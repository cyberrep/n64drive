CORREÇÕES DE JOGOS PARA O N64DRIVE
Aqui só há correções, nenhum jogo. Copie a pasta .n64/patches para o cartão. Quando
você abre um jogo que já tem, o menu acha a correção pelo nome: os 8 números e letras
são a soma (CRC HI) do cabeçalho do jogo. Outra versão do mesmo jogo tem outra soma,
e nada é aplicado. O arquivo do jogo não muda. Para abrir sem ela: Opções do jogo >
Correção.
- patches: vale em qualquer cartucho.
- patches/ed64plus: só o ED64 Plus e o EverDrive 64 V1 usam. Nos outros o jogo abre
  sem correção. Precisa do N64DRIVE 1.3 ou mais novo.
- patches-opcionais: não entram sozinhas. Copie para .n64/patches só o que quiser.
  As PAL para NTSC são para quem joga a versão europeia num console NTSC.
Com a correção, Jet Force Gemini, Donkey Kong 64 e Banjo-Tooie salvam em SRAM: o save
que você já tinha sem ela continua no cartão, mas não aparece no jogo.

GAME PATCHES FOR N64DRIVE
Patches only, no games. Copy the .n64/patches folder to your SD card. When you start
a game you already have, the menu finds its patch by file name: the 8 characters are
the checksum (CRC HI) in the game header. Another version of the same game has
another checksum, so nothing is applied. Your game file is not changed. To play
without it: Game options > Patch.
- patches: used on every cartridge.
- patches/ed64plus: used only on the ED64 Plus and the EverDrive 64 V1. Other carts
  start these games unpatched. Needs N64DRIVE 1.3 or newer.
- patches-opcionais (optional): never used by themselves. Copy to .n64/patches only
  the ones you want. PAL to NTSC is for playing the European version on an NTSC
  console.
With the patch, Jet Force Gemini, Donkey Kong 64 and Banjo-Tooie save to SRAM: a save
made without it stays on the card, but the game will not show it.

patches/
ABA51D09.ips     40 Winks (Europe, prototype/protótipo). Color and 60 Hz on NTSC /
                 Cor e 60 Hz em NTSC. Author/Autor: unknown/desconhecido (2009) [2]
21548CA9.ips     Mini Racers (prototype/protótipo). Track 27 and car textures /
                 Pista 27 e texturas dos carros. Author/Autor: Zoinkity [1]
patches/ed64plus/
8A6009B6.aps     Jet Force Gemini (USA). LaC / Dextrose, 20.06.2000 [1]
68D7A1DE.aps     Jet Force Gemini (Europe). LaC / Dextrose, 22.06.2000 [1]
EC58EABF.aps     Donkey Kong 64 (USA). LaC / Dextrose, 10.06.2000 [1]
11936D8C.aps     Donkey Kong 64 (Europe). LaC / Dextrose, 10.06.2000 [1]
C2E9AA9A.aps     Banjo-Tooie (USA). LaC / Dextrose, 09.23.2011, with/com X-Scale,
                 Tooie, Azimer [1] [2]
72F70398.xdelta  Star Wars Episode I: Racer (USA). Crazy Nation [1]
53ED2DC4.xdelta  Star Wars Episode I: Racer (Europe). Iggy [1]
                 Racer: use only the first two saves / use só os dois primeiros saves.
patches-opcionais: PAL to NTSC / PAL para NTSC
27C425D0.ips     Airboarder 64 (Europe). Author/Autor: unknown/desconhecido [1]
DCCF2134.ips     Centre Court Tennis (Europe). Hotblack / Dextrose, 18.12.1998 [1]
67D21868.xdelta  Rakuga Kids (Europe). Hotblack / Dextrose, 19.12.1998, checksum fixed
                 by / soma acertada por Micro-64 [1]
patches-opcionais: with cheats / com trapaças
6AA4DDE7.ips     BattleTanx (USA). Wildfire / Crazy Nation, 04.01.1999. Adds a menu
                 with 6 cheats / Traz um menu com 6 trapaças [1]

Sources/Fontes:
[1] Micro-64, Kevin Ames: http://micro-64.com/database/patches.shtml
[2] EverDrive 64 OS V2.13, folder/pasta ED64/AUTO:
    https://krikzz.com/pub/support/everdrive-64/v2x-v3x/os-bin/

These patches belong to their authors. Are you one of them and want yours removed?
Estas correções são dos autores delas. Você é um deles e quer tirar a sua?
https://github.com/cyberrep/n64drive/issues
