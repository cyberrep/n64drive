# formato_n64.py
# N64DRIVE - Copyright (c) 2026 CyberRep. Todos os direitos reservados.
# Summary:
#   As imagens do menu no cartão: .tex (uma) e .pak (muitas num arquivo só).
#   O formato está em capas-n64-FORMATO.md; a página faz o mesmo em
#   formato.js e pagina.js. Tudo com o byte maior primeiro.
import os
import struct

HEAD, SECTOR, PAK_MAX, SRC_MAX = 16, 512, 8000, 1024
# Os tamanhos que o menu usa, do maior para o menor: pasta (e pacote) e medida.
SIZES = {"covers": [("large", 280, 208), ("small", 140, 104)],
         "screenshots": [("large", 280, 208), ("medium", 140, 104)]}


def low(name):
    return "".join(c.lower() if "A" <= c <= "Z" else c for c in name)


def name_hash(name):
    """FNV-1a de 32 bits do nome em UTF-8, com A-Z em minúsculas."""
    h = 2166136261
    for c in low(name).encode("utf-8"):
        h = (h ^ c) * 16777619 & 0xFFFFFFFF
    return h


def encode(px):
    """px = h x w x 3, de 0 a 31. Devolve o .tex."""
    h, w, _ = px.shape
    v = px[..., 0] << 11 | px[..., 1] << 6 | px[..., 2] << 1 | 1
    return b"N64T" + struct.pack(">BBHH6x", 1, 0, w, h) + v.astype(">u2").tobytes()


def tex_only(data):
    """O .tex sem a sobra do fim, ou None se não é um .tex que o menu leia."""
    if len(data) < HEAD or data[:6] != b"N64T\1\0":
        return None
    w, h = struct.unpack(">HH", data[6:10])
    size = HEAD + w * h * 2
    return data[:size] if 0 < w <= SRC_MAX and 0 < h <= SRC_MAX and len(data) >= size else None


def from_cel(d):
    """O .cel da página 0.2 (16 bits, sem compressão) em .tex, ou None."""
    if len(d) < 88 or d[:4] != b"CCB " or d[80:84] != b"PDAT" or d[67] & 7 != 6:
        return None
    w, h = struct.unpack(">II", d[72:80])
    row = max(8, (w * 2 + 3) & ~3)
    if not (0 < w <= 320 and 0 < h <= 240) or len(d) < 88 + row * h:
        return None
    px = b"".join(d[88 + y * row:88 + y * row + w * 2] for y in range(h))
    px = struct.unpack(">%dH" % (w * h), px)
    return b"N64T" + struct.pack(">BBHH6x", 1, 0, w, h) + struct.pack(">%dH" % (w * h), *((v & 0x7FFF) << 1 | 1 for v in px))


def pak_read(path):
    """{código: .tex} de um pacote; vazio se não há ou se o menu o recusaria."""
    if not os.path.isfile(path):
        return {}
    with open(path, "rb") as f:
        d = f.read()
    if len(d) < HEAD or d[:5] != b"N64P\1" or struct.unpack(">I", d[8:12])[0] != len(d):
        return {}
    n = struct.unpack(">H", d[6:8])[0]
    first = HEAD + n * 8
    if not 0 < n <= PAK_MAX or first > len(d):
        return {}
    tab = list(struct.iter_unpack(">II", d[HEAD:first]))
    if any(a % SECTOR or not first <= a < len(d) for _, a in tab) or any(x[0] >= y[0] for x, y in zip(tab, tab[1:])):
        return {}
    out = {h: tex_only(d[a:a + HEAD + SRC_MAX * SRC_MAX * 2]) for h, a in tab}
    return {h: t for h, t in out.items() if t}


