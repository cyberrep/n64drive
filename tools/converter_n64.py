#!/usr/bin/env python3
# converter_n64.py
# N64DRIVE - Copyright (c) 2026 CyberRep. Todos os direitos reservados.
# Summary:
#   Converte no PC as suas imagens para o formato do menu do N64DRIVE e põe no
#   cartão, em pacotes .pak ou em arquivos soltos. Faz a mesma conta da página
#   (index.html). O formato em si está em formato_n64.py.
#
#   Pastas de origem, dentro da pasta das mídias:
#     covers  (ou Named_Boxarts)   caixas
#     carts                        fotos de cartucho
#     screenshots (ou Named_Snaps) telas
#     videos                       vídeos dos jogos (precisa do ffmpeg)
#     music                        músicas de fundo, até 30 (precisa do ffmpeg)
#   A imagem tem o nome do jogo; as etiquetas (USA), [!] podem ser outras.
#
#   Uso: converter_n64.py                                   pergunta tudo
#        converter_n64.py --midias PASTA --cartao E:\\ [--formato pak|solto]
#                         [--capa caixa|cartucho] [--segundos 30] [--substituir]
#                         [--idioma pt|en|es]
#   Só converte o que falta no cartão e o que mudou na origem.
#   Precisa de Python 3.9 ou mais novo, com: pip install pillow numpy
import argparse
import os
import re
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed

try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageOps
except ImportError:
    sys.exit("Falta instalar / missing: pip install pillow numpy")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formato_n64 as F
import video_n64 as V

PIC_W, PIC_H = 140, 104
CART_BG = (22, 26, 40)
IMG = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif")
SOURCES = {"covers": {"covers", "cover", "capas", "capa", "boxart", "boxarts", "named_boxarts"},
           "carts": {"carts", "cart", "cartuchos", "cartucho", "cartridges"},
           "screenshots": {"screenshots", "screenshot", "telas", "tela", "snaps", "snap", "named_snaps"},
           "videos": {"videos", "video", "vídeos", "vídeo"},
           "music": {"music", "musica", "musicas", "música", "músicas", "bgm"}}
EXTS = {"videos": V.VID, "music": V.AUD}
# As pastas da raiz que o menu também pula.
SYSTEM = {"ed64", "ed64p", "n64drive", "menu", "system volume information", "$recycle.bin"}
REGIONS = {"usa": "usa", "u": "usa", "us": "usa", "europe": "europe", "e": "europe", "eu": "europe",
           "japan": "japan", "j": "japan", "jp": "japan"}


