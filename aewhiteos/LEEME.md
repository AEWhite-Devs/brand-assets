# AEWhiteOS · Imagen visual

Imagen de **AEWhiteOS**, el sistema operativo propio de AEWhite Devs. Usa el mismo símbolo, colores y tipografía que AEWhite Devs; el nombre se escribe **AEWhite** (Inter ExtraBold) + **OS** (Inter Light).

AEWhiteOS no se basa en otro sistema, así que aquí no hay temas para GRUB, Plymouth ni otros programas: cada pantalla va **en piezas sueltas** y [`sistema/tema.json`](sistema/tema.json) dice dónde va cada una, con qué tamaño y en qué color, para dibujarla desde el código.

![Vista previa](vista_previa.jpg)
![Vista previa del sistema](vista_previa_sistema.jpg)

## Qué hay

| Carpeta | Contenido |
|---|---|
| `logo/` | Horizontal y vertical en `oscuro`, `claro`, `blanco` y `negro`. SVG y PNG. |
| `icono/` | Icono redondeado: SVG, 512 y 1024. |
| `fondos/` | Fondo principal, `claro`, `sin_logo` y `visor`, en 3840×2160, 2560×1440, 1920×1080 y móvil 1290×2796. |
| `arranque/` | Pantalla de arranque completa (1080p y 4K) y una pantalla de bloqueo de muestra. |
| `sistema/arranque/` | Piezas de la pantalla de arranque: fondo (PNG en 1280×720, 1920×1080 y 3840×2160), logo, logo de una tinta, nombre, barra de progreso y animación de carga (12 fotogramas y GIF). |
| `sistema/menu_arranque/` | Fondo con logo (PNG), resalte de la opción elegida y una maqueta con opciones de ejemplo. |
| `sistema/inicio_sesion/` | Fondo, avatar por defecto, campo de texto normal y activo, y una maqueta. |
| `sistema/instalador/` | Tres diapositivas en español (`es/`) e inglés (`en/`), las mismas sin texto, barra lateral e imagen de bienvenida. |
| `sistema/terminal/` | Logo en bloques Unicode: `logo.txt` sin color, `logo.ansi` con color de 24 bits y `logo_colores.txt` con marcas `$1` (sombrero) y `$2` (visor). |
| `sistema/iconos/` | Icono del sistema en PNG de 16 a 1024, SVG, `.ico` y versiones de una tinta para barras y menús. |
| `maquetas/` | Propuesta del escritorio en 4K: escritorio con Terminal, Monitor y Ajustes; buscador; panel rápido; diálogo de permiso; Alt+Tab. Iconos, cursor y sello son propuesta y los datos, de ejemplo. |
| `difusion/` | Vista previa para el repositorio (1280×640), imagen para compartir enlaces (1200×630), icono del instalador y pegatina redonda. |

## Cómo usar las piezas

- **Arranque.** Pinta el fondo de la resolución que toque, o rellena con `#020617` si no hay uno de ese tamaño. Encima van el logo y el nombre, y debajo la barra: recorta `barra_progreso.png` por la derecha según el avance. Si no se sabe cuánto falta, usa la animación de carga a 70 ms por fotograma. Si el cargador de arranque solo lee BMP, en el pack de marca están los fondos en BMP de 24 bits sin compresión (1280×720 y 1920×1080); aquí no se suben por su peso.
- **Menú de arranque.** El fondo ya lleva el logo. Estira `seleccion.png` a lo ancho para marcar la opción elegida. Medidas y colores del texto en `tema.json`.
- **Inicio de sesión.** El fondo no lleva nada en el centro para que se lean la hora, el usuario y el campo de la contraseña.
- **Instalador.** Usa la carpeta `es/` o `en/` según el idioma elegido, 8 segundos por diapositiva.
- **Terminal.** Para mostrarlo al pedir la información del sistema: imprime `logo.ansi` tal cual, o `logo.txt` si la terminal no tiene color.

Las horas y fechas de las maquetas son de ejemplo.

## Colores

| Uso | HEX |
|---|---|
| Fondo | `#020617` |
| Superficie | `#0F172A` |
| Borde | `#1E293B` |
| Acento | `#6366F1` |
| Acento sobre claro | `#4F46E5` |
| Texto secundario | `#C7D2FE` |
| Texto terciario | `#94A3B8` |

## Regenerar

Todo sale de `Pack_Desarrollo/scripts/p15_aewhiteos.py` (logo, icono, fondo principal y pantallas completas), `p16_aewhiteos_sistema.py` (piezas del sistema, fondos y difusión) y `p17_aewhiteos_maquetas.py` (maquetas). Si se cambia algo, se cambia ahí y se vuelven a ejecutar los tres, en ese orden.
