"""Versiones del límite en el Campo de Hielo Sur: países y regiones recortados según cada trazado, y diferencias entre versiones.

Entradas: geojson/chs_trazados.geojson (de 01_trazados_y_zonas.py), fuentes/kml4_laguna_del_desierto.kml y, de solo lectura,
          ../natural_earth_fix/out/{chl_arg_10m_poligonos, chl_arg_10m_frontera, chl_arg_per_bol_10m_regiones}.geojson.
Salidas:  geojson/versiones/<versión>.geojson (Chile, Argentina, Magallanes, Aysén, Santa Cruz y, si la hay, zona pendiente),
          geojson/chs_limites_por_version.geojson, geojson/chs_diferencias_entre_versiones.geojson,
          geojson/laguna_del_desierto.geojson, comprobaciones/resumen_versiones.json, comprobaciones/versiones.png.
Uso: python scripts/02_versiones.py
"""
import json, itertools, xml.etree.ElementTree as ET
from pathlib import Path
from shapely.geometry import LineString, Point, Polygon, shape, mapping, box
from shapely.ops import unary_union, polygonize, split
from pyproj import Geod

AQUI = Path(__file__).resolve().parent.parent; OUT = AQUI / 'geojson'; COMP = AQUI / 'comprobaciones'; (OUT / 'versiones').mkdir(exist_ok=True)
NE = AQUI.parent / 'natural_earth_fix/out'
G = Geod(ellps='WGS84'); NS = {'k': 'http://www.opengis.net/kml/2.2'}
dist = lambda a, b: G.inv(a[0], a[1], b[0], b[1])[2]
km2 = lambda g: 0.0 if g.is_empty else abs(G.geometry_area_perimeter(g)[0]) / 1e6
carga = lambda f: json.load(open(f, encoding='utf-8'))['features']
def escribe(f, feats): json.dump(dict(type='FeatureCollection', features=feats), open(f, 'w', encoding='utf-8'), ensure_ascii=False)
caras = lambda lineas: unary_union(list(polygonize(unary_union(lineas))))

# ---------- base ----------
POL = {f['properties']['ADM0_A3']: f for f in carga(NE / 'chl_arg_10m_poligonos.geojson')}
REG = {f['properties']['iso_3166_2']: f for f in carga(NE / 'chl_arg_per_bol_10m_regiones.geojson') if f['properties']['iso_3166_2'] in ('CL-MA', 'CL-AI', 'AR-Z')}
BASE = {k: shape(f['geometry']) for k, f in {**POL, **REG}.items()}
NOMBRE = {'CHL': 'Chile', 'ARG': 'Argentina', 'CL-MA': 'Región de Magallanes y de la Antártica Chilena', 'CL-AI': 'Región de Aysén', 'AR-Z': 'Provincia de Santa Cruz'}
FR = {f['properties']['ne_id']: [tuple(c) for c in f['geometry']['coordinates']] for f in carga(NE / 'chl_arg_10m_frontera.geojson')}
FN = FR[1746707817]; ESQ, N = FN[-2], FN[-1]                      # frontera de la base al norte: ... -> esquina del Fitz Roy -> nodo norte
T = {f['properties']['id']: [tuple(c) for c in f['geometry']['coordinates']] for f in carga(OUT / 'chs_trazados.geojson')}
nod = json.load(open(COMP / 'resumen_trazados.json', encoding='utf-8'))['nodos_base']; S, DA = tuple(nod['sur']), tuple(nod['daudet'])
assert ESQ == tuple(nod['esquina_fitz_roy']) and N == tuple(nod['norte'])

def tramo(c, a, b):
    """Vértices de la línea c entre los vértices a y b (coincidencia exacta), en ese orden."""
    i, j = c.index(a), c.index(b); return c[i:j + 1] if i <= j else c[j:i + 1][::-1]
def une(*ts):
    r = list(ts[0])
    for t in ts[1:]: assert r[-1] == t[0], (r[-1], t[0]); r += t[1:]
    return r

