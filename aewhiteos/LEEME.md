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
| `maquetas/` | Propuesta del escritorio en 4K: escritorio con Terminal, Monitor y Ajustes; buscador; panel rápido; diálogo de permiso; Alt+Tab; Ficheros; editor de texto; Ajedrez; Bloques; Pinball; vista de escritorios; centro de avisos; captura de pantalla y tema claro. Los datos son de ejemplo. |
| `pantallas/` | Pantallas del sistema en 4K: error grave del núcleo (y su versión de 80×25 en texto para cuando no hay gráficos o por el puerto serie), instalando una actualización, vuelta a la versión anterior, primer arranque en 4 pasos (idioma, usuario, red, listo), apagando, reiniciando y cambios sin guardar al apagar. |
| `controles/` | Hoja de controles de la interfaz en tema oscuro y claro: botones, interruptores, casillas, campos, desplegables, pestañas, deslizadores, progreso, barra de título, listas, menús, avisos, globos e insignias, con todos sus estados. |
| `recursos/` | Lo que el compositor necesita ya calculado: letras en mapa de bits (`fuentes/`), sombras 9-slice (`sombras/`), fondos ya desenfocados para el cristal (`cristal/`) y las reglas de diseño en `diseno.json`. |
| `juegos/` | Piezas propias del ajedrez (blancas y negras) y celdas de Bloques, en SVG y PNG. |
| `unico/` | Lo que solo tiene AEWhiteOS: el **sello del sistema** (pieza y dos maquetas), Ajustes con **Informes** (los códigos de error descifrados), **Actualizaciones con las ranuras A/B** y la **hora firmada**; el **sombrero de carga** (el visor como barra de progreso y como espera, en fotogramas y GIF); el **fondo vivo** (la rejilla del horizonte en movimiento, con muestra y medidas); los **fondos según la hora** (amanecer, día, atardecer y noche, con su horario en hora de Miami) y el **bajo consumo visual**. |
| `ideas/` | Ideas propias dibujadas: la **huella de cada equipo** (dibujo generativo sacado de su clave, con seis ejemplos en SVG y PNG) y el **emparejamiento** con ella; el **arranque que cuenta la verdad**; la **Tienda sin cuentas** (paquetes firmados desde un USB o la red local) y la **ficha de cada programa**; la **Pasarela USB**; el **Gemelo** (copia cifrada que arranca en otro equipo) y el **Pinball con la mesa del sombrero**. Son maquetas: nada de esto existe aún en el sistema. |
| `iconos/` | Pack de iconos: 33 de programas y juegos (`apps/`), 156 del sistema de un color para barra, menús y avisos (`simbolicos/`, en blanco y negro y SVG con `currentColor`), 23 de carpetas y tipos de fichero (`tipos/`) y 11 cursores con su punto activo (`cursores/`, la espera en 12 fotogramas). SVG y PNG a los tamaños de las escalas de 100 a 200 %; índice en `iconos.json` y una hoja `vista_previa_*.png` por grupo. |
| `difusion/` | Vista previa para el repositorio (1280×640), imagen para compartir enlaces (1200×630), icono del instalador y pegatina redonda. |

## Cómo usar las piezas

