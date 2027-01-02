# 🌐 Preparar la tarjeta SD desde el navegador — Manual

[← Volver al inicio](../README.es.md) · [English](SITE.md) · [Português](SITE.pt.md) · **Español**

**Esta es la forma recomendada.** Abres una página, eliges tu cartucho y tu tarjeta, y ella copia el menú, las músicas, los trucos, las portadas, las capturas y los datos de tus juegos, ya listos. No instala nada.

👉 **[https://cyberrep.github.io/n64drive/](https://cyberrep.github.io/n64drive/)**

> ¿Tienes vídeos o muchas imágenes tuyas para convertir? Entonces es mejor el [conversor de PC](MANUAL.es.md).

---

## ✅ Qué necesitas

- Un **ordenador** (Windows, Mac o Linux). El móvil y la tableta no sirven.
- **Chrome, Edge, Brave, Opera o Vivaldi**. En Firefox y Safari la página se abre, pero solo muestra la demostración: esos navegadores no dejan grabar en la tarjeta.
- Tu **tarjeta SD**, con los juegos de N64 ya dentro (`.z64`, `.v64` o `.n64`). Una tarjeta nueva, sin juegos, también sirve: graba el menú y pon los juegos después.
- Internet. El menú y las descripciones vienen de este repositorio; las portadas, las capturas y los datos vienen de Libretro.

**No se proporcionan juegos, BIOS ni emuladores.**

> [!CAUTION]
> **Copia antes toda la tarjeta SD al ordenador**, con las partidas guardadas y el menú original. La página guarda una copia del menú antiguo, pero no de tus partidas.

---

## 🚀 Paso a paso

**La forma más fácil:** pulsa **Paso a paso**. Te lleva por todas las etapas en orden, con **Volver** y **Siguiente** abajo. Las demás casillas siguen ahí para ir directo a una etapa. El botón **Cómo usar** de la propia página muestra un resumen.

<p align="center"><img src="../github/site-1-cartao.png" width="640" alt="La primera pantalla"></p>

### 1. Cartucho — cuál es el tuyo y cómo instalar

Elige tu cartucho: **ED64 Plus**, **EverDrive 64 V1 a V3**, **X5 y X7**, **PRO**, **SummerCart64**, **64drive** o **DreamDrive64**. Después, cómo instalar:

| Elección | Qué hace |
|---|---|
| **Abrir como una ROM** | Pone `n64drive.z64` en la tarjeta. Lo abres desde el menú que ya usas, como si fuera un juego. **Empieza por aquí.** |
| **Cambiar el menú** | N64DRIVE se abre directamente al encender. Hazlo solo después de que se haya abierto bien como una ROM. |
| **No copiar el menú** | Solo las portadas, las capturas y los datos de los juegos. |

**DreamDrive64 (beta):** aquí la página muestra los pasos para grabar el firmware por USB, con los botones para descargar **NTSC** o **PAL**. En la tarjeta solo graba las portadas, las capturas, los datos y las opciones.

<p align="center"><img src="../github/site-8-dreamdrive64.png" width="640" alt="La pantalla del DreamDrive64"></p>

### 2. Tarjeta — elegir la SD

1. Pulsa **Tarjeta** y después **Elegir la tarjeta**.
2. En la ventana del navegador, selecciona **la unidad de la tarjeta** (por ejemplo `E:\`) y confirma.
3. El navegador pregunta si la página puede **ver y editar los archivos**. Responde **sí**: sin eso no puede grabar.

La página lee la tarjeta y muestra cuántos juegos encontró y qué falta. La primera lectura es la que más tarda.

<p align="center"><img src="../github/site-1b-cartao-lido.png" width="640" alt="Tarjeta leída"></p>

> ¿Solo quieres ver cómo funciona? Pulsa **Demostración**: no se graba nada.

### 3. Juegos — revisar la lista

Muestra cada juego y lo que tiene: **portada, captura y datos**. La leyenda dice de dónde viene cada cosa:

| Leyenda | Significa |
|---|---|
| **en la tarjeta** | ya está grabado |
| **libretro** | se descargará de Libretro |
| **de otra versión** | no hay la de esa versión exacta; va la de otra versión del mismo juego |
| **tuya** | una imagen tuya |
| **falta** | no se encontró |

Los filtros **Sin portada**, **Sin captura** y **Sin datos** muestran solo lo que falta. ¿Falta una imagen o está mal? Abre el juego y usa **Buscar el juego**, o pon una imagen tuya: elige el archivo, pégala o arrástrala.

<p align="center"><img src="../github/site-2-jogos.png" width="640" alt="Lista de juegos"></p>

**Renombrar (opcional).** Pulsa **Renombrar → Comprobar los nombres**: la página propone el nombre oficial de cada juego, para que coincidan las portadas y los datos. Las partidas, los trucos, los parches, los favoritos, las estadísticas y las imágenes van con ellos. No se convierte ni se borra nada.
- **por el contenido**: el juego es igual al de la lista oficial, es seguro.
- **por el código** o **por el nombre**: solo coincide una parte. Compruébalo antes de marcar.

Si el navegador no puede renombrar, la página ofrece un archivo `.bat` para Windows: ponlo en la raíz de la tarjeta y haz doble clic.

### 4. Medios — qué copiar

- **Menú N64DRIVE** — cómo instalar, igual que en la etapa 1.
- **Portadas** — la **caja del juego** o un **cartucho** dibujado con el arte de la caja.
- **Capturas** — **durante el juego** o la **pantalla de título**.
- **Datos de los juegos** — año, género, desarrolladora, distribuidora y jugadores.
- **Copiar las descripciones** — el texto de cada juego, en español, inglés o portugués, según el idioma elegido. Francés, italiano y alemán usan el inglés. ¿Tienes un `gamelist.xml` tuyo? Elígelo en **Usar mis descripciones**: vale más.
- **Idioma del menú y de los datos.**
- **Música** y **Trucos** — copia las músicas de N64DRIVE y el paquete de trucos. Ya vienen en **Sí**.
- **Guardar las imágenes** — en un paquete `.pak` o en archivos sueltos.
- **Si ya está en la tarjeta** — **Mantener** (solo copia lo que falta) o **Reemplazar** (graba todo de nuevo).

<p align="center"><img src="../github/site-3-midias.png" width="640" alt="Medios"></p>

**Tus propios medios.** En **Tus medios**, elige una carpeta del ordenador con las subcarpetas `covers` (cajas), `carts` (fotos del cartucho) y `screenshots` (capturas). Los archivos llevan el nombre del juego y valen más que los de Libretro. En **Música**, elige tus músicas de fondo (`.mp3`, `.ogg`, `.wav`, `.flac` o `.m4a`): el menú usa hasta 30, y cada minuto ocupa 2 MB.

### 5. Opciones — ajustar el menú

Son las opciones del propio menú de la consola. Van a la tarjeta y la consola arranca con ellas ya ajustadas. La **Vista previa** muestra, de forma aproximada, cómo quedará el menú.

La más importante es **Conexión**: di cómo está conectada la N64 a la TV, y la resolución, el borde y los colores se ajustan solos.

¿No quieres tocar nada? Salta este paso: las opciones que ya están en la tarjeta quedan como están.

<p align="center"><img src="../github/site-4-opcoes.png" width="640" alt="Opciones del menú"></p>

### 6. Grabar

1. Pulsa **Grabar** y revisa el **resumen**: el cartucho, la forma de instalar, cuántos archivos se graban y cuánto espacio ocupan.
2. Pulsa **Empezar**. Al cambiar el menú, la página pregunta antes si ya tienes la copia.
3. **Deja la pestaña abierta hasta que termine.**
4. Cuando aparezca **"Tarjeta lista"**, expulsa la tarjeta con seguridad, ponla en el cartucho y enciende la consola.

Al final, **"Lo que faltó"** enumera los juegos que quedaron sin algún medio.

<p align="center"><img src="../github/site-5-gravar.png" width="640" alt="Grabar"></p>

> 💾 **ED64 Plus y EverDrive V1, V2, V2.5 y X5:** después de guardar en el juego, pulsa **RESET** y espera a que vuelva el menú antes de apagar. Es entonces cuando la partida va a la tarjeta. En el **V3** y el **X7** puedes apagar: el menú guarda la partida cuando enciendes de nuevo.

---

## 🔄 Actualizar a una versión nueva del menú

En la parte de arriba de la página aparecen la versión actual del menú y la que está en tu tarjeta. Elige el mismo cartucho y la misma forma de instalar, deja **Mantener** y graba. Cambia el menú y copia solo lo que falte.

## 🎮 Poner o quitar juegos después

Después de grabar o renombrar con la página, los juegos nuevos aparecen solos: el menú lee la tarjeta una vez al encender. ¿Pusiste o quitaste juegos sin usar la página? En la consola, elige *Opciones → EverDrive → Leer la tarjeta de nuevo*.

## ↩️ Volver al menú antiguo

Al cambiar el menú, la página guarda el anterior junto al nuevo: el del fabricante con `.antigo` al final del nombre, o un N64DRIVE anterior con su versión. En el ordenador, borra el menú nuevo y quita del nombre de la copia lo que viene después de la terminación original. Por ejemplo, `OS64.v64.antigo` vuelve a ser `OS64.v64`.

---

## 🆕 Tarjeta nueva o vacía

1. Elige tu cartucho con atención: sin el menú antiguo en la tarjeta, la página no puede saber el modelo.
2. Elige **Cambiar el menú**. Sin otro menú en la tarjeta, no hay desde dónde abrir `n64drive.z64` como una ROM.
3. Al grabar, la página avisa de que no encontró el menú. Comprueba el cartucho y pulsa **Copiar de todos modos**: crea la carpeta y pone el menú con el nombre correcto.

<p align="center"><img src="../github/site-7-cartao-novo.png" width="640" alt="El aviso de tarjeta nueva"></p>

En ese caso no hay copia del menú antiguo. Para usar algún día el menú original, copia a la tarjeta los archivos del fabricante. En el **EverDrive 64 PRO**, el menú original está en el propio cartucho: basta con borrar `ed64/menu.n64`.

---

## ❓ Problemas comunes

| Qué pasa | Qué hacer |
|---|---|
| "Este navegador no puede grabar en tu tarjeta." | Usa Chrome, Edge, Brave, Opera o Vivaldi en un ordenador. |
| El navegador no deja elegir la unidad | Elige la unidad de la tarjeta, no una carpeta del sistema (Escritorio, Documentos, Descargas). |
| "Ningún juego (.z64, .v64 o .n64) en esta carpeta." | Elegiste la carpeta equivocada, o los juegos están en `.zip`: extráelos antes. En una tarjeta nueva es normal. |
| "No encontré en esta tarjeta el menú del…" | En una tarjeta nueva o recién formateada es normal: mira [Tarjeta nueva o vacía](#-tarjeta-nueva-o-vacía). Si no, comprueba que el cartucho elegido sea el correcto. |
| Muchos juegos sin portada | Los nombres no coinciden con la lista oficial: usa **Renombrar**. |
| La página avisa de que no pudo acceder al repositorio | Aún graba portadas, capturas y datos, pero no el menú, las músicas ni los trucos. Inténtalo más tarde. |
| "No pude conectar con libretro." | Revisa internet y abre la página de nuevo. |
| La grabación se paró a medias | Graba de nuevo con **Mantener**: copia solo lo que faltó. |
| La TV no muestra la imagen del menú | En la consola, pulsa **L, R y Z a la vez**. |

---

## 🧰 Lo que la página no hace

- Funcionar en Firefox, en Safari o en el móvil.
- Descargar juegos o vídeos.
- Convertir vídeos o copiarlos a la tarjeta. Para eso existe el **[conversor de PC](MANUAL.es.md)**.
