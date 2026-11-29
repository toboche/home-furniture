"""Reguły przedpokoju dla wspólnego pipeline'u (wspolne/pipeline/run.py przedpokoj).
Moduły (korpusy osobno, łatwiejszy montaż): SZ szezlong, NS szafka nad szezlongiem, PW pawlacz,
SD szafa wysoka dół (z komorą robota MOVA Mobius 60 na wysuwanej tacy u dołu), SG szafa wysoka góra.
Fronty bez uchwytów (TIP-ON), zaślepka F6 klejona do pionu, szuflady wewnętrzne S1/S2 z frontami F7/F8."""
import math
import os
from formatki import F
import model as M

# warstwy modelu, w których leżą formatki korpusu (fronty są brane z warstwy 'Fronty')
WARSTWY_FORMATEK = ['Ścianki boczne', 'Ścianki tylne', 'Półki', 'Skrzynki szuflad']

# korpusy i fronty 18 mm; skrzynki szuflad 16 mm (MOVENTO: bok najwyżej 16) -> wyniki/formatki_16mm.csv
GRUBOSCI = (18, 16)

# strefy wykluczenia konfirmatów w skrzynkach szuflad Blum MOVENTO (z dala od zaczepów T51.7601 z przodu
# i od jednostek TIP-ON BLUMOTION T60L / haków z tyłu)
SKR_BOK_DNO_OD_PRZODU = 100
SKR_DNO_CZOLO_OD_BOKU = 100
SKR_DNO_TYL_OD_BOKU = 135


def modul_of(it):
    """moduł (korpus) formatki = dwie pierwsze litery kodu; konfirmaty tylko w obrębie modułu"""
    return it['n'][:2]


def pomijaj_czesc(p):
    return False


def pomijaj_polaczenie(face, edge):
    return False


def rozstaw(face, edge, domyslny):
    return domyslny


def _zaokr(v):
    return math.floor(v + 0.5)


def _od_brzegow(lo, hi, m):
    """punkty m od obu końców, a przy styku > 400 mm między punktami dodatkowo środek"""
    pts = [lo + m, hi - m]
    if hi - lo - 2 * m > 400:
        pts.insert(1, (lo + hi) / 2)
    return pts


def punkty(face, edge, zakres, pts):
    """skrzynki szuflad wg stref okuć Blum MOVENTO; pozycje zaokrąglone do pełnych mm"""
    lo, hi = zakres
    if face[:2] in ('SS', 'S1', 'S2'):
        if face[2] == 'B' and edge[2] == 'D':
            p0, p1 = lo + 50, hi - SKR_BOK_DNO_OD_PRZODU
            pts = [p0, (p0 + p1) / 2, p1] if p1 - p0 > 400 else [p0, p1]
        elif face[2] == 'D' and edge.endswith('C-1'):
            pts = _od_brzegow(lo, hi, SKR_DNO_CZOLO_OD_BOKU)
        elif face[2] == 'D' and edge.endswith('C-2'):
            pts = _od_brzegow(lo, hi, SKR_DNO_TYL_OD_BOKU)
    return [_zaokr(p) for p in pts]


def _pilot(P, loc, code, side, pos, d, depth, partner):
    p = P[code]
    p['holes'].append(dict(kind='FACE', side=side, u=loc(p, p['u'], pos[p['u']]), v=loc(p, p['v'], pos[p['v']]),
                           d=d, depth=depth, partner=partner, axis_n='-', pin=False, pilot=True))


def dodatkowe_otwory(P, parts, loc):
    """nawierty środków Ø5 × 5 na wewnętrznym licu SDBL (+x, lico A):
    1) środek wycięcia pod kratkę wentylacyjną komory robota (y = 565, z = 500; nad szezlongiem),
    2) środek otworu przelotowego Ø12 pod przewód 230V z szafki rozdzielnicy NS do komory robota (y = 545, z = 55;
       wiercić na wylot przez SDBL i przylegający bok NSB-2 po ustawieniu korpusów);
    otwory w zaślepce F6 wierci użytkownik (okleina bezspoinowa 1,0 mm wyłącza nawierty w kalkulatorze)"""
    dane = M.wczytaj(os.path.dirname(os.path.abspath(__file__)))
    items = dane['items']
    kr = [i for i in items if i.get('layer') == 'Osprzęt' and i['n'].startswith('Kratka wentylacyjna komory robota')][0]
    prz = [i for i in items if i.get('t') == 'cyl3' and i['n'].startswith('Przepust kablowy Ø12')][0]
    _pilot(P, loc, 'SDBL', 'A', {'y': kr['y'] + kr['h'] / 2, 'z': kr['z'] + kr['d'] / 2},
           5, 5, 'środek wycięcia pod kratkę wentylacyjną komory robota (wycina użytkownik)')
    _pilot(P, loc, 'SDBL', 'A', {'y': prz['py'], 'z': prz['pz']},
           5, 5, 'środek otworu Ø12 pod przewód 230V z szafki NS (wierci użytkownik)')