K6 = T['acuerdo1998_secB_fitzroy']; CUMBRE = K6[0] if K6[-1] == N else K6[-1]
P = next(e for e in (T['argentina_pre1998_secB'][0], T['argentina_pre1998_secB'][-1]) if e != S)
C = next(e for e in (T['chile_pre1998_secA'][0], T['chile_pre1998_secA'][-1]) if e != DA)
t98 = tramo(T['traza_hitos_1898'], CUMBRE, DA); k6c = tramo(K6, CUMBRE, N)
J = [a for a, b in zip(t98, k6c) if a == b][-1]                   # hasta dónde la traza de 1898 va sobre el tramo de 1998

# ---------- Laguna del Desierto (KML del usuario) ----------
AJ = []; LDD = {}
for pm in ET.parse(AQUI / 'fuentes/kml4_laguna_del_desierto.kml').getroot().iter('{%s}Placemark' % NS['k']):
    g = pm.find('k:LineString', NS)
    if g is not None: LDD[pm.find('k:name', NS).text] = [tuple(map(float, s.split(',')[:2])) for s in g.find('k:coordinates', NS).text.split()]
ch_ldd, ar_ldd = LDD['Límite reclamado por Chile'], LDD['Límite reclamado por Argentina'][::-1]          # ambos de sur (Fitz Roy) a norte
LDD['Límite reclamado por Argentina'] = ar_ldd
LDN = min(FN, key=lambda v: dist(v, ch_ldd[-1]))                 # vértice de la base donde se juntan las dos posiciones al norte
for nombre, c in (('Límite reclamado por Chile', ch_ldd), ('Límite reclamado por Argentina', ar_ldd)):
    for idx, destino, motivo in ((0, CUMBRE, 'cumbre del Fitz Roy del tramo de 1998'), (-1, LDN, 'vértice de la frontera de la base más cercano')):
        AJ.append(dict(trazado='Laguna del Desierto: ' + nombre, vertice='sur' if idx == 0 else 'norte', metros=round(dist(c[idx], destino), 1), motivo=motivo)); c[idx] = destino
# El laudo de 1994 dio casi toda la zona a Argentina, salvo un tramo corto al norte del paso Marconi que cedió a Chile (línea propia en el KML).
# Límite posterior a 1994 = línea reclamada por Argentina con ese tramo reemplazado.
ced = LDD['Pequeña porción del límite cedida a Chile por el tribunal arbitral de 1994']
i0, i1 = (min(range(len(ar_ldd)), key=lambda i: dist(ar_ldd[i], e)) for e in (ced[0], ced[-1]))
if i0 > i1: i0, i1, ced = i1, i0, ced[::-1]
for i, e, n in ((i0, ced[0], 'sur'), (i1, ced[-1], 'norte')):
    assert dist(ar_ldd[i], e) < 50; AJ.append(dict(trazado='Tramo cedido a Chile en 1994', vertice=n, metros=round(dist(ar_ldd[i], e), 1), motivo='empalme con el vértice más cercano de la línea reclamada por Argentina'))
LAUDO = ar_ldd[:i0 + 1] + ced[1:-1] + ar_ldd[i1:]; assert LineString(LAUDO).is_simple
LDD['Límite posterior al laudo de 1994'] = LAUDO
Z_LDD = max(polygonize(unary_union([LineString(ch_ldd), LineString(ar_ldd)])), key=lambda p: p.area)
escribe(OUT / 'laguna_del_desierto.geojson',
        [dict(type='Feature', geometry=mapping(Z_LDD), properties=dict(id='zona_laguna_del_desierto', nombre='Zona en disputa de la Laguna del Desierto (entre ambas posiciones; resuelta por el laudo de 1994)', km2=round(km2(Z_LDD), 2)))] +
        [dict(type='Feature', geometry=mapping(LineString(c)), properties=dict(nombre_kml=n, kml='kml4_laguna_del_desierto.kml', extremos_calzados=n.startswith('Límite reclamado'),
              largo_km=round(G.geometry_length(LineString(c)) / 1000, 2))) for n, c in LDD.items()])

