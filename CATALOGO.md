# Catálogo de GeoJSON

Guía para elegir el archivo correcto. Todo está en WGS84 (EPSG:4326), coordenadas lon, lat. Las áreas (`km2`) son geodésicas. El método y las limitaciones están en `README.md`.

El trazado del límite de 1898 (`traza_hitos_1898`, `limite_1898` y lo que deriva de ellos) es una recreación de Cedomir Marangunic, Juan Ignacio Ipinza Mayor y Helios Murialdo.

## Qué usar según lo que quieras mostrar

- **La situación actual (por ejemplo, para un video):** `versiones/acuerdo_1998`. Trae el límite vigente del Acuerdo de 1998 y la Sección B pendiente como zona aparte (`nivel` = `pendiente`, 1440,75 km²). Para la zona sola, `chs_zonas_agregadas` → `zona_B_post1998`; para las dos líneas que la encierran, `chs_limites_por_version` → `acuerdo_1998_B_chilena` y `acuerdo_1998_B_argentina`.
- **Cómo quedaría si la Sección B se resuelve para un lado:** `versiones/acuerdo_1998_seccion_B_chilena` o `versiones/acuerdo_1998_seccion_B_argentina`.
- **Lo que muestra hoy la cartografía oficial argentina:** `versiones/cartografia_argentina`.
- **La disputa antes de 1998:** `versiones/cartografia_chilena_1994_1998` frente a `versiones/cartografia_argentina`; el área entre ambas es `chs_comparaciones` → `argentina__vs__chile_1994_1998`.
- **La Laguna del Desierto (antes del laudo de 1994):** `laguna_del_desierto`, o cualquier versión terminada en `_laguna_en_disputa`.
- **El límite histórico de 1898:** `versiones/limite_1898` y los hitos en `chs_hitos_1898`.
- **La propuesta que no se ratificó:** `versiones/poligonal_1991`.

## Reglas rápidas

- **Mapa de países o regiones según una versión del límite:** un archivo de `geojson/versiones/`. Cada uno es autosuficiente; no se mezclan entre sí.
- **Solo la línea del límite:** `chs_limites_por_version.geojson` (línea completa) o `chs_trazados.geojson` (tramo por tramo).
- **Área en disputa entre dos límites:** `chs_diferencias_entre_versiones.geojson`, o `chs_zonas*.geojson` para las zonas con nombre.
- **Base cartográfica:** Natural Earth 10m v5.1.0 con la frontera Chile–Argentina rehecha desde LSIB (no es Natural Earth 6). Los países y regiones de `versiones/` calzan vértice a vértice con esa base fuera de la zona.
- **Otros formatos:** `shp/` y `kml/` repiten cada archivo de `geojson/` con el mismo nombre y la misma geometría; en los shapefiles los nombres de campo van acortados a 10 caracteres (ver `README.md`).
- **No usar** `chs_trazados_kml.geojson` para armar polígonos: sus extremos no calzan.

## `geojson/chs_comparaciones.geojson`

El área completa entre dos líneas del Campo de Hielo Sur, un polígono por par (por ejemplo, pretensión argentina y límite de 1898). Tres pares incluyen además la Laguna del Desierto.

- **Cuándo usarlo:** Para pintar o medir «línea A contra línea B» de una vez; `km2` es el total y los otros dos campos dicen cuánto queda a cada lado.
- **Geometría:** MultiPolygon, Polygon; 18 entidades.
- **Propiedades:** `id`, `incluye_laguna_del_desierto`, `km2`, `km2_chileno_segun_linea_1`, `km2_chileno_segun_linea_2`, `linea_1`, `linea_2`, `nombre`.