ZAWIASY_BEZ_PROWADNIKA_W_SCIANCE = set()


def zawias_specjalny(code, fr, cx, cy, cyl):
    pass


# tyły i skrzynki szuflad: bez automatycznej przedniej krawędzi z kalkulatora (górne krawędzie skrzynek i dół SDT
# dopisywane ręcznie wg tabeli w ustalenia.md)
BEZ_OKLEINY_PREFIKSY = ('SZT', 'PWT', 'SDT', 'SGT', 'SS', 'S1', 'S2')

# łby konfirmatów zasłonięte przez bryły z tych warstw nie potrzebują zaślepek
ZASLEPKI_ZASLANIAJA = ['Pion', 'Fronty', 'Tapicerka']

PDF_LICA = {'x': ('PRAWA (od strony pionu)', 'LEWA (od strony D2)'), 'y': ('GÓRNA', 'DOLNA'),
            'z': ('PRZEDNIA (od strony przedpokoju)', 'TYLNA (do ściany)')}

ZAW_INS = 'BLUM INSERTA (70T3590.TL, bez sprężyny, 0 mm), PUSZKA Ø35, ŚRODEK 22,5 MM OD KRAWĘDZI'
DOL_SZ = 'DOLNA KRAWĘDŹ OKLEJONA ABS (stoi na ślizgaczach 2 mm na kafelkach; w kalkulatorze dodać ręcznie Krawędź 3)'
DOL_SD = 'DOLNA KRAWĘDŹ OKLEJONA ABS (stoi na ślizgaczach 2 mm przy komorze robota; w kalkulatorze dodać ręcznie Krawędź 4)'
SKR_OPIS = ('płyta 16 (W960 SM); górna krawędź oklejona ABS 0,8 mm (dodać ręcznie); KONFIRMATY 5 × 40: otwory Ø5 w licu '
            'POGŁĘBIĆ STOŻKOWO pod łeb; otwory pod zaczepy MOVENTO T51.7601 wg wzornika Blum T65.1000.02')
SKR_DNO = ('płyta 16 (W960 SM); KONFIRMATY 5 × 40: otwory Ø5 w licu POGŁĘBIĆ STOŻKOWO pod łeb; otwory pod zaczepy MOVENTO '
           'T51.7601 wg wzornika Blum T65.1000.02; w TYLNEJ KRAWĘDZI DNA 2 otwory Ø6 × 10 pod haki prowadnic: 7 nad spodem dna, '
           '11 od wewnętrznego lica boków; konfirmaty dna odsunięte od zaczepów (100 od przodu/boków) i od strefy TIP-ON z tyłu (135 od boków)')

