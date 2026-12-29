"""Generator parametryczny binarnych plików STL dla przyrządów warsztatowych kuchni (Krok 1):
1. prowadnica_wiertla_8mm.stl    — prowadnica kątowa 90° na krawędź płyty 18 mm pod 2× SKF 608-2Z
                                   + tuleja dystansowa 34,1 mm (obok na stole) do KU-P1 / KU-P3 (Ø8×35 -> 85 mm).
2. cyrkiel_frezarka_fi160.stl    — uniwersalny cyrkiel pod stopę frezarki górnowrzecionowej do otworu Ø160 mm
                                   w KU-SOB-2 posiadanym frezem prostym Ø10 mm i stalowym kołkiem Ø5 mm z 1D.10.
3. tulejka_centrujaca_frez10.stl — wyjmowana tulejka centrująca Ø27,84 / Ø10,18 mm do wyosiowania cyrkla.

Używa wyłącznie biblioteki standardowej Pythona (współdzieli funkcje z redukcja_150_125.py).
Uruchomienie z katalogu głównego repozytorium:
    python3 kuchnia/druk3d/przyrzady_kuchnia.py
"""
import math
import os
import sys

TU = os.path.dirname(os.path.abspath(__file__))
if TU not in sys.path:
    sys.path.insert(0, TU)

from redukcja_150_125 import zapisz_binary_stl, zbuduj_siatke_rury


def _r4(v):
    return round(float(v), 4)


def _key2(p):
    return (_r4(p[0]), _r4(p[1]))


def _pole_ccw(pts):
    s = 0.0
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        s += x0 * y1 - x1 * y0
    return 0.5 * s


def ekstruduj_kompleks_25d(czworokaty, poziomy_z):
    """Buduje zamkniętą siatkę 2-manifold z niezachodzących, zgodnych wierzchołkowo
    czworokątów ((p0, p1, p2, p3), z_min, z_max) w orientacji CCW.

    Każda ścianka pionowa jest dzielona wg globalnej listy `poziomy_z`, co eliminuje
    węzły typu T (T-junctions) na granicach stopni wysokości.
    """
    pz = sorted(_r4(z) for z in poziomy_z)
    pz_idx = {z: i for i, z in enumerate(pz)}

    krawedzie = {}
    wyrownane = []
    for pts, z0, z1 in czworokaty:
        z0r, z1r = _r4(z0), _r4(z1)
        if z1r <= z0r:
            raise ValueError(f"Nieprawidłowy zakres Z: [{z0r}, {z1r}]")
        if z0r not in pz_idx or z1r not in pz_idx:
            raise ValueError(f"Wartość Z poza siatką poziomy_z: [{z0r}, {z1r}]")
        pr = [(_r4(p[0]), _r4(p[1])) for p in pts]
        area = _pole_ccw(pr)
        if area <= 1e-8:
            raise ValueError(f"Czworokąt zdegenerowany lub nie-CCW (pole={area:.6f}): {pr}")
        wyrownane.append((pr, z0r, z1r))
        for i in range(4):
            e = (pr[i], pr[(i + 1) % 4])
            krawedzie.setdefault(e, []).append((z0r, z1r))

    trojkaty = []
    for pr, z0, z1 in wyrownane:
        p0, p1, p2, p3 = pr
        # Denko dolne (normalna -Z)
        trojkaty.append(((p0[0], p0[1], z0), (p3[0], p3[1], z0), (p2[0], p2[1], z0)))
        trojkaty.append(((p0[0], p0[1], z0), (p2[0], p2[1], z0), (p1[0], p1[1], z0)))
        # Denko górne (normalna +Z)
        trojkaty.append(((p0[0], p0[1], z1), (p1[0], p1[1], z1), (p2[0], p2[1], z1)))
        trojkaty.append(((p0[0], p0[1], z1), (p2[0], p2[1], z1), (p3[0], p3[1], z1)))

        i0, i1 = pz_idx[z0], pz_idx[z1]
        for j in range(4):
            u = pr[j]
            w = pr[(j + 1) % 4]
            sasiad = krawedzie.get((w, u), [])
            for k in range(i0, i1):
                za, zb = pz[k], pz[k + 1]
                zakryte = any(nz0 <= za and zb <= nz1 for nz0, nz1 in sasiad)
                if not zakryte:
                    trojkaty.append(((u[0], u[1], za), (w[0], w[1], za), (w[0], w[1], zb)))
                    trojkaty.append(((u[0], u[1], za), (w[0], w[1], zb), (u[0], u[1], zb)))

    return trojkaty


