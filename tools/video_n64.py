#!/usr/bin/env python3
# video_n64.py
# N64DRIVE - Copyright (c) 2026 CyberRep. Todos os direitos reservados.
# Summary:
#   Música (.adp, IMA ADPCM) e vídeo (.cvd, Cinepak) do menu do N64DRIVE, a
#   partir de qualquer arquivo que o ffmpeg abra. É usado pelo converter_n64.py.
#   O ffmpeg pode estar no PATH ou ao lado deste arquivo.
import os
import shutil
import struct
import subprocess
import tempfile
from array import array

import formato_n64 as F

W, H, FPS, GOP = 320, 240, 15, 75
MUSIC_RATE, VIDEO_RATE = 32000, 22050
MUSIC_MAX, NAME_MAX = 30, 23
VID = (".cvd", ".mp4", ".m4v", ".webm", ".mov", ".mkv", ".avi", ".mpg", ".mpeg", ".wmv", ".flv")
AUD = (".adp", ".mp3", ".ogg", ".oga", ".opus", ".wav", ".flac", ".m4a", ".aac", ".wma")
BLOCK = 1024
INDEX = (-1, -1, -1, -1, 2, 4, 6, 8)
STEP = [7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118,
        130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963, 1060,
        1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484,
        7132, 7845, 8630, 9493, 10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767]


def tool():
    """O ffmpeg do PC, ou None."""
    here = os.path.dirname(os.path.abspath(__file__))
    return shutil.which("ffmpeg") or shutil.which("ffmpeg", path=here)


