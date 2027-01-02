# 🎮 N64DRIVE — Menú para EverDrive 64 y SummerCart64

[English](README.md) · [Português](README.pt.md) · **Español**

Un menú nuevo para el cartucho de tu **Nintendo 64**, por **Rodrigo Tadeu "CyberRep"**, hecho igual que el menú del [3DO ODE](https://github.com/cyberrep/3doode). Está en **6 idiomas** (Português, Español, English, Français, Italiano, Deutsch), funciona en **NTSC y PAL**, con o sin **Expansion Pak**, y el mismo archivo sirve en todos los cartuchos de la lista de abajo.

> 🌐 **Empieza aquí — prepara tu tarjeta SD desde el navegador, sin instalar nada:** **[https://cyberrep.github.io/n64drive/](https://cyberrep.github.io/n64drive/)** (Chrome o Edge en el ordenador). 📖 [Manual de la página](docs/SITE.es.md)

> 🧪 **Pruébalo sin cambiar nada.** `n64drive.z64` se abre desde el menú que ya está en tu cartucho, como si fuera un juego. ¿Te gustó? Entonces cambias el menú. [Cómo instalarlo en cada cartucho](docs/CART.es.md).

> 🎮 **Menú dentro del juego y trucos.** Mantén tres botones y se abre una ventanita sobre el juego: continuar, activar trucos, reiniciar o volver al menú. [Cómo funciona](#️-menú-dentro-del-juego).

**Versión actual:** menú **1.3** · [historial de versiones](CHANGELOG.es.md)

> [!CAUTION]
> ### ⚠️ Haz antes una copia de la tarjeta
> Copia la tarjeta SD entera al ordenador, sobre todo las **partidas** y el **menú original**. Son pocos minutos y solo hace falta una vez. Para volver al menú de antes, basta con devolver su archivo.

---

## 🔌 En qué cartuchos funciona

| Cartucho | Menú 1.3 |
|---|---|
| **ED64 Plus** (el rojo) | ✅ Compatible |
| **EverDrive 64 V1, V2, V2.5 y V3** | ✅ Compatible |
| **EverDrive 64 X5 y X7** | ✅ Compatible |
| **EverDrive 64 PRO** | ✅ Compatible |
| **SummerCart64** | ✅ Compatible |
| **64drive** HW1 y HW2, con firmware 2.05 | 🧪 Nuevo: falta probarlo en una placa real |
| **DreamDrive64**, con nuestro firmware | 🧪 Nuevo: falta probarlo en una placa real. [Cómo instalar](docs/CART.es.md#-dreamdrive64-beta) |

> 💾 **X5 y X7:** el menú prueba el guardado de la placa al encender. Si no pasa la prueba, avisa antes de abrir el juego.

El menú descubre solo qué cartucho es y **solo muestra lo que ese cartucho tiene**.

---

## ✨ Lo más destacado

| | |
|---|---|
| 🖼️ **6 modos de vista** | Lista, Portadas, Carrusel, Carrusel FX, Vitrina y Tira. |
| 📺 **Hecho para tu TV** | Dices cómo está conectada la N64 (TV de tubo, LCD por cable AV o RGB con escalador) y el menú ajusta resolución, borde y colores. 480i o 240p en cualquier consola. |
| 🎮 **Menú dentro del juego** | Continuar, trucos, reiniciar y volver al menú, sin salir del juego. |
| 🃏 **Trucos** | Un paquete listo, con hasta 100 por juego, y la pantalla para crear los tuyos con códigos de GameShark. |
| 🩹 **Traducciones y juegos modificados** | Parches `.ips`, `.aps`, `.bps`, `.ups` y `.xdelta` aplicados al abrir. Elige entre los de la carpeta del juego, o guarda el juego ya parcheado en un archivo nuevo. El original no cambia. |
| 💾 **Partidas** | Gestor de partidas y del Controller Pak, con la versión anterior guardada. |
| ⭐ **Favoritos, Recientes y Estadísticas** | Ranking de los más jugados y contador de partidas. |
| 🔎 **Filtro y orden** | Filtra por género y país; ordena por nombre, año, género, productora o más jugados. |
| 🎬 **Vista previa en vídeo, con sonido** | En la lista, en la ficha y a pantalla completa. Los vídeos son tuyos: los convierte el [conversor de PC](docs/MANUAL.es.md). |
| 🎵 **Sonido** | Efectos de sonido, 10 músicas de fondo, tus propias músicas y volumen en barra. |
| ⏰ **Fecha y hora** | En los cartuchos con reloj. Sin reloj, no aparece nada. |
| 📚 **Tarjetas grandes** | Probado con 20 mil juegos con Expansion Pak; cerca de 15 mil sin él. |
| 🧭 **Asistente de configuración** | La primera vez pregunta lo principal: idioma, tu TV, cómo ver los juegos, sonido y fondo. |
| 🌍 **6 idiomas** | Se cambian al momento. |

---

## 📸 Pantallas

Las capturas están en portugués; el menú tiene 6 idiomas.

<table>
<tr>
<td align="center"><b>Menú principal</b><br><img src="github/01-menu-principal.png" width="380"></td>
<td align="center"><b>Descripción del juego</b><br><img src="github/08-descricao.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Lista</b><br><img src="github/02-lista.png" width="380"></td>
<td align="center"><b>Portadas</b><br><img src="github/03-capas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Carrusel</b><br><img src="github/04-carrossel.png" width="380"></td>
<td align="center"><b>Carrusel FX</b><br><img src="github/05-carrossel-fx.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Vitrina</b><br><img src="github/06-vitrine.png" width="380"></td>
<td align="center"><b>Tira</b><br><img src="github/07-faixa.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Opciones</b><br><img src="github/09-opcoes.png" width="380"></td>
<td align="center"><b>Filtro</b><br><img src="github/10-filtro.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Estadísticas</b><br><img src="github/11-estatisticas.png" width="380"></td>
<td align="center"><b>Información de la consola</b><br><img src="github/13-info-console.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Menú dentro del juego</b><br><img src="github/60-menu-no-jogo.png" width="380"></td>
<td align="center"><b>Trucos</b><br><img src="github/61-trapacas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Opciones del juego</b><br><img src="github/62-opcoes-do-jogo.png" width="380"></td>
<td align="center"><b>Gestor de almacenamiento</b><br><img src="github/12-gerenciador.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Asistente de configuración</b><br><img src="github/49-assistente.png" width="380"></td>
<td align="center"><b>Probar cartucho y tarjeta</b><br><img src="github/50-diagnostico.png" width="380"></td>
</tr>
</table>

---

## 🚀 Cómo empezar

1. **Copia la tarjeta SD entera al ordenador.**
2. Abre **[la página](https://cyberrep.github.io/n64drive/)** en Chrome o Edge, elige tu cartucho y la tarjeta. Copia el menú, las portadas, las capturas y los datos de tus juegos. 📖 [Paso a paso](docs/SITE.es.md)
3. En la N64, abre **`n64drive.z64`** desde el menú actual, como un juego.
4. ¿Funcionó? Vuelve a la página y elige **cambiar el menú**. Guarda una copia del menú antiguo al lado.

¿Prefieres hacerlo a mano? Descarga el zip de tu cartucho en la [página de versiones](../../releases) y sigue el [manual de cada cartucho](docs/CART.es.md).

> 💾 **ED64 Plus y EverDrive V1, V2, V2.5 y X5: pulsa RESET antes de apagar.** Después de guardar en el juego, pulsa RESET y espera a que vuelva el menú. En ese momento la partida va a la tarjeta. Si apagas directamente, se pierde lo guardado en esa sesión; lo anterior se conserva.
>
> **V3 y X7:** puedes apagar después de guardar. La batería del cartucho conserva la partida, y esta va a la tarjeta cuando enciendes de nuevo: el menú avisa de que se guardó. La primera vez, comprueba ese aviso con una partida que no te importe perder. Si el menú dice que la batería no aguantó, usa RESET.

---

## 📺 Tu TV: la opción Conexión

La misma N64 necesita ajustes distintos en una TV de tubo y en una TV plana. En *Opciones → Apariencia → PANTALLA: EXTRAS N64 → Conexión* dices cómo está conectada, y el menú ajusta el resto:

| Conexión | Resolución | Borde | Colores |
|---|---|---|---|
| **TV de tubo** | Normal (240p) | Medio | Suaves (AV) |
| **LCD por cable AV** | Alta (480i) | Pequeño | Suaves (AV) |
| **RGB con escalador** | Alta (480i) | Ninguno | Vivos |
| **Otra** | tú eliges | tú eliges | tú eliges |

<p align="center"><img src="github/63-ligacao.png" width="420" alt="La opción Conexión"></p>

- Las dos resoluciones funcionan **con y sin Expansion Pak**. Sin él, en 480i, el menú guarda menos portadas en memoria.
- **¿La TV no mostró la imagen?** Pulsa **L, R y Z a la vez**: la resolución cambia al momento y queda guardada.
- *Opciones → Console N64 → Ajuste de imagen* mueve la imagen y cambia el borde.

---

## 🎞️ Menú dentro del juego

Una ventanita con **Continuar**, **Trucos**, **Reiniciar juego** y **Volver al menú**.

1. Actívalo en *Opciones → EverDrive → DURANTE EL JUEGO → Menú* y elige la combinación: **L + R + C** arriba, abajo, izquierda o derecha. Viene apagado.
2. En el juego, mantén los tres botones un instante, solo esos, en el control 1.

Para volver directamente, sin la ventanita, elige en *Volver al menú*: **L + R + Z + C abajo** o **L + R + A + B**, durante 1 segundo.

- **No todos los juegos lo aceptan.** La ficha del juego lo dice en la línea **IGM**; cuando no lo acepta, se abre normalmente, sin la ventanita.
- Si un juego se cuelga con ella, apágala solo para él en *Opciones del juego → Menú y trucos*.
- En el **EverDrive 64 PRO**, se vuelve al menú con el botón RESET.

---

## 🃏 Trucos

El paquete `cheats.pak` trae trucos de la colección de [Libretro](https://github.com/libretro/libretro-database), hasta 100 por juego. El menú encuentra el juego por el código que lleva dentro: el nombre del archivo no importa.

- **Activar**: en la ficha del juego, **START** → *Trucos*. O en la ventanita, con el juego en marcha.
- **Crear los tuyos**: en la lista de trucos, **Z**. Escribe el nombre y los códigos de GameShark; START guarda.
- **Traerlos de fuera**: un archivo `.cht` de RetroArch con el nombre del juego, en `.n64/cheats/`, vale en lugar del paquete.

---

## 🩹 Opciones del juego

**START** en la ficha abre lo que vale solo para ese juego:

| Opción | Para qué |
|---|---|
| **Trucos** | La lista del juego. |
| **Tipo de partida** | Si el juego no guarda, elige el correcto. |
| **TV del juego** | NTSC, PAL o PAL-M. |
| **Menú y trucos** | Apágalo si el juego se cuelga con ellos. |
| **Parche** | Usa o no un parche. **A** abre la lista de los que están en la carpeta del juego. |
| **FlashRAM como SRAM** | Solo en el V1 a V3 y en el ED64 Plus, en juegos con partida FlashRAM. Automático lo enciende solo en WWF No Mercy. |
| **Chip (CIC)** y **Limpiar la memoria** | Para un juego que se queda en pantalla negra. Lo normal es dejarlos en automático. |

### Parches: elegir y guardar

Pon el parche (`.ips`, `.aps`, `.bps`, `.ups` o `.xdelta`) en la misma carpeta del juego, con cualquier nombre. En la opción **Parche**, pulsa **A** para ver la lista:

| Botón | Qué hace |
|---|---|
| **A** | Elige el parche. La elección queda guardada. |
| **START** | Juega con él. El archivo del juego no cambia. |
| **Z** | Guarda el juego ya parcheado en un `.z64` nuevo, en la misma carpeta. |

- Si no eliges nada, el menú usa el parche que tiene el mismo nombre que el juego, si lo hay.
- Guardar un juego grande puede tardar varios minutos. No apagues antes de que termine. Después, **apaga y enciende la consola**: el juego nuevo aparece en la lista.
- El juego original y el parche no cambian. Después de probar el juego nuevo, puedes borrar el parche.
- El juego nuevo empieza con **su propia partida**, sin el progreso del original.
- Hay una carpeta lista con parches de la comunidad, con sus autores, en [`patches/`](patches). Marca la opción en la [página](https://cyberrep.github.io/n64drive/), que pone cada uno en su sitio de la tarjeta: el menú reconoce el juego y usa el parche solo.

> El `.xdelta` debe crearse sin compresión extra (`xdelta3 -S none`). Con `.bps` y `.xdelta`, el juego original y el corregido, juntos, tienen que caber en 64 MB.

---

## 📺 El menú

### Menú principal

Cinco cajas: **Favoritos**, **Juegos**, **Estadísticas**, **Recientes** y **Opciones**, y debajo el panel del **Último juego**. Arriba, el espacio de la **tarjeta SD** y del **Controller Pak**. Abajo, un control dibujado por cada puerto, encendido si hay uno conectado. En los cartuchos con reloj, también la fecha y la hora.

### 🖼️ Los 6 modos de vista

Elige en *Opciones → Apariencia → JUEGOS → Vista*.

| Modo | Cómo es |
|---|---|
| **Lista** | Nombres a la izquierda; a la derecha la portada, la captura o el vídeo del juego. |
| **Portadas** | Una cuadrícula de portadas. |
| **Carrusel** | Portada grande en el centro y las vecinas más pequeñas a los lados. |
| **Carrusel FX** | El carrusel en perspectiva, con reflejo en el suelo. |
| **Vitrina** | Un juego cada vez: la portada grande, la ficha y la descripción. |
| **Tira** | La captura del juego y la descripción arriba; debajo, una fila de portadas. |

Un juego sin portada muestra un cartucho dibujado, con su nombre.

### Botones

| Dónde | Botones |
|---|---|
| **Menú principal** | La cruceta elige · **A** abre · **START** juega el último juego |
| **Juegos** | **A** ficha · **START** juega · **B** vuelve · **C** favorito · **Z** filtro |
| **Lista** | ◄ ► saltan de letra · **L / R** pasan una página |
| **Carruseles** | ▲ ▼ saltan de letra |
| **Portadas, Vitrina y Tira** | **L / R** saltan de letra |
| **Ficha del juego** | **A** juega · **START** opciones del juego · **B** vuelve · **C** favorito · **Z** vídeo · ◄ ► otro juego · **L / R** página de la descripción |
| **Recientes y Estadísticas** | Iguales a Juegos, con **Z** para borrar la lista |
| **Filtro** | **A** marca · **C** limpia · **B** aplica y vuelve |
| **Opciones** | ▲ ▼ se mueve · ◄ ► o **A** cambia · **B** vuelve |
| **Cualquier pantalla** | **L + R + Z** cambia la resolución |

### Descripción del juego

En *Apariencia → MEDIOS → Descripción* eliges lo que aparece: 10 combinaciones de portada, captura y vídeo. En *Apariencia → DESCRIPCIÓN*, cada dato de la ficha se puede mostrar u ocultar.

<p align="center"><img src="github/21-descricao-arrumacoes.png" width="820" alt="Las disposiciones de la descripción"></p>

---

## ⚙ Opciones — el menú entero

Haz clic en cada sección para abrirla. Todo se guarda solo en la tarjeta (`.n64/config/n64config.ode`).

<details>
<summary><b>🎨 Apariencia</b></summary>

**Menú principal**

| Opción | Valores | Qué hace |
|---|---|---|
| Favoritos · Recientes · Estadísticas · Último jugado | Menú y Juegos · Menú Principal · Juegos · Apagado | Dónde aparece cada uno. |
| Hora · Fecha | Mostrar · Ocultar | Solo aparecen con reloj en el cartucho. |
| Espacio de la tarjeta · Espacio del Pak · Controles | Mostrar · Ocultar | Lo que muestra la pantalla principal. |
| Al encender | Menú principal · Juegos · Favoritos · Recientes · Último juego | Dónde empieza la consola. *Último juego* abre el juego solo; mantén un botón para quedarte en el menú. |

**Juegos**

| Opción | Valores | Qué hace |
|---|---|---|
| Vista | Lista · Portadas · Carrusel · Carrusel FX · Vitrina · Tira | El modo de ver los juegos. |
| Mostrar juegos | Lista · Carpetas | Todo junto o por las carpetas de la tarjeta. |
| Ordenar por | Nombre · Año · Género · Productora · Más jugados | El orden de la lista. |
| Recordar la posición | Encendido · Apagado | Abre Juegos en el último juego jugado. |
| Nombre de los juegos | Título · Archivo | El título o el nombre del archivo. |
| Artículo delante | Encendido · Apagado | "The Legend of Zelda" en vez de "Legend of Zelda, The". |
| Velocidad del nombre | Muy lenta a Muy rápida | Desplazamiento de los nombres largos. |
| Letras | MAYÚSCULAS · minúsculas · Primera mayúscula · Como en el nombre | Cómo se escriben los textos. |

**Medios**

| Opción | Valores | Qué hace |
|---|---|---|
| Lista | Apagado · Portada · Pantalla · Vídeo | Lo que aparece al lado de la lista. |
| Descripción | 10 combinaciones de portada, captura y vídeo | Lo que muestra la ficha. |
| Formato de portadas | Original · Ambilight · Fondo negro · Estirada | Mira [Formato de las portadas](#formato-de-las-portadas). |
| Transparencia de franjas | 0% a 100% | La franja sobre las portadas. |

**Descripción** — muestra u oculta: Desarrolladora, Productora, Género, Año, País, Veces jugado, Última vez (con reloj), Jugadores, Código y guardado.

**Pantalla**

| Opción | Valores | Qué hace |
|---|---|---|
| Tema | N64 | El tema de colores. |
| Fondo | Estándar · Fibra de carbono · Acero cepillado · Panal · Rayas · Rejilla · Chapa · Viñeta · Puntos | El fondo de todas las pantallas. |
| Protector de pantalla | Apagado · 1 · 3 · 5 · 10 minutos | El logo y la consola paseando por la pantalla. |
| Conexión · Resolución · Borde · Colores | mira [Tu TV](#-tu-tv-la-opción-conexión) | La imagen para tu TV. |

</details>

<details>
<summary><b>🎵 Audio</b></summary>

| Opción | Valores | Qué hace |
|---|---|---|
| Efectos de sonido | Encendido · Apagado | Sonidos al moverse, volver y marcar favoritos. |
| Música de fondo | Desactivada · una de las músicas de la tarjeta · Aleatoria | Vienen 10: Arcade, Aurora, Caravana, Deserto, Horizonte, Nebulosa, Neon Drive, Órbita, Pixel Rush y Templo. Caben hasta 30, con las tuyas. |
| Volumen de la música | Barra de 0 a 10 | Cambia al momento. |

</details>

<details>
<summary><b>💾 Memoria y Partidas</b></summary>

| Elemento | Qué hace |
|---|---|
| **Gestor de almacenamiento** | Tres pestañas: Controller Pak, Tarjeta y Juegos. Copia, restaura y borra notas y partidas, y vuelve a la versión anterior de una partida. **L / R** cambia de pestaña. |
| **Copiar el Controller Pak** | Copia el pak entero a `.n64/saves/`. |
| **Restaurar copia del Pak** | Devuelve la última copia. |
| **Diagnóstico del Controller Pak** | Espacio libre y estado del pak. |
| **Formatear el Controller Pak** | Antes guarda una copia en la tarjeta. |

</details>

<details>
<summary><b>🔌 EverDrive</b></summary>

| Elemento | Qué hace |
|---|---|
| **Información del cartucho** · **Recursos** | El modelo de la placa y lo que tiene. |
| **Información de la tarjeta** | Formato, tamaño, espacio libre, juegos, portadas y capturas. |
| **Leer la tarjeta de nuevo** | Vuelve a leer la lista de juegos. Úsalo cuando pongas o quites juegos sin la página. |
| **Leer al encender** | Sí · Solo nuevos · **No** (por defecto). Con No, la consola usa la lista guardada. *Solo nuevos* mira solo la raíz de la tarjeta. |
| **Fecha y hora** | Solo con reloj en el cartucho. |
| **Probar cartucho y tarjeta** | Dice qué está bien y qué merece atención. |
| **Guardar diagnóstico en tarjeta** | Crea `.n64/logs/n64diag.txt`, para enviarlo al pedir ayuda. |
| **Juegos de otras consolas** | Mostrar · Ocultar. [Mira](#juegos-de-otras-consolas). |
| **Corregir juego modificado** | Encendido · Apagado. Recalcula la suma de verificación de un juego modificado, que sin eso se queda en pantalla negra. |
| **Menú** · **Volver al menú** | El [menú dentro del juego](#️-menú-dentro-del-juego). |
| **Registro en la tarjeta** | Siempre · **Solo con error** (por defecto) · Nunca. Anota en `.n64/logs/n64log.txt` lo que pasó al abrir el juego. |
| **Copia rápida del juego** | Solo en el V1 a V3 y en el ED64 Plus. Viene apagada. Si algún juego se congela con ella encendida, apágala. |
| **RESET reabre el juego** | Solo en el SummerCart64 y en el 64drive. |
| **Prueba del guardado** | Solo en el X5 y el X7. |
| **Reloj en los juegos** · **Datos de la placa** | Solo en el EverDrive 64 PRO. |

</details>

<details>
<summary><b>🕹️ Console N64</b></summary>

| Elemento | Qué hace |
|---|---|
| **Información de la consola** | Región, procesador y velocidad medida, chips, memoria y lo que hay conectado en cada puerto de control. |
| **Ajuste de imagen** | Patrón de prueba; mueve la imagen y cambia el borde. |
| **Prueba del control** | Cada botón se enciende en el dibujo del control. |
| **Memoria RAM** · **Memoria del RSP** · **Registros de los chips** | Se guardan en `.n64/roms/`. |

</details>

<details>
<summary><b>🌐 General</b></summary>

| Elemento | Qué hace |
|---|---|
| **Idioma** | Português · Español · English · Français · Italiano · Deutsch. |
| **Acerca de** | Versión del menú y agradecimientos. |
| **Copia de la config.** · **Restaurar la copia** | Las opciones, los favoritos, los recientes y las estadísticas. |
| **Restaurar valores por defecto** | Solo devuelve las opciones a sus valores. |
| **Asistente de configuración** | Abre de nuevo el asistente de la primera vez. |
| **Borrar los favoritos** · **los recientes** · **las estadísticas** | Preguntan antes. |

</details>

---

## 🎬 Medios: portadas, capturas, vídeo y música

La [página](https://cyberrep.github.io/n64drive/) busca las **portadas**, las **capturas** y los **datos** de tus juegos en [Libretro](https://github.com/libretro-thumbnails/Nintendo_-_Nintendo_64) y los graba en el formato del menú. **Este repositorio no guarda portadas ni capturas.** Las **descripciones**, en español, inglés y portugués, vienen de la carpeta [`gamelist/`](gamelist). Las demás músicas son tuyas y las convierte la página. Los vídeos también son tuyos, y los convierte el [conversor de PC](docs/MANUAL.es.md).

| Carpeta | Formato | Tamaño |
|---|---|---|
| `.n64/covers/` | `large.pak` y `small.pak`, o un `.tex` por juego | hasta 280 × 208 y 140 × 104 |
| `.n64/screenshots/` | `large.pak` y `medium.pak`, o un `.tex` por juego | hasta 280 × 208 y 140 × 104 |
| `.n64/videos/` | Cinepak (`.cvd`) y su sonido (`.adp`) | hasta 320 × 240, 15 fotogramas por segundo |
| `.n64/music/` | `.adp` | 32000 Hz |

**Cambiar una portada a mano:** pon la imagen en `.n64/covers/large/`, en `.bmp`, con el nombre del archivo del juego. Vale más que el paquete.

### Formato de las portadas

En *Opciones → Apariencia → MEDIOS → Formato de portadas*:

| Formato | Cómo queda |
|---|---|
| **Original** | La portada en su proporción. |
| **Ambilight** (por defecto) | La portada en el centro y un brillo con sus colores llenando el resto. |
| **Fondo negro** | La portada en el centro y el resto en negro. |
| **Estirada** | La portada estirada hasta llenar la caja. |

<p align="center"><img src="github/22-formato-das-capas.png" width="820" alt="Los cuatro formatos de las portadas"></p>

### Juegos de otras consolas

El menú muestra juegos de otras consolas **si pones en la tarjeta un emulador de N64 para ellas**, en `.n64/emu/`. **No se incluyen emuladores ni juegos.** Esta parte se ha probado poco. En esos juegos no hay trucos ni menú dentro del juego.

---

## 📂 Cómo queda la tarjeta SD

```
n64drive.z64             el menú, para abrirlo como un juego
Juego (USA).z64          tus juegos (.z64, .v64 o .n64), en la raíz o en carpetas
.n64/                    todo lo del menú está aquí
├── config/              opciones, favoritos, recientes, estadísticas y datos de los juegos
├── covers/              portadas
├── screenshots/         capturas
├── videos/              vistas previas en vídeo
├── music/               músicas de fondo
├── cheats/              trucos
├── saves/               partidas de los juegos y copias del Controller Pak
├── emu/                 emuladores (los pones tú, si quieres)
├── roms/                los datos extraídos de la consola
├── logs/                registro y diagnóstico, para enviar al pedir ayuda
└── temp/                archivos temporales
```

El menú solo escribe dentro de la carpeta `.n64`. La única excepción es el juego parcheado que decides guardar, que queda junto al original. En Mac y Linux, las carpetas que empiezan por punto quedan ocultas.

## 📦 Qué hay en este repositorio

```
boot/        el menú (n64drive.z64), siempre la última versión
             menus/ tiene el archivo de cada cartucho, con su carpeta y su nombre
media/       las 10 músicas del menú y el paquete de trucos
gamelist/    las descripciones de los juegos en español, inglés y portugués
patches/     parches de juegos hechos por la comunidad, con los créditos
firmware/    el firmware para el DreamDrive64 (beta), con su código y las licencias
tools/       el conversor de PC (portadas, capturas, vídeos y músicas tuyas)
docs/        la página y los manuales (página, cartuchos y conversor)
github/      las imágenes de esta página
```

---

## ❓ Lo que el menú no tiene

- Wi-Fi, Bluetooth y Homebrew: los cartuchos de la lista no tienen radio.
- Save state (congelar el juego en cualquier punto).
- 64DD y actualización del firmware del cartucho: usa el menú del fabricante.

---

## 🙏 Créditos

- **[Reality Development Kit](https://github.com/n64brew/realitydevkit)** (libdragon) — el kit de desarrollo con el que se hace el menú, con la **libcart**.
- **[krikzz](https://github.com/krikzz/ed64-pro-pub)** — los EverDrive y el código público del EverDrive 64 PRO.
- **[Libretro](https://github.com/libretro)** — las portadas, las capturas, los datos de los juegos y la colección de trucos.
- **[Recalbox](https://github.com/recalbox/recalbox-gamelists)** y **[TheGamesDB](https://thegamesdb.net)** — las descripciones de los juegos, traducidas aquí al portugués y al español.
- **[Dreamdrive64 / PicoCart64](https://github.com/khill25/Dreamdrive64)**, de Kaili Hill y Konrad Beckmann — la base de nuestro firmware para el DreamDrive64.
- **[ares](https://github.com/ares-emulator/ares)** — la tabla de tipos de guardado.
- **[JetBrains Mono](https://github.com/JetBrains/JetBrainsMono)** — las letras del menú en alta resolución.
- **Gracias a** [MrZekrom](https://www.reddit.com/user/MrZekrom/), por las pruebas en el X7, y a **Gamma**, por las sugerencias de parches.

**No** se incluyen juegos, BIOS ni emuladores.

## 📝 Historial

El historial del menú y de la página está en **[CHANGELOG.es.md](CHANGELOG.es.md)**.

---

## 💛 Sobre el proyecto

**Hecho con amor** por un coleccionista brasileño, con una ayudita de Claude por el camino. Es de la misma familia que el menú del **[3DO ODE](https://github.com/cyberrep/3doode)**: quien conoce uno se orienta en el otro.

☕ **¿Te gustó el proyecto? Puedes apoyarlo con una donación:**

- PayPal: `compras@rodrigotadeu.com.br`
- Pix (clave aleatoria): `7337eb1c-74f0-4d14-97bb-b49ff0265869`

## ⚖️ Licencia

**Uso personal y gratuito.** No está permitido modificar, descompilar, hacer ingeniería inversa, vender (ni entregar junto con un producto vendido) o usar este proyecto para entrenar inteligencia artificial. El texto completo está en **[LICENSE.md](LICENSE.md)**; las partes hechas por otras personas y sus licencias están en **[THIRD-PARTY.md](THIRD-PARTY.md)**.

Nintendo 64 es marca de Nintendo. Este proyecto no está vinculado a Nintendo, a krikzz ni a los fabricantes de los cartuchos, ni cuenta con su respaldo.
