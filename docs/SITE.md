# 🌐 Set up the SD card in the browser — Manual

[← Back to the start](../README.md) · **English** · [Português](SITE.pt.md) · [Español](SITE.es.md)

**This is the recommended way.** You open a page, choose your cartridge and your card, and it copies the menu, the music, the cheats and your games' covers, screenshots and details, ready to use. Nothing to install.

👉 **[https://cyberrep.github.io/n64drive/](https://cyberrep.github.io/n64drive/)**

> Do you have videos or many images of your own to convert? The [PC converter](MANUAL.md) is a better fit.

---

## ✅ What you need

- A **computer** (Windows, Mac or Linux). Phones and tablets won't work.
- **Chrome, Edge, Brave, Opera or Vivaldi**. The page opens in Firefox and Safari, but only shows the demo: those browsers don't allow writing to the card.
- Your **SD card**, with your N64 games already on it (`.z64`, `.v64` or `.n64`). A new card with no games works too: write the menu and add the games later.
- Internet. The menu and the descriptions come from this repository; covers, screenshots and details come from Libretro.

**Games, BIOS files and emulators are not provided.**

> [!CAUTION]
> **Copy the whole SD card to your computer first**, with the saves and the original menu. The page keeps a copy of the old menu, but not of your saves.

---

## 🚀 Step by step

**The easiest way:** click **Step by step**. It takes you through every stage in order, with **Back** and **Next** at the bottom. The other boxes are still there to go straight to a stage. The page's own **How to use** button shows a summary.

<p align="center"><img src="../github/site-1-cartao.png" width="640" alt="The first screen"></p>

### 1. Cartridge — which one you have and how to install

Choose your cartridge: **ED64 Plus**, **EverDrive 64 V1 to V3**, **X5 and X7**, **PRO**, **SummerCart64**, **64drive** or **DreamDrive64**. Then, how to install:

| Choice | What it does |
|---|---|
| **Open as a ROM** | Puts `n64drive.z64` on the card. You open it from the menu you already use, as if it were a game. **Start here.** |
| **Replace the menu** | N64DRIVE opens right at power-on. Do this only after it has opened fine as a ROM. |
| **Don't copy the menu** | Only the covers, screenshots and game details. |

**DreamDrive64 (beta):** here the page shows the steps to write the firmware over USB, with the buttons to download **NTSC** or **PAL**. On the card it only writes the covers, screenshots, game details and options.

<p align="center"><img src="../github/site-8-dreamdrive64.png" width="640" alt="The DreamDrive64 screen"></p>

### 2. Card — choose the SD

1. Click **Card**, then **Choose the card**.
2. In the browser window, select **the card's drive** (for example `E:\`) and confirm.
3. The browser asks whether the page may **see and edit the files**. Answer **yes**: without that it cannot write.

The page reads the card and shows how many games it found and what is missing. The first reading takes the longest.

<p align="center"><img src="../github/site-1b-cartao-lido.png" width="640" alt="Card read"></p>

> Just want to see how it works? Click **Demo**: nothing is written.

### 3. Games — check the list

It shows each game and what it has: **cover, screenshot and details**. The legend tells where each item comes from:

| Legend | Meaning |
|---|---|
| **on the card** | already written |
| **libretro** | will be downloaded from Libretro |
| **from another version** | there is none for that exact version; another version of the same game is used |
| **yours** | your own image |
| **missing** | not found |

The **No cover**, **No screenshot** and **No details** filters show only what is missing. Is an image missing or wrong? Open the game and use **Find the game**, or add your own image: choose the file, paste it or drag it.

<p align="center"><img src="../github/site-2-jogos.png" width="640" alt="Game list"></p>

**Rename (optional).** Click **Rename → Check the names**: the page suggests each game's official name, so covers and details match. Saves, cheats, patches, favorites, statistics and images follow along. Nothing is converted or deleted.
- **by content**: the game matches the official list, so it is certain.
- **by code** or **by name**: only part of it matches. Check before ticking.

If the browser cannot rename, the page offers a `.bat` file for Windows: put it in the root of the card and double-click it.

### 4. Media — what to copy

- **N64DRIVE menu** — how to install, same as stage 1.
- **Covers** — the **game box**, or a drawn **cartridge** with the box art.
- **Screenshots** — **in game** or the **title screen**.
- **Game details** — year, genre, developer, publisher and players.
- **Copy the descriptions** — the text for each game, in English, Portuguese or Spanish, following the language you chose. French, Italian and German use English. Do you have a `gamelist.xml` of your own? Choose it under **Use my own descriptions**: yours comes first.
- **Language of the menu and details.**
- **Music** and **Cheats** — copies the N64DRIVE music and the cheat pack. Both are set to **Yes**.
- **Store the images** — in a `.pak` pack or as separate files.
- **If it is already on the card** — **Keep** (only copies what is missing) or **Replace** (writes everything again).

<p align="center"><img src="../github/site-3-midias.png" width="640" alt="Media"></p>

**Your own media.** Under **Your media**, choose a folder on your computer with the subfolders `covers` (boxes), `carts` (cartridge photos) and `screenshots`. The files are named after the game and come before Libretro's. Under **Music**, choose your own background tracks (`.mp3`, `.ogg`, `.wav`, `.flac` or `.m4a`): the menu uses up to 30, and each minute takes 2 MB.

### 5. Options — set up the menu

These are the console menu's own options. They go to the card, and the console starts with them already set. The **Preview** shows roughly how the menu will look.

The most important one is **Connection**: say how the N64 is connected to the TV, and the resolution, border and colors are set for you.

Don't want to change anything? Skip this stage: the options already on the card stay as they are.

<p align="center"><img src="../github/site-4-opcoes.png" width="640" alt="Menu options"></p>

### 6. Write

1. Click **Write** and check the **summary**: the cartridge, how it will be installed, how many files will be written and how much space they take.
2. Click **Start**. When replacing the menu, the page first asks whether you have a backup.
3. **Keep the tab open until it finishes.**
4. When **"Card ready"** shows up, eject the card safely, put it in the cartridge and turn the console on.

At the end, **"What was missing"** lists the games left without some media.

<p align="center"><img src="../github/site-5-gravar.png" width="640" alt="Write"></p>

> 💾 **ED64 Plus and EverDrive V1, V2, V2.5 and X5:** after saving in a game, press **RESET** and wait for the menu to come back before turning the console off. That is when the save goes to the card. On the **V3** and **X7** you can turn it off: the menu stores the save when you turn it on again.

---

## 🔄 Update to a new menu version

The top of the page shows the current menu version and the one on your card. Choose the same cartridge and the same way to install, leave **Keep** on, and write. It replaces the menu and copies only what is missing.

## 🎮 Add or remove games later

After you write or rename through the page, new games show up by themselves: the menu reads the card once at power on. Added or removed games without the page? On the console, choose *Options → EverDrive → Read the card again*.

## ↩️ Go back to the old menu

When it replaces the menu, the page keeps the previous one next to the new one: the manufacturer's with `.antigo` at the end of its name, or an earlier N64DRIVE with its version. On a computer, delete the new menu and remove from the copy's name whatever comes after the original extension. For example, `OS64.v64.antigo` becomes `OS64.v64` again.

---

## 🆕 New or empty card

1. Choose your cartridge carefully: without the old menu on the card, the page cannot tell which model you have.
2. Choose **Replace the menu**. With no other menu on the card, there is nothing to open `n64drive.z64` from as a ROM.
3. When writing, the page warns you that the menu was not found. Check the cartridge and click **Copy anyway**: it creates the folder and puts the menu there with the right name.

<p align="center"><img src="../github/site-7-cartao-novo.png" width="640" alt="The new card warning"></p>

In this case there is no copy of the old menu. To use the original menu some day, copy the manufacturer's files to the card. On the **EverDrive 64 PRO**, the original menu is in the cartridge itself: just delete `ed64/menu.n64`.

---

## ❓ Common problems

| What happens | What to do |
|---|---|
| "This browser cannot write to your card." | Use Chrome, Edge, Brave, Opera or Vivaldi on a computer. |
| The browser won't let you choose the drive | Choose the card's drive, not a system folder (Desktop, Documents, Downloads). |
| "No games (.z64, .v64 or .n64) in this folder." | You chose the wrong folder, or the games are in `.zip` files: extract them first. On a new card this is normal. |
| "This card does not have the … menu" | This is normal on a new or freshly formatted card: see [New or empty card](#-new-or-empty-card). Otherwise, check that you chose the right cartridge. |
| Many games without a cover | The names don't match the official list: use **Rename**. |
| The page says it could not reach the repository | It still writes covers, screenshots and details, but not the menu, music and cheats. Try again later. |
| "Could not reach libretro." | Check your connection and open the page again. |
| Writing stopped halfway | Write again with **Keep**: it copies only what was missing. |
| The TV doesn't show the menu | On the console, press **L, R and Z together**. |

---

## 🧰 What the page doesn't do

- Work in Firefox, Safari or on a phone.
- Download games or videos.
- Convert videos or copy them to the card. The **[PC converter](MANUAL.md)** does that.
