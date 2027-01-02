# Third-party components

The [N64DRIVE license](LICENSE.md) covers only what Rodrigo Tadeu "CyberRep" wrote. The parts below were made by other people and keep their own terms.

## Menu (`n64drive.z64`)

- Built with **Reality Development Kit** (formerly libdragon), including **libcart** — public domain (Unlicense) — https://github.com/n64brew/realitydevkit

### FatFs — reading and writing the SD card (part of Reality Development Kit)

http://elm-chan.org/fsw/ff/

```
FatFs - Generic FAT Filesystem Module

Copyright (C) 2024, ChaN, all right reserved.

FatFs module is an open source software. Redistribution and use of FatFs in
source and binary forms, with or without modification, are permitted provided
that the following condition is met:

1. Redistributions of source code must retain the above copyright notice,
   this condition and the following disclaimer.

This software is provided by the copyright holder and contributors "AS IS"
and any warranties related to this software are DISCLAIMED.
The copyright owner or contributors be NOT LIABLE for any damages caused
by use of this software.
```

### ares — save type table and CIC calculation

https://github.com/ares-emulator/ares

```
ares

Copyright (c) 2004-2025 ares team, Near et al

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
```

### EverDrive 64 PRO code, by krikzz

https://github.com/krikzz/ed64-pro-pub

```
MIT License

Copyright (c) 2026 krikzz

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### JetBrains Mono — the menu's lettering

```
Copyright 2020 The JetBrains Mono Project Authors (https://github.com/JetBrains/JetBrainsMono)

This Font Software is licensed under the SIL Open Font License, Version 1.1.
This license is copied below, and is also available with a FAQ at:
https://openfontlicense.org


-----------------------------------------------------------
SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
-----------------------------------------------------------

PREAMBLE
The goals of the Open Font License (OFL) are to stimulate worldwide
development of collaborative font projects, to support the font creation
efforts of academic and linguistic communities, and to provide a free and
open framework in which fonts may be shared and improved in partnership
with others.

The OFL allows the licensed fonts to be used, studied, modified and
redistributed freely as long as they are not sold by themselves. The
fonts, including any derivative works, can be bundled, embedded, 
redistributed and/or sold with any software provided that any reserved
names are not used by derivative works. The fonts and derivatives,
however, cannot be released under any other type of license. The
requirement for fonts to remain under this license does not apply
to any document created using the fonts or their derivatives.

DEFINITIONS
"Font Software" refers to the set of files released by the Copyright
Holder(s) under this license and clearly marked as such. This may
include source files, build scripts and documentation.

"Reserved Font Name" refers to any names specified as such after the
copyright statement(s).

"Original Version" refers to the collection of Font Software components as
distributed by the Copyright Holder(s).

"Modified Version" refers to any derivative made by adding to, deleting,
or substituting -- in part or in whole -- any of the components of the
Original Version, by changing formats or by porting the Font Software to a
new environment.

"Author" refers to any designer, engineer, programmer, technical
writer or other person who contributed to the Font Software.

PERMISSION & CONDITIONS
Permission is hereby granted, free of charge, to any person obtaining
a copy of the Font Software, to use, study, copy, merge, embed, modify,
redistribute, and sell modified and unmodified copies of the Font
Software, subject to the following conditions:

1) Neither the Font Software nor any of its individual components,
in Original or Modified Versions, may be sold by itself.

2) Original or Modified Versions of the Font Software may be bundled,
redistributed and/or sold with any software, provided that each copy
contains the above copyright notice and this license. These can be
included either as stand-alone text files, human-readable headers or
in the appropriate machine-readable metadata fields within text or
binary files as long as those fields can be easily viewed by the user.

3) No Modified Version of the Font Software may use the Reserved Font
Name(s) unless explicit written permission is granted by the corresponding
Copyright Holder. This restriction only applies to the primary font name as
presented to the users.

4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
Software shall not be used to promote, endorse or advertise any
Modified Version, except to acknowledge the contribution(s) of the
Copyright Holder(s) and the Author(s) or with their explicit written
permission.

5) The Font Software, modified or unmodified, in part or in whole,
must be distributed entirely under this license, and must not be
distributed under any other license. The requirement for fonts to
remain under this license does not apply to any document created
using the Font Software.

TERMINATION
This license becomes null and void if any of the above conditions are
not met.

DISCLAIMER
THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
OTHER DEALINGS IN THE FONT SOFTWARE.
```

## Cheats (`cheats.pak`)

Cheats from **libretro-database**, by the Libretro/RetroArch team and contributors — https://github.com/libretro/libretro-database — licensed under **Creative Commons Attribution-ShareAlike 4.0** (https://creativecommons.org/licenses/by-sa/4.0/).

Changes: merged into one file, indexed by cartridge code and revision; a short list per game (up to 100); unsupported, duplicate, unclear and harmful cheats removed; some names adjusted. `cheats.pak` stays under CC BY-SA 4.0: the restrictions in [LICENSE.md](LICENSE.md) do not apply to it. The full notice is in [media/cheats/LICENCA.txt](media/cheats/LICENCA.txt).

## Game descriptions (`gamelist/`)

- `gamelist.en.xml`: the unmodified N64 gamelist from **recalbox-gamelists** — https://github.com/recalbox/recalbox-gamelists — a repository under the **GNU GPL v2** ([copy](gamelist/LICENSE-recalbox-gamelists.txt)).
- `gamelist.pt.xml` and `gamelist.es.xml`: the same file, with the descriptions translated by N64DRIVE (December 2026).

The texts come from **TheGamesDB** (https://thegamesdb.net) and belong to their respective owners. The restrictions in [LICENSE.md](LICENSE.md) do not apply to this folder.

## DreamDrive64 firmware (`firmware/dreamdrive64/`)

Based on **Dreamdrive64 / PicoCart64** v1.1.0, by Kaili Hill, Konrad Beckmann and contributors (https://github.com/khill25/Dreamdrive64), changed by N64DRIVE. Its authors do not take part in N64DRIVE or endorse it.

| Part | License |
|---|---|
| Dreamdrive64 / PicoCart64 | BSD 2-Clause |
| SDIO driver, from ZuluSCSI | GPL v3 |
| pico-joybus-comms | GPL v3 |
| no-OS-FatFS | Apache 2.0 |
| FatFs | FatFs license |
| UltraCIC_C | MIT |
| FreeRTOS | MIT |
| pico-sdk | BSD 3-Clause |

The firmware's complete source code, with our changes, is the `.zip` in [`firmware/dreamdrive64/`](firmware/dreamdrive64), and the license texts are in its `licencas/` folder. The firmware is distributed under the **GPL v3**. The restrictions in [LICENSE.md](LICENSE.md) do not apply to it. The N64DRIVE menu is a separate N64 program stored next to it, and stays under [LICENSE.md](LICENSE.md).

## PC converter

It uses, without including them: **Python**, **Pillow**, **NumPy** and **FFmpeg**, each under its own license.

## Web page: covers, screenshots and game details

The page downloads them straight from **Libretro** when you use it; this repository does not store them.

- https://github.com/libretro-thumbnails/Nintendo_-_Nintendo_64
- https://github.com/libretro/libretro-database

Covers, screenshots and game names belong to their respective owners. Libretro does not take part in N64DRIVE or endorse it.
