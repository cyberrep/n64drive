# 🛠️ PC converter — Manual

[← Back to the start](../README.md) · **English** · [Português](MANUAL.pt.md) · [Español](MANUAL.es.md)

> 🌐 **Most people don't need this converter.** The [web page](https://cyberrep.github.io/n64drive/) sets up the card in the browser with nothing to install: see the **[page manual](SITE.md)**. Use the converter if you have many images or videos of your own, or videos in `.avi` and other formats the browser can't open.

It converts **your own** covers, screenshots, videos and music to the menu's format and writes them to the card. It only does what is missing or has changed. **It doesn't download anything, copy the menu or touch your games.**

---

## ✅ Installation (Windows 10 and 11)

Download the **three files** in the [`tools/`](../tools) folder and keep them together: `converter_n64.py`, `formato_n64.py` and `video_n64.py`.

Open **PowerShell** or the **Command Prompt** and paste the commands, one at a time.

**1. Python** (3.9 or newer)

```
winget install -e --id Python.Python.3.12
```

**2. FFmpeg** (only for videos and music)

```
winget install -e --id Gyan.FFmpeg
```

**3. Close and reopen PowerShell**, then install the libraries:

```
py -m pip install pillow numpy
```

On **Linux** and **macOS**, install `python3` and `ffmpeg` and run `python3 -m pip install pillow numpy`.

---

## 📁 Prepare the media folder

A folder on your computer, with whichever subfolders you want to use:

| Subfolder | What goes in it |
|---|---|
| `covers` | Game box images |
| `carts` | Cartridge photos |
| `screenshots` | Game screenshots |
| `videos` | Game videos |
| `music` | Background music, up to 30 tracks |

Images and videos are **named after the game**. Tags such as `(USA)` and `[!]` may differ. Images: `.png`, `.jpg`, `.webp`, `.bmp` or `.gif`.

---

## 🚀 The easy way

Run it with no options and answer the questions:

```
py converter_n64.py
```

The first one is the language. Then it asks for the images folder, the SD card, the format and the kind of cover.

## ⚙️ Command line

```
py converter_n64.py --idioma en --midias "C:\N64 Media" --cartao E:\ --formato pak --capa caixa
```

| Option | What it does |
|---|---|
| `--midias "<folder>"` | The media folder. |
| `--cartao <drive>` | The SD card, or a folder with the games. |
| `--formato pak\|solto` | One pack per kind of image (`pak`), or one file per image (`solto`). |
| `--capa caixa\|cartucho` | Uses the game box (`caixa`) or the cartridge (`cartucho`) as the cover. |
| `--segundos N` | Maximum length of each video, in seconds. Default 30. |
| `--substituir` | Also redoes what is already on the card. |
| `--idioma pt\|en\|es` | Language of the messages. |

---

## 📦 What it writes to the card

| Where | What it is |
|---|---|
| `.n64/covers/` | Covers, in two sizes |
| `.n64/screenshots/` | Screenshots, in two sizes |
| `.n64/videos/` | Video preview (`.cvd`) and its sound (`.adp`) |
| `.n64/music/` | Background music (`.adp`) |

## 💡 Tips

- A 30-second video takes up to about 5 MB; music takes 2 MB per minute.
- Each `.pak` pack made by the converter holds up to 8,000 images. For more than that, use `--formato solto`.
- Videos not showing? In the menu, choose **Video** in *Options → Appearance → MEDIA*.
- Game details (year, genre, publisher) are written by the [page](SITE.md).
