# [Vol.10] MAHIOLE — vídeo web (v3: abre con los grabados del viaje de Cook (canoa, heiau con anotaciones); el casco
# con anotaciones y cadena de ampliación sobre la cestería; el ave mamo con cifra que cuenta; retrato del jefe con
# trazo sobre la cresta; clip de canoa (1924) y los regalos de Kalaniʻōpuʻu; página oscura y la muerte de Cook;
# diagrama de línea del viaje del casco hasta 2020 + clip de 1916; conclusión)
import sys, os, math
sys.path.insert(0, os.path.expanduser('~/Desktop/paraphernalia/Claude outputs/videos_web/_motor'))
from motor import *
from diag import *
from recursos import *

V = Video(10, 'MAHIOLE', 'Mahiole')
F = V.F
V.images_credit = ['IMAGES: J. WEBBER, COOK’S THIRD VOYAGE, LONDON 1784 (WELLCOME COLLECTION), BISHOP MUSEUM (1899, CC0),',
                   'J. G. KEULEMANS (1893) · FILMS: HAWAIIAN ISLANDS, FORD, 1924 (PD) · HAWAII, H. HOWE, 1916 (CC0)']
COOK = 'AFTER J. WEBBER · COOK’S VOYAGE, LONDON, 1784 · WELLCOME COLLECTION'


# 01 · la llegada
def s_llegada(c):
    L = c.L
    foto(c, F('canoe_masks'), L[1] - 0.1, maxw=1000, cap='A CANOE OF THE SANDWICH ISLANDS, THE ROWERS MASKED · ' + COOK, ann=[
        {'lab': (W / 2, 200), 'txt': 'JANUARY 1778', 'st': 'bar', 'al': 'c', 't': 0.6}])
    foto(c, F('morai_kauai'), c.T, maxw=980, cap='A HEIAU AT WAIMEA, KAUAʻI, JANUARY 1778 · ' + COOK, ann=[
        {'p': (0.55, 0.30), 'to': (1080, 200), 'txt': 'ORACLE TOWER', 'st': 'bar', 't': 0.4},
        {'p': (0.12, 0.60), 'to': (200, 960), 'txt': 'THATCHED HOUSE', 'st': 'g', 't': 0.9}])


V.sec('llegada', [('In January seventeen seventy-eight, Captain James Cook and his crew',
                   'In January 1778, Captain James Cook and his crew'),
                  'became the first Europeans known to reach the Hawaiian Islands.'],
      s_llegada, fig='[ARCHIVE]', title='JANUARY 1778', min_dur=8.0)


# 02 · el casco: anotaciones, la cestería debajo
def s_casco(c):
    L = c.L
    foto(c, F('kaumualii_helmet'), L[1] - 0.1, maxh=820, cap='MAHIOLE OF KAUMUALIʻI, KING OF KAUAʻI · W. T. BRIGHAM, BISHOP MUSEUM MEMOIRS, 1899 · PD', ann=[
        {'p': (0.55, 0.10), 'to': (1080, 200), 'txt': 'THE CREST', 'st': 'bar', 't': 0.4},
        {'p': (0.30, 0.45), 'to': (200, 400), 'txt': 'RED FEATHERS', 'st': 'bar', 't': 0.9},
        {'p': (0.45, 0.78), 'to': (200, 900), 'txt': 'YELLOW BORDER', 'st': 'bar', 't': 1.4}])
    cadena(c, F('bishop_helmet'), [(0.30, 0.40, 0.70, 0.80)], c.T, times=[c.used, c.used + 0.8], big=(600, 600),
           cap='A MAHIOLE WITH ITS FEATHERS WORN AWAY · BISHOP MUSEUM, HONOLULU · HIART, CC0')
    c.labp(L[1] + 1.0, None, 1090, 1000, 'WOVEN AERIAL ROOTS', 'bar', 'r')


V.sec('casco', ['Among the gifts were feathered helmets, called mahiole, worn by the chiefs.',
                'Under the feathers is a basket, woven from the aerial roots of a forest vine.'],
      s_casco, fig='[OBJECT 01]', title='MAHIOLE')


