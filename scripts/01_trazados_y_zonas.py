"""Cuestión limítrofe del Campo de Hielo Patagónico Sur: KML del usuario -> GeoJSON calzados con la base Natural Earth 10m corregida.

Entradas: fuentes/kml1..3 (copias de los KML del usuario) y ../natural_earth_fix/out/chl_arg_10m_{frontera,poligonos}.geojson
          (NE 10m v5.1.0 con la frontera CHL-ARG rehecha con LSIB; NO es NE 6: de NE 6 solo hay Land.shp en disco, sin límites).
Salidas (geojson/ y comprobaciones/): chs_trazados_kml.geojson (geometría original), chs_trazados.geojson (extremos calzados), chs_zonas.geojson,
          chs_zonas_agregadas.geojson, chs_rectangulo_acuerdo_1998.geojson, chs_hitos_1898.geojson,
          comprobaciones/resumen_trazados.json y trazados_y_zonas.png.
Uso: python scripts/01_trazados_y_zonas.py   (después: scripts/02_versiones.py)
"""
import json, itertools, xml.etree.ElementTree as ET
from pathlib import Path
from shapely.geometry import LineString, Point, Polygon, shape, mapping
from shapely.ops import unary_union, polygonize, linemerge, split
from pyproj import Geod

AQUI = Path(__file__).resolve().parent.parent; OUT = AQUI / 'geojson'; COMP = AQUI / 'comprobaciones'
NE = AQUI.parent / 'natural_earth_fix/out'
G = Geod(ellps='WGS84'); NS = {'k': 'http://www.opengis.net/kml/2.2'}
KML = {1: 'kml1_cuestion_limitrofe_chs.kml', 2: 'kml2_situacion_post_1998.kml', 3: 'kml3_linea_mariano_moreno_torre_post_1998.kml'}
dist = lambda a, b: G.inv(a[0], a[1], b[0], b[1])[2]
km2 = lambda g: abs(G.geometry_area_perimeter(g)[0]) / 1e6
carga = lambda f: json.load(open(f, encoding='utf-8'))['features']

# (kml, n.º de placemark) -> id, pretensión/acuerdo, país. Interpretación mía donde el KML no lo dice (ver resumen.json).
META = {
    (1, 0): ('traza_hitos_1898', 'Recreación del límite según los hitos de las actas de los peritos de 1898 (Marangunic, Ipinza y Murialdo)', None),
    (1, 1): ('chile_pre1998_secB', 'Pretensión chilena anterior a 1998, Sección B', 'Chile'),
    (1, 2): ('chile_pre1998_secA', 'Pretensión chilena anterior a 1998, Sección A', 'Chile'),
    (1, 3): ('argentina_pre1998_secA', 'Pretensión argentina anterior a 1998, Sección A', 'Argentina'),
    (1, 4): ('argentina_pre1998_secB', 'Pretensión argentina anterior a 1998, Sección B', 'Argentina'),
    (1, 6): ('acuerdo1998_secB_fitzroy', 'Acuerdo de 1998, Sección B: tramo definido desde el monte Fitz Roy', 'Acuerdo'),
    (1, 7): ('acuerdo1998_secA', 'Acuerdo de 1998, Sección A (límite acordado)', 'Acuerdo'),
    (1, 8): ('poligonal_1991', 'Poligonal de 1991 (acuerdo no ratificado)', 'Acuerdo'),
    (2, 0): ('chile_post1998', 'Pretensión chilena en la Sección B, recortada a los puntos del Acuerdo de 1998', 'Chile'),
    (2, 1): ('argentina_post1998', 'Pretensión argentina en la Sección B, limitada al norte por el Acuerdo de 1998', 'Argentina'),
    (3, 0): ('linea_moreno_torre_post1998', 'Línea entre el cordón Mariano Moreno y el cordón Torre, posterior a 1998 (sin atribución en el KML)', None),
}

# ---------- lectura ----------
PM = {}                                  # (kml, i) -> dict(nombre, desc, tipo, partes)
for k, f in KML.items():
    for i, pm in enumerate(ET.parse(AQUI / 'fuentes' / f).getroot().iter('{%s}Placemark' % NS['k'])):
        partes = [[tuple(map(float, s.split(',')[:2])) for s in g.find('k:coordinates', NS).text.split()]
                  for g in pm.iter() if g.tag.split('}')[1] in ('LineString', 'LinearRing', 'Point')]
        tipo = 'Point' if pm.find('k:Point', NS) is not None else 'Polygon' if pm.find('k:Polygon', NS) is not None else 'Line'
        d = pm.find('k:description', NS)
        PM[k, i] = dict(nombre=pm.find('k:name', NS).text, desc=d.text if d is not None else None, tipo=tipo, partes=partes)
