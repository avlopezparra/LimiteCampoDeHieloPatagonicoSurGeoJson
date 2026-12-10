"""Catálogo de todos los GeoJSON del repositorio, pensado para que un LLM (o una persona) sepa qué archivo usar.

Entradas: geojson/**/*.geojson (salidas de 01_trazados_y_zonas.py y 02_versiones.py).
Salida:   CATALOGO.md
Uso: python scripts/03_catalogo.py
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
QUE = {   # archivo -> (qué es, cuándo usarlo)
    'chs_trazados_kml.geojson': ('Los trazados tal como vienen en los KML del autor, sin tocar.', 'Para citar o comparar con la fuente original.'),
    'chs_trazados.geojson': ('Los mismos trazados con los extremos calzados a la frontera de la base y entre sí.', 'Para dibujar las líneas de cada pretensión o acuerdo por separado.'),
    'chs_limites_por_version.geojson': ('Cada límite como una sola línea continua, desde el norte de la Laguna del Desierto hasta el cerro Daudet.', 'Para dibujar un límite completo de una versión con una sola línea.'),
    'chs_zonas.geojson': ('Partición sin solapes de las zonas encerradas entre trazados.', 'Para pintar o medir zonas en disputa sin contar nada dos veces.'),
    'chs_zonas_agregadas.geojson': ('Zonas completas (se solapan entre sí): Sección B pendiente, zonas anteriores a 1998 y triángulo norte.', 'Para mostrar una zona de disputa entera.'),
    'chs_diferencias_entre_versiones.geojson': ('Para cada par ordenado de límites, lo que es chileno según uno y argentino según el otro.', 'Para pintar o medir la diferencia entre dos límites cualesquiera: filtrar por `chileno_segun` y `argentino_segun`.'),
    'chs_comparaciones.geojson': ('El área completa entre dos líneas del Campo de Hielo Sur, un polígono por par (por ejemplo, pretensión argentina y límite de 1898). Tres pares incluyen además la Laguna del Desierto.', 'Para pintar o medir «línea A contra línea B» de una vez; `km2` es el total y los otros dos campos dicen cuánto queda a cada lado.'),
    'laguna_del_desierto.geojson': ('Zona en disputa de la Laguna del Desierto (resuelta por el laudo de 1994) y las líneas del KML.', 'Para mostrar esa disputa por separado.'),
    'chs_rectangulo_acuerdo_1998.geojson': ('Rectángulo de la Sección B pendiente tal como lo define el Acuerdo de 1998 (polígono del KML).', 'Solo como referencia del texto del Acuerdo.'),
    'chs_hitos_1898.geojson': ('Hitos de 1898 (puntos del KML).', 'Para rotular el límite histórico.'),
}
VER = 'Chile, Argentina, Magallanes, Aysén y Santa Cruz recortados según esta versión del límite; fuera de la zona, la geometría es la de la base. Si hay zona en disputa o pendiente, viene como entidad aparte (`nivel` = `pendiente`) y no pertenece a ningún país ni región.'
# Cada trazado, límite y zona también va solo en su archivo (las comparaciones las separa 02_versiones.py)
SEP = {'trazados': ['chs_trazados.geojson'], 'limites': ['chs_limites_por_version.geojson'], 'zonas': ['chs_zonas.geojson', 'chs_zonas_agregadas.geojson'], 'comparaciones': ['chs_comparaciones.geojson']}
for carpeta, origenes in SEP.items():
    (AQUI / 'geojson' / carpeta).mkdir(exist_ok=True)
    for x in [x for o in origenes for x in json.load(open(AQUI / 'geojson' / o, encoding='utf-8'))['features']]:
        json.dump(dict(type='FeatureCollection', features=[x]), open(AQUI / 'geojson' / carpeta / (x['properties']['id'] + '.geojson'), 'w', encoding='utf-8'), ensure_ascii=False)
rot = lambda p: p.get('id') or p.get('codigo') or p.get('nombre_kml') or p.get('nombre') or ''
num = lambda p: ' — '.join(f'{p[k]} {u}' for k, u in (('km2', 'km²'), ('largo_km', 'km')) if p.get(k) is not None)

o = ['# Catálogo de GeoJSON', '',
     'Guía para elegir el archivo correcto. Todo está en WGS84 (EPSG:4326), coordenadas lon, lat. Las áreas (`km2`) son geodésicas. El método y las limitaciones están en `README.md`.', '',
     'El trazado del límite de 1898 (`traza_hitos_1898`, `limite_1898` y lo que deriva de ellos) es una recreación de Cedomir Marangunic, Juan Ignacio Ipinza Mayor y Helios Murialdo.', '',
     '## Qué usar según lo que quieras mostrar', '', '- **La situación actual (por ejemplo, para un video):** `versiones/acuerdo_1998`. Trae el límite vigente del Acuerdo de 1998 y la Sección B pendiente como zona aparte (`nivel` = `pendiente`, 1440,75 km²). Para la zona sola, `chs_zonas_agregadas` → `zona_B_post1998`; para las dos líneas que la encierran, `chs_limites_por_version` → `acuerdo_1998_B_chilena` y `acuerdo_1998_B_argentina`.', '- **Cómo quedaría si la Sección B se resuelve para un lado:** `versiones/acuerdo_1998_seccion_B_chilena` o `versiones/acuerdo_1998_seccion_B_argentina`.', '- **Lo que muestra hoy la cartografía oficial argentina:** `versiones/cartografia_argentina`.', '- **La disputa antes de 1998:** `versiones/cartografia_chilena_1994_1998` frente a `versiones/cartografia_argentina`; el área entre ambas es `chs_comparaciones` → `argentina__vs__chile_1994_1998`.', '- **La Laguna del Desierto (antes del laudo de 1994):** `laguna_del_desierto`, o cualquier versión terminada en `_laguna_en_disputa`.', '- **El límite histórico de 1898:** `versiones/limite_1898` y los hitos en `chs_hitos_1898`.', '- **La propuesta que no se ratificó:** `versiones/poligonal_1991`.', '',
     '## Reglas rápidas', '',
     '- **Mapa de países o regiones según una versión del límite:** un archivo de `geojson/versiones/`. Cada uno es autosuficiente; no se mezclan entre sí.',
     '- **Solo la línea del límite:** `chs_limites_por_version.geojson` (línea completa) o `chs_trazados.geojson` (tramo por tramo).',
     '- **Área en disputa entre dos límites:** `chs_diferencias_entre_versiones.geojson`, o `chs_zonas*.geojson` para las zonas con nombre.',
     '- **Base cartográfica:** Natural Earth 10m v5.1.0 con la frontera Chile–Argentina rehecha desde LSIB (no es Natural Earth 6). Los países y regiones de `versiones/` calzan vértice a vértice con esa base fuera de la zona.',
     '- **Otros formatos:** `shp/` y `kml/` repiten cada archivo de `geojson/` con el mismo nombre y la misma geometría; en los shapefiles los nombres de campo van acortados a 10 caracteres (ver `README.md`).',
     '- **No usar** `chs_trazados_kml.geojson` para armar polígonos: sus extremos no calzan.', '']
for f in sorted([f for f in (AQUI / 'geojson').rglob('*.geojson') if f.parent.name not in SEP], key=lambda f: (f.parent.name == 'versiones', f.name)):
    fs = json.load(open(f, encoding='utf-8'))['features']; rel = f.relative_to(AQUI).as_posix()
    que, cuando = QUE.get(f.name, (VER, 'Para un mapa de países o regiones con este límite.'))
    o += [f'## `{rel}`', '', que, '', f'- **Cuándo usarlo:** {cuando}', f"- **Geometría:** {', '.join(sorted({x['geometry']['type'] for x in fs}))}; {len(fs)} entidades.",
          f"- **Propiedades:** {', '.join(f'`{k}`' for k in sorted({k for x in fs for k in x['properties']}))}.", '']
    if f.name == 'chs_diferencias_entre_versiones.geojson':
        o += ['Valores posibles de `chileno_segun` y `argentino_segun`: ' + ', '.join(f'`{k}`' for k in sorted({x['properties']['chileno_segun'] for x in fs})) + '. Su descripción está en `chs_limites_por_version.geojson`.', '']
    else:
        o += ['| Entidad | Descripción | Medida |', '|---|---|---|']
        for x in fs:
            p = x['properties']; d = p.get('descripcion') or p.get('nombre') or p.get('nombre_kml') or ''
            if p.get('km2_respecto_base') is not None: d += f" ({p['km2_respecto_base']:+} km² respecto de la base)"
            o.append(f"| `{rot(p)}` | {d} | {num(p)} |")
        o.append('')
(AQUI / 'CATALOGO.md').write_text('\n'.join(o), encoding='utf-8', newline='\n')
o += ['## Una entidad por archivo', '', 'Las mismas entidades de los archivos de arriba, cada una sola en su archivo `geojson/<carpeta>/<id>.geojson` (igual en `shp/` y `kml/`). Usar cuando se necesita un solo trazado o una sola área.', '',
      '| Carpeta | Sale de | Archivos (`<id>`) |', '|---|---|---|']
for carpeta, origenes in SEP.items():
    o.append(f"| `geojson/{carpeta}/` | {', '.join(f'`{x}`' for x in origenes)} | {', '.join(f'`{f.stem}`' for f in sorted((AQUI / 'geojson' / carpeta).glob('*.geojson')))} |")
o.append('')
(AQUI / 'CATALOGO.md').write_text('\n'.join(o), encoding='utf-8', newline='\n')
assert len([f for f in (AQUI / 'geojson').rglob('*.geojson') if f.parent.name not in SEP]) == sum(l.startswith('## `geojson/') for l in o)
print('CATALOGO.md:', len(o), 'líneas')
