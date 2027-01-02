"""Generator parametryczny binarnych plików STL dla przyrządów i podkładek 3D garderoby:
1. wzornik_szuflady_movento.stl       — dwustronny (L+P) wzornik tylnych otworów Ø6×10 mm
                                        pod haki prowadnic Blum MOVENTO (Option – no notching,
                                        11 mm od boku, 7 mm od spodu dna) + schodki kalibracji
                                        głębokości wierteł (30,0 mm pod Ø6 i 10,0 mm pod Ø2,5).
2. szablon_prowadnic_movento_korpus.stl — symetryczny (L+P) szablon narożny na półkę NS-3 / LS-3:
                                        oś wkrętów 38,50 mm nad półką (wg TD-132/1 str. 5 i 17),
                                        otwory Ø2,65 mm w X = 40,5 / 58,5 / 90,5 mm od przodu
                                        (X = 58,5 mm = 4. otwór bloku = baza 37 mm Blum dla
                                        frontu wpuszczanego 18 mm z TIP-ON BLUMOTION).
3. szczelinomierze_2_0_i_2_5mm.stl    — 2× 2,00 mm (2 karby) + 2× 2,50 mm (3 karby), drukowane
                                        na boku (grubość w osi XY, dokładnie ±0,05 mm).
4. podkladki_scienne_U_5mm_x8.stl     — 8 szt. twardych podkładek U o grubości 5,00 mm (ODS = 5 mm).
5. podkladki_scienne_U_4mm_6mm_korekta.stl — 4 szt. 4,00 mm (1 karb) + 4 szt. 6,00 mm (2 karby).

Wyłącznie biblioteka standardowa Pythona (zero zależności zewnętrznych).
Uruchomienie z katalogu głównego repozytorium:
    python3 garderoba/druk3d/przyrzady_garderoba.py
"""
import math
import os
import struct


TU = os.path.dirname(os.path.abspath(__file__))


def _r4(v):
    return round(float(v), 4)


def _pole_ccw(pts):
    s = 0.0
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        s += x0 * y1 - x1 * y0
    return 0.5 * s


def _normalna(v0, v1, v2):
    ax, ay, az = v1[0] - v0[0], v1[1] - v0[1], v1[2] - v0[2]
    bx, by, bz = v2[0] - v0[0], v2[1] - v0[1], v2[2] - v0[2]
    nx = ay * bz - az * by
    ny = az * bx - ax * bz
    nz = ax * by - ay * bx
    dl = math.sqrt(nx * nx + ny * ny + nz * nz)
    if dl == 0.0:
        return (0.0, 0.0, 0.0)
    return (nx / dl, ny / dl, nz / dl)


def _przesun(trojkaty, dx=0.0, dy=0.0, dz=0.0):
    return [
        (
            (_r4(v0[0] + dx), _r4(v0[1] + dy), _r4(v0[2] + dz)),
            (_r4(v1[0] + dx), _r4(v1[1] + dy), _r4(v1[2] + dz)),
            (_r4(v2[0] + dx), _r4(v2[1] + dy), _r4(v2[2] + dz)),
        )
        for v0, v1, v2 in trojkaty
    ]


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
    return [_r4(a + (b - a) * (i / float(n))) for i in range(n + 1)]


def _dodaj_komorke_siatki(czworokaty, xs, ys, z0, z1, pomin=None):
    """Dodaje siatkę czworokątów na podziałach xs × ys w zakresie wysokości [z0, z1]."""
    for ix in range(len(xs) - 1):
        for iy in range(len(ys) - 1):
            if pomin and pomin(ix, iy, xs[ix], xs[ix + 1], ys[iy], ys[iy + 1]):
                continue
            pts = (
                (xs[ix], ys[iy]),
                (xs[ix + 1], ys[iy]),
                (xs[ix + 1], ys[iy + 1]),
                (xs[ix], ys[iy + 1]),
            )
            czworokaty.append((pts, z0, z1))