def run(args):
    r = subprocess.run([tool(), "-v", "error", "-nostdin", "-y"] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode:
        lines = r.stderr.decode("utf-8", "replace").strip().splitlines()
        raise RuntimeError(lines[-1] if lines else "o ffmpeg falhou")
    return r.stdout


# ---------------------------------------------------------------- som
def nibbles(pcm, pred, idx):
    """Os 4 bits de cada ponto, com a mesma conta do menu."""
    out = bytearray(len(pcm))
    for i, x in enumerate(pcm):
        st = STEP[idx]
        d, n, v = x - pred, 0, st >> 3
        if d < 0:
            n, d = 8, -d
        if d >= st:
            n |= 4
            d -= st
            v += st
        if d >= st >> 1:
            n |= 2
            d -= st >> 1
            v += st >> 1
        if d >= st >> 2:
            n |= 1
            v += st >> 2
        pred = max(-32768, pred - v) if n & 8 else min(32767, pred + v)
        idx = max(0, min(88, idx + INDEX[n & 7]))
        out[i] = n
    return out, idx


def adp(pcm, chans, rate):
    """pcm: array de 16 bits, com os canais intercalados."""
    n, per = len(pcm) // chans, 2040 if chans == 1 else 1016
    out = [struct.pack(">4sHHIIHHI", b"N64A", 1, chans, rate, n, BLOCK, per, 0).ljust(512, b"\0")]
    idx = []
    for c in range(chans):
        first = pcm[c:32 * chans:chans]
        mean = sum(abs(b - a) for a, b in zip(first, first[1:])) / max(1, len(first) - 1)
        idx.append(next((i for i, s in enumerate(STEP) if s >= mean), 88))
    for at in range(0, n, per):
        head, bits = b"", []
        for c in range(chans):
            part = pcm[at * chans + c:(at + per) * chans:chans]
            part.extend([0] * (per - len(part)))
            head += struct.pack(">hBx", part[0], idx[c])
            b, idx[c] = nibbles(part, part[0], idx[c])
            bits.append(b)
        a, b = (bits[0][0::2], bits[0][1::2]) if chans == 1 else bits
        out.append(head + bytes(x << 4 | y for x, y in zip(a, b)))
    return b"".join(out)


def sound(path, chans, rate, secs=None):
    """O som do arquivo em .adp; None se ele não tem som."""
    raw = run(["-i", path, "-vn", "-map", "0:a:0?"] + (["-t", "%.4f" % secs] if secs else []) +
              ["-ac", str(chans), "-ar", str(rate), "-f", "s16le", "-"]) if has_sound(path) else b""
    pcm = array("h")
    pcm.frombytes(raw[:len(raw) // (2 * chans) * 2 * chans])
    if struct.pack("=H", 1) != b"\1\0":
        pcm.byteswap()
    return adp(pcm, chans, rate) if pcm else None


def info(path):
    r = subprocess.run([tool(), "-hide_banner", "-nostdin", "-i", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return [line for line in r.stderr.decode("utf-8", "replace").splitlines() if " Audio: " in line]


def has_sound(path):
    return bool(info(path))


def music(path):
    if path.lower().endswith(".adp"):
        return checked(path, b"N64A")
    lines = info(path)
    data = sound(path, 1 if lines and (" mono" in lines[0] or " 1 channels" in lines[0]) else 2, MUSIC_RATE)
    if not data:
        raise RuntimeError("não tem som")
    return data


# ---------------------------------------------------------------- vídeo
def frames(avi):
    """Os quadros Cinepak de um AVI: [(bytes, é quadro-chave)]."""
    out = []

    def walk(p, end):
        while p + 8 <= end:
            kind, size = struct.unpack_from("<4sI", avi, p)
            if kind in (b"RIFF", b"LIST"):
                walk(p + 12, min(end, p + 8 + size))
            elif kind == b"00dc" and size:
                f = avi[p + 8:p + 8 + size]
                out.append((f, not f[0] & 1))
            p += 8 + size + (size & 1)
    walk(0, len(avi))
    return out


def cvd(list_, w, h, fps):
    table = b"".join(struct.pack(">I", len(f) | key << 31) for f, key in list_)
    body = b"".join(f + bytes(-len(f) % 4) for f, _ in list_)
    return struct.pack(">4s6H4I", b"3DCV", 1, 0, w, h, fps, len(list_), max(len(f) for f, _ in list_), 32 + len(table), len(body), 0) + table + body


def video(path, secs):
    """(.cvd, .adp ou None)"""
    if path.lower().endswith(".cvd"):
        side = os.path.splitext(path)[0] + ".adp"
        return checked(path, b"3DCV"), checked(side, b"N64A") if os.path.isfile(side) else None
    tmp = tempfile.mkdtemp(prefix="n64drive")
    try:
        avi = os.path.join(tmp, "v.avi")
        size = "min(%d/(iw*sar)\\,%d/ih)" % (W, H)
        run(["-i", path, "-t", str(secs), "-an", "-sn",
             "-vf", "scale=w='max(16,round(iw*sar*%s/4)*4)':h='max(16,round(ih*%s/4)*4)':flags=lanczos,setsar=1,fps=%d" % (size, size, FPS),
             "-c:v", "cinepak", "-q:v", "4", "-g", str(GOP), "-min_strips", "3", "-max_strips", "3",
             "-max_extra_cb_iterations", "0", "-threads", "1", avi])
        with open(avi, "rb") as f:
            data = f.read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    list_ = frames(data)
    if not list_:
        raise RuntimeError("não tem vídeo")
    w, h = struct.unpack(">HH", list_[0][0][4:8])
    return cvd(list_, w, h, FPS), sound(path, 1, VIDEO_RATE, len(list_) / FPS)


def checked(path, magic):
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] != magic:
        raise RuntimeError("não é um arquivo do menu: " + os.path.basename(path))
    return data


def save_video(folder, game, path, secs):
    """O som vai antes: com o .cvd no lugar, o vídeo está completo."""
    v, a = video(path, secs)
    side = os.path.join(folder, game + ".adp")
    if a:
        F.write(side, a)
    elif os.path.exists(side):
        os.remove(side)
    F.write(os.path.join(folder, game + ".cvd"), v)
