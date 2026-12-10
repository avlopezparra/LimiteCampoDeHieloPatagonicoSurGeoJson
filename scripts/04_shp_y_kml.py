"""Copia cada GeoJSON a shapefile y a KML, sin cambiar la geometría.

Entradas: geojson/**/*.geojson
Salidas:  shp/** (un shapefile por archivo y tipo de geometría, con .prj WGS84 y .cpg UTF-8) y kml/**/*.kml
Uso: python scripts/04_shp_y_kml.py        (necesita pyshp: pip install pyshp)
"""
import json, shutil
from pathlib import Path
from xml.sax.saxutils import escape
import shapefile

AQUI = Path(__file__).resolve().parent.parent
WGS84 = 'GEOGCS["GCS_WGS_1984",DATUM["D_WGS_1984",SPHEROID["WGS_1984",6378137.0,298.257223563]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]]'
FAM = {'Point': 'puntos', 'LineString': 'lineas', 'MultiLineString': 'lineas', 'Polygon': 'poligonos', 'MultiPolygon': 'poligonos'}
# El dBase de los shapefiles solo admite nombres de campo de 10 caracteres
CORTO = {'km2_respecto_base': 'km2_base', 'argentino_segun': 'arg_segun', 'chileno_segun': 'chl_segun', 'descripcion': 'descrip', 'descripcion_kml': 'desc_kml', 'extremos_calzados': 'calzado',
         'incluye_laguna_del_desierto': 'con_laguna', 'km2_chileno_segun_linea_1': 'km2_chl_l1', 'km2_chileno_segun_linea_2': 'km2_chl_l2', 'diferencia_km2': 'dif_km2', 'diferencia_pct': 'dif_pct'}
txt = lambda v: '' if v is None else v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)

def anillos(g):
    """Partes de la geometría como listas de anillos o líneas, para el KML."""
    t, c = g['type'], g['coordinates']
    return {'Point': [c], 'LineString': [c], 'MultiLineString': c, 'Polygon': [c], 'MultiPolygon': c}[t]
def kml_geom(g):
    cs = lambda c: '<coordinates>' + ' '.join(f'{x},{y}' for x, y, *_ in c) + '</coordinates>'
    if g['type'] == 'Point': return f"<Point>{cs([g['coordinates']])}</Point>"
    if 'Line' in g['type']: ps = [f'<LineString>{cs(l)}</LineString>' for l in anillos(g)]
    else: ps = ['<Polygon><outerBoundaryIs><LinearRing>' + cs(p[0]) + '</LinearRing></outerBoundaryIs>' +
                ''.join(f'<innerBoundaryIs><LinearRing>{cs(r)}</LinearRing></innerBoundaryIs>' for r in p[1:]) + '</Polygon>' for p in anillos(g)]
    return ps[0] if len(ps) == 1 else '<MultiGeometry>' + ''.join(ps) + '</MultiGeometry>'

for d in ('shp', 'kml'): shutil.rmtree(AQUI / d, ignore_errors=True)
n = 0
for f in sorted((AQUI / 'geojson').rglob('*.geojson')):
    fs = json.load(open(f, encoding='utf-8'))['features']; rel = f.relative_to(AQUI / 'geojson').with_suffix('')
    claves = sorted({k for x in fs for k in x['properties']}); nombre = {k: CORTO.get(k, k)[:10] for k in claves}; assert len(set(nombre.values())) == len(claves), (f.name, nombre)
    num = {k for k in claves if all(isinstance(x['properties'].get(k), (int, float)) and not isinstance(x['properties'].get(k), bool) for x in fs if x['properties'].get(k) is not None)}
    # shapefile: un tipo de geometría por archivo
    fams = sorted({FAM[x['geometry']['type']] for x in fs})
    for fam in fams:
        dest = AQUI / 'shp' / (str(rel) + (f'_{fam}' if len(fams) > 1 else '')); dest.parent.mkdir(parents=True, exist_ok=True)
        with shapefile.Writer(str(dest), encoding='utf-8') as w:
            for k in claves: w.field(nombre[k], 'N', 18, 4) if k in num else w.field(nombre[k], 'C', 254)
            for x in fs:
                if FAM[x['geometry']['type']] != fam: continue
                w.shape(x['geometry']); w.record(*[x['properties'].get(k) if k in num else txt(x['properties'].get(k))[:254] for k in claves]); n += 1
        dest.with_suffix('.prj').write_text(WGS84); dest.with_suffix('.cpg').write_text('UTF-8')
    # KML
    dest = (AQUI / 'kml' / rel).with_suffix('.kml'); dest.parent.mkdir(parents=True, exist_ok=True)
    pm = []
    for x in fs:
        p = x['properties']; tit = p.get('id') or p.get('nombre') or p.get('nombre_kml') or p.get('codigo') or ''
        if p.get('km2') is not None: tit = f"{txt(tit)} ({p['km2']} km²)"                    # el área a la vista en el nombre
        pm.append(f'<Placemark><name>{escape(txt(tit))}</name><styleUrl>#e</styleUrl><ExtendedData>' + ''.join(f'<Data name="{k}"><value>{escape(txt(v))}</value></Data>' for k, v in p.items()) + f"</ExtendedData>{kml_geom(x['geometry'])}</Placemark>")
    dest.write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>{escape(rel.name)}</name>\n<Style id="e"><LineStyle><color>ff0000cc</color><width>2</width></LineStyle><PolyStyle><color>660000cc</color></PolyStyle></Style>\n' + '\n'.join(pm) + '\n</Document></kml>\n', encoding='utf-8')

# comprobación: cada shapefile se vuelve a leer y el total de entidades coincide con los GeoJSON
leidas = sum(len(shapefile.Reader(str(s))) for s in (AQUI / 'shp').rglob('*.shp'))
total = sum(len(json.load(open(f, encoding='utf-8'))['features']) for f in (AQUI / 'geojson').rglob('*.geojson'))
assert leidas == n == total, (leidas, n, total)
print('shapefiles:', len(list((AQUI / 'shp').rglob('*.shp'))), '| kml:', len(list((AQUI / 'kml').rglob('*.kml'))), '| entidades:', total)