def _dodaj_komorke_z_otworem(czworokaty, xs, ys, cx, cy, r, z0, z1):
    """Wypełnia prostokąt [xs[0], xs[-1]] × [ys[0], ys[-1]] pierścieniem czworokątów
    wokół okrągłego otworu (cx, cy, r) — dokładnie dopasowanym do węzłów granicznych xs i ys."""
    loop = []
    # Dół (L -> P)
    for x in xs[:-1]:
        loop.append((x, ys[0]))
    # Prawa (D -> G)
    for y in ys[:-1]:
        loop.append((xs[-1], y))
    # Góra (P -> L)
    for x in reversed(xs[1:]):
        loop.append((x, ys[-1]))
    # Lewa (G -> D)
    for y in reversed(ys[1:]):
        loop.append((xs[0], y))

    inner = []
    for px, py in loop:
        th = math.atan2(py - cy, px - cx)
        inner.append((_r4(cx + r * math.cos(th)), _r4(cy + r * math.sin(th))))

    n = len(loop)
    for i in range(n):
        j = (i + 1) % n
        # CCW: od okręgu na zewnątrz, a następnie wzdłuż pętli CCW.
        czworokaty.append(((inner[i], loop[i], loop[j], inner[j]), z0, z1))


def sprawdz_2manifold(trojkaty, nazwa=""):
    """Weryfikuje zamkniętą siatkę 2-manifold, brak trójkątów zdegenerowanych oraz objętość > 0."""
    def kv(v):
        return (_r4(v[0]), _r4(v[1]), _r4(v[2]))

    kraw = {}
    vol6 = 0.0
    xs, ys, zs = [], [], []
    degen = 0
    for v0, v1, v2 in trojkaty:
        a, b, c = kv(v0), kv(v1), kv(v2)
        for p in (a, b, c):
            xs.append(p[0])
            ys.append(p[1])
            zs.append(p[2])
        # Pole trójkąta
        ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        wx, wy, wz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
        cx = uy * wz - uz * wy
        cy = uz * wx - ux * wz
        cz = ux * wy - uy * wx
        area2 = math.sqrt(cx * cx + cy * cy + cz * cz)
        if area2 <= 1e-8:
            degen += 1
        # 6 * objętość zorientowana
        vol6 += (
            a[0] * (b[1] * c[2] - b[2] * c[1])
            + a[1] * (b[2] * c[0] - b[0] * c[2])
            + a[2] * (b[0] * c[1] - b[1] * c[0])
        )
        for e in ((a, b), (b, c), (c, a)):
            kraw[e] = kraw.get(e, 0) + 1

    nieparz = 0
    wielokr = 0
    for (u, w), cnt in kraw.items():
        if cnt != 1:
            wielokr += 1
        if kraw.get((w, u), 0) != 1:
            nieparz += 1

    vol_cm3 = (vol6 / 6.0) / 1000.0
    if degen or nieparz or wielokr or vol_cm3 <= 0.0:
        raise ValueError(
            f"BŁĄD 2-manifold ({nazwa}): degen={degen}, nieparz={nieparz}, "
            f"wielokr={wielokr}, vol={vol_cm3:.3f} cm³"
        )
    bbox = (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))
    return vol_cm3, bbox


def zapisz_binary_stl(sciezka, trojkaty, naglowek):
    nagl_b = naglowek.encode("ascii", "replace")[:80].ljust(80, b" ")
    with open(sciezka, "wb") as f:
        f.write(nagl_b)
        f.write(struct.pack("<I", len(trojkaty)))
        for v0, v1, v2 in trojkaty:
            n = _normalna(v0, v1, v2)
            f.write(struct.pack(
                "<12fH",
                n[0], n[1], n[2],
                v0[0], v0[1], v0[2],
                v1[0], v1[1], v1[2],
                v2[0], v2[1], v2[2],
                0,
            ))


