# 🛠️ Conversor de PC — Manual

[← Volver al inicio](../README.es.md) · [English](MANUAL.md) · [Português](MANUAL.pt.md) · **Español**

> 🌐 **La mayoría de las personas no necesita este conversor.** La [página web](https://cyberrep.github.io/n64drive/) prepara la tarjeta desde el navegador, sin instalar nada: mira el **[manual de la página](SITE.es.md)**. Usa el conversor si tienes muchas imágenes o vídeos tuyos, o vídeos en `.avi` y otros formatos que el navegador no abre.

Convierte al formato del menú **tus** portadas, capturas, vídeos y músicas y los graba en la tarjeta. Solo hace lo que falta y lo que cambió. **No descarga nada, no copia el menú y no toca tus juegos.**

---

## ✅ Instalación (Windows 10 y 11)

Descarga los **tres archivos** de la carpeta [`tools/`](../tools) y déjalos juntos: `converter_n64.py`, `formato_n64.py` y `video_n64.py`.

Abre **PowerShell** o el **Símbolo del sistema** y pega los comandos, uno por uno.

**1. Python** (3.9 o más nuevo)

```
winget install -e --id Python.Python.3.12
```

**2. FFmpeg** (solo para vídeos y músicas)

```
winget install -e --id Gyan.FFmpeg
```

**3. Cierra y abre PowerShell de nuevo** e instala las bibliotecas:

```
py -m pip install pillow numpy
```

En **Linux** y **macOS**, instala `python3` y `ffmpeg` y ejecuta `python3 -m pip install pillow numpy`.

---

## 📁 Prepara la carpeta de los medios

Una carpeta del ordenador, con las subcarpetas que quieras usar:

| Subcarpeta | Qué va en ella |
|---|---|
| `covers` | Imágenes de la caja del juego |
| `carts` | Fotos del cartucho |
| `screenshots` | Capturas del juego |
| `videos` | Vídeos de los juegos |
| `music` | Músicas de fondo, hasta 30 |

Las imágenes y los vídeos llevan el **nombre del juego**. Las etiquetas, como `(USA)` y `[!]`, pueden ser otras. Imágenes: `.png`, `.jpg`, `.webp`, `.bmp` o `.gif`.

---

## 🚀 La forma fácil

Ejecútalo sin opciones y responde a las preguntas:

```
py converter_n64.py
```

La primera es el idioma. Después pregunta la carpeta de las imágenes, la tarjeta SD, el formato y el tipo de portada.

## ⚙️ Línea de comandos

```
py converter_n64.py --idioma es --midias "C:\Medios N64" --cartao E:\ --formato pak --capa caixa
```

| Opción | Qué hace |
|---|---|
| `--midias "<carpeta>"` | La carpeta de los medios. |
| `--cartao <unidad>` | La tarjeta SD, o una carpeta con los juegos. |
| `--formato pak\|solto` | Un paquete por tipo de imagen (`pak`), o un archivo por imagen (`solto`). |
| `--capa caixa\|cartucho` | Usa la caja del juego (`caixa`) o el cartucho como portada. |
| `--segundos N` | Duración máxima de cada vídeo, en segundos. Por defecto, 30. |
| `--substituir` | Rehace también lo que ya está en la tarjeta. |
| `--idioma pt\|en\|es` | El idioma de los mensajes. |

---

## 📦 Qué graba en la tarjeta

| Dónde | Qué es |
|---|---|
| `.n64/covers/` | Portadas, en dos tamaños |
| `.n64/screenshots/` | Capturas, en dos tamaños |
| `.n64/videos/` | Vista previa en vídeo (`.cvd`) y su sonido (`.adp`) |
| `.n64/music/` | Músicas de fondo (`.adp`) |

## 💡 Consejos

- Un vídeo de 30 segundos ocupa hasta unos 5 MB; una música, 2 MB por minuto.
- Cada paquete `.pak` hecho por el conversor lleva hasta 8.000 imágenes. Con más, usa `--formato solto`.
- ¿No aparecen los vídeos? En el menú, elige **Vídeo** en *Opciones → Apariencia → MEDIOS*.
- Los datos de los juegos (año, género, distribuidora) los graba la [página](SITE.es.md).
