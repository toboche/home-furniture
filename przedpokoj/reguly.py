"""Reguły przedpokoju dla wspólnego pipeline'u (wspolne/pipeline/run.py przedpokoj).
Moduły (korpusy osobno, łatwiejszy montaż): SZ szezlong, NS szafka nad szezlongiem, PW pawlacz,
SD szafa wysoka dół (z komorą robota MOVA Mobius 60 na wysuwanej tacy u dołu), SG szafa wysoka góra.
Fronty zewnętrzne F1–F6 bez uchwytów (okleina laserowa 1,0 mm, TIP-ON; na F4 zawiasy Blum 155° zero-uskoku 70T7590.TL
+ ogr. 110° z 2. zawiasem przesuniętym nad SDP-2 na y = 1167 -> zero listew dystansowych!).
Szuflady wewnętrzne S1/S2 w SD: pełnoszerokościowa konstrukcja 3-ścienna (bez podwójnego czoła C-1!), w której fronty
F7 i F8 (ABS 0,8 mm) są bezpośrednio przednią ścianką szuflady; otwieranie TIP-ON BLUMOTION + szczelina 22 mm na palce.
Wszystkie widoczne boki korpusów oraz skrzynki szuflad łączone na Häfele Minifix 15 + kołki Ø8 × 30 -> 0 widocznych konfirmatów."""
import math
import os
from formatki import F
import model as M

# warstwy modelu z formatkami (Fronty włączone dla nawiertów CNC w bezpośrednich frontach F7 i F8; F1–F6 pomijane niżej)
WARSTWY_FORMATEK = ['Ścianki boczne', 'Ścianki tylne', 'Półki', 'Skrzynki szuflad', 'Fronty']
FRONTY_ZEWN = ('F1', 'F2', 'F3', 'F4', 'F5', 'F6')

# korpusy i fronty 18 mm; skrzynki szuflad 16 mm (MOVENTO: bok najwyżej 16) -> wyniki/formatki_16mm.csv
GRUBOSCI = (18, 16)

# widoczne z zewnątrz boki korpusów łączone na mimośrody Minifix 15 + kołki Ø8 × 30 (bez otworów przelotowych)
BOKI_CZYSTE = ('SZBL', 'NSB-1', 'PWB-1', 'SDBL')
MF_ODL = 24       # trzpień mimośrodu Häfele B24: środek obudowy Ø15 w odległości 24 mm od krawędzi styku
MF_GL_18 = 14     # głębokość gniazda obudowy Ø15 w płycie 18 mm (Häfele: 13,5 ± 0,5)
MF_GL_16 = 13     # głębokość gniazda obudowy Ø15 (model 12,5 mm do płyty 16) w płycie 16 mm (Häfele: 12,5 +0,5/-0)


def modul_of(it):
    """moduł (korpus) formatki; bezpośrednie fronty szuflad F7 i F8 należą do modułów S1 i S2"""
    n = it['n']
    if n.startswith('F7:'):
        return 'S1'
    if n.startswith('F8:'):
        return 'S2'
    return n[:2]


def pomijaj_czesc(p):
    """fronty zewnętrzne F1–F6 mają okleinę laserową 1,0 mm (szablony zawiasów / bez Wręgowania w kalkulatorze)"""
    return p['code'] in FRONTY_ZEWN


def pomijaj_polaczenie(face, edge):
    """bez konfirmatów:
    - fronty zewnętrzne F1–F6 oraz bezpośrednie fronty szuflad F7 i F8 (Minifix 15 + kołki);
    - widoczne boki korpusów SZBL, NSB-1, PWB-1 (od D2) oraz SDBL (ściana nad szezlongiem): Minifix 15 + kołki;
    - styk SZD → SZT nad otwartą wnęką na buty: kołki Ø8 × 30 od góry SZD (sufit wnęki na buty w 100% gładki);
    - wszystkie skrzynki szuflad SS, S1, S2 (płyta 16 mm): Minifix 15 + kołki"""
    if face in FRONTY_ZEWN or edge in FRONTY_ZEWN or face in ('F7', 'F8') or edge in ('F7', 'F8'):
        return True
    if face in BOKI_CZYSTE:
        return True
    if (face, edge) == ('SZD', 'SZT'):
        return True
    if face[:2] in ('SS', 'S1', 'S2'):
        return True
    return False


def rozstaw(face, edge, domyslny):
    return domyslny


def _zaokr(v):
    return math.floor(v + 0.5)


def punkty(face, edge, zakres, pts):
    """pozycje konfirmatów zaokrąglone do pełnych mm (wymóg kalkulatora centrum.meble.pl)"""
    return [_zaokr(p) for p in pts]