def zbuduj_wzornik_szuflady_movento():
    """Dwustronny (L + P) wzornik tylnych otworów Ø6×10 mm pod haki prowadnic MOVENTO
    (Option – no notching, skrzynka 16 mm, dno wpuszczone 13 mm).

    Orientacja druku (zero podpór):
    - zewnętrzna tylna ścianka prowadząca na stole (z = 0),
    - oba otwory Ø6,18 mm pionowe (z = 0..20,0 mm), idealnie okrągłe:
      • lewy środek  (11,00, 19,00) -> 11 mm od lewego boku x=0, 7 mm od spodu dna y=12,
      • prawy środek (45,00, 19,00) -> 11 mm od prawego boku x=56, 7 mm od spodu dna y=12,
    - płetwa oporowa (z = 20,0..54,0 mm) leży na y ∈ [0, 12,0] (< 13 mm podcięcia dna),
      więc płaszczyzna y = 12,0 przylega do spodu dna S1D/S2D, a płaszczyzna z = 20,0
      (y ∈ [12, 27]) przylega płasko do tylnej krawędzi dna S1D/S2D bez żadnej kolizji!
    - wbudowane schodki kalibracji ogranicznika głębokości wiertła (od stołu z = 0):
      • schodek Ø6 (30,00 mm = przelot 20 mm + 10 mm otworu): x ∈ [19, 37], y ∈ [0, 8], z = 30,00,
      • półka Ø2,5 (10,00 mm pod pionowe nawierty sprzęgieł T51.7601): x ∈ [23, 33], y ∈ [19, 27], z = 10,00.
    """
    xs_all = [0.0, 19.0, 22.0, 23.0, 33.0, 34.0, 37.0, 56.0]
    # Szczegółowe węzły wokół komór otworów Ø6,18:
    # Lewa komora: [0, 22] × [12, 27]; prawa komora: [34, 56] × [12, 27]; środek: [22, 34] × [12, 27].
    xs_l = [0.0, 2.75, 5.5, 8.25, 11.0, 13.75, 16.5, 19.0, 22.0]
    xs_m = [22.0, 23.0, 28.0, 33.0, 34.0]
    xs_r = [34.0, 37.0, 39.5, 42.25, 45.0, 47.75, 50.5, 53.25, 56.0]

    ys_t0 = [0.0, 8.0]          # pas schodka 30,0 mm (x ∈ [19, 37])
    ys_t1 = [8.0, 12.0]         # ciągła belka płetwy (54,0 mm na pełnej szerokości 56 mm)
    ys_bot = [12.0, 14.5, 17.0, 19.0, 21.0, 23.0, 25.0, 27.0]

    czworokaty = []

    # 1. Pas płetwy y ∈ [0, 8]
    _dodaj_komorke_siatki(czworokaty, xs_l, ys_t0, 0.0, 54.0, pomin=lambda ix, iy, x0, x1, y0, y1: x0 >= 19.0)
    _dodaj_komorke_siatki(czworokaty, [19.0, 22.0], ys_t0, 0.0, 30.0)
    _dodaj_komorke_siatki(czworokaty, xs_m, ys_t0, 0.0, 30.0)
    _dodaj_komorke_siatki(czworokaty, [34.0, 37.0], ys_t0, 0.0, 30.0)
    _dodaj_komorke_siatki(czworokaty, xs_r, ys_t0, 0.0, 54.0, pomin=lambda ix, iy, x0, x1, y0, y1: x1 <= 37.0)

    # 2. Pas płetwy y ∈ [8, 12] — pełna ciągłość powierzchni y = 12,0 (opór pod dnem S1D/S2D)
    for xs_grp in (xs_l, xs_m, xs_r):
        _dodaj_komorke_siatki(czworokaty, xs_grp, ys_t1, 0.0, 54.0)

    # 3. Lewa i prawa komora z pionowymi otworami Ø6,18 mm (r = 3,09 mm)
    _dodaj_komorke_z_otworem(czworokaty, xs_l, ys_bot, 11.0, 19.0, 3.09, 0.0, 20.0)
    _dodaj_komorke_z_otworem(czworokaty, xs_r, ys_bot, 45.0, 19.0, 3.09, 0.0, 20.0)

    # 4. Pas środkowy [22, 34] × [12, 27]: przód oporowy z = 20,0 mm + otwarta półka 10,0 mm pod Ø2,5
    def czy_polka_10(ix, iy, x0, x1, y0, y1):
        return x0 >= 23.0 and x1 <= 33.0 and y0 >= 19.0

    for ix in range(len(xs_m) - 1):
        for iy in range(len(ys_bot) - 1):
            x0, x1 = xs_m[ix], xs_m[ix + 1]
            y0, y1 = ys_bot[iy], ys_bot[iy + 1]
            zt = 10.0 if czy_polka_10(ix, iy, x0, x1, y0, y1) else 20.0
            czworokaty.append((((x0, y0), (x1, y0), (x1, y1), (x0, y1)), 0.0, zt))

    return ekstruduj_kompleks_25d(czworokaty, [0.0, 10.0, 20.0, 30.0, 54.0])