L = {(k, i, j): list(c) for (k, i), p in PM.items() if p['tipo'] == 'Line' for j, c in enumerate(p['partes'])}
ORIG = {key: list(c) for key, c in L.items()}

# ---------- nodos de la base ----------
FR = {f['properties']['ne_id']: f['geometry']['coordinates'] for f in carga(NE / 'chl_arg_10m_frontera.geojson')}
N = tuple(FR[1746707817][-1]); ESQ = tuple(FR[1746707817][-2]); S = tuple(FR[1746708697][-1])
hito_daudet = next(p['partes'][0][0] for p in PM.values() if p['nombre'] == 'Daudet')
DA = tuple(min(FR[1746708697], key=lambda v: dist(v, hito_daudet)))
assert N == tuple(FR[1746708703][-1]) == tuple(FR[1746709091][-1]) and S == tuple(FR[1746708703][0]) == tuple(FR[1746709091][0])

# ---------- ajustes de extremos ----------
AJ = []
def mueve(key, idx, destino, motivo):
    """Reemplaza un vértice por otro ya existente (nodo de la base o vértice de otro trazado)."""
    a = L[key][idx]; L[key][idx] = tuple(destino)
    AJ.append(dict(trazado=META[key[:2]][0], parte=key[2], vertice='inicio' if idx == 0 else 'fin' if idx == -1 else idx,
                   de=a, a=tuple(destino), metros=round(dist(a, destino), 1), motivo=motivo))
def inserta(key, p, motivo):
    """Agrega p como vértice en el segmento más cercano (no mueve nada)."""
    c = L[key]; i = min(range(len(c) - 1), key=lambda i: LineString(c[i:i + 2]).distance(Point(p)))
    q = LineString(c[i:i + 2]).interpolate(LineString(c[i:i + 2]).project(Point(p)))
    AJ.append(dict(trazado=META[key[:2]][0], parte=key[2], vertice=f'nuevo entre {i} y {i + 1}', de=(q.x, q.y), a=tuple(p),
                   metros=round(dist((q.x, q.y), p), 1), motivo=motivo))
    c.insert(i + 1, tuple(p))

for key in [(2, 0, 0), (2, 1, 0)]: mueve(key, -1, N, 'nodo norte de la base (fin del tramo Fitz Roy del Acuerdo de 1998)')
mueve((2, 1, 0), 0, S, 'nodo sur de la base (inicio de la Sección A del Acuerdo de 1998)')
mueve((2, 0, 1), -1, S, 'nodo sur de la base')
# El Acuerdo de 1998 dice que desde el punto B la línea sigue por el paralelo hacia el oeste: el primer vértice al oeste toma la latitud del nodo norte.
mueve((2, 1, 0), -2, (L[2, 1, 0][-2][0], N[1]), 'paralelo del punto B (Acuerdo de 1998): el borde norte de la Sección B queda recto hacia el oeste')
for key in [(1, 3, 0), (1, 4, 0)]: mueve(key, 0, S, 'nodo sur de la base')
for key in [(1, 0, 0), (1, 2, 0), (1, 3, 0), (1, 7, 0), (1, 8, 0)]: mueve(key, -1, DA, 'vértice del cerro Daudet en la frontera de la base')
mueve((1, 6, 0), 10, ESQ, 'vértice de la base junto al Fitz Roy (esquina del tramo de 1998)')
# empalmes entre trazados de los propios KML (para que compartan vértices exactos)
H = L[1, 1, 0][0]                                   # cerro Huemul, inicio de la parte norte de la pretensión chilena
mueve((1, 0, 0), 0, H, 'empalme con la pretensión chilena en el Huemul')
mueve((1, 0, 1), -1, L[1, 0, 2][-1], 'empalme entre partes de la traza de 1898')
mueve((1, 1, 0), -1, L[1, 6, 0][0], 'empalme con el inicio del tramo de 1998 en el Fitz Roy')
C = L[1, 1, 1][-1]                                  # donde se juntan las secciones A y B de la pretensión chilena
mueve((1, 2, 1), -1, C, 'empalme entre secciones A y B de la pretensión chilena')
mueve((1, 2, 1), 0, L[1, 2, 0][0], 'empalme entre partes de la Sección A chilena')
for key in [(1, 1, 1), (2, 0, 1)]:                  # la parte sur parte a 22 m del Huemul: se agrega el Huemul, no se mueve nada
    AJ.append(dict(trazado=META[key[:2]][0], parte=key[2], vertice='nuevo al inicio', de=L[key][0], a=H, metros=round(dist(L[key][0], H), 1),
                   motivo='segmento de unión agregado entre las dos partes de la pretensión chilena en el Huemul'))
    L[key].insert(0, H)