| Entidad | Descripción | Medida |
|---|---|---|
| `argentina__vs__limite_1898` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Límite histórico de 1898 según los hitos de los peritos (recreación de Marangunic, Ipinza y Murialdo)» | 2804.25 km² |
| `argentina__vs__chile_1994_1998` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Pretensión chilena entre 1994 y 1998 (Campo de Hielo Sur; al norte del Fitz Roy, laudo de 1994)» | 2543.89 km² |
| `argentina__vs__poligonal_1991` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Propuesta poligonal de 1991 (no ratificada)» | 1073.32 km² |
| `argentina__vs__acuerdo_1998_B_chilena` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión chilena en la Sección B» | 2041.4 km² |
| `argentina__vs__acuerdo_1998_B_argentina` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión argentina en la Sección B» | 600.68 km² |
| `limite_1898__vs__chile_1994_1998` | Área entre «Límite histórico de 1898 según los hitos de los peritos (recreación de Marangunic, Ipinza y Murialdo)» y «Pretensión chilena entre 1994 y 1998 (Campo de Hielo Sur; al norte del Fitz Roy, laudo de 1994)» | 478.94 km² |
| `limite_1898__vs__poligonal_1991` | Área entre «Límite histórico de 1898 según los hitos de los peritos (recreación de Marangunic, Ipinza y Murialdo)» y «Propuesta poligonal de 1991 (no ratificada)» | 1735.16 km² |
| `limite_1898__vs__acuerdo_1998_B_chilena` | Área entre «Límite histórico de 1898 según los hitos de los peritos (recreación de Marangunic, Ipinza y Murialdo)» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión chilena en la Sección B» | 776.69 km² |
| `limite_1898__vs__acuerdo_1998_B_argentina` | Área entre «Límite histórico de 1898 según los hitos de los peritos (recreación de Marangunic, Ipinza y Murialdo)» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión argentina en la Sección B» | 2216.68 km² |
| `chile_1994_1998__vs__poligonal_1991` | Área entre «Pretensión chilena entre 1994 y 1998 (Campo de Hielo Sur; al norte del Fitz Roy, laudo de 1994)» y «Propuesta poligonal de 1991 (no ratificada)» | 1490.7 km² |
| `chile_1994_1998__vs__acuerdo_1998_B_chilena` | Área entre «Pretensión chilena entre 1994 y 1998 (Campo de Hielo Sur; al norte del Fitz Roy, laudo de 1994)» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión chilena en la Sección B» | 518.36 km² |
| `chile_1994_1998__vs__acuerdo_1998_B_argentina` | Área entre «Pretensión chilena entre 1994 y 1998 (Campo de Hielo Sur; al norte del Fitz Roy, laudo de 1994)» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión argentina en la Sección B» | 1959.11 km² |
| `poligonal_1991__vs__acuerdo_1998_B_chilena` | Área entre «Propuesta poligonal de 1991 (no ratificada)» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión chilena en la Sección B» | 1241.89 km² |
| `poligonal_1991__vs__acuerdo_1998_B_argentina` | Área entre «Propuesta poligonal de 1991 (no ratificada)» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión argentina en la Sección B» | 892.88 km² |
| `acuerdo_1998_B_chilena__vs__acuerdo_1998_B_argentina` | Área entre «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión chilena en la Sección B» y «Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión argentina en la Sección B» | 1440.76 km² |
| `argentina__vs__chile_pre1994` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Pretensión chilena anterior a 1994: Campo de Hielo Sur y Laguna del Desierto» | 3026.41 km² |
| `argentina__vs__limite_1898_con_laguna` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Límite de 1898 al sur del Fitz Roy y pretensión chilena en la Laguna del Desierto al norte» | 3286.81 km² |
| `argentina__vs__poligonal_1991_con_laguna` | Área entre «Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando» y «Poligonal de 1991 al sur del Fitz Roy y pretensión chilena en la Laguna del Desierto al norte» | 1555.89 km² |

## `geojson/chs_diferencias_entre_versiones.geojson`

Para cada par ordenado de límites, lo que es chileno según uno y argentino según el otro.

- **Cuándo usarlo:** Para pintar o medir la diferencia entre dos límites cualesquiera: filtrar por `chileno_segun` y `argentino_segun`.
- **Geometría:** MultiPolygon, Polygon; 69 entidades.
- **Propiedades:** `argentino_segun`, `chileno_segun`, `km2`, `nombre`.

Valores posibles de `chileno_segun` y `argentino_segun`: `acuerdo_1998_B_argentina`, `acuerdo_1998_B_chilena`, `argentina`, `chile_1994_1998`, `chile_pre1994`, `limite_1898`, `limite_1898_con_laguna`, `poligonal_1991`, `poligonal_1991_con_laguna`. Su descripción está en `chs_limites_por_version.geojson`.

## `geojson/chs_hitos_1898.geojson`

Hitos de 1898 (puntos del KML).

- **Cuándo usarlo:** Para rotular el límite histórico.
- **Geometría:** Point; 8 entidades.
- **Propiedades:** `kml`, `nombre`.