# Opisy formatek. Wymiary i ilości są liczone z modelu (model.js).
FORMATKI = [
    F('SZBL', 'Szezlong: bok lewy (od D2, stoi na ślizgaczach 2 mm, wnęka 0-177)', okleina='1SZ + 1DL (dół)', nawierty='KONFIRMATY',
      uwagi='okleina na krawędzi przedniej i dolnej; ' + DOL_SZ),
    F('SZBP', 'Szezlong: bok prawy (stoi na ślizgaczach 2 mm przy SDBL, wnęka 0-177)', okleina='1SZ + 1DL (dół)', nawierty='KONFIRMATY',
      uwagi='skręcony z SDBL 4 śrubami łącznikowymi M4 (łby konfirmatów pogłębić); ' + DOL_SZ),
    F('SZW', 'Szezlong: blat pod poduszką (na bokach)', okleina='1SZ + 1DL (lewa)', nawierty='KONFIRMATY',
      uwagi='w kalkulatorze dodać ręcznie Krawędź 3 (lewy widoczny bok od strony D2); łby konfirmatów z góry pod szafką NS pogłębić'),
    F('SZD', 'Szezlong: dno szuflady nad wnęką na buty (177-195)', okleina='1SZ', nawierty='KONFIRMATY'),
    F('SZT', 'Szezlong: tył', okleina='', nawierty='KONFIRMATY'),
    F('NSB', 'Szafka nad szezlongiem: boki (głębokość 100)', okleina='1DL', nawierty='KONFIRMATY + PILOTY Ø3 × 12 W NSB-1',
      uwagi='prowadniki 4 zawiasów F2 w NSB-1; w NSB-2 otwór przelotowy Ø12 na y = 545, z = 55 pod przewód 230V; bez tyłu (rozdzielnica)'),
    F('NSD', 'Szafka nad szezlongiem: dno (głębokość 100)', okleina='1DL', nawierty='KONFIRMATY'),
    F('NSW', 'Szafka nad szezlongiem: wieniec (głębokość 100)', okleina='1DL', nawierty='KONFIRMATY'),
    F('PWB', 'Pawlacz: boki', okleina='1DL + 1SZ (dół)', nawierty='KONFIRMATY + PILOTY Ø3 × 12 W PWB-1',
      uwagi='w kalkulatorze dodać ręcznie Krawędź 3 (dolna krawędź widoczna od spodu nad NS); łby na PWB-2 od strony SGB-1 pogłębić'),
    F('PWD', 'Pawlacz: dno', okleina='1SZ', nawierty='KONFIRMATY', uwagi='łby konfirmatów na spodzie pogłębić przed zawieszeniem nad NS'),
    F('PWW', 'Pawlacz: wieniec górny', okleina='1SZ', nawierty='KONFIRMATY'),
    F('PWT', 'Pawlacz: tył', okleina='', nawierty='KONFIRMATY'),
    F('SDBL', 'Szafa dół: bok lewy (stoi na ślizgaczach 2 mm; u dołu komora robota i kratka wentylacyjna nad szezlongiem)',
      okleina='1DL + 1SZ (dół)', nawierty='KONFIRMATY + 2 × NAWIERT ŚRODKA Ø5 × 5',
      uwagi='na wewnętrznym licu 2 nawierty środków Ø5 × 5: (1) kratka 60 × 250 na y = 565, z = 500 (wycięcie ok. 48 × 225 wyrzynarką, przekrój zabezpieczyć silikonem), '
            '(2) przepust Ø12 kabla 230V z NS na y = 545, z = 55 (wiercić na wylot przez NSB-2); ' + DOL_SD),
    F('SDBP', 'Szafa dół: bok prawy przy pionie (stoi na ślizgaczach 2 mm, u dołu komora robota)', okleina='1DL + 1SZ (dół)',
      nawierty='KONFIRMATY + NAWIERTY PILOTOWE Ø3 × 12 POD PROWADNIKI ZAWIASÓW F4', uwagi='prowadniki 4 zawiasów F4; dół przyklejony i zdystansowany do pionu EI60; ' + DOL_SD),
    F('SDW', 'Szafa dół: wieniec górny', okleina='1SZ', nawierty='KONFIRMATY', uwagi='łby konfirmatów na górze pogłębić (pod SGD)'),
    F('SDT', 'Szafa dół: tył (od 80 nad podłogą do wieńca SDW)', okleina='1SZ (dół)', nawierty='KONFIRMATY',
      uwagi='DOLNA KRAWĘDŹ (y = 80 w komorze robota) OKLEJONA ABS (w kalkulatorze dodać ręcznie Krawędź 2 — ochrona przed parą z mycia mopów 100°C!)'),
    F('SDP', 'Szafa dół: półki stałe (SDP-1 szczelna nad komorą robota 620-638, SDP-2 nad szufladami 1095-1113)',
      okleina='1SZ', nawierty='KONFIRMATY',
      uwagi='2 identyczne formatki; na przedniej krawędzi SDP-1 przykleić miękką uszczelkę szczotkową włosową 4–5 mm do drzwi F4 (nie gumową D/P, żeby nie blokować TIP-ON!)'),
    F('SGB', 'Szafa góra: boki', okleina='1SZ', nawierty='KONFIRMATY + PILOTY Ø3 × 12 W SGB-2',
      uwagi='łby konfirmatów na SGB-1 od strony PWB-2 pogłębić stożkowo poniżej lica'),
    F('SGD', 'Szafa góra: dno', okleina='1SZ', nawierty='KONFIRMATY', uwagi='łby konfirmatów na spodzie pogłębić (nad SDW)'),
    F('SGW', 'Szafa góra: wieniec górny', okleina='1SZ', nawierty='KONFIRMATY'),
    F('SGT', 'Szafa góra: tył', okleina='', nawierty='KONFIRMATY'),
    F('SSB', 'Szuflada szezlonga: boki skrzynki (MOVENTO 766H7000S, wysokość 190)', okleina='1DL (góra)', nawierty='KONFIRMATY',
      uwagi=SKR_OPIS),
    F('SSD', 'Szuflada szezlonga: dno skrzynki (13 nad dolną krawędzią boków)', okleina='', nawierty='KONFIRMATY',
      uwagi=SKR_DNO),
    F('SSC', 'Szuflada szezlonga: czoło i tył skrzynki (wysokość 161)', okleina='1DL (góra)', nawierty='KONFIRMATY',
      uwagi=SKR_OPIS + '; front F1 przykręcany do czoła wkrętami Ø4 × 30'),
    F('S1B', 'Szafa: szuflada wewnętrzna 1 (dolna): boki skrzynki (MOVENTO 766H7000S, wysokość 210)', okleina='1DL (góra)',
      nawierty='KONFIRMATY', uwagi=SKR_OPIS),
    F('S1D', 'Szafa: szuflada wewnętrzna 1 (dolna): dno skrzynki (13 nad dolną krawędzią boków)', okleina='',
      nawierty='KONFIRMATY', uwagi=SKR_DNO),
    F('S1C', 'Szafa: szuflada wewnętrzna 1 (dolna): czoło i tył skrzynki (wysokość 181)', okleina='1DL (góra)',
      nawierty='KONFIRMATY', uwagi=SKR_OPIS + '; front wewnętrzny F7 przykręcany do czoła wkrętami Ø4 × 30'),
    F('S2B', 'Szafa: szuflada wewnętrzna 2 (górna): boki skrzynki (MOVENTO 766H7000S, wysokość 140)', okleina='1DL (góra)',
      nawierty='KONFIRMATY', uwagi=SKR_OPIS),
    F('S2D', 'Szafa: szuflada wewnętrzna 2 (górna): dno skrzynki (13 nad dolną krawędzią boków)', okleina='',
      nawierty='KONFIRMATY', uwagi=SKR_DNO),
    F('S2C', 'Szafa: szuflada wewnętrzna 2 (górna): czoło i tył skrzynki (wysokość 111)', okleina='1DL (góra)',
      nawierty='KONFIRMATY', uwagi=SKR_OPIS + '; front wewnętrzny F8 przykręcany do czoła wkrętami Ø4 × 30'),
    F('F1', 'Front szuflady szezlonga (zasłania krawędź blatu)', okleina='2DL+2SZ', nawierty='BRAK (mocowanie frontu MOVENTO na wkręty)'),
    F('F2', 'Drzwi nad szezlongiem, zawiasy po LEWEJ (od D2)', okleina='2DL+2SZ', nawierty='SZABLON FRONT LEWY: 4 ZAWIASY, ' + ZAW_INS,
      uwagi='1 × długi TIP-ON 956A1004 na NSB-2 (y = 1125); w szablonie: x1=100, x2=100, x3=599, x4=599'),
    F('F3', 'Front pawlacza, zawiasy po LEWEJ (od D2)', okleina='2DL+2SZ', nawierty='SZABLON FRONT LEWY: 2 ZAWIASY, ' + ZAW_INS,
      uwagi='1 × krótki TIP-ON 956.1004; w szablonie: x1=100, x2=100'),
    F('F4', 'Drzwi szafy (dół, jeden front; prześwit 0-177 na wyjazd robota), zawiasy po PRAWEJ (od pionu)', okleina='2DL+2SZ',
      nawierty='SZABLON FRONT PRAWY: 4 ZAWIASY, ' + ZAW_INS,
      uwagi='1 × długi TIP-ON 956A1004 na SDBL (y = 1125, nad SDP-2); w szablonie: x1=100, x2=100, x3=693.8, x4=693.8'),
    F('F5', 'Front szafy, góra, zawiasy po PRAWEJ (od pionu)', okleina='2DL+2SZ', nawierty='SZABLON FRONT PRAWY: 2 ZAWIASY, ' + ZAW_INS,
      uwagi='1 × krótki TIP-ON 956.1004; w szablonie: x1=100, x2=100'),
    F('F6', 'Zaślepka na czole pionu (klejona w pionie, od podłogi do 2661)', okleina='2DL+2SZ', nawierty='BRAK; otwory wierci użytkownik',
      uwagi='licować do zamkniętych frontów z TIP-ON; dwa otwory: Ø40–60 pod kabel domofonu (środek 243,5 od lewej krawędzi, 1474 od dołu) '
            'oraz Ø66–68 pod pierścień dystansowy Simet PD60×30 włącznika (zmierzyć środek puszki na pionie po zdjęciu dekla; założone 296,5 od lewej, 1214 od dołu)'),
    F('F7', 'Front wewnętrzny szuflady dolnej S1 w szafie SD (nad nim 22 mm szczeliny na palce)', okleina='2DL+2SZ',
      nawierty='BRAK (mocowanie do S1C-1 na wkręty Ø4 × 30 + zaczepy T51.7601; wystaje 19 mm ponad S1C-1 jako rant chwytowy)'),
    F('F8', 'Front wewnętrzny szuflady górnej S2 w szafie SD (nad nim 22 mm szczeliny na palce)', okleina='2DL+2SZ',
      nawierty='BRAK (mocowanie do S2C-1 na wkręty Ø4 × 30 + zaczepy T51.7601; wystaje 14 mm ponad S2C-1 jako rant chwytowy)'),
]