P = L[1, 4, 0][-1]                                  # fin de la pretensión argentina pre-1998 = inicio de la poligonal de 1991
for key in [(1, 6, 0), (1, 0, 1)]: inserta(key, P, 'vértice compartido con el fin de la pretensión argentina pre-1998 y la poligonal de 1991')
# línea Moreno-Torre: su inicio va al vértice más cercano de la pretensión argentina; su fin, al del tramo de 1998
mueve((3, 0, 0), 0, min(L[2, 1, 0], key=lambda v: dist(v, L[3, 0, 0][0])), 'vértice más cercano de la pretensión argentina')
mueve((3, 0, 0), -1, min(L[1, 6, 0], key=lambda v: dist(v, L[3, 0, 0][-1])), 'vértice más cercano del tramo de 1998')

# ---------- zonas ----------
ls = lambda *keys: [LineString(L[k]) for k in keys]
RESIDUOS = {}
def cara(nombre, lineas):
    """Mayor cara encerrada por las líneas; las demás (astillas donde dos trazados se cruzan) se anotan como residuo."""
    c = sorted(polygonize(unary_union(lineas)), key=lambda p: p.area, reverse=True)
    RESIDUOS[nombre] = dict(astillas=len(c) - 1, km2=round(sum(km2(p) for p in c[1:]), 3)); return c[0]

ZB = cara('zona_B_post1998', ls((2, 0, 0), (2, 0, 1), (2, 1, 0)))
ZT = cara('excedente_argentino_pre1998', ls((1, 4, 0), (2, 1, 0), (1, 6, 0)))
TB = cara('zona_pre1998_secB', ls((1, 4, 0), (1, 1, 0), (1, 1, 1), (1, 6, 0)) + [LineString([C, S])])
TA = cara('zona_pre1998_secA', ls((1, 3, 0), (1, 2, 0), (1, 2, 1)) + [LineString([C, S])])
# todo lo que queda al oeste de la línea de 1998, Sección A. La línea del KML se cruza a sí misma en un par de lazos: no se corrige, los lazos cuentan como oeste.
OESTE = unary_union(list(polygonize(unary_union(ls((1, 7, 0)) + [LineString([DA, (-75, -51.5), (-75, -49.5), S])]))))
RESIDUOS['trazados_que_se_cruzan_a_si_mismos'] = [META[k[:2]][0] for k, c in L.items() if not LineString(c).is_simple]
A_CHL, A_ARG = TA.intersection(OESTE), TA.difference(OESTE)
# la línea Moreno-Torre parte la zona B: se recorta a la zona y se inserta su cruce en el borde
corte = LineString(L[3, 0, 0]).intersection(ZB)
partes_B = sorted(split(ZB, LineString(L[3, 0, 0])).geoms, key=lambda p: p.area, reverse=True)
B_SUR, B_NORTE = partes_B[0], unary_union(partes_B[1:])
RESIDUOS['zona_B_norte'] = dict(piezas=len(partes_B) - 1, largo_linea_dentro_km=round(G.geometry_length(corte) / 1000, 2),
                                largo_linea_fuera_km=round((G.geometry_length(LineString(L[3, 0, 0])) - G.geometry_length(corte)) / 1000, 2))

IMG = {'zona_B_post1998': 1501, 'triangulo_norte_combinado': 160, 'excedente_argentino_pre1998': 160, 'secA_pre1998_al_oeste_de_1998': 456}     # cifras del mapa de referencia (interpretación mía de cuál es cuál)
def zona(id_, nombre, g, **extra):
    a = km2(g); p = dict(id=id_, nombre=nombre, km2=round(a, 2), **extra)
    if id_ in IMG: p.update(km2_imagen=IMG[id_], diferencia_km2=round(a - IMG[id_], 2), diferencia_pct=round(100 * (a - IMG[id_]) / IMG[id_], 1))
    return dict(type='Feature', properties=p, geometry=mapping(g))