# ---------- cadenas: cada límite como una sola línea desde un vértice de la frontera de la base hasta el Daudet ----------
ch_chile = une(tramo(T['chile_pre1998_secB'], CUMBRE, C), tramo(T['chile_pre1998_secA'], C, DA))
a98A = tramo(T['acuerdo1998_secA'], S, DA)
# Al norte del Fitz Roy la frontera de la base es muy esquemática y no pasa por la cumbre (queda a unos 390 m). A pedido del autor, los límites usan ahí
# el límite posterior al laudo de 1994 (línea reclamada por Argentina en el KML de la Laguna del Desierto, con el tramo que el laudo cedió a Chile) desde el vértice LDN de la base hasta la cumbre, y de ahí el tramo de 1998.
K6V = lambda x: une(LAUDO[::-1], tramo(K6, CUMBRE, x))
CAD = {
    'limite_1898': une(K6V(J), tramo(t98, J, DA)),
    'chile_pre1994': une(ch_ldd[::-1], ch_chile),
    'chile_1994_1998': une(K6V(CUMBRE), ch_chile),
    'argentina': une(ar_ldd[::-1], tramo(K6, CUMBRE, P), tramo(T['argentina_pre1998_secB'], P, S), tramo(T['argentina_pre1998_secA'], S, DA)),
    'poligonal_1991': une(K6V(P), tramo(T['poligonal_1991'], P, DA)),
    'limite_1898_con_laguna': une(ch_ldd[::-1], tramo(t98, CUMBRE, DA)),
    'poligonal_1991_con_laguna': une(ch_ldd[::-1], tramo(K6, CUMBRE, P), tramo(T['poligonal_1991'], P, DA)),
    'acuerdo_1998_B_chilena': une(K6V(N), tramo(T['chile_post1998'], N, S), a98A),
    'acuerdo_1998_B_argentina': une(K6V(N), tramo(T['argentina_post1998'], N, S), a98A),
}
DESC = {
    'limite_1898': 'Límite histórico de 1898 según los hitos de los peritos (recreación de Marangunic, Ipinza y Murialdo)',
    'chile_pre1994': 'Posición chilena anterior a 1994: Campo de Hielo Sur y Laguna del Desierto',
    'chile_1994_1998': 'Posición chilena entre 1994 y 1998 (Campo de Hielo Sur; al norte del Fitz Roy, laudo de 1994)',
    'argentina': 'Posición argentina anterior a 1998, que la cartografía oficial argentina sigue mostrando',
    'poligonal_1991': 'Propuesta poligonal de 1991 (no ratificada)',
    'limite_1898_con_laguna': 'Límite de 1898 al sur del Fitz Roy y posición chilena en la Laguna del Desierto al norte',
    'poligonal_1991_con_laguna': 'Poligonal de 1991 al sur del Fitz Roy y posición chilena en la Laguna del Desierto al norte',
    'acuerdo_1998_B_chilena': 'Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la posición chilena en la Sección B',
    'acuerdo_1998_B_argentina': 'Acuerdo de 1998 (Sección A y tramo del Fitz Roy) con la posición argentina en la Sección B',
}
# Tramo final hacia el Daudet: ahí los trazados y la frontera de la base dibujan el mismo cordón con formas distintas y dejaban franjas delgadas.
# A pedido del autor, cada cadena termina siguiendo la frontera de la base (no la geometría del KML) desde donde se le acerca a menos de 500 m:
#  a) desde el primer vértice a partir del cual toda la cadena queda a menos de 500 m de la frontera de la base, o
#  b) desde el vértice más cercano a la punta suroeste de la frontera de la base junto al Daudet,
# siempre que ese vértice quede a menos de 500 m de un vértice de la base; se usa el que quede más atrás. Si ninguno cumple, la cadena no cambia.
FS = FR[1746708697]; BDA = FS[FS.index(DA):] if FS.index(DA) < FS.index(S) else FS[:FS.index(DA) + 1][::-1]      # frontera de la base desde el Daudet hacia el norte
LBDA = LineString(BDA); PUNTA = BDA[2]; PEGA = {}
def a_base(p): q = LBDA.interpolate(LBDA.project(Point(p))); return dist(p, (q.x, q.y))
def pega(k, c):
    j = len(c) - 1
    while j > 0 and a_base(c[j - 1]) < 500: j -= 1
    jp = min(range(len(c)), key=lambda i: dist(c[i], PUNTA))
    cand = [(j, B) for j, B in ((j, min(BDA, key=lambda v: dist(v, c[j]))), (jp, PUNTA)) if dist(c[j], B) < 500 and BDA.index(B) > 0 and j > 0]
    if not cand: PEGA[k] = 'sin cambio'; return c
    j, B = min(cand)
    PEGA[k] = dict(desde_vertice_base=B, vertice_del_trazado_reemplazado=c[j], metros=round(dist(c[j], B), 1), km_de_trazado_reemplazados=round(G.geometry_length(LineString(c[j:])) / 1000, 2),
                   km_de_frontera_base=round(G.geometry_length(LineString(BDA[:BDA.index(B) + 1])) / 1000, 2))
    return c[:j] + BDA[:BDA.index(B) + 1][::-1]