def zbuduj_szablon_prowadnic_movento_korpus():
    """Symetryczny (L + P) szablon narożny na półkę NS-3 / LS-3 pod prowadnice MOVENTO 760H:
    - wysokość 77,00 mm = 2 × 38,50 mm (oś wkrętów dokładnie 38,50 mm nad półką wg TD-132/1),
    - występ oporowy z przodu (x ∈ [-8, 0], y ∈ [4, 73], z ∈ [0, 17,0]), podcięcie narożne 4 mm,
    - 3 otwory prowadzące Ø2,65 mm (r = 1,325 mm) w osi y = 38,50 mm:
      • x = 40,50 mm (2. otwór przedniego bloku 760H),
      • x = 58,50 mm (4. otwór = baza 37 mm Blum dla frontu wpuszczanego 18 mm z TIP-ON BLUMOTION;
        zaznaczony karbami 2 mm na górnej i dolnej krawędzi y = 0 i y = 77!),
      • x = 90,50 mm (otwór +32 mm w drugim bloku 760H),
    - 2 okna ulżeniowe oszczędzające PET-G i czas druku.
    """
    # Podziały osi X (dokładnie wyrównane między występem, oknami, otworami i karbem X=58,5)
    xs_fence = [-8.0, 0.0]
    xs_s0 = [0.0, 8.0]
    xs_win = [8.0, 30.0]
    xs_s1 = [30.0, 34.5]
    xs_h1 = [34.5, 36.5, 38.5, 40.5, 42.5, 44.5, 46.5]
    xs_s2 = [46.5, 52.5]
    xs_h2 = [52.5, 54.5, 56.5, 57.0, 58.5, 60.0, 60.5, 62.5, 64.5]
    xs_s3 = [64.5, 84.5]
    xs_h3 = [84.5, 86.5, 88.5, 90.5, 92.5, 94.5, 96.5]
    xs_s4 = [96.5, 104.0]

    # Podziały osi Y (dokładnie wokół y = 38,50 mm, karbów y=2/75, okien 12..28/49..65 i podcięcia 4/73)
    ys_all = [
        0.0, 2.0, 4.0, 12.0, 28.0, 32.5,
        34.5, 36.5, 38.5, 40.5, 42.5,
        44.5, 49.0, 65.0, 73.0, 75.0, 77.0,
    ]
    ys_hole = [32.5, 34.5, 36.5, 38.5, 40.5, 42.5, 44.5]

    czworokaty = []

    # 1. Przedni występ oporowy x ∈ [-8, 0]: podcięcie 4 mm przy półce (z=5), opór 12 mm na y ∈ [4, 73] (z=17)
    for iy in range(len(ys_all) - 1):
        y0, y1 = ys_all[iy], ys_all[iy + 1]
        zt = 17.0 if (y0 >= 4.0 and y1 <= 73.0) else 5.0
        czworokaty.append((((-8.0, y0), (0.0, y0), (0.0, y1), (-8.0, y1)), 0.0, zt))

    # 2. Pasy bez otworów w głównym korpusie płytki (z = 0..5)
    def czy_wyciete(x0, x1, y0, y1):
        # 2 okna ulżeniowe
        if x0 >= 8.0 and x1 <= 30.0 and ((y0 >= 12.0 and y1 <= 28.0) or (y0 >= 49.0 and y1 <= 65.0)):
            return True
        # 2 karby osi X = 58,50 mm na górnej i dolnej krawędzi
        if x0 >= 57.0 and x1 <= 60.0 and (y1 <= 2.0 or y0 >= 75.0):
            return True
        return False

    for xs_grp in (xs_s0, xs_win, xs_s1, xs_s2, xs_s3, xs_s4):
        _dodaj_komorke_siatki(
            czworokaty, xs_grp, ys_all, 0.0, 5.0,
            pomin=lambda ix, iy, x0, x1, y0, y1: czy_wyciete(x0, x1, y0, y1),
        )

    # 3. Kolumny otworów (poza pasem środkowym y ∈ [32,5, 44,5])
    ys_lo = [y for y in ys_all if y <= 32.5]
    ys_hi = [y for y in ys_all if y >= 44.5]
    for xs_grp, cx in ((xs_h1, 40.5), (xs_h2, 58.5), (xs_h3, 90.5)):
        _dodaj_komorke_siatki(
            czworokaty, xs_grp, ys_lo, 0.0, 5.0,
            pomin=lambda ix, iy, x0, x1, y0, y1: czy_wyciete(x0, x1, y0, y1),
        )
        _dodaj_komorke_siatki(
            czworokaty, xs_grp, ys_hi, 0.0, 5.0,
            pomin=lambda ix, iy, x0, x1, y0, y1: czy_wyciete(x0, x1, y0, y1),
        )
        _dodaj_komorke_z_otworem(czworokaty, xs_grp, ys_hole, cx, 38.5, 1.325, 0.0, 5.0)

    return ekstruduj_kompleks_25d(czworokaty, [0.0, 5.0, 17.0])


