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

Just want that file? It is in [`boot/menus/`](../boot/menus), one folder per cartridge. It is always the same menu, only with the name each cartridge looks for. If your card does not have that folder, stop: you may have a different cartridge.

**To go back to the original menu:** delete the new file and give the old one its name back.

---

## 💾 How saving works on each one

| Cartridge | When the save goes to the card |
|---|---|
| **ED64 Plus, V1 to V3, X5 and X7** | When you press **RESET** and the menu comes back. **Never turn off right after saving.** |
| **SummerCart64** | By itself, about 1 second after the game saves. |
| **EverDrive 64 PRO** | The board keeps it. |

- Saves are kept in `.n64/saves/`, with the earlier version next to them.
- In the menu, "GAME SAVED" confirms that it worked.
- **X5 and X7:** the menu tests the board at power on and only keeps the save types it proved. See *Options → EverDrive → Save test*. If everything says "No", do not play anything that needs saving.

---

## 🧪 Help with testing

The ED64 Plus is the only cartridge already used with this menu on a real console. If you have another one, test it and tell us in the [issues](../../../issues):

1. Does the menu open? Does the list show your games?
2. Does a game start? Does RESET go back to the menu?
3. Save in a game, go back to the menu, turn off, turn on and open it again. Is the save there?
4. Is the board name right under *Cartridge information*?
5. *Options → EverDrive → Save diagnostics to the card*: send the `.n64/config/n64diag.txt` file.

---

## ❓ Common problems

| What happens | What to do |
|---|---|
| No picture on the TV, or it flickers | Press **L, R and Z together**: it changes the resolution. |
| A game stays on a black screen | *Game options* (START on the game page): turn off *Menu and cheats*. For a modified game, try *Chip (CIC)* and *Clear the memory*. |
| The game does not save | *Game options → Save type*. |
| The picture is cut at the edges | *Options → Appearance → Connection*, or *Console N64 → Picture adjustment*. |
| The menu says a file is damaged | Copy your saves to the computer, check the card there and copy the file named in the warning again. |
| The screen froze | Note the game and what you did before, and send it with `n64diag.txt`. |