CAD = {k: pega(k, c) for k, c in CAD.items()}

# lado oeste (chileno) de cada cadena: frontera de la base hasta el inicio de la cadena + cadena + cierre lejano por el oeste
def oeste(c):
    cola = FN[FN.index(LDN) - 60:FN.index(c[0]) + 1]                    # mismo arranque para todas, así las diferencias entre lados oeste son solo locales
    return caras([LineString(cola), LineString(c), LineString([DA, (DA[0], -52), (-76, -52), (-76, -48), cola[0]])])
OESTE = {k: oeste(c) for k, c in CAD.items()}
for k, w in OESTE.items(): assert w.contains(Point(-73.7, -49.6)) and not w.contains(Point(-72.85, -49.6)) and w.contains(Point(-73.5, -50.9)), k

# ---------- versiones ----------
VENT = box(-74.6, -51.3, -72.3, -48.6)
BORDES = [BASE[k].boundary.intersection(VENT) for k in ('CHL', 'ARG', 'SPI')]
def local(*cads):
    """Todo lo que queda encerrado entre las cadenas y los bordes de los polígonos de la base (incluye el polígono indeterminado de NE)."""
    return caras(BORDES + [LineString(CAD[c]) for c in cads])
VERS = {   # versión -> (cadena que limita a Chile, cadena que limita a Argentina, mapa de Commons)
    'acuerdo_1998': ('acuerdo_1998_B_argentina', 'acuerdo_1998_B_chilena', 'Límite … según el Acuerdo de 1998 (en uso en la cartografía oficial chilena actual).svg; Southern Patagonian Ice Field border.svg'),
    'acuerdo_1998_seccion_B_chilena': ('acuerdo_1998_B_chilena', 'acuerdo_1998_B_chilena', 'sin mapa propio: Acuerdo de 1998 con la Sección B pendiente entera para Chile (posición chilena posterior a 1998)'),
    'acuerdo_1998_seccion_B_argentina': ('acuerdo_1998_B_argentina', 'acuerdo_1998_B_argentina', 'sin mapa propio: Acuerdo de 1998 con la Sección B pendiente entera para Argentina (posición argentina posterior a 1998)'),
    'cartografia_argentina': ('argentina', 'argentina', 'Límite … según la cartografía oficial argentina.svg'),
    'cartografia_chilena_1994_1998': ('chile_1994_1998', 'chile_1994_1998', 'Límite … según la cartografía oficial chilena 1994-1998.svg'),
    'cartografia_chilena_anterior_1994': ('chile_pre1994', 'chile_pre1994', 'Límite … según la cartografía oficial chilena anterior a 1994.svg'),
    'cartografia_chilena_laguna_en_disputa': ('chile_1994_1998', 'chile_pre1994', 'sin mapa propio: posición chilena en el Campo de Hielo Sur con la Laguna del Desierto en disputa (antes del laudo de 1994)'),
    'poligonal_1991_laguna_en_disputa': ('poligonal_1991', 'poligonal_1991_con_laguna', 'sin mapa propio: poligonal de 1991 con la Laguna del Desierto en disputa'),
    'limite_1898_laguna_en_disputa': ('limite_1898', 'limite_1898_con_laguna', 'sin mapa propio: límite de 1898 con la Laguna del Desierto en disputa'),
    'poligonal_1991': ('poligonal_1991', 'poligonal_1991', 'Límite … según la propuesta poligonal de 1991.svg'),
    'limite_1898': ('limite_1898', 'limite_1898', 'Límite histórico … de 1898 en base a los hitos acordados descritos por el perito Moreno en sus memorias.svg'),
}
# El límite Aysén-Magallanes de la base termina en la frontera de la base apuntando al Fitz Roy (su prolongación recta pasa a unos 400 m de la cumbre).
# Donde Chile gana terreno al este de ese punto, el límite regional se prolonga en línea recta hasta la cumbre del Fitz Roy.
FIN_REG = tuple(next(f for f in carga(NE / 'chl_arg_per_bol_10m_lineas_regionales.geojson') if (f['properties']['NAME'] or '').startswith('Aisén del General Carlos Ibáñez del Campo - Magallanes'))['geometry']['coordinates'][-1])
e = 1e-6; CORTE = LineString([(FIN_REG[0] - e * (CUMBRE[0] - FIN_REG[0]), FIN_REG[1] - e * (CUMBRE[1] - FIN_REG[1])), CUMBRE])    # arranca 0,01 m antes para cortar el borde con seguridad
def partes(g): return [p for p in getattr(g, 'geoms', [g]) if not p.is_empty and p.geom_type == 'Polygon']
def sin_espigas(g, zona):
    """Quita las idas y vueltas de ancho cero (A, B, A) que la unión deja donde un límite cruza un segmento de la frontera de la base. Solo toca polígonos de la zona."""
    def anillo(c):
        c = list(c)[:-1]; i = 0
        while len(c) > 3 and i < len(c):
            a, b = c[i - 1], c[(i + 1) % len(c)]
            if abs(a[0] - b[0]) < 1e-7 and abs(a[1] - b[1]) < 1e-7:      # 1e-7 grados ~ 1 cm
                for j in sorted((i, (i + 1) % len(c)), reverse=True): del c[j]
                i = max(i - 2, 0)
            else: i += 1
        return c + c[:1]
    return unary_union([Polygon(anillo(p.exterior.coords), [anillo(r.coords) for r in p.interiors]) if p.intersects(zona) else p for p in partes(g)])