| Entidad | Descripción | Medida |
|---|---|---|
| `Fitz Roy` | Fitz Roy |  |
| `Huemul` | Huemul |  |
| `Campana` | Campana |  |
| `Agassiz` | Agassiz |  |
| `Heim` | Heim |  |
| `Mayo 2380` | Mayo 2380 |  |
| `Stokes/Cervantes` | Stokes/Cervantes |  |
| `Daudet` | Daudet |  |

## `geojson/chs_limites_por_version.geojson`

Cada límite como una sola línea continua, desde el norte de la Laguna del Desierto hasta el cerro Daudet.

- **Cuándo usarlo:** Para dibujar un límite completo de una versión con una sola línea.
- **Geometría:** LineString; 9 entidades.
- **Propiedades:** `descripcion`, `desde`, `hasta`, `id`, `largo_km`.

| Entidad | Descripción | Medida |
|---|---|---|
| `limite_1898` | Límite histórico de 1898 según los hitos de los peritos (recreación de Marangunic, Ipinza y Murialdo) | 315.76 km |
| `chile_pre1994` | Pretensión chilena anterior a 1994: Campo de Hielo Sur y Laguna del Desierto | 259.8 km |
| `chile_1994_1998` | Pretensión chilena entre 1994 y 1998 (Campo de Hielo Sur; al norte del Fitz Roy, laudo de 1994) | 287.5 km |
| `argentina` | Pretensión argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando | 369.38 km |
| `poligonal_1991` | Propuesta poligonal de 1991 (no ratificada) | 297.27 km |
| `limite_1898_con_laguna` | Límite de 1898 al sur del Fitz Roy y pretensión chilena en la Laguna del Desierto al norte | 288.06 km |
| `poligonal_1991_con_laguna` | Poligonal de 1991 al sur del Fitz Roy y pretensión chilena en la Laguna del Desierto al norte | 269.58 km |
| `acuerdo_1998_B_chilena` | Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión chilena en la Sección B | 340.39 km |
| `acuerdo_1998_B_argentina` | Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la pretensión argentina en la Sección B | 362.88 km |

## `geojson/chs_rectangulo_acuerdo_1998.geojson`

Rectángulo de la Sección B pendiente tal como lo define el Acuerdo de 1998 (polígono del KML).

- **Cuándo usarlo:** Solo como referencia del texto del Acuerdo.
- **Geometría:** Polygon; 1 entidades.
- **Propiedades:** `descripcion_kml`, `km2`, `kml`, `nombre_kml`.

| Entidad | Descripción | Medida |
|---|---|---|
| `Sección B - (Límite pendiente desde 1998)` | Sección B - (Límite pendiente desde 1998) | 3274.2 km² |

## `geojson/chs_trazados.geojson`

Los mismos trazados con los extremos calzados a la frontera de la base y entre sí.

- **Cuándo usarlo:** Para dibujar las líneas de cada pretensión o acuerdo por separado.
- **Geometría:** LineString; 11 entidades.
- **Propiedades:** `descripcion_kml`, `id`, `kml`, `largo_km`, `nombre_kml`, `pais`, `partes_kml`, `pretension`.

| Entidad | Descripción | Medida |
|---|---|---|
| `traza_hitos_1898` | Traza en base a los hitos de 1898 acordado por los peritos | 244.47 km |
| `chile_pre1998_secB` | Límite reclamado por Chile antes de 1998 (Sección B) | 84.16 km |
| `chile_pre1998_secA` | Límite reclamado por Chile antes de 1998 (Sección A) | 132.06 km |
| `argentina_pre1998_secA` | Límite reclamado por Argentina antes de 1998 (Sección A) | 176.45 km |
| `argentina_pre1998_secB` | Límite reclamado por Argentina antes de 1998 (Sección B) | 121.33 km |
| `acuerdo1998_secB_fitzroy` | Sección B - Acuerdo de 1998 (Monte Fitz Roy límite sur) | 4.97 km |
| `acuerdo1998_secA` | Sección A - Acuerdo de 1998 | 184.79 km |
| `poligonal_1991` | Poligonal de 1991 | 225.03 km |
| `chile_post1998` | Border claimed by Chile before 1998 | 81.34 km |
| `argentina_post1998` | Border claimed by Argentina (limited to 1998 agreement conditions to the north, line from point b of section B) | 103.83 km |
| `linea_moreno_torre_post1998` | Línea entre cordón Mariano Moreno y cordón Torre post 1998 | 25.47 km |

## `geojson/chs_trazados_kml.geojson`

Los trazados tal como vienen en los KML del autor, sin tocar.