def _lin(a, b, n):
    return [a + (b - a) * (i / float(n)) for i in range(n + 1)]


def _przesun_trojkaty(trojkaty, dx=0.0, dy=0.0, dz=0.0):
    return [
        (
            (v0[0] + dx, v0[1] + dy, v0[2] + dz),
            (v1[0] + dx, v1[1] + dy, v1[2] + dz),
            (v2[0] + dx, v2[1] + dy, v2[2] + dz),
        )
        for v0, v1, v2 in trojkaty
    ]


def zbuduj_prowadnice_wiertla_8mm():
    """Buduje prowadnicę 90° na krawędź płyty 18 mm (szczelina 18,20 mm) pod 2× SKF 608-2Z
    oraz tuleję dystansową Ø21,75 / Ø17,00 × 34,10 mm obok (dy = +33,0 mm).

    Orientacja druku (bez podpór): wieża łożyskowa na stole (z = 0), szczęki U w górę (z = 105 mm).
    Stopki oporowe: z = 55,00 mm -> znacznik głębokości na wiertle 8×250 = 85 + 55 = 140,0 mm.
    """
    x_ext = 38.0
    x_mid = 13.0   # margines ≥ 1,93 mm między otworem łożyska r=11,07 a krawędzią okna środkowego
    y_ext = 17.1
    y_slot = 9.10  # szczelina 18,20 mm pod płytę 18,0 mm
    y_chamf = 10.20

    z_bore_top = 48.0
    z_cone_top = 50.8
    z_tower = 51.0
    z_stop = 55.0
    z_jaw_ch = 103.5
    z_top = 105.0

    r_bearing = 11.07  # Ø22,14 mm pod SKF 608-2Z (22,00 mm)
    r_thru = 8.27      # Ø16,54 mm (stożek 45°: 11,07 - 8,27 = 2,80 mm na Δz = 2,80 mm)

    # Podziały osi siatki 3×3 (zgodne między wieżą dolną i górnymi kolumnami).
    nx_side = 5
    nx_mid = 16
    ny_jaw = 4
    ny_slot = 10

    xs_left = _lin(-x_ext, -x_mid, nx_side)
    xs_mid = _lin(-x_mid, x_mid, nx_mid)
    xs_right = _lin(x_mid, x_ext, nx_side)

    ys_bot = _lin(-y_ext, -y_slot, ny_jaw)
    ys_mid = _lin(-y_slot, y_slot, ny_slot)
    ys_top = _lin(y_slot, y_ext, ny_jaw)

    # Obwód CCW komórki centralnej M = [-x_mid, +x_mid] × [-y_ext, +y_ext]
    # (zawiera dokładnie węzły na y = ±y_slot po lewej i prawej krawędzi).
    m_loop = []
    # Dół: y = -y_ext, x: -x_mid -> +x_mid
    for x in xs_mid[:-1]:
        m_loop.append((_r4(x), _r4(-y_ext)))
    # Prawa: x = +x_mid, y: -y_ext -> +y_ext
    for y in (ys_bot[:-1] + ys_mid[:-1] + ys_top[:-1]):
        m_loop.append((_r4(x_mid), _r4(y)))
    # Góra: y = +y_ext, x: +x_mid -> -x_mid
    for x in reversed(xs_mid[1:]):
        m_loop.append((_r4(x), _r4(y_ext)))
    # Lewa: x = -x_mid, y: +y_ext -> -y_ext
    for y in reversed(ys_bot[1:] + ys_mid[1:] + ys_top[1:]):
        m_loop.append((_r4(-x_mid), _r4(y)))

    n_m = len(m_loop)
    # Kąty otworu okrągłego dopasowane promieniście do wierzchołków obwodu M.
    thetas = [math.atan2(y, x) for x, y in m_loop]
    bore_levels = [
        (0.0, r_bearing),
        (z_bore_top, r_bearing),
        (z_cone_top, r_thru),
        (z_tower, r_thru),
    ]

    trojkaty = []
    # 1. Wnętrze komórki centralnej M (z = 0 .. z_tower)
    pier_bore = [
        [(_r4(r * math.cos(th)), _r4(r * math.sin(th)), _r4(z)) for th in thetas]
        for z, r in bore_levels
    ]
    # Denko dolne (z = 0, normalna -Z) i denko górne (z = z_tower, normalna +Z)
    for k in range(n_m):
        k1 = (k + 1) % n_m
        bx0, by0 = m_loop[k]
        bx1, by1 = m_loop[k1]
        i0, i1 = pier_bore[0][k], pier_bore[0][k1]
        t0, t1 = pier_bore[-1][k], pier_bore[-1][k1]
        # Dolne: normalna -Z (m_loop idzie CCW, więc (i0, b1, b0) i (i0, i1, b1))
        trojkaty.append((i0, (bx1, by1, 0.0), (bx0, by0, 0.0)))
        trojkaty.append((i0, i1, (bx1, by1, 0.0)))
        # Górne: normalna +Z
        trojkaty.append((t0, (bx0, by0, z_tower), (bx1, by1, z_tower)))
        trojkaty.append((t0, (bx1, by1, z_tower), t1))

    # Ścianki wewnętrzne otworu łożyskowego i stożka 45°
    for lvl in range(len(bore_levels) - 1):
        p0 = pier_bore[lvl]
        p1 = pier_bore[lvl + 1]
        for k in range(n_m):
            k1 = (k + 1) % n_m
            trojkaty.append((p0[k], p1[k1], p0[k1]))
            trojkaty.append((p0[k], p1[k], p1[k1]))

    # Ścianki zewnętrzne komórki M wyłącznie na przodzie/tyle (y = ±y_ext),
    # ponieważ lewy i prawy bok (x = ±x_mid) łączą się wprost z kolumnami bocznymi.
    for k in range(n_m):
        k1 = (k + 1) % n_m
        p0, p1 = m_loop[k], m_loop[k1]
        if abs(p0[1] - p1[1]) < 1e-6 and abs(abs(p0[1]) - y_ext) < 1e-6:
            for lvl in range(len(bore_levels) - 1):
                za = _r4(bore_levels[lvl][0])
                zb = _r4(bore_levels[lvl + 1][0])
                trojkaty.append(((p0[0], p0[1], za), (p1[0], p1[1], za), (p1[0], p1[1], zb)))
                trojkaty.append(((p0[0], p0[1], za), (p1[0], p1[1], zb), (p0[0], p0[1], zb)))

    # 2. Lewa i prawa kolumna (wspólna siatka Z z poziomami wieży i szczęk).
    poziomy_z = [0.0, z_bore_top, z_cone_top, z_tower, z_stop, z_jaw_ch]
    czworokaty_lr = []
    # Śledzimy krawędzie na x = ±x_mid, które są zaklejone do M dla z ∈ [0, z_tower].
    krawedzie_do_m = set()
    for ys_grp, z_max in ((ys_bot, z_jaw_ch), (ys_mid, z_stop), (ys_top, z_jaw_ch)):
        for xs_grp in (xs_left, xs_right):
            for ix in range(len(xs_grp) - 1):
                x0, x1 = _r4(xs_grp[ix]), _r4(xs_grp[ix + 1])
                for iy in range(len(ys_grp) - 1):
                    y0, y1 = _r4(ys_grp[iy]), _r4(ys_grp[iy + 1])
                    pts = ((x0, y0), (x1, y0), (x1, y1), (x0, y1))
                    czworokaty_lr.append((pts, 0.0, z_max))
                    if abs(x1 - (-x_mid)) < 1e-6:
                        krawedzie_do_m.add(((x1, y0), (x1, y1)))
                    if abs(x0 - x_mid) < 1e-6:
                        krawedzie_do_m.add(((x0, y1), (x0, y0)))

    # Ekstruzja L/R z pominięciem wewnętrznych ścianek styku z M dla z ∈ [0, z_tower]
    # oraz górnych denek szczęk na z = z_jaw_ch (tam doklejamy skośne fazy wejściowe).
    pz = sorted(_r4(z) for z in poziomy_z)
    pz_idx = {z: i for i, z in enumerate(pz)}
    mapa_kr = {}
    for pts, z0, z1 in czworokaty_lr:
        for j in range(4):
            mapa_kr.setdefault((pts[j], pts[(j + 1) % 4]), []).append((z0, z1))

    for pts, z0, z1 in czworokaty_lr:
        p0, p1, p2, p3 = pts
        # Dolne denko zawsze (z = 0)
        trojkaty.append(((p0[0], p0[1], z0), (p3[0], p3[1], z0), (p2[0], p2[1], z0)))
        trojkaty.append(((p0[0], p0[1], z0), (p2[0], p2[1], z0), (p1[0], p1[1], z0)))
        # Górne denko tylko dla stopek oporowych (z_stop); na szczękach jest warstwa fazy.
        if abs(z1 - z_stop) < 1e-6:
            trojkaty.append(((p0[0], p0[1], z1), (p1[0], p1[1], z1), (p2[0], p2[1], z1)))
            trojkaty.append(((p0[0], p0[1], z1), (p2[0], p2[1], z1), (p3[0], p3[1], z1)))

        i0, i1 = pz_idx[z0], pz_idx[z1]
        for j in range(4):
            u, w = pts[j], pts[(j + 1) % 4]
            sasiad = mapa_kr.get((w, u), [])
            do_m = (u, w) in krawedzie_do_m
            for k in range(i0, i1):
                za, zb = pz[k], pz[k + 1]
                if do_m and zb <= z_tower + 1e-6:
                    continue
                if any(nz0 <= za and zb <= nz1 for nz0, nz1 in sasiad):
                    continue
                trojkaty.append(((u[0], u[1], za), (w[0], w[1], za), (w[0], w[1], zb)))
                trojkaty.append(((u[0], u[1], za), (w[0], w[1], zb), (u[0], u[1], zb)))

    # 3. Faza naprowadzająca na 4 szczękach (z = 103,5 -> 105,0 mm: ±9,10 -> ±10,20 mm).
    for xs_grp in (xs_left, xs_right):
        for side_sign in (-1, 1):
            ys_bot_jaw = _lin(-y_ext, -y_slot, ny_jaw) if side_sign == -1 else _lin(y_slot, y_ext, ny_jaw)
            ys_top_jaw = _lin(-y_ext, -y_chamf, ny_jaw) if side_sign == -1 else _lin(y_chamf, y_ext, ny_jaw)
            nx = len(xs_grp) - 1
            ny = ny_jaw
            for ix in range(nx):
                x0, x1 = _r4(xs_grp[ix]), _r4(xs_grp[ix + 1])
                for iy in range(ny):
                    yb0, yb1 = _r4(ys_bot_jaw[iy]), _r4(ys_bot_jaw[iy + 1])
                    yt0, yt1 = _r4(ys_top_jaw[iy]), _r4(ys_top_jaw[iy + 1])
                    # Górne denko szczęki na z = z_top
                    trojkaty.append(((x0, yt0, z_top), (x1, yt0, z_top), (x1, yt1, z_top)))
                    trojkaty.append(((x0, yt0, z_top), (x1, yt1, z_top), (x0, yt1, z_top)))
                    # Ścianki zewnętrzne obwodu filaru
                    if ix == 0:
                        trojkaty.append(((x0, yb1, z_jaw_ch), (x0, yb0, z_jaw_ch), (x0, yt0, z_top)))
                        trojkaty.append(((x0, yb1, z_jaw_ch), (x0, yt0, z_top), (x0, yt1, z_top)))
                    if ix == nx - 1:
                        trojkaty.append(((x1, yb0, z_jaw_ch), (x1, yb1, z_jaw_ch), (x1, yt1, z_top)))
                        trojkaty.append(((x1, yb0, z_jaw_ch), (x1, yt1, z_top), (x1, yt0, z_top)))
                    if iy == 0:
                        trojkaty.append(((x0, yb0, z_jaw_ch), (x1, yb0, z_jaw_ch), (x1, yt0, z_top)))
                        trojkaty.append(((x0, yb0, z_jaw_ch), (x1, yt0, z_top), (x0, yt0, z_top)))
                    if iy == ny - 1:
                        trojkaty.append(((x1, yb1, z_jaw_ch), (x0, yb1, z_jaw_ch), (x0, yt1, z_top)))
                        trojkaty.append(((x1, yb1, z_jaw_ch), (x0, yt1, z_top), (x1, yt1, z_top)))

    # 4. Tuleja dystansowa między pierścieniami zewnętrznymi 2× SKF 608-2Z (obok prowadnicy).
    r_sp_out = 21.75 / 2.0  # 10,875 mm
    r_sp_in = 17.00 / 2.0   # 8,50 mm
    ch = 0.4
    profil_tulei = [
        (0.0, 0.0, r_sp_out - ch, r_sp_in),
        (ch, 0.0, r_sp_out, r_sp_in),
        (34.10 - ch, 0.0, r_sp_out, r_sp_in),
        (34.10, 0.0, r_sp_out - ch, r_sp_in),
    ]
    tuleja = _przesun_trojkaty(zbuduj_siatke_rury(profil_tulei, n_seg=120), dy=33.0)
    trojkaty.extend(tuleja)
    return trojkaty