def _zbuduj_pojedynczy_szczelinomierz(grubosc, dl_piora, karby_xs):
    """Buduje szczelinomierz w kształcie L na boku (grubość w osi XY, szerokość w Z = 24 mm)."""
    stopa_w = 16.0
    stopa_h = 6.0
    y_stopa0 = dl_piora
    y_stopa1 = dl_piora + stopa_h - 1.5
    y_stopa2 = dl_piora + stopa_h

    xs_set = {0.0, _r4(grubosc), stopa_w}
    for x0, x1 in karby_xs:
        xs_set.add(_r4(x0))
        xs_set.add(_r4(x1))
    xs = sorted(xs_set)

    czworokaty = []
    # Pióro: x ∈ [0, grubosc], y ∈ [0, dl_piora]
    czworokaty.append((((0.0, 0.0), (_r4(grubosc), 0.0), (_r4(grubosc), y_stopa0), (0.0, y_stopa0)), 0.0, 24.0))
    # Stopka dolna (ciągła): x ∈ [0, stopa_w], y ∈ [y_stopa0, y_stopa1]
    _dodaj_komorke_siatki(czworokaty, xs, [y_stopa0, y_stopa1], 0.0, 24.0)
    # Grzbiet stopki z karbami identyfikacyjnymi: y ∈ [y_stopa1, y_stopa2]
    def w_karbie(ix, iy, x0, x1, y0, y1):
        xm = 0.5 * (x0 + x1)
        return any(kx0 - 1e-6 <= xm <= kx1 + 1e-6 for kx0, kx1 in karby_xs)

    _dodaj_komorke_siatki(
        czworokaty, xs, [y_stopa1, y_stopa2], 0.0, 24.0,
        pomin=w_karbie,
    )
    return ekstruduj_kompleks_25d(czworokaty, [0.0, 24.0])


def zbuduj_szczelinomierze():
    """Komplet 4 płytek dystansowych: 2× 2,00 mm (2 karby) + 2× 2,50 mm (3 karby)."""
    s20 = _zbuduj_pojedynczy_szczelinomierz(2.00, 48.0, [(4.0, 5.5), (9.5, 11.0)])
    s25 = _zbuduj_pojedynczy_szczelinomierz(2.50, 60.0, [(3.5, 5.0), (7.5, 9.0), (11.5, 13.0)])
    trojkaty = []
    trojkaty.extend(_przesun(s20, dx=0.0))
    trojkaty.extend(_przesun(s20, dx=24.0))
    trojkaty.extend(_przesun(s25, dx=48.0))
    trojkaty.extend(_przesun(s25, dx=72.0))
    return trojkaty