def delta(nuevo, viejo): return round(km2(nuevo.difference(viejo)) - km2(viejo.difference(nuevo)), 2)
TOL = 2e-9                                                           # grados², unos 16 m²: la base ya trae astillas de ese orden entre países y regiones
RES = dict(ajustes_laguna_del_desierto=AJ, laguna_del_desierto_km2=round(km2(Z_LDD), 2), versiones={}, criterio_regiones=
           'El límite Aysén-Magallanes de la base se prolonga en línea recta desde su extremo en la frontera de la base hasta la cumbre del Fitz Roy; cada trozo que gana Chile va a la región chilena con la que más contacto tiene.',
           prolongacion_limite_regional=dict(desde=FIN_REG, hasta=CUMBRE, largo_km=round(dist(FIN_REG, CUMBRE) / 1000, 2)))
GEO = {}
for v, (cw, ce, commons) in VERS.items():
    LOC = local(cw, ce); lado_chl = LOC.intersection(OESTE[cw]); lado_arg = LOC.difference(OESTE[ce]).difference(lado_chl);   # donde las dos líneas se cruzan (astillas), manda la chilena
    pend = unary_union([p for p in partes(LOC.difference(lado_chl).difference(lado_arg)) if p.area > 1e-13])
    g = {'CHL': unary_union([BASE['CHL'].difference(LOC), lado_chl]), 'ARG': unary_union([BASE['ARG'].difference(LOC), lado_arg]),
         'AR-Z': unary_union([BASE['AR-Z'].difference(LOC), lado_arg])}
    zona_v = box(*LOC.buffer(1e-6).bounds); chl_v = g['CHL'].intersection(zona_v)
    g['AR-Z'] = unary_union([p for p in partes(g['AR-Z']) if p.area > 1e-9])   # la base trae astillas de Santa Cruz (unos 80 m²) al oeste de la frontera: sueltas dentro de Chile, se descartan y pasan a la región chilena vecina
    gan = {'CL-MA': [], 'CL-AI': []}
    for p in [q for p0 in partes(chl_v.difference(unary_union([BASE['CL-MA'], BASE['CL-AI']]))) for q in partes(split(p0, CORTE))]:
        if p.area < 1e-13: continue
        gan[max(gan, key=lambda r: p.buffer(1e-5).intersection(BASE[r]).area)].append(p)
    for r in gan: g[r] = unary_union([BASE[r].difference(LOC), BASE[r].intersection(lado_chl)] + gan[r])
    g = {k: sin_espigas(x, zona_v) for k, x in g.items()}             # fuera las líneas sueltas que deja una intersección de bordes que solo se tocan
    # comprobaciones
    for k, x in g.items(): assert x.is_valid and not x.is_empty and x.geom_type in ('Polygon', 'MultiPolygon'), (v, k, x.geom_type)
    chk = dict(solape_CHL_ARG=g['CHL'].intersection(g['ARG']).area - BASE['CHL'].intersection(BASE['ARG']).area, solape_pendiente=pend.intersection(unary_union([g['CHL'], g['ARG']])).area,
               solape_regiones=sum(g[a].intersection(g[b]).area - BASE[a].intersection(BASE[b]).area for a, b in itertools.combinations(('CL-MA', 'CL-AI', 'AR-Z'), 2)),
               paises_cobertura=unary_union([g['CHL'], g['ARG'], pend]).symmetric_difference(unary_union([BASE['CHL'], BASE['ARG'], BASE['SPI']])).area,
               regiones_vs_paises=abs(g['CL-MA'].intersection(LOC).area + g['CL-AI'].intersection(LOC).area - g['CHL'].intersection(LOC).area) + abs(g['AR-Z'].intersection(LOC).area - g['ARG'].intersection(LOC).area))
    assert all(abs(x) < TOL for x in chk.values()), (v, chk)
    caja = box(*LOC.buffer(1e-6).bounds)                              # fuera de la zona tocada, los vértices son los de la base
    for k in g:
        a, b = set(c for p in partes(g[k]) for c in p.exterior.coords), set(c for p in partes(BASE[k]) for c in p.exterior.coords)
        assert all(caja.contains(Point(c)) for c in a ^ b), (v, k)
    feats = [dict(type='Feature', geometry=mapping(g[k]), properties=dict(version=v, nivel='pais' if len(k) == 3 else 'region', codigo=k, nombre=NOMBRE[k],
                  km2=round(km2(g[k]), 1), km2_respecto_base=delta(g[k], BASE[k]))) for k in ('CHL', 'ARG', 'CL-MA', 'CL-AI', 'AR-Z')]
    if pend.area > 1e-12: feats.append(dict(type='Feature', geometry=mapping(pend), properties=dict(version=v, nivel='pendiente', codigo='SPI', nombre='Laguna del Desierto en disputa (hasta el laudo de 1994)' if 'laguna' in v else 'Sección B pendiente (Acuerdo de 1998)', km2=round(km2(pend), 2))))
    escribe(OUT / 'versiones' / f'{v}.geojson', feats); GEO[v] = (g, pend)
    RES['versiones'][v] = dict(mapa_commons=commons, limite_chile=cw, limite_argentina=ce, km2_respecto_base={NOMBRE[k]: delta(g[k], BASE[k]) for k in g}, pendiente_km2=round(km2(pend), 2),
                               ganancias_chilenas_asignadas={r: round(sum(km2(p) for p in ps), 2) for r, ps in gan.items()}, comprobaciones_grados2=chk)
