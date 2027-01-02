# 📝 Version history

[← Back to the start](README.md) · **English** · [Português](CHANGELOG.pt.md) · [Español](CHANGELOG.es.md)

Everything that changed in the **menu** (`n64drive.z64`), the **web page** and the **PC converter**, newest first.

- [Menu — 1.3](#menu--13)
- [Menu — 1.2](#menu--12)
- [Menu — 1.1](#menu--11)
- [Menu — 1.0](#menu--10)
- [Menu — before 1.0 (0.x versions)](#menu--before-10-0x-versions)
- [Web page and PC converter](#web-page-and-pc-converter)

---

## Menu — 1.3

**New cartridges (beta)**
- **64drive HW1 and HW2**: copy `menu.bin` to the root of the card. List, covers, settings, patches, cheats, in-game menu, and EEPROM, SRAM and FlashRAM saves. The board needs firmware 2.05 to keep the saves.
- **DreamDrive64 (beta firmware)**: made by us on top of Kaili Hill's original, and it now writes to the card. N64DRIVE is inside it. Settings, recents, favorites and statistics are kept, and `.v64` and `.n64` games open. EEPROM saves go to the card; if you save early in a game, leave the console on for at least 40 seconds. SRAM saves are written too, but **do not rely on them yet**: in a simulator of the board, SRAM failed at the speed games normally use. Patches, cheats, the in-game menu and FlashRAM do not work on it. **No real board has run this firmware**: keep the original first. Its source code is in the firmware folder.

> 🧪 The 64drive and the DreamDrive64 are beta: neither has run on a real board yet. Back up your card first and [tell us how it went](https://github.com/cyberrep/n64drive/issues).

**Safer SD card (ED64 Plus, V1, V2, V2.5 and V3)**
- Fixed a bug in 1.1 and 1.2 that could damage the card's file table when a read failed at the wrong moment. **Please update.**
- New card reader: it checks every sector and repeats the ones that arrive wrong.

**Game patches**
- The menu recognizes the game and applies the right patch from `.n64/patches` by itself, whatever your game file is called. There is a ready-made folder in [`patches/`](https://github.com/cyberrep/n64drive/tree/main/patches), with the authors.
- It also uses the patches in the original EverDrive menu's folders.
- **WWF No Mercy** (V1 to V3 and ED64 Plus): automatic patch for the black screen. Experimental.

**Saves**
- Games with a save show a green floppy disk in the list and on the covers.
- The GAME SAVED notice shows the game's cover.
- Saves from alt64 and Altra64 in `ED64P/SDSAVE` are picked up the first time (except the 128 KB ones).
- Right save type for 13 mods, prototypes and conversions.
- A warning for the first release of WWF No Mercy (USA), which can erase its save because of a factory bug.

**When a game starts**
- The 5167 chip is recognized automatically, for some translations and converted 64DD games.
- Less work on the card before each game.
- **Fast game copy** (V1 to V3 and ED64 Plus): new option, off by default.

**Other**
- EverDrive 64 PRO: fixed a read that could freeze the board.
- SummerCart64: voltage and temperature in *Cartridge information*.
- EverDrive V2.5 shows its right name.
- Logs in `.n64/logs`. They are only written when something goes wrong, and you can change that in *Diagnostics*.
- *About → Thanks*: MrZekrom (X7 testing), Gamma (patch suggestions) and the authors of the patches.

---

## Menu — 1.2

**Patches and game options**
- **Choose the patch**: *Game options → Patch* lists every patch in the game's folder (`.ips`, `.aps`, `.bps`, `.ups` and `.xdelta`), whatever its name. No renaming needed, and your choice is remembered.
- **Save the patched game**: in the same list, **Z** creates a new `.z64` file and verifies it. The original game is not changed, and the patch can be deleted afterwards. On the EverDrive 64 PRO, this has not been tested yet.

**Saves**
- **X7**: fixed saves being lost when the console was turned off without pressing RESET.
- **X5 and X7**: saves the original menu kept in `ED64/gamedata` are picked up the first time the game is opened in N64DRIVE.
- Fixed saving in four Japanese games that were treated as having no save: Akumajou Dracula Mokushiroku, Akumajou Dracula Mokushiroku Gaiden, Ganbare! Nippon! Olympics 2000 and 64 Oozumou 2.

**Game loading**
- **X7**: games start faster. On one X7, a 32 MB game took about 10 seconds. The original menu is still faster (under 4 seconds), and we will keep improving this.
- **X5 and X7**: on some cartridges, part of any game larger than 8 MB landed in the wrong place in memory, and the menu reloaded everything slowly. It now detects this first and works around it.
- **ED64 Plus, V1 to V3, X5, X7 and SummerCart64**: the menu reads larger pieces of the card at a time, so it waits for the card less. If a read fails, it tries the fast path again before using the slow one.

**When a game starts**
- Video is reset before each game, to avoid some of them freezing at startup.
- Consoles without an Expansion Pak: Donkey Kong 64, Majora's Mask and Dinosaur Planet now warn you before starting, instead of staying on a black screen.

---

## Menu — 1.1

- **SummerCart64**: fixed a case in which a card reading failure kept games from starting.
- **V3 and X7**: saving no longer depends on RESET. If you turn off after saving, the cartridge battery holds the save, and the menu moves it to the card when you turn the console on again. Works for EEPROM, SRAM and FlashRAM.
- **X5 and X7**: fixed the save test, which never passed and kept saves from being stored.
- **A game did not start?** The screen now tells you why and shows a code.
- **Opens faster**: *Read at power on* is now set to **No**. The menu reads the card once, saves the game list and opens with it. If you had already chosen a value, it stays. Added games without the page? *Options → EverDrive → Read the card again*.
- Adding or removing an emulator on the card also makes the menu read the card again.

---

## Menu — 1.0

First public version. It gathers everything done in the development versions, up to 0.2.7.

**What 1.0 has, in short**
- **A single file** for ED64 Plus, EverDrive 64 V1 to V3, X5, X7, PRO and SummerCart64. The menu finds out the cartridge by itself.
- **6 view modes**: List, Covers, Carousel, Carousel FX, Showcase and Strip.
- **480i and 240p** on any console, NTSC and PAL, with ready-made settings for CRT TVs, LCDs over AV cable and RGB with an upscaler.
- **In-game menu**: continue, cheats, reset and return to menu.
- **Cheats**: a pack with up to 100 per game, plus your own, with GameShark codes.
- **Patches** in `.ips`, `.aps`, `.bps`, `.ups` and `.xdelta`, and options for each game.
- **Saves and Controller Pak**: manager, backup, restore and the earlier version kept.
- **Favorites, recent games, statistics, filter and sorting.**
- **Video with sound, 10 background tracks** and sound effects.
- **6 languages** and a setup wizard.

---

## Menu — before 1.0 (0.x versions)

The development versions, newest first.

### 0.2 — Every game and every cartridge its own way
- **Game options**: save type, TV mode, patch, chip (CIC), clear the memory, and menu and cheats for that game only.
- **Patches** in `.ips` and `.aps`, later also `.bps`, `.ups` and `.xdelta`.
- **Modified games** start again: the menu recalculates the checksum.
- **Cheats written by you**, on the console screen.
- **Sharper in-game menu**, with its own picture, the same size in any game.
- **Functions of each cartridge**: save test (X5 and X7), clock in games (PRO) and RESET reopens game (SummerCart64).
- **Games for other consoles** in the list, with emulators you put on the card.
- **Start the last game at power on** and **format the Controller Pak**.
- **Menu organized like the 3DO one**, with the same names, order and groups.

### 0.1 — Sound, video and the in-game menu
- **10 background tracks** and **video previews with sound**.
- **Filter** by genre and country.
- **SummerCart64** joins the supported cartridges.
- **Return to the menu without RESET** and the **in-game menu**.
- **Cheats** in a single pack, matched by the game's code.
- **Covers drawn by the N64's video chip**: much faster carousels.
- **Large cards**: tested with 20 thousand games with the Expansion Pak.
- **Checked card reading**: if a read fails, the menu reads again and tells you which file is damaged.
- Full **console information** and memory extraction to the card.

### 0.0 — From the first test to the full menu
December 24 to 25, 2026.
- Main screen in the 3DO format, with Favorites, Recent, Games, Statistics and Options.
- Starting `.z64`, `.v64` and `.n64` games, with saves kept on the card.
- The 6 view modes, the game page and the full options, in 6 languages.
- Manager for saves and the Controller Pak.
- 640 × 480 and 320 × 240 screens, the Connection option, border and colors for each TV.
- Covers and screenshots in the N64's own format, as separate files or in a pack.
- Date and time on cartridges with a clock.

---

## Web page and PC converter

### 1.2
- **Rename** keeps the patch you chose in the menu.

### 1.1
- **New games show up by themselves**: after you write or rename through the page, the menu reads the card once.
- The options follow menu 1.1, with *Read at power on* set to **No**.

### 1.0
- **The menu comes from this repository**: the page always downloads the current version and checks the file before writing.
- **Choose your cartridge** and how to install: open as a game or replace the menu, always with a copy of the old one.
- **New or empty card**: the page creates the menu folder and writes the file with the right name.
- **Covers, screenshots and details** of your games fetched from Libretro, and **descriptions** in English, Portuguese and Spanish.
- **Music and cheats** copied to the card.
- **Rename the games** to their official names, taking saves, cheats, patches, favorites and images along.
- **Your own media**: images and music from your computer, converted on the spot.
- **Menu options** with a preview, in 6 languages.
- **PC converter** for those with many images or videos.