# 03 · las aves: el mamo, la cifra
def s_aves(c):
    L = c.L
    foto(c, F('mamo_plate'), c.T, maxh=820, cap='HAWAIʻI MAMO · J. G. KEULEMANS, THE AVIFAUNA OF LAYSAN, LONDON, 1893 · PD', ann=[
        {'p': (0.66, 0.34), 'to': (1080, 260), 'txt': 'A FEW YELLOW FEATHERS', 'st': 'bar', 't': 0.5},
        {'p': (0.35, 0.60), 'to': (200, 700), 'txt': 'THE REST: BLACK', 'st': 'g', 't': 1.1}])
    cuenta(c, L[1] + 0.3, None, 200, 200, 0, 20000, fmt='{:,} BIRDS', st='bar', al='l', secs=1.4, steps=14)
    c.labp(L[1] + 1.8, None, 200, 234, 'FOR ONE ROYAL CLOAK', 'g', 'l')


V.sec('aves', ['The yellow came from black forest birds that carried only a few yellow feathers each.',
               'One royal cloak needed the feathers of about twenty thousand birds.'],
      s_aves, fig='[FIG. 01]', title='TWENTY THOUSAND BIRDS', min_dur=8.4)


# 04 · el casco puesto: retrato con trazo
def s_retrato(c):
    foto(c, F('kanaina_helmet'), c.T, maxh=820, cap='A MAN OF THE SANDWICH ISLANDS, WITH HIS HELMET, 1779 · ' + COOK, ann=[
        {'trace': [(0.22, 0.42), (0.26, 0.20), (0.40, 0.08), (0.56, 0.06), (0.68, 0.14), (0.72, 0.34)], 't': 0.4, 'd': 1.2, 'w': 2},
        {'p': (0.50, 0.08), 'to': (1080, 200), 'txt': 'WORN, 1779', 'st': 'bar', 't': 1.6}])


V.sec('retrato', ['The expedition\'s artist drew one: red and yellow, readable from far away.'],
      s_retrato, fig='[ARCHIVE]', title='WORN', min_dur=5.0)


# 05 · el regalo
def s_regalo(c):
    L = c.L
    clip(c, 'hawaiian_islands_ford_1924', 339.0, c.used + 2.6, maxw=640, maxh=440, crop=(0.0, 0.0, 1.0, 0.80),
         cap='AN OUTRIGGER CANOE AT THE SHORE · THE HAWAIIAN ISLANDS, FORD MOTOR CO., 1924 · PD')
    t0 = c.used
    foto(c, F('tereoboo_presents'), c.T, maxw=1040, cap='KALANIʻŌPUʻU BRINGING PRESENTS TO CAPTAIN COOK, 26 JAN. 1779 · ' + COOK, ann=[
        {'p': (0.35, 0.62), 'to': (200, 220), 'txt': 'FEATHER CLOAKS', 'st': 'bar', 't': 0.5},
        {'lab': (W / 2, 960), 'txt': 'HIS OWN CLOAK AND HELMET, PUT ON COOK', 'st': 'bar', 'al': 'c', 't': max(1.0, L[1] - t0)}])


V.sec('regalo', [('On the twenty-sixth of January, seventeen seventy-nine, the king Kalaniʻōpuʻu came out by canoe,',
                  'On 26 January 1779, the king Kalaniʻōpuʻu came out by canoe,'),
                 'and placed his own feather cloak and helmet on Cook.'],
      s_regalo, fig='[ARCHIVE]', title='THE GIFT', min_dur=8.4)


# 06 · la muerte
def s_muerte(c):
    L = c.L
    c.until(oscuro(), c.used + 0.3, key=True)
    c.labp(0.3, None, W / 2, H / 2, '14 FEBRUARY 1779', 'bar', 'c')
    c.until(oscuro(), c.used + 1.6)
    foto(c, F('death_cook'), c.T, maxw=1020, dark=True, cap='THE DEATH OF CAPTAIN COOK · AFTER J. WEBBER, 1784 · WELLCOME COLLECTION', ann=[
        {'lab': (W / 2, 960), 'txt': 'A LATER RECONSTRUCTION, NOT AN EYEWITNESS VIEW', 'st': 'g', 'al': 'c', 't': 0.8}])