RES['base'] = dict(indeterminado_NE_km2=round(km2(BASE['SPI']), 2), nota='En la base, el polígono indeterminado no pertenece a ningún país ni región; por eso las versiones sin zona pendiente suman más que la base.')

# ---------- límites por versión y diferencias entre pares ----------
escribe(OUT / 'chs_limites_por_version.geojson', [dict(type='Feature', geometry=mapping(LineString(c)), properties=dict(id=k, descripcion=DESC[k], desde=list(c[0]), hasta=list(c[-1]),
        largo_km=round(G.geometry_length(LineString(c)) / 1000, 2))) for k, c in CAD.items()])
dif, MAT = [], {a: {} for a in CAD}
for a, b in itertools.permutations(CAD, 2):
    d = OESTE[a].difference(OESTE[b]); d = unary_union([p for p in partes(d) if p.area > 1e-12]); MAT[a][b] = round(km2(d), 2)
    if MAT[a][b] > 0: dif.append(dict(type='Feature', geometry=mapping(d), properties=dict(chileno_segun=a, argentino_segun=b, km2=MAT[a][b],
                                      nombre=f'Chileno según «{a}» y argentino según «{b}»')))
escribe(OUT / 'chs_diferencias_entre_versiones.geojson', dif)
for a, b in itertools.combinations(CAD, 2):                           # las dos mitades de cada par no se pisan
    assert OESTE[a].difference(OESTE[b]).intersection(OESTE[b].difference(OESTE[a])).area < 1e-13
