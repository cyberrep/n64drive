# 📝 Historial de versiones

[← Volver al inicio](README.es.md) · [English](CHANGELOG.md) · [Português](CHANGELOG.pt.md) · **Español**

Todo lo que cambió en el **menú** (`n64drive.z64`), en la **página** y en el **conversor de PC**, de la versión más nueva a la más antigua.

- [Menú — 1.3](#menú--13)
- [Menú — 1.2](#menú--12)
- [Menú — 1.1](#menú--11)
- [Menú — 1.0](#menú--10)
- [Menú — antes de la 1.0 (versiones 0.x)](#menú--antes-de-la-10-versiones-0x)
- [Página y conversor de PC](#página-y-conversor-de-pc)

---

## Menú — 1.3

**Cartuchos nuevos (beta)**
- **64drive HW1 y HW2**: copia `menu.bin` a la raíz de la tarjeta. Lista, carátulas, configuración, parches, trucos, menú dentro del juego y guardados de EEPROM, SRAM y FlashRAM. Para conservar los guardados, la placa necesita el firmware 2.05.
- **DreamDrive64 (firmware beta)**: hecho por nosotros sobre el original de Kaili Hill, y ahora graba en la tarjeta. N64DRIVE va dentro. Configuración, recientes, favoritos y estadísticas se conservan, y los juegos `.v64` y `.n64` abren. Los guardados de EEPROM van a la tarjeta; si guardas al principio del juego, deja la consola encendida al menos 40 segundos. Los de SRAM también se graban, pero **no confíes en ellos todavía**: en un simulador de la placa, la SRAM falló a la velocidad normal de los juegos. Parches, trucos, menú dentro del juego y FlashRAM no funcionan en él. **Ninguna placa real ha usado este firmware**: guarda antes el original. Su código está en la carpeta del firmware.

> 🧪 El 64drive y el DreamDrive64 son beta: ninguno de los dos ha funcionado aún en una placa real. Haz una copia de la tarjeta antes y [cuéntanos cómo fue](https://github.com/cyberrep/n64drive/issues).

**Tarjeta más protegida (ED64 Plus, V1, V2, V2.5 y V3)**
- Corregido un fallo de la 1.1 y la 1.2 que podía dañar la tabla de la tarjeta cuando una lectura fallaba en mal momento. **Actualiza.**
- Lector de tarjeta nuevo: comprueba cada sector y repite lo que llegó mal.

**Parches de juegos**
- El menú reconoce el juego y usa solo el parche correcto de la carpeta `.n64/patches`, sea cual sea el nombre del archivo del juego. Hay una carpeta lista en [`patches/`](https://github.com/cyberrep/n64drive/tree/main/patches), con los autores.
- También aprovecha los parches de las carpetas del menú original de EverDrive.
- **WWF No Mercy** (V1 a V3 y ED64 Plus): parche automático para la pantalla negra. Experimental.

**Guardados**
- Los juegos con guardado muestran un disquete verde en la lista y en las carátulas.
- El aviso de partida guardada muestra la carátula del juego.
- Los guardados de alt64 y Altra64 en `ED64P/SDSAVE` se aprovechan la primera vez (menos los de 128 KB).
- Tipo de guardado correcto en 13 juegos modificados, prototipos y conversiones.
- Aviso en la primera versión de WWF No Mercy (USA), que puede borrar el guardado por un fallo de fábrica.

**Al abrir el juego**
- El chip 5167 se reconoce solo, para algunas traducciones y juegos de 64DD convertidos.
- Menos trabajo en la tarjeta antes de cada juego.
- **Copia rápida del juego** (V1 a V3 y ED64 Plus): opción nueva, apagada de fábrica.

**Otros**
- EverDrive 64 PRO: corregida una lectura que podía bloquear la placa.
- SummerCart64: tensión y temperatura en *Información del cartucho*.
- EverDrive V2.5 aparece con su nombre correcto.
- Registros en `.n64/logs`. Solo se graban cuando algo sale mal, y se puede cambiar en *Diagnóstico*.
- *Acerca de → Agradecimientos*: MrZekrom (pruebas en el X7), Gamma (sugerencias de parches) y los autores de los parches.

---

## Menú — 1.2

**Parches y opciones del juego**
- **Elige el parche**: *Opciones del juego → Parche* muestra todos los de la carpeta del juego (`.ips`, `.aps`, `.bps`, `.ups` y `.xdelta`), con cualquier nombre. No hace falta renombrar nada, y la elección queda guardada.
- **Guarda el juego ya parcheado**: en la misma lista, **Z** crea un archivo `.z64` nuevo y comprueba lo que grabó. El juego original no cambia, y el parche se puede borrar después. En el EverDrive 64 PRO, esto aún no se ha probado.

**Guardados**
- **X7**: corregido el guardado que se perdía al apagar la consola sin pulsar RESET.
- **X5 y X7**: los guardados que el menú original dejó en `ED64/gamedata` se aprovechan la primera vez que el juego se abre en N64DRIVE.
- Corregido el guardado de cuatro juegos japoneses que se trataban como juegos sin guardado: Akumajou Dracula Mokushiroku, Akumajou Dracula Mokushiroku Gaiden, Ganbare! Nippon! Olympics 2000 y 64 Oozumou 2.

**Carga de los juegos**
- **X7**: los juegos abren más rápido. En un X7, un juego de 32 MB tardó unos 10 segundos. El menú original sigue siendo más rápido (menos de 4 segundos), y vamos a seguir mejorando.
- **X5 y X7**: en algunos cartuchos, parte de los juegos de más de 8 MB llegaba a un lugar equivocado de la memoria, y el menú volvía a cargar todo despacio. Ahora lo detecta antes y lo evita.
- **ED64 Plus, V1 a V3, X5, X7 y SummerCart64**: el menú lee trozos más grandes de la tarjeta cada vez, para esperarla menos. Si una lectura falla, lo intenta otra vez por la vía rápida antes de usar la lenta.

**Al abrir el juego**
- El vídeo se reinicia antes de cada juego, para evitar que algunos se congelen al arrancar.
- Consola sin Expansion Pak: Donkey Kong 64, Majora's Mask y Dinosaur Planet avisan antes de abrir, en vez de quedarse en la pantalla negra.

---

## Menú — 1.1

- **SummerCart64**: corregido un caso en el que un fallo de lectura de la tarjeta impedía abrir los juegos.
- **V3 y X7**: el guardado ya no depende del RESET. Si apagas después de guardar, la batería del cartucho conserva la partida, y el menú la lleva a la tarjeta cuando enciendes de nuevo. Vale para EEPROM, SRAM y FlashRAM.
- **X5 y X7**: corregida la prueba del guardado, que nunca pasaba e impedía guardar las partidas.
- **¿Un juego no se abrió?** La pantalla ahora dice el motivo y muestra un código.
- **Se abre más rápido**: *Leer al encender* ahora viene en **No**. El menú lee la tarjeta una vez, guarda la lista de juegos y se abre con ella. Quien ya había elegido un valor lo conserva. ¿Pusiste juegos sin usar la página? *Opciones → EverDrive → Leer la tarjeta de nuevo*.
- Poner o quitar un emulador de la tarjeta también hace que el menú la lea de nuevo.

---

## Menú — 1.0

Primera versión pública. Reúne todo lo que se hizo en las versiones de desarrollo, hasta la 0.2.7.

**Lo que tiene la 1.0, en resumen**
- **Un solo archivo** para ED64 Plus, EverDrive 64 V1 a V3, X5, X7, PRO y SummerCart64. El menú descubre el cartucho solo.
- **6 modos de vista**: Lista, Portadas, Carrusel, Carrusel FX, Vitrina y Tira.
- **480i y 240p** en cualquier consola, NTSC y PAL, con ajustes listos para TV de tubo, LCD por cable AV y RGB con escalador.
- **Menú dentro del juego**: continuar, trucos, reiniciar y volver al menú.
- **Trucos**: paquete con hasta 100 por juego, y los tuyos, con códigos de GameShark.
- **Parches** `.ips`, `.aps`, `.bps`, `.ups` y `.xdelta`, y opciones propias de cada juego.
- **Partidas y Controller Pak**: gestor, copia, restauración y la versión anterior guardada.
- **Favoritos, recientes, estadísticas, filtro y orden.**
- **Vídeo con sonido, 10 músicas de fondo** y efectos de sonido.
- **6 idiomas** y asistente de configuración.

---

## Menú — antes de la 1.0 (versiones 0.x)

Las versiones de desarrollo, de la más nueva a la más antigua.

### 0.2 — Cada juego y cada cartucho a su manera
- **Opciones del juego**: tipo de partida, TV, parche, chip (CIC), limpiar la memoria, y menú y trucos solo para ese juego.
- **Parches** `.ips` y `.aps`, después también `.bps`, `.ups` y `.xdelta`.
- **Los juegos modificados** vuelven a abrirse: el menú recalcula la suma de verificación.
- **Trucos creados por ti**, en la pantalla de la consola.
- **Menú dentro del juego más nítido**, con imagen propia, del mismo tamaño en cualquier juego.
- **Funciones propias de cada cartucho**: prueba del guardado (X5 y X7), reloj en los juegos (PRO) y RESET reabre el juego (SummerCart64).
- **Juegos de otras consolas** en la lista, con emuladores que tú pones en la tarjeta.
- **Abrir el último juego al encender** y **formatear el Controller Pak**.
- **Menú organizado como el del 3DO**, con los mismos nombres, orden y grupos.

### 0.1 — Sonido, vídeo y menú dentro del juego
- **10 músicas de fondo** y **vista previa en vídeo con sonido**.
- **Filtro** por género y país.
- **SummerCart64** entre los cartuchos.
- **Volver al menú sin RESET** y el **menú dentro del juego**.
- **Trucos**, en un solo paquete, reconocidos por el código del juego.
- **Portadas dibujadas por el chip de vídeo** de la N64: carruseles mucho más rápidos.
- **Tarjetas grandes**: probado con 20 mil juegos con Expansion Pak.
- **Lectura de la tarjeta comprobada**: si una lectura falla, el menú lee de nuevo y avisa qué archivo está dañado.
- **Información de la consola** completa y extracción de la memoria a la tarjeta.

### 0.0 — De la primera prueba al menú completo
Del 24 al 25 de diciembre de 2026.
- Pantalla principal con el formato del 3DO, con Favoritos, Recientes, Juegos, Estadísticas y Opciones.
- Abrir juegos `.z64`, `.v64` y `.n64`, con las partidas guardadas en la tarjeta.
- Los 6 modos de vista, la ficha del juego y las opciones completas, en 6 idiomas.
- Gestor de partidas y del Controller Pak.
- Pantalla en 640 × 480 y 320 × 240, la opción Conexión, el borde y los colores para cada TV.
- Portadas y capturas en formato propio de la N64, sueltas o en paquete.
- Fecha y hora en los cartuchos con reloj.

---

## Página y conversor de PC

### 1.2
- **Renombrar** mantiene el parche elegido en el menú.

### 1.1
- **Los juegos nuevos aparecen solos**: después de grabar o renombrar con la página, el menú lee la tarjeta una vez.
- Las opciones siguen el menú 1.1, con *Leer al encender* en **No**.

### 1.0
- **El menú viene de este repositorio**: la página descarga siempre la versión actual y comprueba el archivo antes de grabar.
- **Elección del cartucho** y de la forma de instalar: abrir como un juego o cambiar el menú, siempre con copia del menú antiguo.
- **Tarjeta nueva o vacía**: la página crea la carpeta del menú y graba con el nombre correcto.
- **Portadas, capturas y datos** de los juegos tomados de Libretro, y **descripciones** en español, inglés y portugués.
- **Músicas y trucos** copiados a la tarjeta.
- **Renombrar los juegos** con su nombre oficial, llevando también partidas, trucos, parches, favoritos e imágenes.
- **Tus propios medios**: imágenes y músicas de tu ordenador, convertidas al momento.
- **Opciones del menú** con vista previa, en 6 idiomas.
- **Conversor de PC** para quien tiene muchas imágenes o vídeos.