def _pilot(P, loc, code, side, pos, d, depth, partner):
    p = P[code]
    p['holes'].append(dict(kind='FACE', side=side, u=loc(p, p['u'], pos[p['u']]), v=loc(p, p['v'], pos[p['v']]),
                           d=d, depth=depth, partner=partner, axis_n='-', pin=False, pilot=True))


def _face_blind(q, loc, side, pos, d, depth, partner, opis):
    q['holes'].append(dict(kind='FACE', side=side, u=loc(q, q['u'], pos[q['u']]), v=loc(q, q['v'], pos[q['v']]),
                           d=d, depth=depth, partner=partner, axis_n='-', pin=True, opis=opis))


def _edge_hole(q, loc, n_ax, n_val, along_ax, along_val, d, depth, partner, opis, do_obudowy=False):
    eu = (q['u'] == n_ax)
    ec = loc(q, n_ax, n_val)
    L = q['DL'] if eu else q['SZ']
    h = dict(kind='EDGE', n_axis_is_u=eu, edge_coord=ec, along=loc(q, along_ax, along_val), depth=depth, d=d,
             partner=partner, into=(-1 if ec >= L - 0.01 else 1), opis=opis)
    if do_obudowy:
        h['do_obudowy'] = True
    q['holes'].append(h)


def _minifix_bok_x(P, loc, bok_code, q_code, q_side, along_ax, mf_pts, kolki_pts, mf_depth=MF_GL_18):
    """łączy pionowy bok (t == 'x') z płytą q za pomocą mimośrodów Minifix 15 (B24) i kołków Ø8 × 30"""
    bok = P[bok_code]
    q = P[q_code]
    lewy = abs(bok['hi']['x'] - q['lo']['x']) < 0.01
    bok_side = 'A' if lewy else 'B'
    x_styk = bok['hi']['x'] if lewy else bok['lo']['x']
    x_mf = x_styk + (MF_ODL if lewy else -MF_ODL)
    mid_ax = 'y' if along_ax == 'z' else 'z'
    mid_val = (q['lo'][mid_ax] + q['hi'][mid_ax]) / 2
    for a in mf_pts:
        _face_blind(q, loc, q_side, {'x': x_mf, along_ax: a}, 15, mf_depth, bok_code,
                    'Otwór Ø15 x %d pod obudowę mimośrodu' % mf_depth)
        _edge_hole(q, loc, 'x', x_styk, along_ax, a, 8, MF_ODL + 9, bok_code,
                   'Otwór Ø8 x 33 pod trzpień mimośrodu', do_obudowy=True)
        _face_blind(bok, loc, bok_side, {mid_ax: mid_val, along_ax: a}, 5, 11, q_code,
                    'Otwór Ø5 x 11 pod trzpień mimośrodu (do %s)' % q_code)
    for a in kolki_pts:
        _edge_hole(q, loc, 'x', x_styk, along_ax, a, 8, 22, bok_code, 'Otwór Ø8 x 22 pod kołek')
        _face_blind(bok, loc, bok_side, {mid_ax: mid_val, along_ax: a}, 8, 10, q_code,
                    'Otwór Ø8 x 10 pod kołek (do %s)' % q_code)


def _minifix_front_z(P, loc, fr_code, q_code, q_side, along_ax, mf_pts, kolki_pts, mf_depth=MF_GL_16):
    """łączy bezpośredni front szuflady F7/F8 (t == 'z', lico B = -z) z przednim czołem boku lub dna skrzynki (q)"""
    fr = P[fr_code]
    q = P[q_code]
    z_styk = fr['lo']['z']
    z_mf = z_styk - MF_ODL
    mid_ax = 'x' if along_ax == 'y' else 'y'
    mid_val = (q['lo'][mid_ax] + q['hi'][mid_ax]) / 2
    for a in mf_pts:
        _face_blind(q, loc, q_side, {'z': z_mf, along_ax: a}, 15, mf_depth, fr_code,
                    'Otwór Ø15 x %d pod obudowę mimośrodu' % mf_depth)
        _edge_hole(q, loc, 'z', z_styk, along_ax, a, 8, MF_ODL + 9, fr_code,
                   'Otwór Ø8 x 33 pod trzpień mimośrodu', do_obudowy=True)
        _face_blind(fr, loc, 'B', {mid_ax: mid_val, along_ax: a}, 5, 11, q_code,
                    'Otwór Ø5 x 11 pod trzpień mimośrodu (do %s)' % q_code)
    for a in kolki_pts:
        _edge_hole(q, loc, 'z', z_styk, along_ax, a, 8, 22, fr_code, 'Otwór Ø8 x 22 pod kołek')
        _face_blind(fr, loc, 'B', {mid_ax: mid_val, along_ax: a}, 8, 10, q_code,
                    'Otwór Ø8 x 10 pod kołek (do %s)' % q_code)