RES['tramo_final_pegado_a_la_base'] = PEGA
# ---------- comparaciones: el área completa entre dos líneas (las dos mitades del par juntas) ----------
CHS = ['argentina', 'limite_1898', 'chile_1994_1998', 'poligonal_1991', 'acuerdo_1998_B_chilena', 'acuerdo_1998_B_argentina']       # líneas sin la Laguna del Desierto
PARES = list(itertools.combinations(CHS, 2)) + [('argentina', k) for k in ('chile_pre1994', 'limite_1898_con_laguna', 'poligonal_1991_con_laguna')]
COMPAR = []
for a, b in PARES:
    ab, ba = (unary_union([p for p in partes(OESTE[x].difference(OESTE[y])) if p.area > 1e-12]) for x, y in ((a, b), (b, a)))
    COMPAR.append(dict(type='Feature', geometry=mapping(unary_union([ab, ba])), properties=dict(id=f'{a}__vs__{b}', linea_1=a, linea_2=b, nombre=f'Área entre «{DESC[a]}» y «{DESC[b]}»',
                       incluye_laguna_del_desierto=b in PARES[-3][1] + PARES[-2][1] + PARES[-1][1] and b != 'argentina' and (b.endswith('laguna') or b == 'chile_pre1994'),
                       km2=round(km2(ab) + km2(ba), 2), km2_chileno_segun_linea_1=round(km2(ab), 2), km2_chileno_segun_linea_2=round(km2(ba), 2))))