V.sec('muerte', [('Three weeks later, Cook was killed on the shore of the same bay,',
                  'Three weeks later, Cook was killed on the shore of the same bay,'),
                 'in a fight with the people who had welcomed him.'],
      s_muerte, fig='[PAUSE]', title='KEALAKEKUA BAY')


# 07 · el viaje del casco: diagrama de línea
STOPS = [(170, 'HAWAIʻI', '1779'), (470, 'LONDON', '1819'), (790, 'NEW ZEALAND', '1912'), (1110, 'HAWAIʻI', '2020')]
YV = H / 2 + 60


def viaje(n, p=1.0):
    cv = Canvas()
    for k in range(n):
        x, _, _ = STOPS[k]
        cv.dot((x, YV), 7)
        if k > 0:
            x0 = STOPS[k - 1][0]
            q = p if k == n - 1 else 1.0
            pts = bezier((x0, YV), (x, YV), ((x0 + x) / 2, YV - 160), 60)
            m = max(2, int(len(pts) * q))
            for a, b in zip(pts[:m - 1], pts[1:m]):
                cv.line(a, b, 1.5, WH if k < 3 else WH)
    return cv.out()


def s_viaje(c):
    L = c.L
    clip(c, 'hawaii_paradise_howe_1916', 241.0, c.used + 2.6, maxw=560, maxh=460, crop=(0.16, 0.04, 0.85, 0.95), gray=True,
         cap='A FISHERMAN CASTS HIS NET · HAWAII, THE PARADISE OF THE PACIFIC, H. HOWE, 1916 · CC0')
    c.until(viaje(1), c.used + 0.3, key=True)
    c.labp(c.used - 0.3, None, STOPS[0][0], YV + 30, STOPS[0][1], '', 'c')
    c.labp(c.used - 0.3, None, STOPS[0][0], YV + 60, STOPS[0][2], 'g', 'c')
    for k in range(1, 4):
        if k == 3:
            c.until(viaje(3), max(c.used, L[1] - 0.2))
        c.anim(lambda p, k=k: viaje(k + 1, p), 0.7)
        x, name, yr = STOPS[k]
        c.labp(c.used, None, x, YV + 30, name, 'bar' if k == 3 else '', 'c')
        c.labp(c.used, None, x, YV + 60, yr, 'g', 'c')
    c.labp(c.used + 0.4, None, W / 2, 260, 'THE KING’S CLOAK AND HELMET, HOME FOR GOOD', 'bar', 'c')
    c.hold(viaje(4))


V.sec('viaje', ['The king\'s cloak and helmet travelled to London, and then to New Zealand.',
                ('In twenty twenty, they went home to Hawaiʻi, for good.',
                 'In 2020, they went home to Hawaiʻi, for good.')],
      s_viaje, fig='[DIAGRAM NO. 1]', title='THE WAY HOME', min_dur=9.0)


# 08 · la pieza
LAY = piece_layers_ilu(os.path.join(ILU, '10_MAHIOLE'))


def s_pieza(c):
    render_piece(c, LAY)
    c.lab(c.L[0] + 0.3, None, 0.02, 0.86, 'A LOGO MADE OF FEATHERS.', 'bar', 'l')
    c.lab(c.L[1], None, 0.02, 0.90, 'NOT MADE TO BE READ AT FIRST SIGHT.', 'bar', 'l')


V.sec('pieza', ['A mahiole is a logo made of feathers.',
                'Some designs are not made to be understood at first sight.'],
      s_pieza, fig='[VOL. 10]', title='MAHIOLE', min_dur=8.0, tail=1.4)

# 06/12: fotos ya descargadas y sin usar → ráfaga anotada muda antes de la pieza
anexo(V, ['berlin_helmet', 'bm_helmet', 'chiefs_1923', 'dancer', 'feather_lei', 'kealakekua', 'man_mask', 'moho_ledger', 'objects_1784', ], per=0.7)

if __name__ == '__main__':
    V.build(only_voice='voz' in sys.argv)