# ---------------------------------------------------------------- idioma
# O português é a chave: [inglês, espanhol].
TXT = {
    "Pasta das imagens": ["Images folder", "Carpeta de las imágenes"],
    "Cartão SD": ["SD card", "Tarjeta SD"],
    "Formato (pak = um pacote, solto = um arquivo por imagem)": ["Format (pak = one pack, solto = one file per image)", "Formato (pak = un paquete, solto = un archivo por imagen)"],
    "Capa (caixa ou cartucho)": ["Cover (caixa = game box, cartucho = cartridge)", "Portada (caixa = caja del juego, cartucho = cartucho)"],
    " ou ": [" or ", " o "],
    "Não achei a pasta: ": ["Folder not found: ", "No encontré la carpeta: "],
    "Achei: %s. Jogos no cartão: %d": ["Found: %s. Games on the card: %d", "Encontré: %s. Juegos en la tarjeta: %d"],
    "Nenhum jogo (.z64, .v64 ou .n64) no cartão.": ["No games (.z64, .v64 or .n64) on the card.", "Ningún juego (.z64, .v64 o .n64) en la tarjeta."],
    "ERRO em %s: %s": ["ERROR in %s: %s", "ERROR en %s: %s"],
    "%s: %d de %d": ["%s: %d of %d", "%s: %d de %d"],
    "%s: %d gravadas, %d já estavam, %d sem imagem": ["%s: %d written, %d already there, %d without an image", "%s: %d grabadas, %d ya estaban, %d sin imagen"],
    "... e mais %d": ["... and %d more", "... y %d más"],
    "vídeos: %d ficaram de fora. Falta o ffmpeg: winget install -e --id Gyan.FFmpeg": ["videos: %d left out. ffmpeg is missing: winget install -e --id Gyan.FFmpeg", "vídeos: %d quedaron fuera. Falta ffmpeg: winget install -e --id Gyan.FFmpeg"],
    "vídeos: %d de %d": ["videos: %d of %d", "vídeos: %d de %d"],
    "vídeos: %d gravados, %d já estavam": ["videos: %d written, %d already there", "vídeos: %d grabados, %d ya estaban"],
    "falta o ffmpeg: winget install -e --id Gyan.FFmpeg": ["ffmpeg is missing: winget install -e --id Gyan.FFmpeg", "falta ffmpeg: winget install -e --id Gyan.FFmpeg"],
    "música: ": ["music: ", "música: "],
    "músicas: %d gravadas, %d já estavam": ["music: %d written, %d already there", "músicas: %d grabadas, %d ya estaban"],
    ", %d de fora (o menu usa até %d)": [", %d left out (the menu uses up to %d)", ", %d fuera (el menú usa hasta %d)"],
    "Terminou com %d erros.": ["Finished with %d errors.", "Terminó con %d errores."],
    "Pronto. Ejete o cartão antes de tirar.": ["Done. Eject the card before removing it.", "Listo. Expulsa la tarjeta antes de sacarla."],
    "Interrompido. O que não chegou a ser gravado ficou de fora.": ["Stopped. Anything not written yet was left out.", "Interrumpido. Lo que no llegó a grabarse quedó fuera."],
    "ERRO: %s": ["ERROR: %s", "ERROR: %s"],
    "Aperte Enter para fechar.": ["Press Enter to close.", "Pulsa Enter para cerrar."],
    "o ffmpeg falhou": ["ffmpeg failed", "ffmpeg falló"],
    "não tem som": ["it has no sound", "no tiene sonido"],
    "não tem vídeo": ["it has no video", "no tiene vídeo"],
}
LANGS = ("pt", "en", "es")
lang = "pt"


def t(text):
    return text if lang == "pt" else TXT.get(text, (text, text))[lang == "es"]