ZONAS = [   # partición sin solapes
    zona('zona_B_sur', 'Zona B pendiente (post 1998), al sur de la línea Moreno–Torre', B_SUR, estado='pendiente'),
    zona('zona_B_norte_linea_moreno_torre', 'Zona B pendiente (post 1998), entre la línea Moreno–Torre y el paralelo del punto B', B_NORTE, estado='pendiente'),
    zona('excedente_argentino_pre1998', 'Diferencia entre la pretensión argentina anterior a 1998 y la limitada por el Acuerdo de 1998', ZT, estado='resuelto en 1998 (Chile)'),
    zona('secA_pre1998_al_oeste_de_1998', 'Sección A: zona entre pretensiones anterior a 1998, al oeste del límite acordado (quedó en Chile)', A_CHL, estado='resuelto en 1998 (Chile)'),
    zona('secA_pre1998_al_este_de_1998', 'Sección A: zona entre pretensiones anterior a 1998, al este del límite acordado (quedó en Argentina)', A_ARG, estado='resuelto en 1998 (Argentina)'),
]
PRE = [     # agregados (se solapan con los de arriba, por eso van en otro archivo)
    zona('zona_B_post1998', 'Zona B pendiente desde 1998 (entre ambas pretensiones del KML 2)', ZB, estado='pendiente'),
    zona('zona_pre1998_secB', 'Zona entre pretensiones anterior a 1998, Sección B', TB),
    zona('zona_pre1998_secA', 'Zona entre pretensiones anterior a 1998, Sección A', TA),
    zona('triangulo_norte_combinado', 'Excedente argentino pre-1998 más la zona B al norte de la línea Moreno–Torre (combinados a pedido)', unary_union([ZT, B_NORTE])),
]

# ---------- base recalzada: CHL, ARG y la zona B sin rendijas ----------
POL = {f['properties']['ADM0_A3']: f for f in carga(NE / 'chl_arg_10m_poligonos.geojson')}
spi = shape(POL['SPI']['geometry']); viejo, nuevo = {}, {}
for a3 in ('CHL', 'ARG'):
    ps = list(shape(POL[a3]['geometry']).geoms); i = next(i for i, p in enumerate(ps) if p.intersects(spi)); viejo[a3] = (ps, i)
sobras = spi.difference(ZB); sobras = list(getattr(sobras, 'geoms', [sobras]))
for a3 in ('CHL', 'ARG'):
    ps, i = viejo[a3]; otro = viejo['ARG' if a3 == 'CHL' else 'CHL']; otro = otro[0][otro[1]]
    mias = [s for s in sobras if s.buffer(1e-5).intersection(ps[i]).area > s.buffer(1e-5).intersection(otro).area]   # cada sobra va al país que la toca
    nuevo[a3] = unary_union([ps[i].difference(ZB)] + mias)
tot0 = unary_union([viejo['CHL'][0][viejo['CHL'][1]], viejo['ARG'][0][viejo['ARG'][1]], spi]); tot1 = unary_union([nuevo['CHL'], nuevo['ARG'], ZB])
CALCE = dict(base_menos_nuevo_km2=round(km2(tot0.difference(tot1)), 6) if not tot0.difference(tot1).is_empty else 0,
             nuevo_menos_base_km2=round(km2(tot1.difference(tot0)), 6) if not tot1.difference(tot0).is_empty else 0,
             solape_CHL_ARG_grados2=nuevo['CHL'].intersection(nuevo['ARG']).area, solape_CHL_B=nuevo['CHL'].intersection(ZB).area, solape_ARG_B=nuevo['ARG'].intersection(ZB).area,
             zona_base_SPI_km2=round(km2(spi), 2), zona_B_km2=round(km2(ZB), 2),
             excedente_1998_sobre_ARG_de_la_base_km2=round(km2(ZT.intersection(nuevo['ARG'])), 3),      # la base une esquina-N con una recta; el KML no
             secA_oeste_sobre_ARG_de_la_base_km2=round(km2(A_CHL.intersection(nuevo['ARG'])), 2), secA_este_sobre_CHL_de_la_base_km2=round(km2(A_ARG.intersection(nuevo['CHL'])), 2),
             pasa_a_CHL_km2=round(km2(nuevo['CHL']) - km2(viejo['CHL'][0][viejo['CHL'][1]]), 2), pasa_a_ARG_km2=round(km2(nuevo['ARG']) - km2(viejo['ARG'][0][viejo['ARG'][1]]), 2))