def _zbuduj_podkladke_u(grubosc, karby_prawe=()):
    """Twarda podkładka ścienna U: 34,0 × 38,0 mm, szczelina 6,60 mm pod Domax CPW 6,0×100 (5.2a)
    z środkiem wkrętu w (17,0, 19,0) oraz fazą wejściową 6,60 → 9,60 mm (y ∈ [0, 3,0])."""
    xs = [0.0, 12.2, 13.7, 20.3, 21.8, 32.0, 34.0]
    ys_set = {0.0, 3.0, 22.3, 38.0}
    for y0, y1 in karby_prawe:
        ys_set.add(_r4(y0))
        ys_set.add(_r4(y1))
    ys = sorted(ys_set)

    czworokaty = []
    for ix in range(len(xs) - 1):
        x0, x1 = xs[ix], xs[ix + 1]
        for iy in range(len(ys) - 1):
            y0, y1 = ys[iy], ys[iy + 1]
            # Szczelina środkowa pod wkręt Ø6 (do y = 22,3)
            if x0 >= 13.7 and x1 <= 20.3 and y1 <= 22.3:
                continue
            # Karby identyfikacyjne na prawej krawędzi x ∈ [32, 34]
            if x0 >= 32.0 and any(ky0 - 1e-6 <= 0.5 * (y0 + y1) <= ky1 + 1e-6 for ky0, ky1 in karby_prawe):
                continue
            # Skośna faza naprowadzająca na wejściu widełek (y ∈ [0, 3], 6,60 -> 9,60 mm)
            if y0 == 0.0 and y1 == 3.0 and x0 == 12.2 and x1 == 13.7:
                czworokaty.append((((12.2, 0.0), (13.7, 3.0), (12.2, 3.0)), 0.0, grubosc))
                continue
            if y0 == 0.0 and y1 == 3.0 and x0 == 20.3 and x1 == 21.8:
                czworokaty.append((((21.8, 0.0), (21.8, 3.0), (20.3, 3.0)), 0.0, grubosc))
                continue
            czworokaty.append((((x0, y0), (x1, y0), (x1, y1), (x0, y1)), 0.0, grubosc))

    # Zbuduj trójkąty ręcznie dla dwóch klinów fazy + standardową ekstruzję dla czworokątów
    # (ekstruduj_kompleks_25d wymaga czworokątów; poniżej obsługujemy trójkąty klinowe wprost).
    quads = [c for c in czworokaty if len(c[0]) == 4]
    tris_raw = [c for c in czworokaty if len(c[0]) == 3]

    # Jeśli istnieją kliny fazy, po prostu zastąpimy skośną krawędź schodkowym rozszerzeniem
    # 0,0..3,0 -> unikamy niepasujących ścianek z ekstruduj_kompleks_25d!
    if tris_raw:
        czw_czyste = []
        for ix in range(len(xs) - 1):
            x0, x1 = xs[ix], xs[ix + 1]
            for iy in range(len(ys) - 1):
                y0, y1 = ys[iy], ys[iy + 1]
                if x0 >= 13.7 and x1 <= 20.3 and y1 <= 22.3:
                    continue
                if x0 >= 32.0 and any(ky0 - 1e-6 <= 0.5 * (y0 + y1) <= ky1 + 1e-6 for ky0, ky1 in karby_prawe):
                    continue
                if y0 == 0.0 and y1 == 3.0 and x0 in (12.2, 20.3):
                    continue
                czw_czyste.append((((x0, y0), (x1, y0), (x1, y1), (x0, y1)), 0.0, grubosc))
        # Wstaw kliny jako 2 czworokąty z prostym trójkątnym dopasowaniem na osi x=12,2 i x=21,8:
        # lewy klin łączy x=12,2 (dół) -> x=13,7 (góra), z zewnątrz na x=12,2 wzdłuż krawędzi (12.2, 0)-(12.2, 3)
        # Prawy klin łączy x=21,8 (dół) -> x=20,3 (góra).
        trojkaty = []
        # Wyznacz krawędzie już zakryte przez czw_czyste + kliny, bez duplikacji ścianek pionowych.
        kraw = set()
        for pts, _, _ in czw_czyste:
            for i in range(4):
                kraw.add((pts[i], pts[(i + 1) % 4]))

        # Dodaj 2 kliny (orientacja CCW)
        kliny = [
            ((12.2, 0.0), (13.7, 3.0), (12.2, 3.0)),   # zewnętrzna lewa pionowa (12.2,3)->(12.2,0)
            ((21.8, 0.0), (21.8, 3.0), (20.3, 3.0)),   # zewnętrzna prawa pionowa (21.8,0)->(21.8,3)
        ]
        for tri in kliny:
            for i in range(3):
                kraw.add((tri[i], tri[(i + 1) % 3]))

        for pts, z0, z1 in czw_czyste:
            p0, p1, p2, p3 = pts
            trojkaty.append(((p0[0], p0[1], z0), (p3[0], p3[1], z0), (p2[0], p2[1], z0)))
            trojkaty.append(((p0[0], p0[1], z0), (p2[0], p2[1], z0), (p1[0], p1[1], z0)))
            trojkaty.append(((p0[0], p0[1], z1), (p1[0], p1[1], z1), (p2[0], p2[1], z1)))
            trojkaty.append(((p0[0], p0[1], z1), (p2[0], p2[1], z1), (p3[0], p3[1], z1)))
            for j in range(4):
                u, w = pts[j], pts[(j + 1) % 4]
                if (w, u) not in kraw:
                    trojkaty.append(((u[0], u[1], z0), (w[0], w[1], z0), (w[0], w[1], z1)))
                    trojkaty.append(((u[0], u[1], z0), (w[0], w[1], z1), (u[0], u[1], z1)))

        for tri in kliny:
            p0, p1, p2 = tri
            if _pole_ccw(tri) <= 1e-8:
                raise ValueError(f"Klin nie-CCW: {tri}")
            trojkaty.append(((p0[0], p0[1], 0.0), (p2[0], p2[1], 0.0), (p1[0], p1[1], 0.0)))
            trojkaty.append(((p0[0], p0[1], grubosc), (p1[0], p1[1], grubosc), (p2[0], p2[1], grubosc)))
            for j in range(3):
                u, w = tri[j], tri[(j + 1) % 3]
                if (w, u) not in kraw:
                    trojkaty.append(((u[0], u[1], 0.0), (w[0], w[1], 0.0), (w[0], w[1], grubosc)))
                    trojkaty.append(((u[0], u[1], 0.0), (w[0], w[1], grubosc), (u[0], u[1], grubosc)))
        return trojkaty

    return ekstruduj_kompleks_25d(quads, [0.0, grubosc])