- **Arranque.** Pinta el fondo de la resolución que toque, o rellena con `#020617` si no hay uno de ese tamaño. Encima van el logo y el nombre, y debajo la barra: recorta `barra_progreso.png` por la derecha según el avance. Si no se sabe cuánto falta, usa la animación de carga a 70 ms por fotograma. Si el cargador de arranque solo lee BMP, en el pack de marca están los fondos en BMP de 24 bits sin compresión (1280×720 y 1920×1080); aquí no se suben por su peso.
- **Menú de arranque.** El fondo ya lleva el logo. Estira `seleccion.png` a lo ancho para marcar la opción elegida. Medidas y colores del texto en `tema.json`.
- **Inicio de sesión.** El fondo no lleva nada en el centro para que se lean la hora, el usuario y el campo de la contraseña.
- **Instalador.** Usa la carpeta `es/` o `en/` según el idioma elegido, 8 segundos por diapositiva.
- **Terminal.** Para mostrarlo al pedir la información del sistema: imprime `logo.ansi` tal cual, o `logo.txt` si la terminal no tiene color.
- **Letras.** Cada tamaño de `recursos/fuentes/<letra>/` trae un atlas en escala de grises (`<px>.png`, cobertura de 0 a 255) y un JSON con, para cada letra, su posición en el atlas, su desplazamiento desde la línea base (`dx`, `dy`) y su `avance`, más el ajuste entre pares en `ajuste_pares`. Para pintar: por cada letra, mezcla el color del texto con el fondo usando la cobertura como alfa y avanza el cursor. Hay Inter (Regular, Medium, SemiBold) y JetBrains Mono (Regular, Bold), las dos con licencia OFL, a los tamaños de las escalas de 100 a 200 %.
- **Sombras.** En `recursos/sombras/sombras.json` está cuánto sobresale cada sombra (`fuera`) y dónde se corta (`corte`): las esquinas se copian tal cual, los bordes se estiran y el centro queda vacío. Hay sombra de ventana con y sin foco, panel, menú, dock y aviso, a escala 1 y 2.
- **Cristal.** En vez de desenfocar en tiempo real, recorta `recursos/cristal/` por detrás de la barra, el dock y los paneles y pinta encima el color `cristal` de `diseno.json`.
- **Reglas de diseño.** `recursos/diseno.json` tiene los colores de los dos temas, espaciados, radios, estilos de letra, medidas, estados de los controles y duración y curva de cada animación. Las maquetas y la hoja de controles salen de ahí.
- **Sello del sistema.** Solo lo pinta el sistema, por encima de todo, en contraseñas, permisos, actualizaciones e instalaciones. Ningún programa puede dibujar el marco índigo con brillo ni la pastilla con el sombrero: así se distingue una ventana de verdad de una copia.
- **Sombrero de carga.** En vez de un círculo, el visor del sombrero se llena de izquierda a derecha (progreso) o lo recorre un brillo (espera, 12 fotogramas a 70 ms). Medidas en `unico/sombrero_carga/sombrero_carga.json`.
- **Fondo vivo y fondos según la hora.** Lo que se mueve y cuándo se para está en `unico/fondo_vivo/fondo_vivo.json`; el horario de los cuatro fondos, en `unico/fondos_hora/horario.json`.
- **Error grave.** Lo pinta el núcleo directamente en la pantalla, sin compositor: por eso solo usa colores planos y la letra mono. El código del informe resume el error en 24 letras para poder contarlo sin enviar datos.

### Formato `.aewi` (propuesta)

Para leer imágenes desde el núcleo o el compositor sin descompresor, el pack de marca guarda el atlas de letras y las sombras también en `.aewi`. No se suben aquí por su peso: el sistema puede generarlos al compilar a partir de los PNG. Cabecera de 16 bytes en little-endian y luego los píxeles por filas:

| Bytes | Campo |
|---|---|
| 0–3 | `AEWI` |
| 4–5 | versión (1) |
| 6–7 | formato: 1 = A8 (un byte de cobertura), 2 = BGRA8 con alfa premultiplicado |
| 8–11 | ancho |
| 12–15 | alto |

Las horas y fechas de las maquetas son de ejemplo. «Bloques» es un juego de piezas que caen con nombre, colores y dibujo propios.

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

Todo sale de `Pack_Desarrollo/scripts/`: `p15_aewhiteos.py` (logo, icono, fondo principal y pantallas completas), `p16_aewhiteos_sistema.py` (piezas del sistema, fondos y difusión), `p17_aewhiteos_maquetas.py` (primeras maquetas), `p18_aewhiteos_iconos.py` (pack de iconos), `p19_aewhiteos_recursos.py` (letras, sombras, cristal y reglas de diseño), `p20_aewhiteos_pantallas.py` (controles y pantallas del sistema) `p21_aewhiteos_maquetas2.py` (resto de maquetas y piezas de los juegos) `p22_aewhiteos_unico.py` (lo que solo tiene AEWhiteOS) y `p23_aewhiteos_ideas.py` (ideas propias). Si se cambia algo, se cambia ahí y se vuelven a ejecutar en ese orden.