def _kat_wezla(node, r):
    """Zwraca kąt (w stopniach) węzła kątowego na promieniu r przy stałej szerokości fasolek."""
    kind = node[0]
    if kind == "slot":
        _, th_s, w = node
        if w == 0.0:
            return th_s
        r_eff = max(r, 20.0)
        sign = 1.0 if w > 0.0 else -1.0
        return th_s + sign * math.degrees(math.asin(abs(w) / r_eff))
    if kind == "fixed":
        return node[1]
    if kind == "fill":
        _, n_left, n_right, frac = node
        a0 = _kat_wezla(n_left, r)
        a1 = _kat_wezla(n_right, r)
        if a1 < a0:
            a1 += 360.0
        return a0 + (a1 - a0) * frac
    raise ValueError(f"Nieznany typ węzła: {node}")


def zbuduj_cyrkiel_frezarka_fi160():
    """Buduje cyrkiel do frezarki Ø172,0 × 8,2 mm pod otwór Ø160,0 mm frezem Ø10,0 mm
    na stalowym kołku Ø5 × 16 mm z paczki 1D.10 (oś kołka w (75,00, 0,00)).

    Orientacja druku (bez podpór): strona frezarki (z = 0) na stole, strona płyty (z = 8,2) u góry.
    Zagłębienia pod łby śrub M4 i kieszeń na kołnierz kołka 1D.10 otwierają się ku górze (z = 8,2).
    """
    r_rings = [14.0, 20.0, 23.0, 29.0, 35.0, 41.0, 47.0, 54.0, 56.5, 60.0, 62.5, 64.0]
    w_thru = 2.25   # przelot 4,50 mm (M4)
    w_cb = 4.70     # zagłębienie pod łeb 9,40 mm
    slot_degs = [0.0, 90.0, 180.0, 210.0, 270.0, 330.0]

    # Węzły kątowe (wspólna siatka na wszystkich pierścieniach R ∈ [14, 64]).
    nodes = []
    slot_meta = {}
    for s_idx, th_s in enumerate(slot_degs):
        n_cb_l = ("slot", th_s, -w_cb)
        n_th_l = ("slot", th_s, -w_thru)
        n_mid = ("slot", th_s, 0.0)
        n_th_r = ("slot", th_s, w_thru)
        n_cb_r = ("slot", th_s, w_cb)
        # Kolejność wokół 0° zaczyna się od -w_cb; na koniec normalizujemy kąty do [0, 360).
        slot_meta[th_s] = (n_cb_l, n_th_l, n_mid, n_th_r, n_cb_r)

    # Granice wycinka pod kołek osiowy: ±15,0° (na r=20 w_cb daje 13,59° < 15,0°).
    n_p15 = ("fixed", 15.0)
    n_m15 = ("fixed", 345.0)

    def dodaj_fill(n_a, n_b, ile):
        for i in range(1, ile):
            nodes.append(("fill", n_a, n_b, i / float(ile)))

    for s_idx, th_s in enumerate(slot_degs):
        n_cb_l, n_th_l, n_mid, n_th_r, n_cb_r = slot_meta[th_s]
        if s_idx == 0:
            # 0° -> 15° -> 90°
            nodes.extend([n_mid, n_th_r, n_cb_r])
            dodaj_fill(n_cb_r, n_p15, 3)
            nodes.append(n_p15)
            nxt = slot_meta[slot_degs[1]][0]
            dodaj_fill(n_p15, nxt, 10)
        elif s_idx == len(slot_degs) - 1:
            # 330° -> 345° -> 360° (0°)
            nodes.extend([n_cb_l, n_th_l, n_mid, n_th_r, n_cb_r])
            dodaj_fill(n_cb_r, n_m15, 2)
            nodes.append(n_m15)
            n_0_l = slot_meta[0.0][0]
            dodaj_fill(n_m15, n_0_l, 3)
            nodes.extend([n_0_l, slot_meta[0.0][1]])
        else:
            nodes.extend([n_cb_l, n_th_l, n_mid, n_th_r, n_cb_r])
            nxt = slot_meta[slot_degs[s_idx + 1]][0]
            gap = slot_degs[s_idx + 1] - th_s
            ile = 4 if gap <= 35.0 else 10
            dodaj_fill(n_cb_r, nxt, ile)

    n_ang = len(nodes)
    # Zbuduj słownik indeksu kąta dla sprawdzania zakresu każdej fasolki.
    def klasyfikuj_sektor(idx, r_mid):
        na = nodes[idx]
        nb = nodes[(idx + 1) % n_ang]
        a0 = _kat_wezla(na, r_mid) % 360.0
        a1 = _kat_wezla(nb, r_mid) % 360.0
        if a1 < a0:
            a1 += 360.0
        am = 0.5 * (a0 + a1)
        for th_s in slot_degs:
            # Odległość kątowa od środka fasolki (z zawinięciem 360°).
            diff = abs(((am - th_s + 180.0) % 360.0) - 180.0)
            r_thru_max = 54.0 if abs(th_s) < 1e-6 else 60.0
            r_cb_max = 56.5 if abs(th_s) < 1e-6 else 62.5
            cb_deg = math.degrees(math.asin(w_cb / max(r_mid, 20.0)))
            th_deg = math.degrees(math.asin(w_thru / max(r_mid, 20.0)))
            if diff < th_deg - 1e-4 and 23.0 <= r_mid <= r_thru_max:
                return "thru"
            if diff < cb_deg - 1e-4 and 20.0 <= r_mid <= r_cb_max:
                return "cb"
        return "full"

    def pt_pol(r, idx):
        th = math.radians(_kat_wezla(nodes[idx], r))
        return (_r4(r * math.cos(th)), _r4(r * math.sin(th)))

    # Kontrola ścisłej monotoniczności kątów na każdym promieniu.
    for r in r_rings:
        angs = [(_kat_wezla(nd, r) % 360.0) for nd in nodes]
        # Zaczynamy na 0° i zawijamy w górę
        prev = angs[0]
        for j in range(1, n_ang):
            cur = angs[j]
            while cur <= prev - 180.0:
                cur += 360.0
            if cur <= prev + 1e-4:
                raise ValueError(f"Niemotoniczne kąty na r={r}, j={j}: {prev:.3f} >= {cur:.3f}")
            prev = cur

    czworokaty = []
    # 1. Strefa wewnętrzna R ∈ [14, 64]
    for ir in range(len(r_rings) - 1):
        r0, r1 = r_rings[ir], r_rings[ir + 1]
        r_mid = 0.5 * (r0 + r1)
        for j in range(n_ang):
            j1 = (j + 1) % n_ang
            typ = klasyfikuj_sektor(j, r_mid)
            if typ == "thru":
                continue
            z_top = 4.2 if typ == "cb" else 8.2
            pts = (pt_pol(r0, j), pt_pol(r1, j), pt_pol(r1, j1), pt_pol(r0, j1))
            czworokaty.append((pts, 0.0, z_top))

    # 2. Strefa zewnętrzna R ∈ [64, 86] poza wycinkiem [-15°, +15°]
    idx_p15 = nodes.index(n_p15)
    idx_m15 = nodes.index(n_m15)
    r_ext_rings = [64.0, 75.0, 86.0]
    for ir in range(len(r_ext_rings) - 1):
        r0, r1 = r_ext_rings[ir], r_ext_rings[ir + 1]
        for j in range(idx_p15, idx_m15):
            j1 = j + 1
            pts = (pt_pol(r0, j), pt_pol(r1, j), pt_pol(r1, j1), pt_pol(r0, j1))
            czworokaty.append((pts, 0.0, 8.2))

    # 3. Wycinek pod gniazdo kołka 1D.10 dokładnie w P = (75,00, 0,00)
    # Budujemy obwód wycinka idąc CCW wokół środka kołka (75, 0).
    idx_patch_arc = list(range(idx_m15, n_ang)) + list(range(0, idx_p15 + 1))
    outer_loop = []
    # Łuk dolny R=64 od +15° do 345° (tj. odwrotność idx_patch_arc)
    for j in reversed(idx_patch_arc):
        outer_loop.append(pt_pol(64.0, j))
    # Lewa krawędź promieniowa (345°): R=75, R=86
    outer_loop.append(pt_pol(75.0, idx_m15))
    # Łuk górny R=86 od 345° do +15°
    for j in idx_patch_arc:
        outer_loop.append(pt_pol(86.0, j))
    # Prawa krawędź promieniowa (+15°): R=75
    outer_loop.append(pt_pol(75.0, idx_p15))

    px, py = 75.0, 0.0
    r_p1 = 2.56  # Ø5,12 mm przelot pod stalowy kołek 1D.10
    r_p2 = 3.70  # Ø7,40 mm kieszeń 2,0 mm pod kołnierz kołka 1D.10

    phis = []
    for x, y in outer_loop:
        ph = math.atan2(y - py, x - px)
        if phis:
            while ph <= phis[-1]:
                ph += 2.0 * math.pi
        phis.append(ph)

    # Sprawdzenie pełnego obrotu 2π
    if phis[-1] - phis[0] >= 2.0 * math.pi - 1e-4:
        raise ValueError("Kąty phi obwodu wycinka przekroczyły pełny obrót!")

    p_in1 = [(_r4(px + r_p1 * math.cos(ph)), _r4(py + r_p1 * math.sin(ph))) for ph in phis]
    p_in2 = [(_r4(px + r_p2 * math.cos(ph)), _r4(py + r_p2 * math.sin(ph))) for ph in phis]
    np_len = len(outer_loop)
    for k in range(np_len):
        k1 = (k + 1) % np_len
        # Pierścień kieszeni kołnierza kołka (z = 0 .. 6,2)
        czworokaty.append(((p_in1[k], p_in2[k], p_in2[k1], p_in1[k1]), 0.0, 6.2))
        # Pierścień pełny łączący kieszeń z obwodem wycinka (z = 0 .. 8,2)
        czworokaty.append(((p_in2[k], outer_loop[k], outer_loop[k1], p_in2[k1]), 0.0, 8.2))

    return ekstruduj_kompleks_25d(czworokaty, [0.0, 4.2, 6.2, 8.2])


