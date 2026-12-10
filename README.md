# Campo de Hielo Patagónico Sur: trazados del límite Chile–Argentina

GeoJSON de la cuestión limítrofe del Campo de Hielo Patagónico Sur (y de la Laguna del Desierto), generados desde los KML del autor y calzados con una base Natural Earth 1:10 M, para reutilizarlos en mapas hechos sobre esa misma base.

```
fuentes/         KML originales (copias sin modificar)
scripts/         01_trazados_y_zonas.py y 02_versiones.py (en ese orden)
geojson/         capas resultantes; geojson/versiones/ trae un archivo por versión del límite
comprobaciones/  imágenes de control y resúmenes JSON con ajustes, áreas y validaciones
```

Requiere Python con `shapely`, `pyproj` y `matplotlib`. Los scripts leen la base desde `../natural_earth_fix/out/` (solo lectura).

El archivo `CATALOGO.md` lista todos los GeoJSON, con sus propiedades y cuándo usar cada uno.

### Skill para Claude

`skill/campo-de-hielo-sur/SKILL.md` es una skill para Claude con el contexto histórico de cada trazado (resumido del artículo de Wikipedia «Litigio del campo de hielo patagónico sur») y qué archivo usar en cada caso. Para instalarla, copia la carpeta `campo-de-hielo-sur` a `~/.claude/skills/`.

### Una entidad por archivo

Además de los archivos de conjunto, cada trazado, límite, zona y comparación va solo en su propio archivo: `geojson/trazados/`, `geojson/limites/`, `geojson/zonas/` y `geojson/comparaciones/` (y lo mismo en `shp/` y `kml/`). Por ejemplo, las dos zonas del triángulo norte combinadas son `zonas/triangulo_norte_combinado`.

### Otros formatos

Las carpetas `shp/` y `kml/` traen los mismos datos que `geojson/`, archivo por archivo y con la misma geometría (WGS84). Las genera `scripts/04_shp_y_kml.py`.

- **Shapefile:** un tipo de geometría por archivo, así que los GeoJSON mixtos se reparten con sufijo (`laguna_del_desierto_lineas`, `laguna_del_desierto_poligonos`). Los nombres de campo se acortan a 10 caracteres (`km2_respecto_base` → `km2_base`, `chileno_segun` → `chl_segun`, `argentino_segun` → `arg_segun`, `descripcion` → `descrip`) y los textos de más de 254 bytes se cortan; el texto completo está en el GeoJSON.
- **KML:** las propiedades van en `ExtendedData`. No confundir con `fuentes/`, que son los KML originales del autor.

Orden de ejecución: `01_trazados_y_zonas.py`, `02_versiones.py`, `03_catalogo.py`, `04_shp_y_kml.py` (este último necesita `pyshp`).

## Vista rápida

Las once versiones del límite (`geojson/versiones/`): Magallanes en rosado, Aysén en naranjo, Santa Cruz en celeste y las zonas pendientes o en disputa en gris.

![Versiones del límite](comprobaciones/versiones.png)

Trazados de los KML y zonas encerradas entre ellos (`chs_trazados`, `chs_zonas`):

![Trazados y zonas](comprobaciones/trazados_y_zonas.png)

Área entre cada par de líneas (`chs_comparaciones`):

![Comparaciones entre pares de líneas](comprobaciones/comparaciones.png)

Detalle del límite al norte del Fitz Roy, con la frontera de la base en rojo punteado:

![Detalle del Fitz Roy](comprobaciones/zoom_fitz_roy.png)

## Fuentes

| Archivo | Contenido |
|---|---|
| `kml1_cuestion_limitrofe_chs.kml` | Traza de 1898, pretensiones chilena y argentina anteriores a 1998 (secciones A y B), Acuerdo de 1998 (Sección A y tramo del Fitz Roy), rectángulo de la Sección B pendiente, poligonal de 1991 e hitos de 1898 |
| `kml2_situacion_post_1998.kml` | Las dos pretensiones en la Sección B recortadas a los puntos del Acuerdo de 1998 |
| `kml3_linea_mariano_moreno_torre_post_1998.kml` | Línea entre el cordón Mariano Moreno y el cordón Torre |
| `kml4_laguna_del_desierto.kml` | Disputa de la Laguna del Desierto: pretensiones chilena y argentina, mapa del laudo de 1902, demarcador de 1903 y dos tramos menores |