def _kolki_dno_pion(P, loc, dno_code, pion_code, xs):
    """kołki pionowe Ø8 × 30 między górnym licem dna (A = +y, schowane pod płytą stojącą) a dolnym czołem płyty pionowej"""
    dno = P[dno_code]
    pion = P[pion_code]
    y_styk = dno['hi']['y']
    z_mid = (pion['lo']['z'] + pion['hi']['z']) / 2
    for x in xs:
        _face_blind(dno, loc, 'A', {'x': x, 'z': z_mid}, 8, 10, pion_code,
                    'Otwór Ø8 x 10 pod kołek (do %s)' % pion_code)
        _edge_hole(pion, loc, 'y', y_styk, 'x', x, 8, 22, dno_code, 'Otwór Ø8 x 22 pod kołek')


def dodatkowe_otwory(P, parts, loc):
    """1) Nawierty środków Ø5 × 5 na wewnętrznym licu SDBL (+x, lico A) pod kratkę wentylacyjną i przepust Ø12.
    2) Niewidoczne złącza mimośrodowe Häfele Minifix 15 + kołki Ø8 × 30 na widocznych bokach korpusów
       (SZBL, NSB-1, PWB-1, SDBL), w szufladzie SS (4-ścienna za F1) oraz w 3-ściennych szufladach S1+F7 i S2+F8."""
    dane = M.wczytaj(os.path.dirname(os.path.abspath(__file__)))
    items = dane['items']
    kr = [i for i in items if i.get('layer') == 'Osprzęt' and i['n'].startswith('Kratka wentylacyjna komory robota')][0]
    prz = [i for i in items if i.get('t') == 'cyl3' and i['n'].startswith('Przepust kablowy Ø12')][0]
    _pilot(P, loc, 'SDBL', 'A', {'y': kr['y'] + kr['h'] / 2, 'z': kr['z'] + kr['d'] / 2},
           5, 5, 'środek wycięcia pod kratkę wentylacyjną komory robota (wycina użytkownik)')
    _pilot(P, loc, 'SDBL', 'A', {'y': prz['py'], 'z': prz['pz']},
           5, 5, 'środek otworu Ø12 pod przewód 230V z szafki NS (wierci użytkownik)')

    # --- Widoczne boki korpusów 18 mm: Minifix 15 (gniazda Ø15 x 14 na niewidocznych licach) + kołki Ø8 x 30 ---
    _minifix_bok_x(P, loc, 'SZBL', 'SZD', 'A', 'z', (68, 396, 723), (232, 560))     # gniazda od góry SZD (pod szufladą SS)
    _minifix_bok_x(P, loc, 'SZBL', 'SZT', 'B', 'y', (235, 372), (304,))             # gniazda z tyłu SZT (od ściany)
    _kolki_dno_pion(P, loc, 'SZD', 'SZT', (1120, 1440))

    _minifix_bok_x(P, loc, 'NSB-1', 'NSD', 'B', 'z', (50,), (22, 78))
    _minifix_bok_x(P, loc, 'NSB-1', 'NSW', 'A', 'z', (50,), (22, 78))

    _minifix_bok_x(P, loc, 'PWB-1', 'PWD', 'A', 'z', (68, 396, 723), (232, 560))
    _minifix_bok_x(P, loc, 'PWB-1', 'PWW', 'A', 'z', (68, 396, 723), (232, 560))
    _minifix_bok_x(P, loc, 'PWB-1', 'PWT', 'B', 'y', (2238, 2582), (2410,))

    _minifix_bok_x(P, loc, 'SDBL', 'SDP-1', 'B', 'z', (86, 405, 723), (245, 564))
    _minifix_bok_x(P, loc, 'SDBL', 'SDP-2', 'B', 'z', (86, 405, 723), (245, 564))
    _minifix_bok_x(P, loc, 'SDBL', 'SDW', 'A', 'z', (68, 396, 723), (232, 560))
    _minifix_bok_x(P, loc, 'SDBL', 'SDT', 'B', 'y', (140, 480, 860, 1450, 2060), (310, 1755))

    # --- Wszystkie 3 szuflady 3-ścienne: SS + F1 (szezlong), S1 + F7 (szafa dół) i S2 + F8 (szafa góra) ---
    # W S1 i S2 fronty F7/F8 mają okleinę ABS 0,8 mm -> otwory pod trzpienie i kołki wierci od razu CNC w centrum.meble.pl.
    # W SS front zewnętrzny F1 ma okleinę laserową 1,0 mm (pomijany w kalkulatorze CNC) -> CNC wierci wszystkie gniazda
    # i czoła w SSB-1, SSB-2 i SSD, a użytkownik przenosi osie na tył F1 znacznikami kołkowymi Ø8 (z ogranicznikiem 11 mm).
    for kod, fr_code, fr_cnc in (('SS', 'F1', False), ('S1', 'F7', True), ('S2', 'F8', True)):
        dno, tyl, b1, b2 = P[kod + 'D'], P[kod + 'C'], P[kod + 'B-1'], P[kod + 'B-2']
        z0, z1 = int(dno['lo']['z']), int(dno['hi']['z'])
        yt0, yt1 = int(tyl['lo']['y']), int(tyl['hi']['y'])
        yb0, yb1 = int(b1['lo']['y']), int(b1['hi']['y'])
        x0, x1 = int(dno['lo']['x']), int(dno['hi']['x'])
        for b_suf in ('B-1', 'B-2'):
            _minifix_bok_x(P, loc, kod + b_suf, kod + 'D', 'B', 'z', (z0 + 60, z0 + 355, z1 - 105), (z0 + 210, z0 + 495), MF_GL_16)
            _minifix_bok_x(P, loc, kod + b_suf, kod + 'C', 'B', 'y', (yt0 + 30, yt1 - 30), ((yt0 + yt1) // 2,), MF_GL_16)
        _kolki_dno_pion(P, loc, kod + 'D', kod + 'C', (x0 + 135, x1 - 135))
        yf_mf = (yb0 + 50, yb1 - 30)
        yf_kl = ((yb0 + 50 + yb1 - 30) // 2,)
        dx_kl = 200 if x1 - x0 >= 470 else 185
        xf_mf, xf_kl = (x0 + 110, x1 - 110), (x0 + dx_kl, x1 - dx_kl)
        if fr_cnc:
            _minifix_front_z(P, loc, fr_code, kod + 'B-1', 'B', 'y', yf_mf, yf_kl, MF_GL_16)
            _minifix_front_z(P, loc, fr_code, kod + 'B-2', 'A', 'y', yf_mf, yf_kl, MF_GL_16)
            _minifix_front_z(P, loc, fr_code, kod + 'D', 'B', 'x', xf_mf, xf_kl, MF_GL_16)
        else:
            # dla SS: gniazda i otwory czołowe CNC w SSB-1, SSB-2 i SSD (tył F1 wiercony od znaczników Ø8)
            for q, q_side, ax_a, mfs, kls in ((b1, 'B', 'y', yf_mf, yf_kl), (b2, 'A', 'y', yf_mf, yf_kl), (dno, 'B', 'x', xf_mf, xf_kl)):
                for a in mfs:
                    _face_blind(q, loc, q_side, {'z': z1 - MF_ODL, ax_a: a}, 15, MF_GL_16, fr_code,
                                'Otwór Ø15 x %d pod obudowę mimośrodu' % MF_GL_16)
                    _edge_hole(q, loc, 'z', z1, ax_a, a, 8, MF_ODL + 9, fr_code,
                               'Otwór Ø8 x 33 pod trzpień mimośrodu', do_obudowy=True)
                for a in kls:
                    _edge_hole(q, loc, 'z', z1, ax_a, a, 8, 22, fr_code, 'Otwór Ø8 x 22 pod kołek')


ZAWIASY_BEZ_PROWADNIKA_W_SCIANCE = set()


def zawias_specjalny(code, fr, cx, cy, cyl):
    pass


# tyły i skrzynki szuflad: bez automatycznej przedniej krawędzi z kalkulatora (górne krawędzie skrzynek, dół SDT
# oraz 4 krawędzie ABS 0,8 na F7 i F8 dopisywane wg tabeli w ustalenia.md)
BEZ_OKLEINY_PREFIKSY = ('SZT', 'PWT', 'SDT', 'SGT', 'SS', 'S1', 'S2', 'F7', 'F8')

# łby konfirmatów zasłonięte przez bryły z tych warstw nie potrzebują zaślepek
ZASLEPKI_ZASLANIAJA = ['Pion', 'Fronty', 'Tapicerka']

PDF_LICA = {'x': ('PRAWA (od strony pionu)', 'LEWA (od strony D2)'), 'y': ('GÓRNA', 'DOLNA'),
            'z': ('PRZEDNIA (od strony przedpokoju)', 'TYLNA (do ściany)')}

ZAW_INS = 'BLUM INSERTA (70T3590.TL 110° bez sprężyny, 0 mm), PUSZKA Ø35, ŚRODEK 22,5 MM OD KRAWĘDZI'
ZAW_F4 = 'BLUM INSERTA 155° ZERO-USKOKU (70T7590.TL bez sprężyny + ogr. 110° 70T7553.09), PUSZKA Ø35, ŚRODEK 22,5 MM OD KRAWĘDZI'
DOL_SZ = 'DOLNA KRAWĘDŹ OKLEJONA ABS (stoi na ślizgaczach 2 mm na kafelkach; w kalkulatorze dodać ręcznie Krawędź 3)'
DOL_SD = 'DOLNA KRAWĘDŹ OKLEJONA ABS (stoi na ślizgaczach 2 mm przy komorze robota; w kalkulatorze dodać ręcznie Krawędź 4)'
SKR_BOK_SS = ('płyta 16 (W960 SM); górna krawędź oklejona ABS 0,8 mm (dodać ręcznie); CZYSTE LICO ZEWNĘTRZNE: od wewnątrz '
              'trzpienie Minifix B24 Ø5 × 11 + kołki Ø8 × 10')
SKR_BOK_3 = ('płyta 16 (W960 SM); górna krawędź oklejona ABS 0,8 mm (dodać ręcznie); konstrukcja 3-ścienna (bezpośredni styk '
             'z frontem F7/F8): od wewnątrz w100% gładkie (trzpienie do dna/tyłu, a 2 gniazda do F7/F8 na zewnątrz w 5 mm luzie szyny)')
SKR_DNO = ('płyta 16 (W960 SM); wszystkie gniazda mimośrodów Minifix 15 Ø15 × 13 od SPODU (całkowicie niewidoczne) + kołki Ø8 × 10 '
           'od góry pod tylnikiem; otwory pod zaczepy MOVENTO T51.7601 wg wzornika Blum T65.1000.02; w TYLNEJ KRAWĘDZI DNA 2 otwory '
           'Ø6 × 10 pod haki prowadnic: 7 nad spodem dna, 11 od wewnętrznego lica boków')

# Opisy formatek. Wymiary i ilości są liczone z modelu (model.js).
FORMATKI = [
    F('SZBL', 'Szezlong: bok lewy (od D2, czyste lico zewnętrzne bez konfirmatów)', okleina='1SZ + 1DL (dół)',
      nawierty='TRZPIENIE MIMOŚRODÓW Ø5 × 11 + KOŁKI Ø8 × 10 (od wewnątrz) + CZOŁO GÓRA (pod SZW)',
      uwagi='zewnętrzne lico w 100% gładkie; okleina na krawędzi przedniej i dolnej; ' + DOL_SZ),
    F('SZBP', 'Szezlong: bok prawy (stoi na ślizgaczach 2 mm przy SDBL, wnęka 0-177)', okleina='1SZ + 1DL (dół)', nawierty='KONFIRMATY',
      uwagi='konfirmaty od strony SDBL (łby pogłębić na równo); skręcony z SDBL od wnętrza SZ wkrętami Ø4 × 30; ' + DOL_SZ),
    F('SZW', 'Szezlong: blat pod poduszką (na bokach)', okleina='1SZ + 1DL (lewa)', nawierty='KONFIRMATY',
      uwagi='w kalkulatorze dodać ręcznie Krawędź 3 (lewy widoczny bok od strony D2); wszystkie konfirmaty z góry zasłonięte poduszką i szafką NS (łby pod NS pogłębić)'),
    F('SZD', 'Szezlong: dno szuflady nad wnęką na buty (177-195, gładki sufit wnęki)', okleina='1SZ',
      nawierty='MIMOŚRODY + KOŁKI OD GÓRY (do SZBL i SZT) + KONFIRMATY (z SZBP)',
      uwagi='wszystkie gniazda mimośrodów i kołki na GÓRNYM licu (ukryte pod szufladą SS — spód nad butami w 100% gładki)'),
    F('SZT', 'Szezlong: tył', okleina='', nawierty='MIMOŚRODY OD TYŁU (do SZBL) + KOŁKI + KONFIRMATY'),
    F('NSB', 'Szafka nad szezlongiem: boki (głębokość 100; NSB-1 z czystym licem od D2)', okleina='1DL',
      nawierty='NSB-1: MIMOŚRODY + KOŁKI + PILOTY Ø3 × 12; NSB-2: KONFIRMATY OD STRONY SDBL',
      uwagi='NSB-1 w 100% gładkie z zewnątrz; w NSB-2 otwór Ø12 na y = 545, z = 55 pod przewód 230V i skręcenie z SDBL wkrętami Ø4 × 30 z wnętrza NS'),
    F('NSD', 'Szafka nad szezlongiem: dno (głębokość 100)', okleina='1DL',
      nawierty='MIMOŚRÓD OD SPODU + KOŁKI (do NSB-1) + KONFIRMAT (z NSB-2)',
      uwagi='gniazdo mimośrodu od spodu ukryte w szczelinie 4 mm nad szezlongiem — wnętrze po otwarciu F2 gładkie'),
    F('NSW', 'Szafka nad szezlongiem: wieniec (głębokość 100)', okleina='1DL',
      nawierty='MIMOŚRÓD OD GÓRY + KOŁKI (do NSB-1) + KONFIRMAT (z NSB-2)',
      uwagi='gniazdo mimośrodu od góry ukryte pod dnem pawlacza PWD — wnętrze po otwarciu F2 gładkie'),
    F('PWB', 'Pawlacz: boki (PWB-1 z czystym licem od D2)', okleina='1DL + 1SZ (dół)',
      nawierty='PWB-1: MIMOŚRODY + KOŁKI + PILOTY Ø3 × 12; PWB-2: KONFIRMATY OD STRONY SGB-1',
      uwagi='PWB-1 gładkie z zewnątrz; w kalkulatorze dodać ręcznie Krawędź 3 (dół widoczny nad NS); łby na PWB-2 od strony SGB-1 pogłębić'),
    F('PWD', 'Pawlacz: dno', okleina='1SZ', nawierty='MIMOŚRODY OD GÓRY + KOŁKI (do PWB-1) + KONFIRMATY',
      uwagi='spód widoczny nad szezlongiem (z = 100–783) w 100% gładki; łby 2 konfirmatów z tyłu (z = 17 nad NS) pogłębić'),
    F('PWW', 'Pawlacz: wieniec górny', okleina='1SZ', nawierty='MIMOŚRODY OD GÓRY + KOŁKI (do PWB-1) + KONFIRMATY'),
    F('PWT', 'Pawlacz: tył', okleina='', nawierty='MIMOŚRODY OD TYŁU (do PWB-1) + KOŁKI + KONFIRMATY'),
    F('SDBL', 'Szafa dół: bok lewy (czyste lico zewnętrzne nad szezlongiem, bez konfirmatów!)',
      okleina='1DL + 1SZ (dół)', nawierty='TRZPIENIE MIMOŚRODÓW Ø5 × 11 + KOŁKI Ø8 × 10 + 2 × NAWIERT ŚRODKA Ø5 × 5',
      uwagi='zewnętrzne i wewnętrzne lico bez konfirmatów; na wewnętrznym licu 2 nawierty środków Ø5 × 5: (1) kratka 60 × 250 na y = 565, z = 500, '
            '(2) przepust Ø12 kabla 230V z NS na y = 545, z = 55; ' + DOL_SD),
    F('SDBP', 'Szafa dół: bok prawy przy pionie (stoi na ślizgaczach 2 mm, u dołu komora robota)', okleina='1DL + 1SZ (dół)',
      nawierty='KONFIRMATY (od strony pionu) + NAWIERTY PILOTOWE Ø3 × 12 POD PROWADNIKI ZAWIASÓW F4 (cy 277, 1167, 1612.5, 2058.5)',
      uwagi='2. zawias F4 przesunięty na y = 1167 (nad SDP-2!) — cała strefa szuflad 638–1095 wolna bez listew dystansowych; ' + DOL_SD),
    F('SDW', 'Szafa dół: wieniec górny', okleina='1SZ', nawierty='MIMOŚRODY OD GÓRY + KOŁKI (do SDBL) + KONFIRMATY',
      uwagi='wszystkie mimośrody i konfirmaty z góry przykryte dnem SGD — spód w strefie kurtek gładki (łby konfirmatów pogłębić)'),
    F('SDT', 'Szafa dół: tył (od 80 nad podłogą do wieńca SDW)', okleina='1SZ (dół)',
      nawierty='MIMOŚRODY OD TYŁU + KOŁKI (do SDBL) + KONFIRMATY',
      uwagi='wszystkie mimośrody i konfirmaty od strony ściany — wnętrze szafy gładkie; DOLNA KRAWĘDŹ (y = 80) OKLEJONA ABS (dodać ręcznie Krawędź 2)'),
    F('SDP', 'Szafa dół: półki stałe (SDP-1 szczelna nad komorą robota 620-638, SDP-2 nad szufladami 1095-1113)',
      okleina='1SZ', nawierty='MIMOŚRODY OD SPODU + KOŁKI (do SDBL) + KONFIRMATY (z SDBP i SDT)',
      uwagi='2 identyczne formatki; gniazda mimośrodów od SPODU (w komorze robota i nad S2 — góry półek w 100% gładkie!); na przodzie SDP-1 uszczelka szczotkowa 4–5 mm'),
    F('SGB', 'Szafa góra: boki', okleina='1SZ', nawierty='KONFIRMATY (ukryte od zewnątrz) + PILOTY Ø3 × 12 W SGB-2',
      uwagi='wszystkie konfirmaty ukryte między SGB-1 a PWB-2 (łby pogłębić) oraz przy pionie — wnętrze SG gładkie'),
    F('SGD', 'Szafa góra: dno', okleina='1SZ', nawierty='KONFIRMATY', uwagi='łby konfirmatów na spodzie pogłębić (ukryte nad SDW)'),
    F('SGW', 'Szafa góra: wieniec górny', okleina='1SZ', nawierty='KONFIRMATY (od góry pod sufitem)'),
    F('SGT', 'Szafa góra: tył', okleina='', nawierty='KONFIRMATY'),
    F('SSB', 'Szuflada szezlonga (3-ścienna, bez podwójnego czoła!): boki skrzynki (wysokość 190)', okleina='1DL (góra)',
      nawierty='TRZPIENIE MIMOŚRODÓW + GNIAZDA DO F1 + KOŁKI', uwagi=SKR_BOK_3),
    F('SSD', 'Szuflada szezlonga (3-ścienna): dno skrzynki (442 × 690)', okleina='',
      nawierty='MIMOŚRODY Ø15 × 13 OD SPODU (do boków i frontu F1) + KOŁKI', uwagi=SKR_DNO),
    F('SSC', 'Szuflada szezlonga (3-ścienna): tył skrzynki (442 × 161; z przodu od razu F1!)', okleina='1DL (góra)',
      nawierty='MIMOŚRODY Ø15 × 13 OD TYŁU + KOŁKI',
      uwagi='płyta 16 (W960 SM); góra oklejona ABS 0,8; tylko 1 szt. (brak zbędnego czoła SSC-1!)'),
    F('S1B', 'Szafa: szuflada wewnętrzna 1 (dolna, pełna szer. 514, 3-ścienna): boki (wysokość 211)',
      okleina='1DL (góra)', nawierty='TRZPIENIE MIMOŚRODÓW + GNIAZDA DO F7 + KOŁKI', uwagi=SKR_BOK_3),
    F('S1D', 'Szafa: szuflada wewnętrzna 1 (dolna, pełna szer., 3-ścienna): dno (482 × 690)', okleina='',
      nawierty='MIMOŚRODY Ø15 × 13 OD SPODU (do boków i frontu F7) + KOŁKI', uwagi=SKR_DNO),
    F('S1C', 'Szafa: szuflada wewnętrzna 1 (dolna, 3-ścienna): tył skrzynki (482 × 182; z przodu od razu F7!)', okleina='1DL (góra)',
      nawierty='MIMOŚRODY Ø15 × 13 OD TYŁU + KOŁKI', uwagi='płyta 16 (W960 SM); góra oklejona ABS 0,8; tylko 1 szt. (brak zbędnego czoła C-1!)'),
    F('S2B', 'Szafa: szuflada wewnętrzna 2 (górna, pełna szer. 514, 3-ścienna): boki (wysokość 172)',
      okleina='1DL (góra)', nawierty='TRZPIENIE MIMOŚRODÓW + GNIAZDA DO F8 + KOŁKI', uwagi=SKR_BOK_3),
    F('S2D', 'Szafa: szuflada wewnętrzna 2 (górna, pełna szer., 3-ścienna): dno (482 × 690)', okleina='',
      nawierty='MIMOŚRODY Ø15 × 13 OD SPODU (do boków i frontu F8) + KOŁKI', uwagi=SKR_DNO),
    F('S2C', 'Szafa: szuflada wewnętrzna 2 (górna, 3-ścienna): tył skrzynki (482 × 143; z przodu od razu F8!)', okleina='1DL (góra)',
      nawierty='MIMOŚRODY Ø15 × 13 OD TYŁU + KOŁKI', uwagi='płyta 16 (W960 SM); góra oklejona ABS 0,8; tylko 1 szt. (brak zbędnego czoła C-1!)'),
    F('F1', 'Front szuflady szezlonga (517 × 253; bezpośrednia ścianka przednia 3-ściennej skrzynki SS!)', okleina='2DL+2SZ (laser 1,0)',
      nawierty='BRAK W SKLEPIE (okleina laserowa 1,0); nawierty na plecach od znaczników kołkowych Ø8 z CNC skrzynki SS',
      uwagi='przenieść znacznikami Ø8 z gotowych otworów CNC w SSB/SSD: 6 × Ø5 × 11 pod trzpienie Minifix B24 + 4 × Ø8 × 10 pod kołki (z ogranicznikiem głębokości!) + zaczepy T51.7601; pełna regulacja 4D w prowadnicach MOVENTO!'),
    F('F2', 'Drzwi nad szezlongiem, zawiasy po LEWEJ (od D2)', okleina='2DL+2SZ (laser 1,0)', nawierty='SZABLON FRONT LEWY: 4 ZAWIASY, ' + ZAW_INS,
      uwagi='1 × długi TIP-ON 956A1004 na NSB-2 (y = 1125); w szablonie: x1=100, x2=100, x3=599, x4=599'),
    F('F3', 'Front pawlacza, zawiasy po LEWEJ (od D2)', okleina='2DL+2SZ (laser 1,0)', nawierty='SZABLON FRONT LEWY: 2 ZAWIASY, ' + ZAW_INS,
      uwagi='1 × krótki TIP-ON 956.1004; w szablonie: x1=100, x2=100'),
    F('F4', 'Drzwi szafy (dół, jeden front; prześwit 0-177 na wyjazd robota), zawiasy 155° zero-uskoku po PRAWEJ', okleina='2DL+2SZ (laser 1,0)',
      nawierty='SZABLON FRONT PRAWY: 4 ZAWIASY, ' + ZAW_F4,
      uwagi='2. zawias przesunięty nad SDP-2 (brak kolizji i brak dystansów szuflad!): w szablonie x1=100 (góra), x2=100 (dół), x3=ręcznie 546 (góra), x4=ręcznie 990 (dół)!'),
    F('F5', 'Front szafy, góra, zawiasy po PRAWEJ (od pionu)', okleina='2DL+2SZ (laser 1,0)', nawierty='SZABLON FRONT PRAWY: 2 ZAWIASY, ' + ZAW_INS,
      uwagi='1 × krótki TIP-ON 956.1004; w szablonie: x1=100, x2=100'),
    F('F6', 'Zaślepka na czole pionu (klejona w pionie, od podłogi do 2661)', okleina='2DL+2SZ (laser 1,0)', nawierty='BRAK; otwory wierci użytkownik',
      uwagi='licować do zamkniętych frontów z TIP-ON; dwa otwory: Ø40–60 pod kabel domofonu (środek 243,5 od lewej krawędzi, 1474 od dołu) '
            'oraz Ø66–68 pod pierścień dystansowy Simet PD60×30 włącznika (zmierzyć środek puszki na pionie po zdjęciu dekla; założone 296,5 od lewej, 1214 od dołu)'),
    F('F7', 'Front szuflady wewnętrznej S1 (518 × 223; bezpośrednia ścianka przednia skrzynki, bez podwójnej płyty!)', okleina='2DL+2SZ (ABS 0,8)',
      nawierty='WRĘGOWANIE CNC NA PLECACH (Tył B): 6 × Ø5 × 11 (trzpienie Minifix B24) + 4 × Ø8 × 10 (kołki)',
      uwagi='w kalkulatorze zaznaczyć 4 krawędzie ABS 0,8 mm (odblokowuje Wręgowanie CNC!); zaczepy T51.7601 wg wzornika T65.1000.02; wnętrze i przód w 100% gładkie bez wkrętów!'),
    F('F8', 'Front szuflady wewnętrznej S2 (518 × 186; bezpośrednia ścianka przednia skrzynki, bez podwójnej płyty!)', okleina='2DL+2SZ (ABS 0,8)',
      nawierty='WRĘGOWANIE CNC NA PLECACH (Tył B): 6 × Ø5 × 11 (trzpienie Minifix B24) + 4 × Ø8 × 10 (kołki)',
      uwagi='w kalkulatorze zaznaczyć 4 krawędzie ABS 0,8 mm (odblokowuje Wręgowanie CNC!); zaczepy T51.7601 wg wzornika T65.1000.02; wnętrze i przód w 100% gładkie bez wkrętów!'),
]
