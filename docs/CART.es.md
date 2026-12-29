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

¿Solo quieres ese archivo? Está en [`boot/menus/`](../boot/menus), una carpeta por cartucho. Es siempre el mismo menú, solo con el nombre que busca cada cartucho. Si tu tarjeta no tiene esa carpeta, para: el cartucho puede ser otro.

**Para volver al menú original:** borra el archivo nuevo y devuélvele el nombre al antiguo.

---

## 💾 Cómo funciona el guardado en cada uno

| Cartucho | Cuándo va la partida a la tarjeta |
|---|---|
| **ED64 Plus, V1 a V3, X5 y X7** | Cuando pulsas **RESET** y vuelve el menú. **Nunca apagues justo después de guardar.** |
| **SummerCart64** | Solo, cerca de 1 segundo después de que el juego guarde. |
| **EverDrive 64 PRO** | La guarda la propia placa. |

- Las partidas están en `.n64/saves/`, con la versión anterior al lado.
- En el menú, el aviso de partida guardada confirma que salió bien.
- **X5 y X7:** el menú prueba la placa al encender y solo guarda los tipos de partida que ella demostró. Mira *Opciones → EverDrive → Prueba del guardado*. Si todo dice "No", no juegues nada que necesite guardar.

---

## 🧪 Ayuda a probar

ED64 Plus es el único cartucho ya usado con este menú en una consola de verdad. Si tienes otro, pruébalo y cuéntalo en los [issues](../../../issues):

1. ¿Se abre el menú? ¿La lista muestra los juegos?
2. ¿Se abre un juego? ¿RESET vuelve al menú?
3. Guarda en un juego, vuelve al menú, apaga, enciende y ábrelo de nuevo. ¿Está la partida?
4. ¿El nombre de la placa es correcto en *Información del cartucho*?
5. *Opciones → EverDrive → Guardar diagnóstico en tarjeta*: envía el archivo `.n64/config/n64diag.txt`.

---

## ❓ Problemas comunes

| Qué pasa | Qué hacer |
|---|---|
| La TV no muestra la imagen, o tiembla | Pulsa **L, R y Z a la vez**: cambia la resolución. |
| Un juego se queda en pantalla negra | *Opciones del juego* (START en la ficha): apaga *Menú y trucos*. Si es un juego modificado, prueba *Chip (CIC)* y *Limpiar la memoria*. |
| El juego no guarda | *Opciones del juego → Tipo de partida*. |
| La imagen se corta en los bordes | *Opciones → Apariencia → Conexión*, o *Console N64 → Ajuste de imagen*. |
| El menú avisa que un archivo está dañado | Copia las partidas al ordenador, comprueba la tarjeta allí y copia de nuevo el archivo que muestra el aviso. |
| La pantalla se paró | Anota el juego y lo que hiciste antes, y envíalo con el `n64diag.txt`. |