- **Cuándo usarlo:** Para citar o comparar con la fuente original.
- **Geometría:** LineString, MultiLineString; 11 entidades.
- **Propiedades:** `descripcion_kml`, `id`, `kml`, `largo_km`, `nombre_kml`, `pais`, `partes_kml`, `pretension`.

| Entidad | Descripción | Medida |
|---|---|---|
| `traza_hitos_1898` | Traza en base a los hitos de 1898 acordado por los peritos | 244.43 km |
| `chile_pre1998_secB` | Límite reclamado por Chile antes de 1998 (Sección B) | 84.12 km |
| `chile_pre1998_secA` | Límite reclamado por Chile antes de 1998 (Sección A) | 131.67 km |
| `argentina_pre1998_secA` | Límite reclamado por Argentina antes de 1998 (Sección A) | 176.15 km |
| `argentina_pre1998_secB` | Límite reclamado por Argentina antes de 1998 (Sección B) | 121.39 km |
| `acuerdo1998_secB_fitzroy` | Sección B - Acuerdo de 1998 (Monte Fitz Roy límite sur) | 4.97 km |
| `acuerdo1998_secA` | Sección A - Acuerdo de 1998 | 184.21 km |
| `poligonal_1991` | Poligonal de 1991 | 224.67 km |
| `chile_post1998` | Border claimed by Chile before 1998 | 81.34 km |
| `argentina_post1998` | Border claimed by Argentina (limited to 1998 agreement conditions to the north, line from point b of section B) | 103.2 km |
| `linea_moreno_torre_post1998` | Línea entre cordón Mariano Moreno y cordón Torre post 1998 | 25.35 km |

## `geojson/chs_zonas.geojson`

Partición sin solapes de las zonas encerradas entre trazados.

- **Cuándo usarlo:** Para pintar o medir zonas en disputa sin contar nada dos veces.
- **Geometría:** MultiPolygon, Polygon; 5 entidades.
- **Propiedades:** `diferencia_km2`, `diferencia_pct`, `estado`, `id`, `km2`, `km2_imagen`, `nombre`.

| Entidad | Descripción | Medida |
|---|---|---|
| `zona_B_sur` | Zona B pendiente (post 1998), al sur de la línea Moreno–Torre | 1412.3 km² |
| `zona_B_norte_linea_moreno_torre` | Zona B pendiente (post 1998), entre la línea Moreno–Torre y el paralelo del punto B | 28.46 km² |
| `excedente_argentino_pre1998` | Diferencia entre la pretensión argentina anterior a 1998 y la limitada por el Acuerdo de 1998 | 140.9 km² |
| `secA_pre1998_al_oeste_de_1998` | Sección A: zona entre pretensiones anterior a 1998, al oeste del límite acordado (quedó en Chile) | 456.03 km² |
| `secA_pre1998_al_este_de_1998` | Sección A: zona entre pretensiones anterior a 1998, al este del límite acordado (quedó en Argentina) | 496.11 km² |

## `geojson/chs_zonas_agregadas.geojson`

Zonas completas (se solapan entre sí): Sección B pendiente, zonas anteriores a 1998 y triángulo norte.

- **Cuándo usarlo:** Para mostrar una zona de disputa entera.
- **Geometría:** Polygon; 4 entidades.
- **Propiedades:** `diferencia_km2`, `diferencia_pct`, `estado`, `id`, `km2`, `km2_imagen`, `nombre`.

| Entidad | Descripción | Medida |
|---|---|---|
| `zona_B_post1998` | Zona B pendiente desde 1998 (entre ambas pretensiones del KML 2) | 1440.76 km² |
| `zona_pre1998_secB` | Zona entre pretensiones anterior a 1998, Sección B | 1595.84 km² |
| `zona_pre1998_secA` | Zona entre pretensiones anterior a 1998, Sección A | 952.14 km² |
| `triangulo_norte_combinado` | Excedente argentino pre-1998 más la zona B al norte de la línea Moreno–Torre (combinados a pedido) | 169.36 km² |

## `geojson/laguna_del_desierto.geojson`

Zona en disputa de la Laguna del Desierto (resuelta por el laudo de 1994) y las líneas del KML.

- **Cuándo usarlo:** Para mostrar esa disputa por separado.
- **Geometría:** LineString, Polygon; 7 entidades.
- **Propiedades:** `extremos_calzados`, `id`, `km2`, `kml`, `largo_km`, `nombre`, `nombre_kml`.

