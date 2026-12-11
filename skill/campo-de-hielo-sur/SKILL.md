---
name: campo-de-hielo-sur
description: Contexto histórico y guía de datos del límite Chile–Argentina en el Campo de Hielo Patagónico Sur (Fitz Roy–Daudet) y la Laguna del Desierto. Úsala al hacer mapas, videos, textos o análisis con los GeoJSON, shapefiles o KML del repositorio LimiteCampoDeHieloPatagonicoSurGeoJson, o cuando se pregunte qué línea es cuál (1898, posiciones chilena y argentina, poligonal de 1991, Acuerdo de 1998, Sección B pendiente).
---

# Campo de Hielo Patagónico Sur: qué es cada trazado

Datos: https://github.com/avlopezparra/LimiteCampoDeHieloPatagonicoSurGeoJson (carpetas `geojson/`, `shp/`, `kml/`; detalle de archivos en `CATALOGO.md`, método en `README.md`).

Contexto histórico: resumido del artículo de Wikipedia en español «Litigio del campo de hielo patagónico sur» (https://es.wikipedia.org/wiki/Litigio_del_campo_de_hielo_patagónico_sur, consultado en diciembre de 2026). Las cifras de km² son las medidas en este repositorio, no las del artículo, salvo donde se indica.

## Reglas al usar estos datos

1. **El tema es una disputa vigente.** Describe cada línea por lo que es (posición, propuesta, acuerdo, recreación histórica) y no presentes ninguna posición como «el límite». El único límite acordado y vigente es el del Acuerdo de 1998, y deja un tramo sin definir.
2. **Para la situación actual usa `versiones/acuerdo_1998`**: límite vigente más la Sección B pendiente como zona aparte. No la asignes a ningún país salvo que te pidan explícitamente un escenario.
3. **No mezcles archivos de `versiones/` entre sí**: cada uno es un mapa completo y autosuficiente.
4. **No inventes ni suavices geometría.** Si falta una línea, dilo.
5. **Cita las áreas con su origen**: son geodésicas (WGS84) calculadas sobre estos trazados; no son cifras oficiales.
6. **Créditos obligatorios** al usar el trazado de 1898: recreación de Cedomir Marangunic, Juan Ignacio Ipinza Mayor y Helios Murialdo.

## Cronología mínima

| Año | Hecho | Qué archivo lo representa |
|---|---|---|
| 1881 | Tratado de Límites: el límite sigue las cumbres más elevadas que dividen las aguas. | — |
| 1893 | Protocolo: repite ese criterio como norma invariable; al oriente Argentina, al occidente Chile. | — |
| 1898 | Acta del 1 de octubre de los peritos Diego Barros Arana (Chile) y Francisco P. Moreno (Argentina): acuerdan la línea entre el Fitz Roy y el Stokes por cerros que no visitaron, con la salvedad de corregirla si no cumplía el principio geográfico. | `chs_hitos_1898`, `trazados/traza_hitos_1898`, `versiones/limite_1898` |
| 1902 | Laudo británico: no se pronuncia sobre esta zona; da la línea Fitz Roy–Stokes por ya determinada. | — |
| 1972 | Carta chilena 1:50.000: Chile traza el límite por el cordón Adela, Huemul, Campana, Murallón, Agassiz, Bolados, Mayo, Cervantes y Daudet. | `trazados/chile_pre1998_secB` y `secA`, `versiones/cartografia_chilena_*` |
| 1981–1991 | Cartas argentinas 1:100.000: Argentina traza el límite más al oeste, por el cordón Mariano Moreno y las cumbres divisorias. | `trazados/argentina_pre1998_secA` y `secB`, `versiones/cartografia_argentina` |
| 1991 | Acuerdo Aylwin–Menem (2 de agosto): línea poligonal de rectas que repartía la zona. Ningún congreso la aprobó. | `trazados/poligonal_1991`, `versiones/poligonal_1991` |
| 1994 | Laudo de la Laguna del Desierto (21 de octubre): casi toda la zona para Argentina. | `laguna_del_desierto`, versiones `*_laguna_en_disputa` |
| 1998 | Acuerdo Frei–Menem (16 de diciembre): reemplaza la poligonal. Define la Sección A (Murallón–Daudet) y solo el inicio de la Sección B (Fitz Roy–punto B). | `trazados/acuerdo1998_secA`, `acuerdo1998_secB_fitzroy`, `versiones/acuerdo_1998` |
| Desde 1998 | La Sección B sigue sin demarcar. Los mapas oficiales chilenos muestran un rectángulo «límite no definido»; los argentinos no. | `zonas/zona_B_post1998`, `chs_rectangulo_acuerdo_1998` |

## Las líneas, una por una

### Límite de 1898 (`limite_1898`, `traza_hitos_1898`)
Recreación moderna, hecha por Marangunic, Ipinza y Murialdo, de la línea que une los cerros del acta de 1898 siguiendo los cordones que los rodean. Los ocho hitos son Fitz Roy, Huemul, Campana, Agassiz, Heim, Mayo (2380 m), Stokes (hoy Cervantes) y Daudet. Es una interpretación de autores, no una línea demarcada: preséntala como «límite histórico según los hitos de 1898».

### Posición chilena anterior a 1998 (`chile_1994_1998`, `chile_pre1994`)
La línea de la cartografía oficial chilena, por el borde oriental del campo de hielo. `chile_pre1994` agrega al norte la posición chilena en la Laguna del Desierto (anterior al laudo de 1994); `chile_1994_1998` usa ahí la línea del laudo.

### Posición argentina (`argentina`)
La línea de la cartografía oficial argentina, más al oeste, por el cordón Mariano Moreno. Es anterior a 1998, pero los mapas oficiales argentinos la siguen mostrando: úsala para «cómo lo dibuja Argentina hoy».

### Poligonal de 1991 (`poligonal_1991`)
Propuesta de 1991 hecha de segmentos rectos entre cerros. Nunca entró en vigor. Según Wikipedia, cada país alegó que perdía con ella: Argentina 1057 km² del parque Los Glaciares y Chile 1238 km² del parque Bernardo O'Higgins.

### Acuerdo de 1998 (`acuerdo_1998_B_chilena`, `acuerdo_1998_B_argentina`)
Es el límite vigente. Tiene dos partes definidas y una pendiente:
- **Tramo Fitz Roy–punto B:** desde la cumbre baja por la divisoria al punto A, sigue en recta al punto B (49°17′02″ S, 73°05′12″ O) y desde ahí va al oeste por el paralelo.
- **Sección A (Murallón–Daudet):** definida, mezcla divisoria de aguas y rectas entre puntos.
- **Sección B (punto B–Murallón):** sin definir. En los datos hay dos líneas para ella: la posición chilena posterior a 1998 (lado este) y la argentina (lado oeste). El área entre ambas es la zona pendiente.

### Línea Moreno–Torre (`linea_moreno_torre_post1998`)
Línea del autor de los KML, sin atribución oficial, que separa una franja al norte de la Sección B. No la presentes como posición de ningún país.

### Laguna del Desierto (`laguna_del_desierto`)
Disputa distinta, al norte del Fitz Roy, cerrada por el laudo de 1994. Inclúyela solo cuando el relato sea anterior a 1994 o trate de esa disputa.

## Qué tramo es qué en la línea «Acuerdo de 1998»

Los archivos `acuerdo_1998_B_chilena` y `acuerdo_1998_B_argentina` son líneas continuas armadas con tramos de distinto origen. No rotules la línea entera como «Acuerdo de 1998»:

| Tramo | Qué es | Cómo rotularlo |
|---|---|---|
| Norte de la Laguna del Desierto → cumbre del Fitz Roy | Límite no disputado, fijado por el laudo de 1994 | «Límite internacional» o «laudo de 1994» |
| Fitz Roy → punto B (−73,0975; −49,2839) | Tramo definido por el Acuerdo de 1998 | «Acuerdo de 1998» |
| Punto B → cerro Murallón (−73,4501; −49,7894) | **Pendiente.** En `_B_chilena` es la posición chilena previa a 1998; en `_B_argentina`, la posición argentina | «Posición chilena» / «posición argentina», nunca «Acuerdo de 1998» |
| Murallón → Daudet (Sección A) | Definido por el Acuerdo de 1998 | «Acuerdo de 1998» |

### Laguna del Desierto después de 1994
El laudo de 1994 dio casi toda la zona a Argentina, pero cedió a Chile un tramo corto al norte del paso Marconi (cerca de −73,11; −49,14). El límite vigente ahí es la línea reclamada por Argentina **con ese tramo reemplazado**: es la entidad «Límite posterior al laudo de 1994» de `laguna_del_desierto`, y es la que usan todas las líneas de `limites/` al norte del Fitz Roy, salvo `argentina` (que conserva la reclamación argentina completa) y las que llevan la posición chilena (`chile_pre1994`, `*_con_laguna`).

## Convenciones de cartografía (pedidas por el autor)

- **Tramos del Acuerdo de 1998:** rojo continuo.
- **Posición chilena previa a 1998 en la Sección B:** otro tono (naranjo), punteada, con su propia fila en la leyenda; nunca como parte del acuerdo.
- **Posición argentina en la Sección B:** azulada, punteada.
- **Límite no disputado fuera de la zona:** amarillo, como los bordes de Google Earth, sin fila en la leyenda. Sale de la base Natural Earth 10m corregida con LSIB, recortada desde donde terminan estas líneas para no superponerla.
- **Vocabulario:** «posición» o «reclamación» de cada país, nunca «pretensión».
- **Nada encimado:** rótulos, recuadros, leyendas y subtítulos sin superponerse; los pines no van en blanco.
- **En video:** el mapa puede ir a pantalla completa con el entrevistado en una ventana; la leyenda y las cifras, en una columna aparte.

## Qué usar según el caso

| Quiero mostrar… | Usa |
|---|---|
| La situación actual (límite de 1998 y zona pendiente) | `versiones/acuerdo_1998` |
| Solo la zona pendiente | `zonas/zona_B_post1998` (1440,76 km²) |
| El rectángulo «no definido» de los mapas chilenos | `chs_rectangulo_acuerdo_1998` |
| Cómo quedaría si la Sección B fuera chilena o argentina | `versiones/acuerdo_1998_seccion_B_chilena` / `_argentina` |
| Cómo lo dibuja Argentina | `versiones/cartografia_argentina` |
| Cómo lo dibujaba Chile antes de 1998 | `versiones/cartografia_chilena_1994_1998` (o `_anterior_1994` con Laguna del Desierto) |
| La disputa completa antes de 1998 | `comparaciones/argentina__vs__chile_1994_1998` (2543,89 km²) |
| El límite histórico de 1898 | `versiones/limite_1898` y `chs_hitos_1898` |
| 1898 frente a la posición argentina | `comparaciones/argentina__vs__limite_1898` (2804,25 km²) |
| La poligonal de 1991 | `versiones/poligonal_1991` |
| Una sola línea | `limites/<id>` (completa) o `trazados/<id>` (por tramo) |

## Vocabulario de los datos

- **`versiones/`**: polígonos de Chile, Argentina, Magallanes, Aysén y Santa Cruz según un límite. `nivel` vale `pais`, `region` o `pendiente`.
- **`limites/`**: cada límite como una línea continua desde el norte de la Laguna del Desierto hasta el Daudet.
- **`trazados/`**: los tramos de los KML del autor, calzados a la base.
- **`zonas/`**: áreas en disputa con nombre.
- **`comparaciones/<a>__vs__<b>`**: área total entre dos líneas; `km2_chileno_segun_linea_1` y `_2` dicen cuánto deja cada línea del lado chileno.
- **Base**: Natural Earth 10m con la frontera Chile–Argentina rehecha desde LSIB. Fuera de la zona, los polígonos calzan vértice a vértice con esa base.

## Límites de estos datos

- Los trazados vienen de KML dibujados por el autor (Janitoalevic, Wikimedia Commons), no de cartografía oficial digital. Sirven para mapas a escala regional, no para medir en terreno.
- Las áreas de las comparaciones menores que unos 10 km² son astillas donde dos líneas siguen el mismo cordón.
- Varios ajustes se hicieron a pedido del autor (borde norte de la Sección B por el paralelo del punto B, llegada al Fitz Roy, tramo final al Daudet sobre la frontera de la base); están descritos en el README.
- El artículo de Wikipedia no da la superficie de la zona pendiente ni el reparto de la poligonal; no atribuyas a Wikipedia las cifras de este repositorio.
