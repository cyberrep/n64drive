# 🎮 N64DRIVE — A menu for EverDrive 64 and SummerCart64

**English** · [Português](README.pt.md) · [Español](README.es.md)

A new menu for your **Nintendo 64** flash cartridge, by **Rodrigo Tadeu "CyberRep"**, built the same way as the [3DO ODE](https://github.com/cyberrep/3doode) menu. It comes in **6 languages** (Português, Español, English, Français, Italiano, Deutsch), runs on **NTSC and PAL**, with or without the **Expansion Pak**, and the same file works on every cartridge listed below.

> 🌐 **Start here — prepare your SD card in the browser, with nothing to install:** **[https://cyberrep.github.io/n64drive/](https://cyberrep.github.io/n64drive/)** (Chrome or Edge on a computer). 📖 [Page manual](docs/SITE.md)

> 🧪 **Try it without replacing anything.** `n64drive.z64` opens from the menu already on your cartridge, as if it were a game. Like it? Then replace the menu. [How to install on each cartridge](docs/CART.md).

> 🎮 **In-game menu and cheats.** Hold three buttons and a small window opens over the game: continue, turn cheats on, reset or go back to the menu. [How it works](#️-in-game-menu).

**Current version:** menu **1.3** · [version history](CHANGELOG.md)

> [!CAUTION]
> ### ⚠️ Copy your card first
> Copy the whole SD card to your computer, especially your **saves** and the **original menu**. It takes a few minutes and you only do it once. To go back to the old menu, just put its file back.

---

## 🔌 Which cartridges it works on

| Cartridge | Menu 1.3 |
|---|---|
| **ED64 Plus** (the red one) | ✅ Compatible |
| **EverDrive 64 V1, V2, V2.5 and V3** | ✅ Compatible |
| **EverDrive 64 X5 and X7** | ✅ Compatible |
| **EverDrive 64 PRO** | ✅ Compatible |
| **SummerCart64** | ✅ Compatible |
| **64drive** HW1 and HW2, with firmware 2.05 | 🧪 New: not yet tested on a real board |
| **DreamDrive64**, with our firmware | 🧪 New: not yet tested on a real board. [How to install](docs/CART.md#-dreamdrive64-beta) |

> 💾 **X5 and X7:** the menu tests saving on the board at power on. If the board does not pass, it warns you before starting the game.

The menu finds out which cartridge it is running on and **only shows what that cartridge has**.

---

## ✨ Highlights

| | |
|---|---|
| 🖼️ **6 view modes** | List, Covers, Carousel, Carousel FX, Showcase and Strip. |
| 📺 **Made for your TV** | Tell it how the N64 is connected (CRT TV, LCD over AV cable or RGB with upscaler) and the menu sets the resolution, border and colors. 480i or 240p on any console. |
| 🎮 **In-game menu** | Continue, cheats, reset and return to menu, without leaving the game. |
| 🃏 **Cheats** | A ready-made pack with up to 100 per game, and a screen to write your own with GameShark codes. |
| 🩹 **Translations and modified games** | `.ips`, `.aps`, `.bps`, `.ups` and `.xdelta` patches applied when the game starts. Choose from those in the game's folder, or save the patched game as a new file. The original does not change. |
| 💾 **Saves** | A manager for game saves and the Controller Pak, with the earlier version kept. |
| ⭐ **Favorites, Recent and Statistics** | A most-played ranking and a play counter. |
| 🔎 **Filter and sorting** | Filter by genre and country; sort by name, year, genre, publisher or most played. |
| 🎬 **Video previews with sound** | In the list, on the game page and full screen. The videos are yours: the [PC converter](docs/MANUAL.md) converts them. |
| 🎵 **Sound** | Sound effects, 10 background tracks, your own music and a volume bar. |
| ⏰ **Date and time** | On cartridges with a clock. Without one, nothing is shown. |
| 📚 **Large cards** | Tested with 20 thousand games with the Expansion Pak; about 15 thousand without it. |
| 🧭 **Setup wizard** | The first time, it asks the essentials: language, your TV, how to show the games, sound and background. |
| 🌍 **6 languages** | Switched on the spot. |

---

## 📸 Screens

The screenshots are in Portuguese; the menu has 6 languages.

<table>
<tr>
<td align="center"><b>Main menu</b><br><img src="github/01-menu-principal.png" width="380"></td>
<td align="center"><b>Game description</b><br><img src="github/08-descricao.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>List</b><br><img src="github/02-lista.png" width="380"></td>
<td align="center"><b>Covers</b><br><img src="github/03-capas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Carousel</b><br><img src="github/04-carrossel.png" width="380"></td>
<td align="center"><b>Carousel FX</b><br><img src="github/05-carrossel-fx.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Showcase</b><br><img src="github/06-vitrine.png" width="380"></td>
<td align="center"><b>Strip</b><br><img src="github/07-faixa.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Options</b><br><img src="github/09-opcoes.png" width="380"></td>
<td align="center"><b>Filter</b><br><img src="github/10-filtro.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Statistics</b><br><img src="github/11-estatisticas.png" width="380"></td>
<td align="center"><b>Console information</b><br><img src="github/13-info-console.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>In-game menu</b><br><img src="github/60-menu-no-jogo.png" width="380"></td>
<td align="center"><b>Cheats</b><br><img src="github/61-trapacas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Game options</b><br><img src="github/62-opcoes-do-jogo.png" width="380"></td>
<td align="center"><b>Storage manager</b><br><img src="github/12-gerenciador.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Setup wizard</b><br><img src="github/49-assistente.png" width="380"></td>
<td align="center"><b>Test the cartridge and card</b><br><img src="github/50-diagnostico.png" width="380"></td>
</tr>
</table>

---

## 🚀 Getting started

1. **Copy the whole SD card to your computer.**
2. Open **[the page](https://cyberrep.github.io/n64drive/)** in Chrome or Edge, choose your cartridge and your card. It copies the menu, covers, screenshots and details of your games. 📖 [Step by step](docs/SITE.md)
3. On the N64, open **`n64drive.z64`** from the current menu, like a game.
4. Did it work? Go back to the page and choose to **replace the menu**. It keeps a copy of the old menu next to it.

Prefer to do it by hand? Download the zip for your cartridge from the [releases page](../../releases) and follow the [guide for each cartridge](docs/CART.md).

> 💾 **ED64 Plus and EverDrive V1, V2, V2.5 and X5: press RESET before turning off.** After saving in the game, press RESET and wait for the menu to come back. That is when the save goes to the card. If you just turn the console off, that session's save is lost; the earlier one is kept.
>
> **V3 and X7:** you can turn off after saving. The cartridge battery holds the save, and it goes to the card when you turn the console on again: the menu tells you the game was saved. The first time, check that message with a save you can afford to lose. If the menu says the battery did not hold, use RESET.

---

## 📺 Your TV: the Connection option

The same N64 needs different settings on a CRT and on a flat TV. In *Options → Appearance → SCREEN: N64 EXTRAS → Connection* you say how it is connected and the menu does the rest:

| Connection | Resolution | Screen border | Colors |
|---|---|---|---|
| **CRT TV** | Normal (240p) | Medium | Soft (AV cable) |
| **LCD over AV cable** | High (480i) | Small | Soft (AV cable) |
| **RGB with upscaler** | High (480i) | None | Vivid |
| **Other** | your choice | your choice | your choice |

<p align="center"><img src="github/63-ligacao.png" width="420" alt="The Connection option"></p>

- Both resolutions work **with and without the Expansion Pak**. Without it, in 480i, the menu keeps fewer covers in memory.
- **No picture on the TV?** Press **L, R and Z together**: the resolution changes at once and is saved.
- *Options → Console N64 → Picture adjustment* moves the picture and changes the border.

---

## 🎞️ In-game menu

A small window with **Continue**, **Cheats**, **Reset game** and **Return to menu**.

1. Turn it on in *Options → EverDrive → DURING THE GAME → Menu* and pick the combination: **L + R + C** up, down, left or right. It is off by default.
2. In the game, hold those three buttons for a moment, and only those, on controller 1.

To go straight back without the window, choose under *Return to menu*: **L + R + Z + C down** or **L + R + A + B**, for 1 second.

- **Not every game accepts it.** The **IGM** line on the game page tells you; when it does not, the game starts normally, without the window.
- If a game freezes with it, turn it off for that game only in *Game options → Menu and cheats*.
- On the **EverDrive 64 PRO**, use the RESET button to go back to the menu.

---

## 🃏 Cheats

The `cheats.pak` pack brings cheats from the [Libretro](https://github.com/libretro/libretro-database) collection, up to 100 per game. The menu finds the game by the code inside it: the file name does not matter.

- **Turn on**: on the game page, **START** → *Cheats*. Or in the in-game window, while playing.
- **Write your own**: in the cheat list, **Z**. Type the name and the GameShark codes; START saves.
- **Bring your own file**: a RetroArch `.cht` file named after the game, in `.n64/cheats/`, is used instead of the pack.

---

## 🩹 Game options

**START** on the game page opens what applies only to that game:

| Option | What for |
|---|---|
| **Cheats** | The game's list. |
| **Save type** | If the game does not save, pick the right one. |
| **Game TV mode** | NTSC, PAL or PAL-M. |
| **Menu and cheats** | Turn off if the game freezes with them. |
| **Patch** | Use or ignore a patch. **A** opens the list of those in the game's folder. |
| **FlashRAM as SRAM** | V1 to V3 and ED64 Plus only, in games with FlashRAM saves. Automatic turns it on only for WWF No Mercy. |
| **Chip (CIC)** and **Clear the memory** | For a game stuck on a black screen. Normally leave them on automatic. |

### Patches: choose and save

Put the patch (`.ips`, `.aps`, `.bps`, `.ups` or `.xdelta`) in the same folder as the game, with any name. On the **Patch** option, press **A** to see the list:

| Button | What it does |
|---|---|
| **A** | Chooses the patch. Your choice is remembered. |
| **START** | Plays with it. The game file does not change. |
| **Z** | Saves the patched game as a new `.z64`, in the same folder. |

- If you choose nothing, the menu uses the patch with the same name as the game, if there is one.
- Saving a large game can take several minutes. Do not turn the console off before it ends. Then **turn the console off and on**: the new game shows up in the list.
- The original game and the patch do not change. Once you have tested the new game, you can delete the patch.
- The new game starts with **its own save**, without the progress from the original.
- There is a ready-made folder of community patches, with their authors, in [`patches/`](patches). Tick the option on the [page](https://cyberrep.github.io/n64drive/), which puts each one in the right place on the card: the menu recognizes the game and uses the patch by itself.

> `.xdelta` files must be made without extra compression (`xdelta3 -S none`). With `.bps` and `.xdelta`, the original and the patched game together must fit in 64 MB.

---

## 📺 The menu

### Main menu

Five boxes: **Favorites**, **Games**, **Statistics**, **Recent** and **Options**, with the **Last game** panel below. At the top, the free space on the **SD card** and the **Controller Pak**. At the bottom, one drawn controller per port, lit when a controller is plugged in. On cartridges with a clock, the date and time too.

### 🖼️ The 6 view modes

Choose in *Options → Appearance → GAMES → View*.

| Mode | What it looks like |
|---|---|
| **List** | Names on the left; the game's cover, screenshot or video on the right. |
| **Covers** | A grid of covers. |
| **Carousel** | A large cover in the center and smaller neighbors at the sides. |
| **Carousel FX** | The carousel in perspective, with a floor reflection. |
| **Showcase** | One game at a time: large cover, details and description. |
| **Strip** | The game's screenshot and description on top; a row of covers below. |

A game without a cover shows a drawn cartridge with its name.

### Buttons

| Where | Buttons |
|---|---|
| **Main menu** | D-pad chooses · **A** opens · **START** plays the last game |
| **Games** | **A** game page · **START** plays · **B** back · **C** favorite · **Z** filter |
| **List** | ◄ ► jump by letter · **L / R** turn the page |
| **Carousels** | ▲ ▼ jump by letter |
| **Covers, Showcase and Strip** | **L / R** jump by letter |
| **Game page** | **A** plays · **START** game options · **B** back · **C** favorite · **Z** video · ◄ ► another game · **L / R** description page |
| **Recent and Statistics** | Same as Games, with **Z** to clear the list |
| **Filter** | **A** marks · **C** clears · **B** applies and goes back |
| **Options** | ▲ ▼ move · ◄ ► or **A** change · **B** back |
| **Any screen** | **L + R + Z** changes the resolution |

### Game description

In *Appearance → MEDIA → Description* you choose what is shown: 10 combinations of cover, screenshot and video. In *Appearance → DESCRIPTION*, each detail can be shown or hidden.

<p align="center"><img src="github/21-descricao-arrumacoes.png" width="820" alt="The description layouts"></p>

---

## ⚙ Options — the whole menu

Click a section to open it. Everything is saved to the card automatically (`.n64/config/n64config.ode`).

<details>
<summary><b>🎨 Appearance</b></summary>

**Main menu**

| Option | Values | What it does |
|---|---|---|
| Favorites · Recent · Statistics · Last played | Menu and Games · Main Menu · Games · Off | Where each one appears. |
| Time · Date | Show · Hide | Only with a clock on the cartridge. |
| Card space · Pak space · Controllers | Show · Hide | What the main screen shows. |
| Start screen | Main menu · Games · Favorites · Recent · Last game | Where the console starts. *Last game* opens the game by itself; hold a button to stay in the menu. |

**Games**

| Option | Values | What it does |
|---|---|---|
| View | List · Covers · Carousel · Carousel FX · Showcase · Strip | How the games are shown. |
| Show games | List · Folders | All together or by the card's folders. |
| Sort by | Name · Year · Genre · Publisher · Most played | The order of the list. |
| Remember position | On · Off | Opens Games at the last game played. |
| Game names | Title · File | The title or the file name. |
| Article first | On · Off | "The Legend of Zelda" instead of "Legend of Zelda, The". |
| Name speed | Very slow to Very fast | Scrolling of long names. |
| Letters | UPPERCASE · lowercase · First capital · As in the name | How texts are written. |

**Media**

| Option | Values | What it does |
|---|---|---|
| List | Off · Cover · Screen · Video | What appears next to the list. |
| Description | 10 combinations of cover, screenshot and video | What the game page shows. |
| Cover format | Original · Ambilight · Black background · Stretched | See [Cover format](#cover-format). |
| Strip transparency | 0% to 100% | The strip over the covers. |

**Description** — show or hide: Developer, Publisher, Genre, Year, Country, Times played, Last time (with a clock), Players, Code and save type.

**Screen**

| Option | Values | What it does |
|---|---|---|
| Theme | N64 | The color theme. |
| Background | Default · Carbon fiber · Brushed steel · Honeycomb · Stripes · Grid · Plate · Vignette · Dots | The background of every screen. |
| Screen saver | Off · 1 · 3 · 5 · 10 minutes | The logo and the console drifting across the screen. |
| Connection · Resolution · Screen border · Colors | see [Your TV](#-your-tv-the-connection-option) | The picture for your TV. |

</details>

<details>
<summary><b>🎵 Audio</b></summary>

| Option | Values | What it does |
|---|---|---|
| Sound effects | On · Off | Sounds for moving, going back, favorites. |
| Background music | Off · one of the tracks on the card · Random | 10 included: Arcade, Aurora, Caravana, Deserto, Horizonte, Nebulosa, Neon Drive, Órbita, Pixel Rush and Templo. Up to 30 with your own. |
| Music volume | Bar from 0 to 10 | Changes at once. |

</details>

<details>
<summary><b>💾 Storage and Saves</b></summary>

| Item | What it does |
|---|---|
| **Storage manager** | Three tabs: Controller Pak, Card and Games. Copies, restores and deletes notes and saves, and goes back to a save's earlier version. **L / R** changes tab. |
| **Back up the Controller Pak** | Copies the whole pak to `.n64/saves/`. |
| **Restore Pak backup** | Puts the last backup back. |
| **Controller Pak diagnostics** | Free space and state of the pak. |
| **Format the Controller Pak** | Keeps a copy on the card first. |

</details>

<details>
<summary><b>🔌 EverDrive</b></summary>

| Item | What it does |
|---|---|
| **Cartridge information** · **Features** | The board model and what it has. |
| **Card information** | Format, size, free space, games, covers and screenshots. |
| **Read the card again** | Rebuilds the game list. Use it when you add or remove games without the page. |
| **Read at power on** | Yes · Only new · **No** (default). With No, the console uses the saved list. *Only new* checks only the root of the card. |
| **Date and time** | Only with a clock on the cartridge. |
| **Test the cartridge and card** | Says what is fine and what needs attention. |
| **Save diagnostics to the card** | Creates `.n64/logs/n64diag.txt`, to attach when asking for help. |
| **Games for other consoles** | Show · Hide. [See below](#games-for-other-consoles). |
| **Fix modified game** | On · Off. Recalculates the checksum of a modified game, which would otherwise stay on a black screen. |
| **Menu** · **Return to menu** | The [in-game menu](#️-in-game-menu). |
| **Log on the card** | Always · **Only on errors** (default) · Never. Notes in `.n64/logs/n64log.txt` what happened when a game started. |
| **Fast game copy** | V1 to V3 and ED64 Plus only. Off by default. If a game freezes with it on, turn it off. |
| **RESET reopens game** | SummerCart64 and 64drive only. |
| **Save test** | X5 and X7 only. |
| **Clock in games** · **Board data** | EverDrive 64 PRO only. |

</details>

<details>
<summary><b>🕹️ Console N64</b></summary>

| Item | What it does |
|---|---|
| **Console information** | Region, processor and measured speed, chips, memory and what is plugged into each controller port. |
| **Picture adjustment** | Test pattern; moves the picture and changes the border. |
| **Controller test** | Each button lights up on the drawing of the controller. |
| **RAM** · **RSP memory** · **Chip registers** | Saved to `.n64/roms/`. |

</details>

<details>
<summary><b>🌐 General</b></summary>

| Item | What it does |
|---|---|
| **Language** | Português · Español · English · Français · Italiano · Deutsch. |
| **About** | Menu version and thanks. |
| **Back up settings** · **Restore backup** | Options, favorites, recent games and statistics. |
| **Restore defaults** | Resets only the options. |
| **Setup wizard** | Opens the first-time wizard again. |
| **Clear favorites** · **recent games** · **statistics** | They ask first. |

</details>

---

## 🎬 Media: covers, screenshots, video and music

The [page](https://cyberrep.github.io/n64drive/) gets the **covers**, **screenshots** and **details** of your games from [Libretro](https://github.com/libretro-thumbnails/Nintendo_-_Nintendo_64) and writes them in the menu's format. **This repository does not store covers or screenshots.** The **descriptions**, in English, Portuguese and Spanish, come from the [`gamelist/`](gamelist) folder. Other music is your own, and the page converts it. Videos are your own too, and the [PC converter](docs/MANUAL.md) converts them.

| Folder | Format | Size |
|---|---|---|
| `.n64/covers/` | `large.pak` and `small.pak`, or one `.tex` per game | up to 280 × 208 and 140 × 104 |
| `.n64/screenshots/` | `large.pak` and `medium.pak`, or one `.tex` per game | up to 280 × 208 and 140 × 104 |
| `.n64/videos/` | Cinepak (`.cvd`) and its sound (`.adp`) | up to 320 × 240, 15 frames per second |
| `.n64/music/` | `.adp` | 32000 Hz |

**Changing one cover by hand:** put the image in `.n64/covers/large/`, as a `.bmp` named after the game file. It wins over the pack.

### Cover format

In *Options → Appearance → MEDIA → Cover format*:

| Format | Result |
|---|---|
| **Original** | The cover in its own proportions. |
| **Ambilight** (default) | The cover in the middle and a glow in its own colors filling the rest. |
| **Black background** | The cover in the middle, black around it. |
| **Stretched** | The cover stretched to fill the box. |

<p align="center"><img src="github/22-formato-das-capas.png" width="820" alt="The four cover formats"></p>

### Games for other consoles

The menu lists games for other consoles **if you put an N64 emulator for them on the card**, in `.n64/emu/`. **Emulators and games are not provided.** This part has had little testing. These games have no cheats and no in-game menu.

---

## 📂 What the SD card looks like

```
n64drive.z64             the menu, to open like a game
Game (USA).z64           your games (.z64, .v64 or .n64), in the root or in folders
.n64/                    everything from the menu lives here
├── config/              options, favorites, recent, statistics and game details
├── covers/              covers
├── screenshots/         screenshots
├── videos/              video previews
├── music/               background music
├── cheats/              cheats
├── saves/               game saves and Controller Pak backups
├── emu/                 emulators (you add them, if you want)
├── roms/                data extracted from the console
├── logs/                log and diagnostics, to attach when asking for help
└── temp/                temporary files
```

The menu only writes inside the `.n64` folder. The one exception is a patched game you choose to save, which goes next to the original. On Mac and Linux, folders starting with a dot are hidden.

## 📦 What is in this repository

```
boot/        the menu (n64drive.z64), always the latest version
             menus/ has the file for each cartridge, in its own folder and name
media/       the menu's 10 music tracks and the cheat pack
gamelist/    game descriptions in English, Portuguese and Spanish
patches/     game patches made by the community, with credits
firmware/    the firmware for the DreamDrive64 (beta), with its source code and licenses
tools/       the PC converter (your own covers, screenshots, videos and music)
docs/        the web page and the manuals (page, cartridges and converter)
github/      the images on this page
```

---

## ❓ What the menu does not have

- Wi-Fi, Bluetooth and Homebrew: the cartridges listed have no radio.
- Save states (freezing the game at any point).
- 64DD and cartridge firmware updates: use the manufacturer's menu.

---

## 🙏 Credits

- **[Reality Development Kit](https://github.com/n64brew/realitydevkit)** (libdragon) — the development kit the menu is built with, including **libcart**.
- **[krikzz](https://github.com/krikzz/ed64-pro-pub)** — the EverDrives and the public EverDrive 64 PRO code.
- **[Libretro](https://github.com/libretro)** — covers, screenshots, game details and the cheat collection.
- **[Recalbox](https://github.com/recalbox/recalbox-gamelists)** and **[TheGamesDB](https://thegamesdb.net)** — the game descriptions, translated here into Portuguese and Spanish.
- **[Dreamdrive64 / PicoCart64](https://github.com/khill25/Dreamdrive64)**, by Kaili Hill and Konrad Beckmann — the base of our firmware for the DreamDrive64.
- **[ares](https://github.com/ares-emulator/ares)** — the save type table.
- **[JetBrains Mono](https://github.com/JetBrains/JetBrainsMono)** — the menu's high-resolution lettering.
- **Thanks to** [MrZekrom](https://www.reddit.com/user/MrZekrom/) for testing on the X7, and **Gamma** for the patch suggestions.

Games, BIOS files and emulators are **not** provided.

## 📝 History

The history of the menu and the page is in **[CHANGELOG.md](CHANGELOG.md)**.

---

## 💛 About the project

**Made with love** by a Brazilian collector, with a little help from Claude along the way. It belongs to the same family as the **[3DO ODE](https://github.com/cyberrep/3doode)** menu: if you know one, you will find your way around the other.

☕ **Enjoying the project? You can support it with a donation:**

- PayPal: `compras@rodrigotadeu.com.br`
- Pix (random key): `7337eb1c-74f0-4d14-97bb-b49ff0265869`

## ⚖️ License

**Free for personal use.** You may not modify, decompile, reverse engineer or sell this project (nor ship it with a product that is sold), nor use it to train artificial intelligence. The full text is in **[LICENSE.md](LICENSE.md)**; the parts made by other people and their licenses are in **[THIRD-PARTY.md](THIRD-PARTY.md)**.

Nintendo 64 is a trademark of Nintendo. This project is not affiliated with or endorsed by Nintendo, krikzz or the cartridge makers.