recal = []
for a3 in ('CHL', 'ARG'):
    ps, i = viejo[a3]; g = unary_union(ps[:i] + [nuevo[a3]] + ps[i + 1:]); recal.append(dict(type='Feature', properties=POL[a3]['properties'], geometry=mapping(g)))
recal.append(dict(type='Feature', properties=POL['SPI']['properties'], geometry=mapping(ZB)))

# ---------- comprobaciones ----------
for z in ZONAS + PRE + recal: assert shape(z['geometry']).is_valid and not shape(z['geometry']).is_empty, z['properties']
for a, b in itertools.combinations(ZONAS, 2):
    s = shape(a['geometry']).intersection(shape(b['geometry'])).area
    assert s < 1e-13, (a['properties']['id'], b['properties']['id'], s)                     # 1e-13 grados² ~ 1 m²
# la base ya trae 0,8 m² de solape CHL-ARG en 51,39° S (fuera de esta zona): se exige no agregar nada
CALCE['solape_CHL_ARG_que_ya_traia_la_base'] = viejo['CHL'][0][viejo['CHL'][1]].intersection(viejo['ARG'][0][viejo['ARG'][1]]).area
assert CALCE['solape_CHL_ARG_grados2'] <= CALCE['solape_CHL_ARG_que_ya_traia_la_base'] + 1e-15 and max(CALCE['solape_CHL_B'], CALCE['solape_ARG_B']) < 1e-13 and CALCE['base_menos_nuevo_km2'] < 1e-4 and CALCE['nuevo_menos_base_km2'] < 1e-4, CALCE
borde = set(ZB.exterior.coords); assert N in borde and S in borde
assert abs(km2(B_SUR) + km2(B_NORTE) - km2(ZB)) < 1e-6

# ---------- escritura ----------
def escribe(nombre, feats):
    json.dump(dict(type='FeatureCollection', features=feats), open(OUT / nombre, 'w', encoding='utf-8'), ensure_ascii=False)
def lineas(src):
    fs = []
    for (k, i), (id_, pret, pais) in META.items():
        partes = [LineString(src[key]) for key in sorted(src) if key[:2] == (k, i)]; g = linemerge(partes) if len(partes) > 1 else partes[0]
        fs.append(dict(type='Feature', geometry=mapping(g), properties=dict(id=id_, nombre_kml=PM[k, i]['nombre'], descripcion_kml=PM[k, i]['desc'],
                  pretension=pret, pais=pais, kml=KML[k], partes_kml=len(partes), largo_km=round(G.geometry_length(g) / 1000, 2))))
    return fs
escribe('chs_trazados_kml.geojson', lineas(ORIG)); escribe('chs_trazados.geojson', lineas(L))
escribe('chs_zonas.geojson', ZONAS); escribe('chs_zonas_agregadas.geojson', PRE)
escribe('chs_rectangulo_acuerdo_1998.geojson', [dict(type='Feature', geometry=mapping(Polygon(p['partes'][0])), properties=dict(nombre_kml=p['nombre'], descripcion_kml=p['desc'],
        km2=round(km2(Polygon(p['partes'][0])), 1), kml=KML[k])) for (k, i), p in PM.items() if p['tipo'] == 'Polygon'])
escribe('chs_hitos_1898.geojson', [dict(type='Feature', geometry=dict(type='Point', coordinates=p['partes'][0][0]), properties=dict(nombre=p['nombre'], kml=KML[k]))
        for (k, i), p in PM.items() if p['tipo'] == 'Point'])
RES = dict(nodos_base=dict(norte=N, sur=S, esquina_fitz_roy=ESQ, daudet=DA), ajustes=AJ, residuos=RESIDUOS, calce_base=CALCE,
           areas={z['properties']['id']: {k: v for k, v in z['properties'].items() if 'km2' in k or 'dif' in k} for z in ZONAS + PRE})
