# 🔌 Installing on each cartridge — Manual

[← Back to the start](../README.md) · **English** · [Português](CART.pt.md) · [Español](CART.es.md)

The [web page](https://cyberrep.github.io/n64drive/) does all of this for you: see the [page manual](SITE.md). This text is for those who prefer to do it by hand, with the zip for their cartridge from the [releases page](../../../releases).

---

## 1. Copy your card

1. Put the SD in the computer and create an empty folder on it.
2. Copy **everything** on the card into it, hidden files too.
3. Check that your **saves** and the **original menu** are in the copy.

To go back, copy everything to the card again.

## 2. Try it, without replacing anything

1. In the zip, open the `1-experimentar` folder (try it) and copy its contents to the root of the card: `n64drive.z64` and the `.n64` folder.
2. On the N64, open `n64drive.z64` from the menu already on the cartridge, like a game.
3. Go to *Options → EverDrive → Test the cartridge and card*.
4. Open a game whose save you can afford to lose.

> At this step, RESET may take you to the old menu. The save is only kept when N64DRIVE opens again, without turning the console off first.

## 3. Replace the menu

Only do this if step 2 worked.

1. If you played something, press RESET and wait for the old menu before turning off.
2. On the computer, keep the original menu under another name. For example, `OS64.v64` becomes `OS64.v64.old`.
3. Copy the contents of the zip's `2-trocar-o-menu` folder (replace the menu) to the root of the card. The file goes here:

| Cartridge | File on the card |
|---|---|
| **ED64 Plus** | `ED64P/OS64P.V64` |
| **EverDrive 64 V1, V2, V2.5, V3, X5 and X7** | `ED64/OS64.v64` |
| **EverDrive 64 PRO** | `ed64/menu.n64` |
| **SummerCart64** | `sc64menu.n64`, in the root |
| **64drive** | `menu.bin`, in the root |

Just want that file? It is in [`boot/menus/`](../boot/menus), one folder per cartridge. It is always the same menu, only with the name each cartridge looks for. If your card does not have that folder, check which cartridge you have. On a new card this is normal: the folder comes with the file.

> 🧪 **64drive:** go straight to step 3. Keep the original `menu.bin` and copy ours.

**To go back to the original menu:** delete the new file and give the old one its name back.

---

## 🧪 DreamDrive64 (beta)

On this one the menu is **inside the board's firmware**. `n64drive.z64` is not used, and steps 2 and 3 do not apply.

> ⚠️ **This firmware has not run on a real DreamDrive64 yet.** If something goes wrong, the cartridge may not start until you write the original firmware back over USB. Keep the original first.

1. Download the file for your console's region from [`firmware/dreamdrive64/`](../firmware/dreamdrive64): **NTSC** (Americas and Japan) or **PAL** (Europe and Australia). The wrong one will not start anything.
2. With the cartridge **out of the console**, hold the board's **Boot** button and plug the USB cable into the computer. A drive called `RPI-RP2` appears.
3. Keep the original firmware with [picotool](https://github.com/raspberrypi/picotool): `picotool save -a original.uf2`. Then repeat step 2. If you prefer, use the one the board's authors publish in [Releases](https://github.com/khill25/Dreamdrive64/releases).
4. Copy the N64DRIVE `.uf2` to the `RPI-RP2` drive. The drive goes away by itself when it is done.
5. Unplug the cable, insert the SD card and turn the console on.

**To go back to the original firmware:** repeat steps 2 and 4 with the original file.

| Should work | Does not work yet |
|---|---|
| `.z64`, `.v64` and `.n64` games | Patches and cheats |
| EEPROM saves | FlashRAM and 128K SRAM saves |
| Covers, options, favorites, recents and statistics | In-game menu, clock and going back to the menu with RESET |

> ⚠️ **Do not rely on 32K SRAM saves yet.** They are written, but in a simulator of the board SRAM failed at the speed games normally use. Copy your saves first.

Saves from the original firmware work too: copy `ddr_firmware/n64/eeprom/Game.z64.eep` to `.n64/saves/Game.eep`.

---

> 🎮 **Added new games to the card on your computer?** On the console, choose *Options → EverDrive → Read the card again*. The menu keeps the game list and opens with it. Want it to read every time? Set *Read at power on* to **Yes**.

---

## 💾 How saving works on each one

| Cartridge | When the save goes to the card |
|---|---|
| **ED64 Plus, V1, V2, V2.5 and X5** | When you press **RESET** and the menu comes back. **Never turn off right after saving.** |
| **V3 and X7** | When you press RESET or, if you just turn off, when you **turn it on again**: the cartridge battery holds the save until then. |
| **SummerCart64** | By itself, about 1 second after the game saves. |
| **EverDrive 64 PRO** | The board keeps it. |
| **64drive** | The board stores it. It needs firmware 2.05, and the USB cable must be unplugged: while it is connected to a computer, the board does not store the save. |
| **DreamDrive64** | EEPROM: by itself, 1 second after the game saves, but never in the first 30 seconds. If you save early in a game, **leave the console on for at least 40 seconds**. SRAM: do not rely on it yet. |

- Saves are kept in `.n64/saves/`, with the earlier version next to them.
- In the menu, "GAME SAVED" confirms that it worked.
- **V3 and X7:** the first time, test with a save you can afford to lose: save, turn off, turn on and check for "GAME SAVED". If the battery is worn out, the menu warns you and keeps the save already on the card. In that case, use RESET.
- **X5 and X7:** the menu tests the board at power on and only keeps the save types it proved. See *Options → EverDrive → Save test*. If everything says "No", do not play anything that needs saving.

---

## ❓ Common problems

| What happens | What to do |
|---|---|
| No picture on the TV, or it flickers | Press **L, R and Z together**: it changes the resolution. |
| A game stays on a black screen | *Game options* (START on the game page): turn off *Menu and cheats*. For a modified game, try *Chip (CIC)* and *Clear the memory*. |
| A game does not start | The screen shows the reason and a code. Take a photo and send it in the [issues](../../../issues), with your cartridge model. |
| The game does not save | *Game options → Save type*. |
| The picture is cut at the edges | *Options → Appearance → Connection*, or *Console N64 → Picture adjustment*. |
| The menu says a file is damaged | Copy your saves to the computer, check the card there and copy the file named in the warning again. |
| The screen froze | Note the game and what you did before, and send it with `.n64/logs/n64diag.txt` (*Options → EverDrive → Save diagnostics to the card*). |
