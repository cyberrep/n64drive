# 🔌 Instalar en cada cartucho — Manual

[← Volver al inicio](../README.es.md) · [English](CART.md) · [Português](CART.pt.md) · **Español**

La [página](https://cyberrep.github.io/n64drive/) hace todo esto por ti: mira el [manual de la página](SITE.es.md). Este texto es para quien prefiere hacerlo a mano, con el zip de su cartucho, de la [página de versiones](../../../releases).

---

## 1. Haz una copia de la tarjeta

1. Pon la SD en el ordenador y crea allí una carpeta vacía.
2. Copia en ella **todo** lo que hay en la tarjeta, también los archivos ocultos.
3. Comprueba que las **partidas** y el **menú original** estén en la copia.

Para volver atrás, cópialo todo de vuelta.

## 2. Pruébalo, sin cambiar nada

1. En el zip, abre la carpeta `1-experimentar` (probar) y copia lo que hay en ella a la raíz de la tarjeta: `n64drive.z64` y la carpeta `.n64`.
2. En la N64, abre `n64drive.z64` desde el menú que ya está en el cartucho, como un juego.
3. Ve a *Opciones → EverDrive → Probar cartucho y tarjeta*.
4. Abre un juego cuya partida no te importe perder.

> En este paso, RESET puede volver al menú antiguo. La partida solo se guarda cuando N64DRIVE se abre de nuevo, sin apagar antes.

## 3. Cambia el menú

Hazlo solo si el paso 2 funcionó.

1. Si jugaste algo, pulsa RESET y espera a que vuelva el menú antiguo antes de apagar.
2. En el ordenador, guarda el menú original con otro nombre. Por ejemplo, `OS64.v64` pasa a `OS64.v64.antiguo`.
3. Copia lo que hay en la carpeta `2-trocar-o-menu` (cambiar el menú) del zip a la raíz de la tarjeta. El archivo va aquí:

| Cartucho | Archivo en la tarjeta |
|---|---|
| **ED64 Plus** | `ED64P/OS64P.V64` |
| **EverDrive 64 V1, V2, V2.5, V3, X5 y X7** | `ED64/OS64.v64` |
| **EverDrive 64 PRO** | `ed64/menu.n64` |
| **SummerCart64** | `sc64menu.n64`, en la raíz |
| **64drive** | `menu.bin`, en la raíz |

¿Solo quieres ese archivo? Está en [`boot/menus/`](../boot/menus), una carpeta por cartucho. Es siempre el mismo menú, solo con el nombre que busca cada cartucho. Si tu tarjeta no tiene esa carpeta, comprueba el modelo del cartucho. En una tarjeta nueva es normal: la carpeta viene incluida.

> 🧪 **64drive:** ve directo al paso 3. Guarda el `menu.bin` original y copia el nuestro.

**Para volver al menú original:** borra el archivo nuevo y devuélvele el nombre al antiguo.

---

## 🧪 DreamDrive64 (beta)

En este el menú va **dentro del firmware de la placa**. `n64drive.z64` no se usa, y los pasos 2 y 3 no valen.

> ⚠️ **Este firmware todavía no ha funcionado en un DreamDrive64 real.** Si algo sale mal, el cartucho puede no encender hasta que vuelvas a grabar el firmware original por USB. Guarda antes el original.

1. Descarga el archivo de la región de tu consola, en [`firmware/dreamdrive64/`](../firmware/dreamdrive64): **NTSC** (América y Japón) o **PAL** (Europa y Australia). Con el equivocado, la consola no abre nada.
2. Con el cartucho **fuera de la consola**, mantén pulsado el botón **Boot** de la placa y conecta el cable USB al ordenador. Aparece una unidad llamada `RPI-RP2`.
3. Guarda el firmware original con [picotool](https://github.com/raspberrypi/picotool): `picotool save -a original.uf2`. Después repite el paso 2. Si prefieres, usa el que publican los autores de la placa en [Releases](https://github.com/khill25/Dreamdrive64/releases).
4. Copia el `.uf2` de N64DRIVE a la unidad `RPI-RP2`. Al terminar, desaparece sola.
5. Quita el cable, pon la tarjeta SD y enciende la consola.

**Para volver al firmware original:** repite los pasos 2 y 4 con el archivo original.

| Debe funcionar | Todavía no funciona |
|---|---|
| Juegos `.z64`, `.v64` y `.n64` | Parches y trucos |
| Guardados de EEPROM | Guardados de FlashRAM y de SRAM 128K |
| Portadas, opciones, favoritos, recientes y estadísticas | Menú dentro del juego, reloj y volver al menú con RESET |

> ⚠️ **No confíes todavía en los guardados de SRAM de 32K.** Se graban, pero en un simulador de la placa la SRAM falló a la velocidad normal de los juegos. Copia antes tus guardados.

Los guardados del firmware original también sirven: copia `ddr_firmware/n64/eeprom/Juego.z64.eep` a `.n64/saves/Juego.eep`.

---

> 🎮 **¿Pusiste juegos nuevos en la tarjeta desde el ordenador?** En la consola, elige *Opciones → EverDrive → Leer la tarjeta de nuevo*. El menú guarda la lista de juegos y se abre con ella. ¿Prefieres que la lea siempre? Pon *Leer al encender* en **Sí**.

---

## 💾 Cómo funciona el guardado en cada uno

| Cartucho | Cuándo va la partida a la tarjeta |
|---|---|
| **ED64 Plus, V1, V2, V2.5 y X5** | Cuando pulsas **RESET** y vuelve el menú. **Nunca apagues justo después de guardar.** |
| **V3 y X7** | Cuando pulsas RESET o, si apagas directamente, cuando **enciendes de nuevo**: la batería del cartucho conserva la partida hasta entonces. |
| **SummerCart64** | Solo, cerca de 1 segundo después de que el juego guarde. |
| **EverDrive 64 PRO** | La guarda la propia placa. |
| **64drive** | La propia placa la guarda. Necesita el firmware 2.05, y el cable USB tiene que estar desconectado: con él conectado al ordenador, la placa no guarda la partida. |
| **DreamDrive64** | EEPROM: solo, 1 segundo después de que el juego guarda, pero nunca en los primeros 30 segundos. Si guardas al principio del juego, **deja la consola encendida al menos 40 segundos**. SRAM: no confíes todavía. |

- Las partidas están en `.n64/saves/`, con la versión anterior al lado.
- En el menú, el aviso de partida guardada confirma que salió bien.
- **V3 y X7:** la primera vez, prueba con una partida que no te importe perder: guarda, apaga, enciende y mira si aparece el aviso de partida guardada. Si la batería está gastada, el menú avisa y mantiene la partida que ya estaba en la tarjeta. En ese caso, usa RESET.
- **X5 y X7:** el menú prueba la placa al encender y solo guarda los tipos de partida que ella demostró. Mira *Opciones → EverDrive → Prueba del guardado*. Si todo dice "No", no juegues nada que necesite guardar.

---

## ❓ Problemas comunes

| Qué pasa | Qué hacer |
|---|---|
| La TV no muestra la imagen, o tiembla | Pulsa **L, R y Z a la vez**: cambia la resolución. |
| Un juego se queda en pantalla negra | *Opciones del juego* (START en la ficha): apaga *Menú y trucos*. Si es un juego modificado, prueba *Chip (CIC)* y *Limpiar la memoria*. |
| Un juego no se abre | La pantalla muestra el motivo y un código. Hazle una foto y envíala en los [issues](../../../issues), con el modelo del cartucho. |
| El juego no guarda | *Opciones del juego → Tipo de partida*. |
| La imagen se corta en los bordes | *Opciones → Apariencia → Conexión*, o *Console N64 → Ajuste de imagen*. |
| El menú avisa que un archivo está dañado | Copia las partidas al ordenador, comprueba la tarjeta allí y copia de nuevo el archivo que muestra el aviso. |
| La pantalla se paró | Anota el juego y lo que hiciste antes, y envíalo con el `.n64/logs/n64diag.txt` (*Opciones → EverDrive → Guardar diagnóstico en tarjeta*). |