escribe(OUT / 'chs_comparaciones.geojson', COMPAR); (OUT / 'comparaciones').mkdir(exist_ok=True)
for f in COMPAR: escribe(OUT / 'comparaciones' / (f['properties']['id'] + '.geojson'), [f])      # la misma área, un archivo por par
RES['comparaciones_km2'] = {f['properties']['id']: f['properties']['km2'] for f in COMPAR}
RES['diferencias_km2'] = dict(lectura='fila = límite según el cual es chileno; columna = límite según el cual es argentino', matriz=MAT)
json.dump(RES, open(COMP / 'resumen_versiones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- imagen ----------
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, axs = plt.subplots(1, len(VERS), figsize=(5 * len(VERS), 14)); x0, x1, y0, y1 = -73.75, -72.6, -50.87, -48.85
CORTO = {'Chile': 'Chile', 'Argentina': 'Argentina', NOMBRE['CL-MA']: 'Magallanes', NOMBRE['CL-AI']: 'Aysén', NOMBRE['AR-Z']: 'Santa Cruz'}
COL = {'CL-MA': '#e9a3a3', 'CL-AI': '#f3cfa0', 'AR-Z': '#a9c3e8'}
for ax, (v, (g, pend)) in zip(axs, GEO.items()):
    for k, c in COL.items():
        for p in partes(g[k].intersection(box(x0, y0, x1, y1))): ax.fill(*p.exterior.xy, color=c, zorder=0)
    for p in partes(pend): ax.fill(*p.exterior.xy, color='#888', zorder=1)
    for k in ('CHL', 'ARG'):
        for p in partes(g[k].intersection(box(x0, y0, x1, y1))): ax.plot(*p.exterior.xy, color='k', lw=1.3, zorder=3)
    d = RES['versiones'][v]['km2_respecto_base']
    ax.set_title(v + '\n' + '\n'.join(f'{CORTO[n]}: {x:+.1f} km²' for n, x in d.items()) + (f"\npendiente: {RES['versiones'][v]['pendiente_km2']} km²" if pend.area > 1e-12 else ''), fontsize=11)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect(1.54); ax.set_xticks([]); ax.set_yticks([])
fig.suptitle('Versiones del límite: Magallanes (rosado), Aysén (naranjo), Santa Cruz (celeste), pendiente (gris). Cifras: km² respecto de la base', y=.995, fontsize=14)
fig.tight_layout(rect=(0, 0, 1, .93)); fig.savefig(COMP / 'versiones.png', dpi=70)

fig, axs = plt.subplots(3, 6, figsize=(30, 30)); y0 = -50.87
for ax, f in zip(axs.flat, COMPAR):
    pr = f['properties']; y1 = -48.85 if pr['incluye_laguna_del_desierto'] else -49.15
    for p in partes(shape(f['geometry'])): ax.fill(*p.exterior.xy, color='#c33', zorder=1)
    for k, c in ((pr['linea_1'], 'k'), (pr['linea_2'], 'b')): ax.plot(*zip(*CAD[k]), color=c, lw=1, zorder=2, label=k)
    ax.set_title(f"{pr['linea_1']}\nvs {pr['linea_2']}\n{pr['km2']} km²", fontsize=13); ax.legend(fontsize=9, loc='lower left')
    ax.set_xlim(x0, x1); ax.set_ylim(y0, -48.85); ax.set_aspect(1.54); ax.set_xticks([]); ax.set_yticks([])
fig.tight_layout(); fig.savefig(COMP / 'comparaciones.png', dpi=50)

print('Laguna del Desierto km2', RES['laguna_del_desierto_km2'], AJ)
for v, r in RES['versiones'].items(): print(v, r['km2_respecto_base'], 'pend', r['pendiente_km2'], r['ganancias_chilenas_asignadas'], {k: f'{x:.1e}' for k, x in r['comprobaciones_grados2'].items()})
print('matriz', json.dumps(MAT))
for k, x in PEGA.items(): print('pega', k, x)