json.dump(RES, open(COMP / 'resumen_trazados.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- imagen de comprobación ----------
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
COL = {'Chile': '#d62728', 'Argentina': '#1f4fd8', 'Acuerdo': '#2ca02c', None: '#8c564b'}
ZC = ['#bbbbbb', '#ffb000', '#c080ff', '#ff9a9a', '#9ab8ff']
VIS = [('Conjunto', (-73.75, -72.85, -50.85, -49.15)), ('Fitz Roy / nodo norte', (-73.115, -73.03, -49.292, -49.266)),
       ('Nodo sur (Murallón)', (-73.47, -73.41, -49.805, -49.78)), ('Cerro Daudet', (-73.125, -73.08, -50.785, -50.765)),
       ('Inicio línea Moreno–Torre', (-73.47, -73.38, -49.335, -49.275)), ('Cerro Huemul', (-73.04, -73.03, -49.4245, -49.4205))]
fig = plt.figure(figsize=(22, 17)); gs = fig.add_gridspec(3, 3, width_ratios=[1.25, 1, 1])
ejes = [fig.add_subplot(gs[:, 0])] + [fig.add_subplot(gs[r, c]) for c in (1, 2) for r in (0, 1, 2)]; tabla = ejes.pop()
for ax, (tit, (x0, x1, y0, y1)) in zip(ejes, VIS):
    for f, c in zip(recal[:2], ('#f3e9e9', '#e9edf5')):
        g = shape(f['geometry'])
        for p in g.geoms:
            if p.intersects(Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])): ax.fill(*p.exterior.xy, color=c, zorder=0)
    for z, c in zip(ZONAS, ZC):
        g = shape(z['geometry'])
        for n, p in enumerate(getattr(g, 'geoms', [g])): ax.fill(*p.exterior.xy, color=c, alpha=.6, zorder=1, label=None if n else z['properties']['id'])
    for f in carga(NE / 'chl_arg_10m_frontera.geojson'):
        g = shape(f['geometry'])
        for p in getattr(g, 'geoms', [g]): ax.plot(*p.xy, color='k', lw=4 if 'Indef' not in f['properties']['FEATURECLA'] else 1, alpha=.3, ls='-' if 'Indef' not in f['properties']['FEATURECLA'] else ':', zorder=2)
    for f in lineas(L):
        g = shape(f['geometry']); p_ = f['properties']
        for n, q in enumerate(getattr(g, 'geoms', [g])): ax.plot(*q.xy, color=COL[p_['pais']], lw=1.2, ls='--' if 'post' in p_['id'] or p_['id'] == 'poligonal_1991' else '-', marker='.' if ax is not ejes[0] else None, ms=4, zorder=3,
                                                 label=None if n else p_['id'])
    if ax is not ejes[0]:
        for key, c in ORIG.items(): ax.plot(*zip(*c), color='gray', lw=.6, ls=':', zorder=2)      # geometría original del KML
    for nm, p in (('N', N), ('S', S), ('esq.', ESQ), ('Daudet base', DA)): ax.plot(*p, 'ko', ms=7, mfc='none', zorder=5); ax.annotate(nm, p, xytext=(4, 4), textcoords='offset points')
    for f in carga(OUT / 'chs_hitos_1898.geojson'): ax.plot(*f['geometry']['coordinates'], 'k*', zorder=5); ax.annotate(f['properties']['nombre'], f['geometry']['coordinates'], fontsize=7, clip_on=True)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect(1.545); ax.set_title(tit)
ejes[0].legend(fontsize=7, loc='lower right'); tabla.axis('off')
tabla.text(0, 1, 'km² geodésicos (imagen de referencia)\n\n' + '\n'.join(f"{z['properties']['id']}: {z['properties']['km2']}" + (f"  ({z['properties']['km2_imagen']})" if 'km2_imagen' in z['properties'] else '')
           for z in ZONAS + PRE), va='top', fontsize=11, family='monospace')
fig.suptitle('Campo de Hielo Sur: trazados calzados (color), KML original (gris punteado), frontera de la base NE 10m corregida (gris grueso)')
fig.tight_layout(); fig.savefig(COMP / 'trazados_y_zonas.png', dpi=75)

print(json.dumps({k: RES[k] for k in ('areas', 'residuos', 'calce_base')}, ensure_ascii=False))
print({f['properties']['id']: f['geometry']['type'] for f in lineas(L)})
for a in AJ: print(f"{a['trazado']:30s} p{a['parte']} {str(a['vertice']):22s} {a['metros']:8.1f} m  {a['motivo']}")