def zbuduj_tulejke_centrujaca_frez10():
    """Buduje wyjmowaną tulejkę centrującą Ø27,84 / Ø10,18 mm pod frez prosty Ø10,0 mm."""
    profil = [
        (0.0, 0.0, 17.40, 5.65),
        (0.6, 0.0, 18.00, 5.09),
        (2.5, 0.0, 18.00, 5.09),
        (2.7, 0.0, 13.92, 5.09),
        (9.4, 0.0, 13.92, 5.09),
        (10.0, 0.0, 13.30, 5.65),
    ]
    return zbuduj_siatke_rury(profil, n_seg=120)


def main():
    modele = [
        ("prowadnica_wiertla_8mm.stl", zbuduj_prowadnice_wiertla_8mm(), "Prowadnica wiertla 8mm 90deg + tuleja SKF 608-2Z"),
        ("cyrkiel_frezarka_fi160.stl", zbuduj_cyrkiel_frezarka_fi160(), "Cyrkiel frezarka fi160 frez 10mm kolek 1D.10 R75"),
        ("tulejka_centrujaca_frez10.stl", zbuduj_tulejke_centrujaca_frez10(), "Tulejka centrujaca frez 10mm OD27.84 ID10.18"),
    ]
    for nazwa, trojkaty, nagl in modele:
        sciezka = os.path.join(TU, nazwa)
        zapisz_binary_stl(sciezka, trojkaty, nagl)
        print(f"zapisano {sciezka}: {len(trojkaty)} trójkątów ({os.path.getsize(sciezka)} B)")


if __name__ == "__main__":
    main()