def zbuduj_podkladki_5mm_x8():
    p5 = _zbuduj_podkladke_u(5.00)
    trojkaty = []
    for row in range(2):
        for col in range(4):
            trojkaty.extend(_przesun(p5, dx=col * 42.0, dy=row * 46.0))
    return trojkaty


def zbuduj_podkladki_4mm_6mm():
    p4 = _zbuduj_podkladke_u(4.00, karby_prawe=((17.0, 21.0),))
    p6 = _zbuduj_podkladke_u(6.00, karby_prawe=((11.0, 15.0), (23.0, 27.0)))
    trojkaty = []
    for col in range(4):
        trojkaty.extend(_przesun(p4, dx=col * 42.0, dy=0.0))
        trojkaty.extend(_przesun(p6, dx=col * 42.0, dy=46.0))
    return trojkaty


def main():
    modele = [
        ("wzornik_szuflady_movento.stl", zbuduj_wzornik_szuflady_movento(), "Wzornik Blum MOVENTO tyl fi6x10 L+P + stopnie 30/10"),
        ("szablon_prowadnic_movento_korpus.stl", zbuduj_szablon_prowadnic_movento_korpus(), "Szablon prowadnic MOVENTO 760H 38.5x58.5 (40.5/58.5/90.5)"),
        ("szczelinomierze_2_0_i_2_5mm.stl", zbuduj_szczelinomierze(), "Szczelinomierze 2x 2.0mm (2 karby) + 2x 2.5mm (3 karby)"),
        ("podkladki_scienne_U_5mm_x8.stl", zbuduj_podkladki_5mm_x8(), "Podkladki scienne U 5.0mm x8 (ODS=5mm, Domax CPW 6x100)"),
        ("podkladki_scienne_U_4mm_6mm_korekta.stl", zbuduj_podkladki_4mm_6mm(), "Podkladki scienne U 4x 4.0mm (1 karb) + 4x 6.0mm (2 karby)"),
    ]
    for nazwa, trojkaty, nagl in modele:
        vol_cm3, bbox = sprawdz_2manifold(trojkaty, nazwa)
        sciezka = os.path.join(TU, nazwa)
        zapisz_binary_stl(sciezka, trojkaty, nagl)
        dx = bbox[1] - bbox[0]
        dy = bbox[3] - bbox[2]
        dz = bbox[5] - bbox[4]
        masa_100 = vol_cm3 * 1.27
        print(
            f"OK {nazwa}: {len(trojkaty)} tr. | {os.path.getsize(sciezka)} B | "
            f"obrys {dx:.2f}×{dy:.2f}×{dz:.2f} mm | V={vol_cm3:.2f} cm³ "
            f"(~{masa_100:.1f} g PET-G 100%)"
        )


if __name__ == "__main__":
    main()