La recreación del límite de 1898 es de Cedomir Marangunic, Juan Ignacio Ipinza Mayor y Helios Murialdo. Índice de versiones: categoría de Wikimedia Commons [Southern Patagonian Ice Field international boundary](https://commons.wikimedia.org/wiki/Category:Southern_Patagonian_Ice_Field_international_boundary) (consultada el 10-12-2026, solo lectura).

### Base cartográfica

La base **no es Natural Earth 6**. Es Natural Earth 10m v5.1.0 con la frontera Chile–Argentina rehecha con LSIB (trabajo de `natural_earth_fix/`): `chl_arg_10m_poligonos`, `chl_arg_10m_frontera` y `chl_arg_per_bol_10m_regiones`. De Natural Earth 6 solo hay en disco tierra y barreras de hielo (preliminar), sin límites políticos.

## Capas

| Archivo | Qué es |
|---|---|
| `chs_trazados_kml.geojson` | Los 11 trazados tal como vienen en los KML 1 a 3 |
| `chs_trazados.geojson` | Los mismos, con los extremos calzados (ver método) |
| `chs_limites_por_version.geojson` | Cada versión del límite como una sola línea continua desde la frontera de la base hasta el cerro Daudet |
| `chs_zonas.geojson` | Zonas en disputa, sin solapes entre sí |
| `chs_zonas_agregadas.geojson` | Zonas completas (se solapan con las anteriores) |
| `chs_diferencias_entre_versiones.geojson` | Para cada par de versiones, lo que es chileno según una y argentino según la otra |
| `laguna_del_desierto.geojson` | Zona en disputa de la Laguna del Desierto y sus trazados |
| `chs_rectangulo_acuerdo_1998.geojson`, `chs_hitos_1898.geojson` | Rectángulo de la Sección B del Acuerdo e hitos de 1898 |
| `versiones/*.geojson` | Chile, Argentina, Magallanes, Aysén y Santa Cruz según cada versión |

### Versiones y mapas de Commons

| Versión (`versiones/`) | Mapa de Commons | Trazados usados |
|---|---|---|
| `acuerdo_1998` | «…según el Acuerdo de 1998 (en uso en la cartografía oficial chilena actual)», «Southern Patagonian Ice Field border.svg», «Límites Campo de Hielo Patagónico Sur.svg» | Tramo Fitz Roy y Sección A de 1998; Sección B pendiente entre ambas pretensiones |
| `acuerdo_1998_seccion_B_chilena` | sin mapa propio | Como `acuerdo_1998`, con la Sección B pendiente entera para Chile (pretensión chilena posterior a 1998) |
| `acuerdo_1998_seccion_B_argentina` | sin mapa propio | Como `acuerdo_1998`, con la Sección B pendiente entera para Argentina (pretensión argentina posterior a 1998) |
| `cartografia_argentina` | «…según la cartografía oficial argentina» | Pretensión argentina anterior a 1998, secciones A y B |
| `cartografia_chilena_1994_1998` | «…según la cartografía oficial chilena 1994-1998», «…antes de 1998» | Pretensión chilena anterior a 1998 |
| `cartografia_chilena_anterior_1994` | «…según la cartografía oficial chilena anterior a 1994», «…antes de 1994», «Southern Patagonian Ice Field dispute before 1994.svg» | La anterior más la pretensión chilena en la Laguna del Desierto |
| `poligonal_1991` | «…según la propuesta poligonal de 1991» | Poligonal de 1991 |
| `limite_1898` | «Límite histórico … de 1898 …» (dos SVG y un PNG) | Traza de 1898 |
| `cartografia_chilena_laguna_en_disputa` | sin mapa propio | Pretensión chilena en el Campo de Hielo Sur, con la Laguna del Desierto en disputa: zona gris entre ambas pretensiones |
| `poligonal_1991_laguna_en_disputa` | sin mapa propio | Poligonal de 1991, con la Laguna del Desierto en disputa: zona gris entre ambas pretensiones |
| `limite_1898_laguna_en_disputa` | sin mapa propio | Límite de 1898, con la Laguna del Desierto en disputa: zona gris entre ambas pretensiones |

Todas las versiones de la serie están en los KML; no hubo que extraer nada de los SVG. En `cartografia_argentina`, `poligonal_1991` y `limite_1898` el límite al norte del Fitz Roy es el de la base (laudo de 1994): el mapa de la poligonal en Commons muestra además la Laguna del Desierto «en disputa en 1991», que aquí va aparte en `laguna_del_desierto.geojson`.

Otros archivos de la categoría, no usados como geometría: mapas históricos escaneados (1898, laudo de 1902, Zacarías Sánchez 1910, Anuario 1912, Ludwig 1914, político de Chile 1929, carta IGM 4973), fotografías e imágenes satelitales (Laguna Escondida, Circo de los Altares, glaciar Perito Moreno, Anexo II del Acuerdo), mapas de localización (Magallanes, Santa Cruz, Los Glaciares, perspectivas chilena y argentina), «Disputed territory … .svg» y las páginas `Data:Southern Patagonian Ice Field dispute.map` y `Data:Historical boundary … 1898.map`. Estas dos últimas no se compararon con los KML.

## Método de calce

1. **Nodos de la base.** La frontera de la base ya comparte dos vértices con el KML 1: el fin del tramo Fitz Roy de 1998 (−73,097509; −49,283931) y el inicio de la Sección A (−73,450125; −49,789447). Los extremos de las pretensiones se reemplazan por esos vértices (109 a 203 m).
2. **Cerro Daudet.** Los cinco trazados que terminan ahí se llevan al vértice Daudet de la base, 560 m al este del hito del KML (75 a 581 m).
3. **Fitz Roy.** La base no pasa por la cumbre (queda a unos 390 m). Solo se mueve 3 m la esquina del tramo de 1998 al vértice de la base; los extremos en la cumbre quedan como en el KML.
4. **Empalmes entre trazados.** Extremos que debían coincidir se igualan (0,1 a 24 m); en el Huemul se agrega un segmento de 22 m.
5. **Línea Moreno–Torre.** Su inicio va al vértice más cercano de la pretensión argentina (198 m) y su fin a un vértice del tramo de 1998 (8 m).
6. **Laguna del Desierto.** Las dos pretensiones se juntan al sur en la cumbre del Fitz Roy (2 y 13 m) y al norte en el vértice más cercano de la base (128 y 171 m).
7. **Versiones.** Todo lo encerrado entre cada límite y los bordes de los polígonos de la base se reasigna: al oeste del límite, Chile; al este, Argentina. Fuera de esa zona los vértices son los de la base.
8. **Regiones.** Santa Cruz sigue a Argentina. El límite Aysén–Magallanes de la base termina en la frontera en −73,1412; −49,2158, apuntando al Fitz Roy (su prolongación recta pasa a unos 400 m de la cumbre). Donde Chile gana terreno al este de ese punto, el límite regional se prolonga en línea recta 9,43 km hasta la cumbre del Fitz Roy; cada trozo ganado va a la región con la que tiene contacto. Así, el Campo de Hielo Sur queda en Magallanes y la Laguna del Desierto se reparte: al norte de esa recta, Aysén; al sur, Magallanes. Las astillas de Santa Cruz que la base trae al oeste de la frontera (unos 80 m² cada una) pasan a la región chilena vecina.

9. **Paralelo del punto B.** El Acuerdo de 1998 dice que desde el punto B la línea sigue por el paralelo hacia el oeste. En el KML ese borde norte de la Sección B bajaba 805 m en su extremo oeste; ese vértice se llevó a la latitud del punto B (−49,283931) para que el borde quede recto.
10. **Al norte del Fitz Roy (solo en `versiones/` y `chs_limites_por_version.geojson`).** La frontera de la base es ahí muy esquemática y no pasa por la cumbre (queda a unos 390 m). A pedido del autor, entre el vértice de la base donde se juntan las dos pretensiones de la Laguna del Desierto (−49,0°) y la cumbre, los límites usan el «Límite reclamado por Argentina» del KML 4 (la línea del laudo de 1994), y desde la cumbre el tramo de 1998. Por eso todas las versiones, salvo la anterior a 1994, le restan 1,47 km² a Aysén respecto de la base.
11. **Tramo final hacia el Daudet (solo en `versiones/` y `chs_limites_por_version.geojson`).** Ahí los trazados y la frontera de la base dibujan el mismo cordón con formas distintas y dejaban franjas delgadas. A pedido del autor, cada límite termina siguiendo la frontera de la base desde donde se le acerca a menos de 500 m: la pretensión argentina y la poligonal de 1991 en sus últimos 9 km, y la Sección A de 1998 en sus últimos 34 km. Los trazados de `chs_trazados.geojson` y las zonas conservan la geometría del KML. El detalle está en `resumen_versiones.json` (`tramo_final_pegado_a_la_base`).

Salvo los pasos 9 a 11, no se suaviza ni se redibuja ningún trazado. El detalle de cada ajuste está en `comprobaciones/resumen_trazados.json` y `resumen_versiones.json`.

## Áreas (km², geodésicas sobre WGS84)

### Zonas

| Zona | km² | Mapa de referencia |
|---|---|---|
| Sección B pendiente desde 1998 (entre ambas pretensiones) | 1440,76 | 1501 |
| — al sur de la línea Moreno–Torre | 1412,30 | |
| — entre la línea Moreno–Torre y el paralelo del punto B | 28,46 | |
| Diferencia entre la pretensión argentina anterior a 1998 y la limitada por el Acuerdo | 140,90 | 160 |
| Las dos anteriores combinadas (triángulo norte) | 169,36 | 160 |
| Sección A entre pretensiones, al oeste del límite de 1998 | 456,03 | 456 |
| Sección A entre pretensiones, al este del límite de 1998 | 496,11 | |
| Zona entre pretensiones anterior a 1998, Sección B | 1595,84 | |
| Zona entre pretensiones anterior a 1998, Sección A | 952,14 | |
| Laguna del Desierto | 482,57 | |

### Cambio respecto de la base por versión

En la base, el polígono indeterminado de Natural Earth (1455,39 km²) no es de ningún país ni región; por eso las versiones sin zona pendiente suman más que la base.

| Versión | Chile | Argentina | Magallanes | Aysén | Santa Cruz | Pendiente |
|---|---|---|---|---|---|---|
| `acuerdo_1998` | +2,58 | +12,07 | +4,05 | −1,47 | +12,07 | 1440,75 |
| `acuerdo_1998_seccion_B_chilena` | +1443,32 | +12,07 | +1444,80 | −1,47 | +12,07 | |
| `acuerdo_1998_seccion_B_argentina` | +2,58 | +1452,82 | +4,05 | −1,47 | +1452,82 | |
| `cartografia_argentina` | −585,93 | +2041,32 | −584,46 | −1,47 | +2041,32 | |
| `cartografia_chilena_1994_1998` | +1957,75 | −502,36 | +1959,22 | −1,47 | −502,36 | |
| `cartografia_chilena_anterior_1994` | +2440,26 | −984,87 | +1977,43 | +462,83 | −984,87 | |
| `poligonal_1991` | +482,96 | +972,56 | +484,43 | −1,47 | +972,56 | |
| `limite_1898` | +2217,86 | −762,47 | +2219,33 | −1,47 | −762,47 | |
| `cartografia_chilena_laguna_en_disputa` | +1957,75 | −984,90 | +1959,22 | −1,47 | −984,89 | 482,54 |
| `poligonal_1991_laguna_en_disputa` | +482,96 | +490,00 | +484,43 | −1,47 | +489,99 | 482,57 |
| `limite_1898_laguna_en_disputa` | +2217,86 | −1245,03 | +2219,33 | −1,47 | −1245,03 | 482,57 |

### Diferencias entre versiones

Cada celda es lo que es chileno según el límite de la fila y argentino según el de la columna.

| Chileno según ↓ / argentino según → | 1898 | Chile pre-1994 | Chile 1994–1998 | Argentina | Poligonal 1991 | 1998 + B chilena | 1998 + B argentina |
|---|---|---|---|---|---|---|---|
| **1898** | | 369,53 | 369,53 | 2804,02 | 1735,13 | 775,61 | 2215,98 |
| **Chile pre-1994** | 591,92 | | 482,54 | 3026,29 | 1965,37 | 998,90 | 2439,66 |
| **Chile 1994–1998** | 109,41 | 0,03 | | 2543,78 | 1482,86 | 516,39 | 1957,14 |
| **Argentina** | 0,23 | 0,11 | 0,11 | | 2,39 | 6,07 | 6,09 |
| **Poligonal 1991** | 0,03 | 7,85 | 7,85 | 1070,93 | | 140,67 | 686,62 |
| **1998 + B chilena** | 1,08 | 1,97 | 1,97 | 2035,33 | 1101,21 | | 1440,76 |
| **1998 + B argentina** | 0,70 | 1,97 | 1,97 | 594,59 | 206,26 | 0 | |

Las cifras menores que unos 10 km² son astillas donde dos trazados que siguen el mismo cordón se cruzan.

### Comparaciones entre pares de límites

«Más al este el primero» es lo que el primer límite deja en Chile y el segundo en Argentina; «más al este el segundo», lo contrario. El área total de cada par, como un solo polígono, está en `chs_comparaciones.geojson` y también sola en su propio archivo en `geojson/comparaciones/<línea 1>__vs__<línea 2>.geojson` (igual en `shp/` y `kml/`) (imagen en `comprobaciones/comparaciones.png`); las dos mitades por separado, en `chs_diferencias_entre_versiones.geojson`.

| Par (`chileno_segun` / `argentino_segun`) | Más al este el primero | Más al este el segundo | Total entre ambos |
|---|---|---|---|
| Pretensión chilena anterior a 1998 y pretensión argentina, sin la Laguna del Desierto (`chile_1994_1998` / `argentina`) | 2543,78 | 0,11 | 2543,89 |
| La misma, con la Laguna del Desierto (`chile_pre1994` / `argentina`) | 3026,29 | 0,11 | 3026,40 |
| Límite de 1898 y pretensión argentina, sin la Laguna del Desierto (`limite_1898` / `argentina`) | 2804,02 | 0,23 | 2804,25 |
| La misma, con la Laguna del Desierto (`limite_1898_con_laguna` / `argentina`) | 3286,58 | 0,23 | 3286,81 |
| Poligonal de 1991 y pretensión argentina, sin la Laguna del Desierto (`poligonal_1991` / `argentina`) | 1070,93 | 2,39 | 1073,32 |
| La misma, con la Laguna del Desierto (`poligonal_1991_con_laguna` / `argentina`) | 1553,49 | 2,39 | 1555,88 |
| Límite de 1898 y Acuerdo de 1998 con la Sección B chilena (`limite_1898` / `acuerdo_1998_B_chilena`) | 775,61 | 1,08 | 776,69 |
| Límite de 1898 y Acuerdo de 1998 con la Sección B argentina (`limite_1898` / `acuerdo_1998_B_argentina`) | 2215,98 | 0,70 | 2216,68 |
| Límite de 1898 y poligonal de 1991 (`limite_1898` / `poligonal_1991`) | 1735,13 | 0,03 | 1735,16 |
| Límite de 1898 y pretensión chilena anterior a 1998 (`limite_1898` / `chile_1994_1998`) | 369,53 | 109,41 | 478,94 |
| Pretensión chilena anterior a 1998 y poligonal de 1991 (`chile_1994_1998` / `poligonal_1991`) | 1482,86 | 7,85 | 1490,71 |
| Pretensión chilena anterior a 1998 y Acuerdo de 1998 con la Sección B chilena (`chile_1994_1998` / `acuerdo_1998_B_chilena`) | 516,39 | 1,97 | 518,36 |
| Pretensión chilena anterior a 1998 y Acuerdo de 1998 con la Sección B argentina (`chile_1994_1998` / `acuerdo_1998_B_argentina`) | 1957,14 | 1,97 | 1959,11 |
| Poligonal de 1991 y Acuerdo de 1998 con la Sección B chilena (`poligonal_1991` / `acuerdo_1998_B_chilena`) | 140,67 | 1101,21 | 1241,88 |
| Poligonal de 1991 y Acuerdo de 1998 con la Sección B argentina (`poligonal_1991` / `acuerdo_1998_B_argentina`) | 686,62 | 206,26 | 892,88 |
| Acuerdo de 1998 con la Sección B chilena y pretensión argentina (`acuerdo_1998_B_chilena` / `argentina`) | 2035,33 | 6,07 | 2041,40 |
| Acuerdo de 1998 con la Sección B argentina y pretensión argentina (`acuerdo_1998_B_argentina` / `argentina`) | 594,59 | 6,09 | 600,68 |

## Créditos

- **Trazado del límite de 1898:** recreación de Cedomir Marangunic, Juan Ignacio Ipinza Mayor y Helios Murialdo, siguiendo los cordones que rodean los hitos acordados por los peritos en las actas de 1898.
- **KML, mapas de referencia y compilación:** Janitoalevic (Wikimedia Commons).
- **Base cartográfica:** Natural Earth y LSIB.

## Limitaciones

- Las cifras del mapa de referencia para la Sección B (1501) y el triángulo norte (160) no se reproducen con estos trazados; la de 456 sí.
- La línea de 1998 de la Sección A del KML y la frontera LSIB de la base son dos versiones del mismo límite: difieren en unos 14 km² a cada lado.
- La línea de 1998 Sección A se cruza a sí misma en un par de lazos y la pretensión argentina de la Sección A tiene una espiga junto al nodo sur; se dejaron como están en el KML.
- La línea Moreno–Torre no tiene atribución en su KML.
- En la Laguna del Desierto, la pretensión argentina del KML y la frontera de la base no coinciden exactamente: la zona mide 482,57 km², pero la versión anterior a 1994 le suma a Chile 479,54 km² más que la de 1994–1998 (462,83 a Aysén y 16,71 a Magallanes, al sur de la prolongación del límite regional).