# ---------------------------------------------------------------- nomes
def norm(name):
    s = re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", name).replace(" _ ", " & ")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not "\u0300" <= c <= "\u036f").lower().replace("&", " and ")
    s = re.sub(r",\s*(the|a|an)\b", " ", s)
    s = re.sub(r"^\s*(the|a|an)\s+", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def regions(name):
    return [REGIONS[p.strip().lower()] for tag in re.findall(r"\(([^)]*)\)", name) for p in tag.split(",")
            if p.strip().lower() in REGIONS]


def best(files, game):
    """Entre as imagens do mesmo título: a de nome igual, a da mesma região,
    USA, Europa e a primeira."""
    mine = regions(game)[:1]

    def score(p):
        stem = os.path.splitext(os.path.basename(p))[0]
        r = regions(stem)
        return (stem.lower() == game.lower(), bool(mine and mine[0] in r), "usa" in r, "europe" in r)
    return max(sorted(files), key=score)


def read_sources(root):
    out = {k: {} for k in SOURCES}
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        kind = next((k for part in reversed(os.path.relpath(d, root).split(os.sep)) for k in SOURCES if part.lower() in SOURCES[k]), None)
        if not kind:
            continue
        for f in files:
            if f.lower().endswith(EXTS.get(kind, IMG)) and not f.startswith("."):
                out[kind].setdefault(norm(os.path.splitext(f)[0]), []).append(os.path.join(d, f))
    return out


def read_games(card):
    games = set()
    for d, dirs, files in os.walk(card):
        top = os.path.abspath(d) == os.path.abspath(card)
        dirs[:] = [x for x in dirs if not x.startswith(".") and not (top and x.lower() in SYSTEM)]
        for f in files:
            if re.search(r"\.[znv]64$", f, re.I) and not f.startswith(".") and not is_menu(os.path.join(d, f)):
                games.add(f[:-4])
    return sorted(games, key=str.lower)


def is_menu(path):
    with open(path, "rb") as f:
        h = f.read(64)
    return h[:1] == b"\x80" and h[0x20:0x28] == b"N64DRIVE"


# ---------------------------------------------------------------- imagem
_C = np.arange(256) / 255.0
LIN = np.where(_C <= 0.04045, _C / 12.92, ((_C + 0.055) / 1.055) ** 2.4)


def weights(n, m):
    """A média por área: quanto de cada ponto de origem cai em cada destino."""
    edge = np.arange(m + 1) * n / m
    lo, hi, k = edge[:-1, None], edge[1:, None], np.arange(n)[None]
    return np.clip(np.minimum(hi, k + 1) - np.maximum(lo, k), 0, None) / (hi - lo)


def load(path):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGBA")
    back = Image.new("RGBA", im.size, CART_BG + (255,))
    return Image.alpha_composite(back, im).convert("RGB")


def draw_cart(art):
    """O cartucho com a arte na etiqueta, como o da página."""
    k = 4
    out = Image.new("RGB", (PIC_W * k, PIC_H * k), CART_BG)

    def box(x, y, w, h, r, a, b):
        m = Image.new("L", out.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((x * k, y * k, (x + w) * k - 1, (y + h) * k - 1), r * k, 255)
        ramp = np.linspace(a, b, h * k)[:, None, :].repeat(w * k, 1).round().astype("uint8")
        full = Image.new("RGB", out.size)
        full.paste(Image.fromarray(ramp), (x * k, y * k))
        out.paste(full, (0, 0), m)

    def art_at(s):
        im = art.resize((max(1, round(art.width * s * k)), max(1, round(art.height * s * k))), Image.LANCZOS)
        return im, (round(70 * k - im.width / 2), round(53 * k - im.height / 2))
    box(6, 5, 128, 105, 16, (58, 62, 74), (58, 62, 74))
    box(7, 6, 126, 104, 15, (158, 162, 174), (96, 100, 112))
    for x in (7, 124):
        ImageDraw.Draw(out).rectangle((x * k, 88 * k, (x + 9) * k - 1, 104 * k - 1), (74, 78, 90))
    box(17, 17, 106, 72, 6, (40, 43, 52), (40, 43, 52))
    label = Image.new("RGB", out.size)
    label.paste(*art_at(max(104 / art.width, 70 / art.height)))
    if art.width < art.height * 1.15:
        label = label.point(lambda v: v // 3)
        label.paste(*art_at(min(104 / art.width, 70 / art.height)))
    m = Image.new("L", out.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((18 * k, 18 * k, 122 * k - 1, 88 * k - 1), 5 * k, 255)
    out.paste(label, (0, 0), m)
    return out


def shrink(im, max_w, max_h):
    """A imagem inteira na medida pedida: média por área em luz linear, nitidez
    leve e 5 bits por cor. Devolve h x w x 3, de 0 a 31."""
    s = min(max_w / im.width, max_h / im.height)
    w, h = max(1, int(im.width * s + 0.5)), max(1, int(im.height * s + 0.5))
    if s > 1:
        v = np.asarray(im.resize((w, h), Image.BICUBIC), dtype=float)
    else:
        if im.width * im.height > 4e6:
            p = (4e6 / (im.width * im.height)) ** 0.5
            im = im.resize((max(w, round(im.width * p)), max(h, round(im.height * p))), Image.BOX)
        a = LIN[np.asarray(im)]
        a = np.stack([weights(im.height, h) @ a[..., c] @ weights(im.width, w).T for c in range(3)], -1)
        v = 255 * np.where(a <= 0.0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, 1) ** (1 / 2.4) - 0.055)
    p = np.pad(v, ((1, 1), (1, 1), (0, 0)), "edge")
    v = v + (4 * v - p[1:-1, :-2] - p[1:-1, 2:] - p[:-2, 1:-1] - p[2:, 1:-1]) / 5
    return np.clip(np.floor(v * 31 / 255 + 0.5), 0, 31).astype("uint16")


# ---------------------------------------------------------------- o trabalho
def convert(sources, kind, game, cart):
    """A imagem do jogo no formato do menu, um .tex por tamanho, ou None. Cada
    tamanho é feito da imagem original."""
    key = norm(game)
    if kind == "covers" and cart and key in sources["carts"]:
        im = load(best(sources["carts"][key], game))
    elif key not in sources[kind]:
        return None
    else:
        im = load(best(sources[kind][key], game))
        if kind == "covers" and cart:
            im = draw_cart(im)
    return [F.encode(shrink(im, w, h)) for _, w, h in F.SIZES[kind]]


def source_time(sources, kind, game, cart):
    """Quando a imagem de origem mudou pela última vez (0 = não há)."""
    key = norm(game)
    files = (cart and kind == "covers" and sources["carts"].get(key)) or sources[kind].get(key)
    return os.path.getmtime(best(files, game)) if files else 0


def note_media(card, covers, pak, cart):
    """Anota para a página: o formato e as capas que são da pessoa."""
    path = os.path.join(card, ".n64", "config", "n64media.ode")
    old = ""
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            old = f.read()
    mine = {l[4:] for l in old.splitlines() if l.startswith("sua=")} | {g.lower() for g in covers}
    style = next((l for l in old.splitlines() if l.startswith("capas=")), "capas=" + ("cartucho" if cart else "caixa"))
    text = "#N64MEDIA\n%s\nformato=%s\n%s#END#\n" % (style, "pak" if pak else "solto", "".join("sua=%s\n" % g for g in sorted(mine)))
    if text != old:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        F.write(path, text.encode("utf-8"))


def ask(text, default):
    return input("%s [%s]: " % (text, default)).strip().strip('"') or default


def choose(text, options):
    while True:
        v = ask("%s: %s" % (text, t(" ou ").join(options)), options[0]).lower()
        if v in options:
            return v


# ---------------------------------------------------------------- vídeo e música
def music_name(path, used):
    """O menu mostra o nome do arquivo, com até 23 bytes."""
    full, k = os.path.splitext(os.path.basename(path))[0].strip(), 1
    while True:
        tail = "" if k == 1 else " %d" % k
        name = full.encode("utf-8")[:V.NAME_MAX - len(tail)].decode("utf-8", "ignore").strip() + tail
        if name.lower() not in used:
            return name
        k += 1


def convert_videos(sources, games, card, secs, again):
    """Devolve quantos deram erro."""
    folder = os.path.join(card, ".n64", "videos")
    os.makedirs(folder, exist_ok=True)
    has, todo, kept, bad = {f.lower() for f in os.listdir(folder)}, [], 0, 0
    for g in games:
        files = sources["videos"].get(norm(g))
        if g.lower() + ".cvd" in has and not (again and files):
            kept += 1
        elif files:
            todo.append((g, best(files, g)))
    if not V.tool():
        need = [x for x in todo if not x[1].lower().endswith(".cvd")]
        if need:
            print(t("vídeos: %d ficaram de fora. Falta o ffmpeg: winget install -e --id Gyan.FFmpeg") % len(need))
        todo = [x for x in todo if x not in need]
    pool = ThreadPoolExecutor(os.cpu_count() or 2)
    try:
        jobs = {pool.submit(V.save_video, folder, g, f, secs): g for g, f in todo}
        for n, j in enumerate(as_completed(jobs), 1):
            if j.exception():
                bad += 1
                print("\n  " + t("ERRO em %s: %s") % (jobs[j], t(str(j.exception()))))
            print("\r" + t("vídeos: %d de %d") % (n, len(jobs)), end="", flush=True)
    finally:
        pool.shutdown(wait=True, cancel_futures=True)
    print("\r" + t("vídeos: %d gravados, %d já estavam") % (len(todo) - bad, kept) + " " * 12)
    return bad


def convert_music(sources, card, again):
    folder = os.path.join(card, ".n64", "music")
    os.makedirs(folder, exist_ok=True)
    has = {f[:-4].lower() for f in os.listdir(folder) if f.lower().endswith(".adp") and not f.startswith(".")}
    files = sorted((f for l in sources["music"].values() for f in l), key=lambda f: os.path.basename(f).lower())
    used, new, kept, over, bad = set(), 0, 0, 0, 0
    for f in files:
        name = music_name(f, used)
        used.add(name.lower())
        if name.lower() in has and not again:
            kept += 1
        elif name.lower() not in has and len(has) >= V.MUSIC_MAX:
            over += 1
        else:
            try:
                if not V.tool() and not f.lower().endswith(".adp"):
                    raise RuntimeError(t("falta o ffmpeg: winget install -e --id Gyan.FFmpeg"))
                F.write(os.path.join(folder, name + ".adp"), V.music(f))
                has.add(name.lower())
                new += 1
                print("  " + t("música: ") + name)
            except Exception as e:
                bad += 1
                print("  " + t("ERRO em %s: %s") % (os.path.basename(f), t(str(e))))
    print(t("músicas: %d gravadas, %d já estavam") % (new, kept) + (t(", %d de fora (o menu usa até %d)") % (over, V.MUSIC_MAX) if over else ""))
    return bad


def main():
    global lang
    sys.stdout.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description="Converte imagens para o menu do N64DRIVE.")
    ap.add_argument("--midias", help="pasta com covers, carts, screenshots, videos e music")
    ap.add_argument("--cartao", help="o cartão SD (ou uma pasta com os jogos)")
    ap.add_argument("--formato", choices=("pak", "solto"), help="um pacote por tipo de imagem, ou um arquivo por imagem")
    ap.add_argument("--capa", choices=("caixa", "cartucho"))
    ap.add_argument("--segundos", type=int, default=30, help="duração máxima de cada vídeo (padrão 30)")
    ap.add_argument("--substituir", action="store_true", help="refaz também o que já está no cartão")
    ap.add_argument("--idioma", choices=LANGS, help="idioma das mensagens / language / idioma")
    a = ap.parse_args()
    quiet = a.midias and a.cartao
    lang = a.idioma or ("pt" if quiet else choose("Idioma / Language", LANGS))
    a.midias = a.midias or ask(t("Pasta das imagens"), os.getcwd())
    a.cartao = a.cartao or ask(t("Cartão SD"), "E:\\")
    a.formato = a.formato or ("pak" if quiet else choose(t("Formato (pak = um pacote, solto = um arquivo por imagem)"), ("pak", "solto")))
    a.capa = a.capa or ("caixa" if quiet else choose(t("Capa (caixa ou cartucho)"), ("caixa", "cartucho")))
    for d in (a.midias, a.cartao):
        if not os.path.isdir(d):
            sys.exit(t("Não achei a pasta: ") + d)
    sources, games = read_sources(a.midias), read_games(a.cartao)
    print(t("Achei: %s. Jogos no cartão: %d") % (", ".join("%s %d" % (k, sum(map(len, v.values()))) for k, v in sources.items()), len(games)))
    if not games:
        sys.exit(t("Nenhum jogo (.z64, .v64 ou .n64) no cartão."))
    bad = 0
    for kind in ("covers", "screenshots"):
        store, new, kept, lost = F.Store(os.path.join(a.cartao, ".n64"), kind, games), {}, 0, []
        for n, g in enumerate(games, 1):
            since = store.since(g)
            if not a.substituir and since is not None and since >= source_time(sources, kind, g, a.capa == "cartucho"):
                kept += 1
                continue
            try:
                data = convert(sources, kind, g, a.capa == "cartucho")
            except Exception as e:
                bad += 1
                print("\n  " + t("ERRO em %s: %s") % (g, e))
                continue
            if data:
                new[g] = data
            elif any(store.held(i, g) for i in range(len(store.sizes))):
                kept += 1
            else:
                lost.append(g)
            print("\r" + t("%s: %d de %d") % (kind, n, len(games)), end="", flush=True)
        store.save(new, games, a.formato == "pak")
        if kind == "covers":
            note_media(a.cartao, new, a.formato == "pak", a.capa == "cartucho")
        print("\r" + t("%s: %d gravadas, %d já estavam, %d sem imagem") % (kind, len(new), kept, len(lost)) + " " * 12)
        for g in lost[:20]:
            print("    " + g)
        if len(lost) > 20:
            print("    " + t("... e mais %d") % (len(lost) - 20))
    if sources["videos"]:
        bad += convert_videos(sources, games, a.cartao, max(1, min(a.segundos, 2400)), a.substituir)
    if sources["music"]:
        bad += convert_music(sources, a.cartao, a.substituir)
    print(t("Terminou com %d erros.") % bad if bad else t("Pronto. Ejete o cartão antes de tirar."))
    return int(bad != 0)


if __name__ == "__main__":
    try:
        code = main()
    except KeyboardInterrupt:
        code = "\n" + t("Interrompido. O que não chegou a ser gravado ficou de fora.")
    except (SystemExit, OSError) as e:
        code = getattr(e, "code", None) if isinstance(e, SystemExit) else t("ERRO: %s") % e
    # Aberto com dois cliques, a janela espera antes de fechar.
    if len(sys.argv) == 1:
        print(code if isinstance(code, str) else "")
        input(t("Aperte Enter para fechar."))
    sys.exit(code)