| Entidad | Descripción | Medida |
|---|---|---|
| `zona_laguna_del_desierto` | Zona en disputa de la Laguna del Desierto (entre ambas pretensiones; resuelta por el laudo de 1994) | 482.57 km² |
| `Límite reclamado por Chile` | Límite reclamado por Chile | 43.59 km |
| `Límite reclamado por Argentina` | Límite reclamado por Argentina | 71.28 km |
| `Límite en el mapa del laudo de 1902` | Límite en el mapa del laudo de 1902 | 44.96 km |
| `Límite en el mapa del demarcador de 1903` | Límite en el mapa del demarcador de 1903 | 48.79 km |
| `Pequeña porción del límite cedida a Chile por el tribunal arbitral de 1994` | Pequeña porción del límite cedida a Chile por el tribunal arbitral de 1994 | 3.61 km |
| `Pequeña porción reclamada en algunos mapas por Chile (final del cordón Martínez de Rozas)` | Pequeña porción reclamada en algunos mapas por Chile (final del cordón Martínez de Rozas) | 11.6 km |

## `geojson/versiones/acuerdo_1998.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon, Polygon; 6 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+2.58 km² respecto de la base) | 743061.4 km² |
| `ARG` | Argentina (+12.07 km² respecto de la base) | 2777623.3 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+4.05 km² respecto de la base) | 122514.2 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (+12.07 km² respecto de la base) | 242415.3 km² |
| `SPI` | Sección B pendiente (Acuerdo de 1998) | 1440.75 km² |

## `geojson/versiones/acuerdo_1998_seccion_B_argentina.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon, Polygon; 5 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+2.58 km² respecto de la base) | 743061.4 km² |
| `ARG` | Argentina (+1452.82 km² respecto de la base) | 2779064.0 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+4.05 km² respecto de la base) | 122514.2 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (+1452.82 km² respecto de la base) | 243856.1 km² |

## `geojson/versiones/acuerdo_1998_seccion_B_chilena.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon; 5 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+1443.32 km² respecto de la base) | 744502.1 km² |
| `ARG` | Argentina (+12.07 km² respecto de la base) | 2777623.3 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+1444.8 km² respecto de la base) | 123955.0 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (+12.07 km² respecto de la base) | 242415.3 km² |

## `geojson/versiones/cartografia_argentina.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon; 5 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (-585.93 km² respecto de la base) | 742472.9 km² |
| `ARG` | Argentina (+2041.32 km² respecto de la base) | 2779652.5 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (-584.46 km² respecto de la base) | 121925.7 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (+2041.32 km² respecto de la base) | 244444.6 km² |

## `geojson/versiones/cartografia_chilena_1994_1998.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon; 5 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+1957.75 km² respecto de la base) | 745016.5 km² |
| `ARG` | Argentina (-502.36 km² respecto de la base) | 2777108.8 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+1959.22 km² respecto de la base) | 124469.4 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (-502.36 km² respecto de la base) | 241900.9 km² |

## `geojson/versiones/cartografia_chilena_anterior_1994.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon; 5 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+2440.26 km² respecto de la base) | 745499.1 km² |
| `ARG` | Argentina (-984.87 km² respecto de la base) | 2776626.3 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+1977.43 km² respecto de la base) | 124487.5 km² |
| `CL-AI` | Región de Aysén (+462.83 km² respecto de la base) | 104453.0 km² |
| `AR-Z` | Provincia de Santa Cruz (-984.87 km² respecto de la base) | 241418.4 km² |

## `geojson/versiones/cartografia_chilena_laguna_en_disputa.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon, Polygon; 6 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+1957.75 km² respecto de la base) | 745016.5 km² |
| `ARG` | Argentina (-984.9 km² respecto de la base) | 2776626.3 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+1959.22 km² respecto de la base) | 124469.4 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (-984.89 km² respecto de la base) | 241418.4 km² |
| `SPI` | Laguna del Desierto en disputa (hasta el laudo de 1994) | 482.54 km² |

## `geojson/versiones/limite_1898.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon; 5 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+2217.86 km² respecto de la base) | 745276.7 km² |
| `ARG` | Argentina (-762.47 km² respecto de la base) | 2776848.7 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+2219.33 km² respecto de la base) | 124729.5 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (-762.47 km² respecto de la base) | 241640.8 km² |