def pak_build(images):
    """{código: .tex} no pacote inteiro."""
    if not 0 < len(images) <= PAK_MAX:
        raise ValueError(".pak com %d imagens; cabem %d" % (len(images), PAK_MAX))
    keys = sorted(images)
    at = -(-(HEAD + 8 * len(keys)) // SECTOR) * SECTOR
    table, body, start, seen = [], [], at, {}
    for h in keys:
        one = images[h]
        if one not in seen:             # imagem igual entra uma vez só
            seen[one] = at
            body.append(one + bytes(-len(one) % SECTOR))
            at += len(body[-1])
        table.append(struct.pack(">II", h, seen[one]))
    head = b"N64P" + struct.pack(">BBHI4x", 1, 0, len(keys), at) + b"".join(table)
    return head + bytes(start - len(head)) + b"".join(body)


def write(path, data):
    """Grava ao lado, confere e troca no fim: nunca fica um arquivo pela metade."""
    tmp = path + ".tmp"
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        if os.path.getsize(tmp) != len(data):
            raise OSError("não gravou inteiro: " + path)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


class Store:
    """As capas (ou as telas) de um cartão, em todos os tamanhos."""

    def __init__(self, root, kind, games):
        self.sizes = SIZES[kind]
        self.dirs = [os.path.join(root, kind, s[0]) for s in self.sizes]
        self.paks = [pak_read(d + ".pak") for d in self.dirs]
        self.loose = []
        for d in self.dirs:
            files = {}
            for f in (os.listdir(d) if os.path.isdir(d) else ()):
                if f[-4:].lower() in (".tex", ".bmp", ".cel"):
                    files.setdefault(f[:-4].lower(), {})[f[-3:].lower()] = os.path.join(d, f)
            self.loose.append(files)
        by = {}
        for g in games:
            by.setdefault(name_hash(g), set()).add(low(g))
        # Nomes diferentes com o mesmo código: nenhum entra no pacote.
        self.clash = {h for h, v in by.items() if len(v) > 1}

    def files(self, i, g):
        return self.loose[i].get(g.lower(), {})

    def by_hand(self, g):
        """A pessoa pôs um .bmp, ou um .tex num tamanho só: vale para os dois."""
        have = [self.files(i, g) for i in range(len(self.sizes))]
        tex = sum("tex" in f for f in have)
        return any("bmp" in f for f in have) or 0 < tex < len(have)

    def since(self, g):
        """Quando a imagem foi gravada; None se falta um tamanho ou só há o .cel
        antigo. A que a pessoa pôs à mão vale sempre."""
        if self.by_hand(g):
            return float("inf")
        when = []
        for i, d in enumerate(self.dirs):
            if "tex" in self.files(i, g):
                when.append(os.path.getmtime(self.files(i, g)["tex"]))
            elif name_hash(g) in self.paks[i] and name_hash(g) not in self.clash:
                when.append(os.path.getmtime(d + ".pak"))
            else:
                return None
        return min(when)

    def held(self, i, g):
        """A imagem que já está no cartão neste tamanho, em .tex, ou None."""
        f = self.files(i, g)
        h = name_hash(g)
        for ext, fix in (("tex", tex_only), (None, None), ("cel", from_cel)):
            if ext is None:
                if h in self.paks[i] and h not in self.clash:
                    return self.paks[i][h]
            elif ext in f:
                with open(f[ext], "rb") as x:
                    data = fix(x.read())
                if data:
                    return data
        return None

    def save(self, new, games, pak):
        """new = {jogo: [um .tex por tamanho]}. O que já estava e não é novo só
        muda de lugar. Imagem de jogo que não está no cartão fica no pacote."""
        for i, d in enumerate(self.dirs):
            all_, drop = {h: t for h, t in self.paks[i].items() if h not in self.clash}, []
            for g in games:
                h, into = name_hash(g), pak and name_hash(g) not in self.clash
                tex = new[g][i] if g in new else None if self.by_hand(g) else self.held(i, g)
                if not tex:
                    continue
                if into:
                    all_[h] = tex
                else:
                    all_.pop(h, None)
                    f = self.files(i, g).get("tex")
                    if g in new or not f:
                        os.makedirs(d, exist_ok=True)
                        write(f or os.path.join(d, g + ".tex"), tex)
                drop += [p for e, p in self.files(i, g).items() if into or e != "tex"]
            if all_ != self.paks[i]:
                if all_:
                    os.makedirs(os.path.dirname(d), exist_ok=True)
                    write(d + ".pak", pak_build(all_))
                else:
                    os.remove(d + ".pak")
            # Só agora, com a imagem nova gravada, saem as soltas antigas.
            for p in set(drop):
                if os.path.exists(p):
                    os.remove(p)
