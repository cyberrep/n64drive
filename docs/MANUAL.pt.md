# 🛠️ Conversor de PC — Manual

[← Voltar ao início](../README.pt.md) · [English](MANUAL.md) · **Português** · [Español](MANUAL.es.md)

> 🌐 **A maioria das pessoas não precisa deste conversor.** A [página web](https://cyberrep.github.io/n64drive/) prepara o cartão pelo navegador, sem instalar nada: veja o **[manual da página](SITE.pt.md)**. Use o conversor se você tem muitas imagens ou vídeos seus, ou vídeos em `.avi` e outros formatos que o navegador não abre.

Ele converte para o formato do menu as **suas** capas, telas, vídeos e músicas e grava no cartão. Só faz o que falta e o que mudou. **Não baixa nada, não copia o menu e não mexe nos seus jogos.**

---

## ✅ Instalação (Windows 10 e 11)

Baixe os **três arquivos** da pasta [`tools/`](../tools) e deixe-os juntos: `converter_n64.py`, `formato_n64.py` e `video_n64.py`.

Abra o **PowerShell** ou o **Prompt de Comando** e cole os comandos, um de cada vez.

**1. Python** (3.9 ou mais novo)

```
winget install -e --id Python.Python.3.12
```

**2. FFmpeg** (só para vídeos e músicas)

```
winget install -e --id Gyan.FFmpeg
```

**3. Feche e abra o PowerShell de novo** e instale as bibliotecas:

```
py -m pip install pillow numpy
```

No **Linux** e no **macOS**, instale `python3` e `ffmpeg` e rode `python3 -m pip install pillow numpy`.

---

## 📁 Prepare a pasta das mídias

Uma pasta do computador, com as subpastas que você quiser usar:

| Subpasta | O que vai nela |
|---|---|
| `covers` | Imagens da caixa do jogo |
| `carts` | Fotos do cartucho |
| `screenshots` | Telas do jogo |
| `videos` | Vídeos dos jogos |
| `music` | Músicas de fundo, até 30 |

As imagens e os vídeos têm o **nome do jogo**. As etiquetas, como `(USA)` e `[!]`, podem ser outras. Imagens: `.png`, `.jpg`, `.webp`, `.bmp` ou `.gif`.

---

## 🚀 Jeito fácil

Rode sem opções e responda as perguntas:

```
py converter_n64.py
```

A primeira é o idioma. Depois ele pergunta a pasta das imagens, o cartão SD, o formato e o tipo de capa.

## ⚙️ Linha de comando

```
py converter_n64.py --midias "C:\Midias N64" --cartao E:\ --formato pak --capa caixa
```

| Opção | O que faz |
|---|---|
| `--midias "<pasta>"` | A pasta das mídias. |
| `--cartao <unidade>` | O cartão SD, ou uma pasta com os jogos. |
| `--formato pak\|solto` | Um pacote por tipo de imagem, ou um arquivo por imagem. |
| `--capa caixa\|cartucho` | Usa a caixa do jogo ou o cartucho como capa. |
| `--segundos N` | Duração máxima de cada vídeo. Padrão 30. |
| `--substituir` | Refaz também o que já está no cartão. |
| `--idioma pt\|en\|es` | O idioma das mensagens. |

---

## 📦 O que ele grava no cartão

| Onde | O que é |
|---|---|
| `.n64/covers/` | Capas, em dois tamanhos |
| `.n64/screenshots/` | Telas, em dois tamanhos |
| `.n64/videos/` | Prévia em vídeo (`.cvd`) e o som dela (`.adp`) |
| `.n64/music/` | Músicas de fundo (`.adp`) |

## 💡 Dicas

- Um vídeo de 30 segundos ocupa até uns 5 MB; uma música, 2 MB por minuto.
- Cada pacote `.pak` feito pelo conversor leva até 8.000 imagens. Com mais que isso, use `--formato solto`.
- Vídeos não aparecem? No menu, escolha **Vídeo** em *Opções → Aparência → MÍDIAS*.
- Os dados dos jogos (ano, gênero, produtora) são gravados pela [página](SITE.pt.md).