## `geojson/versiones/limite_1898_laguna_en_disputa.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon, Polygon; 6 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+2217.86 km² respecto de la base) | 745276.7 km² |
| `ARG` | Argentina (-1245.03 km² respecto de la base) | 2776366.2 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+2219.33 km² respecto de la base) | 124729.5 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (-1245.03 km² respecto de la base) | 241158.2 km² |
| `SPI` | Laguna del Desierto en disputa (hasta el laudo de 1994) | 482.57 km² |

## `geojson/versiones/poligonal_1991.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon; 5 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+482.96 km² respecto de la base) | 743541.6 km² |
| `ARG` | Argentina (+972.56 km² respecto de la base) | 2778583.8 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+484.43 km² respecto de la base) | 122994.5 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (+972.56 km² respecto de la base) | 243375.8 km² |

## `geojson/versiones/poligonal_1991_laguna_en_disputa.geojson`

Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.

- **Cuándo usarlo:** Para un mapa de países o regiones con este límite.
- **Geometría:** MultiPolygon, Polygon; 6 entidades.
- **Propiedades:** `codigo`, `km2`, `km2_respecto_base`, `nivel`, `nombre`, `version`.

| Entidad | Descripción | Medida |
|---|---|---|
| `CHL` | Chile (+482.96 km² respecto de la base) | 743541.6 km² |
| `ARG` | Argentina (+490.0 km² respecto de la base) | 2778101.2 km² |
| `CL-MA` | Región de Magallanes y de la Antártica Chilena (+484.43 km² respecto de la base) | 122994.5 km² |
| `CL-AI` | Región de Aysén (-1.47 km² respecto de la base) | 103988.7 km² |
| `AR-Z` | Provincia de Santa Cruz (+489.99 km² respecto de la base) | 242893.3 km² |
| `SPI` | Laguna del Desierto en disputa (hasta el laudo de 1994) | 482.57 km² |

## Una entidad por archivo

Las mismas entidades de los archivos de arriba, cada una sola en su archivo `geojson/<carpeta>/<id>.geojson` (igual en `shp/` y `kml/`). Usar cuando se necesita un solo trazado o una sola área.

| Carpeta | Sale de | Archivos (`<id>`) |
|---|---|---|
| `geojson/trazados/` | `chs_trazados.geojson` | `acuerdo1998_secA`, `acuerdo1998_secB_fitzroy`, `argentina_post1998`, `argentina_pre1998_secA`, `argentina_pre1998_secB`, `chile_post1998`, `chile_pre1998_secA`, `chile_pre1998_secB`, `linea_moreno_torre_post1998`, `poligonal_1991`, `traza_hitos_1898` |
| `geojson/limites/` | `chs_limites_por_version.geojson` | `acuerdo_1998_B_argentina`, `acuerdo_1998_B_chilena`, `argentina`, `chile_1994_1998`, `chile_pre1994`, `limite_1898`, `limite_1898_con_laguna`, `poligonal_1991`, `poligonal_1991_con_laguna` |
| `geojson/zonas/` | `chs_zonas.geojson`, `chs_zonas_agregadas.geojson` | `excedente_argentino_pre1998`, `secA_pre1998_al_este_de_1998`, `secA_pre1998_al_oeste_de_1998`, `triangulo_norte_combinado`, `zona_B_norte_linea_moreno_torre`, `zona_B_post1998`, `zona_B_sur`, `zona_pre1998_secA`, `zona_pre1998_secB` |
| `geojson/comparaciones/` | `chs_comparaciones.geojson` | `acuerdo_1998_B_chilena__vs__acuerdo_1998_B_argentina`, `argentina__vs__acuerdo_1998_B_argentina`, `argentina__vs__acuerdo_1998_B_chilena`, `argentina__vs__chile_1994_1998`, `argentina__vs__chile_pre1994`, `argentina__vs__limite_1898`, `argentina__vs__limite_1898_con_laguna`, `argentina__vs__poligonal_1991`, `argentina__vs__poligonal_1991_con_laguna`, `chile_1994_1998__vs__acuerdo_1998_B_argentina`, `chile_1994_1998__vs__acuerdo_1998_B_chilena`, `chile_1994_1998__vs__poligonal_1991`, `limite_1898__vs__acuerdo_1998_B_argentina`, `limite_1898__vs__acuerdo_1998_B_chilena`, `limite_1898__vs__chile_1994_1998`, `limite_1898__vs__poligonal_1991`, `poligonal_1991__vs__acuerdo_1998_B_argentina`, `poligonal_1991__vs__acuerdo_1998_B_chilena` |
