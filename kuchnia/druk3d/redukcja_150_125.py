"""Generator parametryczny binarnych plików STL dla redukcji mimośrodowej (asymetrycznej)
150/125 mm typu nypel–nypel (kuchnia, pozycja OKUCIA-01 4.6, KU-WS).

Używa wyłącznie biblioteki standardowej Pythona (bez zewnętrznych zależności).
Uruchomienie z katalogu głównego repozytorium:
    python3 kuchnia/druk3d/redukcja_150_125.py
Przykład zmiany średnicy po pomiarze rury w ścianie suwmiarką (np. 121,8 mm):
    python3 kuchnia/druk3d/redukcja_150_125.py --d125 121.8

Domyślne wymiary wg kuchnia/pomiary.md (RU1 = 125 mm wewn., RU4 = 115 mm) i kuchnia/model.js
(ZPI = 109,5 mm, ZRU = 97,0 mm, YRU = 2564,0 mm -> mimośród dokładnie 12,5 mm w jednej płaszczyźnie;
tylna ścianka od strony KU-WST jest płaska). Domyślne średnice 151,0 / 126,0 mm uwzględniają korektę
+1,0 mm po przymiarce pierścieni testowych PET-G do rzeczywistych rur.
"""
import argparse
import math
import os
import struct


def _ease_lin_quad(u, p=0.15):
    """Płynna funkcja przejścia C1 z [0, 1] na [0, 1] (liniowa w środku, kwadratowa na końcach).
    Dla p = 0.15 maksymalna pochodna wynosi 1 / 0.85 ≈ 1.1765 (łagodny kąt zwisu)."""
    if u <= 0.0:
        return 0.0
    if u >= 1.0:
        return 1.0
    if p <= 0.0:
        return u
    s = 1.0 / (1.0 - p)
    if u < p:
        return (s / (2.0 * p)) * u * u
    if u <= 1.0 - p:
        return (s * p / 2.0) + s * (u - p)
    w = 1.0 - u
    return 1.0 - (s / (2.0 * p)) * w * w


def profil_redukcji(
    d150_rura=151.0,
    d125_rura=126.0,
    luz_150=0.9,
    luz_125=0.8,
    zbieznosc=0.75,
    mimosrod=12.5,
    grubosc=2.4,
    l150=38.0,
    l_stozek=53.0,
    l125=38.0,
    n_stozek=24,
):
    """Zwraca listę stacji (z, cy, r_out, r_in) dla pełnej redukcji mimośrodowej nypel–nypel.

    Orientacja do druku 3D: szerszy króciec Ø150 stoi na stole (z = 0),
    środek węższego króćca Ø125 przesuwa się w -Y o wartość `mimosrod`,
    dzięki czemu tylna ścianka (-Y) pozostaje płaska.
    """
    r150_base = (d150_rura - luz_150) / 2.0
    r150_tip = r150_base - zbieznosc / 2.0
    r125_base = (d125_rura - luz_125) / 2.0
    r125_tip = r125_base - zbieznosc / 2.0

    faza_d = 1.8
    faza_g = 1.8
    kolnierz_150_r = r150_base + 1.15  # OD 152.4 mm dla d150_rura = 151.0
    kolnierz_125_r = r125_base + 1.90  # OD 129.0 mm dla d125_rura = 126.0
    r_cone_start = r150_base + 0.05    # OD 150.2 mm dla d150_rura = 151.0

    # Króciec Ø150 (z = 0 .. l150) z dolną fazą eliminującą efekt stopy słonia.
    stacje = [
        (0.0, 0.0, r150_tip - 0.675, r150_tip - grubosc),
        (faza_d, 0.0, r150_tip, r150_tip - grubosc),
        (l150, 0.0, r150_base, r150_base - grubosc),
    ]

    # Kołnierz oporowy Ø150 (z = 38.0 .. 43.5 dla l150 = 38.0, kąt rampy ok. 29.9°).
    z_c150_a = l150 + 2.0
    z_c150_b = z_c150_a + 1.5
    z_cone_0 = z_c150_b + 2.0
    stacje.extend([
        (z_c150_a, 0.0, kolnierz_150_r, r150_base - grubosc),
        (z_c150_b, 0.0, kolnierz_150_r, r150_base - grubosc),
        (z_cone_0, 0.0, r_cone_start, r_cone_start - grubosc),
    ])

    # Stożek mimośrodowy (z = 43.5 .. 96.5 dla l_stozek = 53.0), stała ścianka pozioma.
    for i in range(1, n_stozek + 1):
        u = i / float(n_stozek)
        f = _ease_lin_quad(u, p=0.15)
        z = z_cone_0 + l_stozek * u
        cy = -mimosrod * f
        r_out = r_cone_start + (r125_base - r_cone_start) * f
        stacje.append((z, cy, r_out, r_out - grubosc))

    # Kołnierz oporowy Ø125 (z = 96.5 .. 102.8, rampa ok. 34.2°, półka oporowa 1.5 mm).
    z_cone_1 = z_cone_0 + l_stozek
    z_c125_a = z_cone_1 + 2.8
    z_c125_b = z_c125_a + 1.5
    z_sp125_0 = z_c125_b + 2.0
    stacje.extend([
        (z_c125_a, -mimosrod, kolnierz_125_r, r125_base - grubosc),
        (z_c125_b, -mimosrod, kolnierz_125_r, r125_base - grubosc),
        (z_sp125_0, -mimosrod, r125_base, r125_base - grubosc),
    ])

    # Króciec Ø125 (z = 102.8 .. 140.8, 40.0 mm ponad półką oporową z_c125_b = 100.8).
    z_top = z_sp125_0 + l125
    stacje.extend([
        (z_top - faza_g, -mimosrod, r125_tip, r125_tip - grubosc),
        (z_top, -mimosrod, r125_tip - 1.0, r125_tip - grubosc),
    ])
    return stacje


def profile_pierscieni_testowych(
    d150_rura=151.0,
    d125_rura=126.0,
    luz_150=0.9,
    luz_125=0.8,
    zbieznosc=0.75,
    grubosc=2.4,
    l150=38.0,
    l125=38.0,
    wysokosc=10.0,
):
    """Zwraca listę dwóch profili pierścieni kontrolnych wys. `wysokosc` (pierwsze 10 mm króćców)."""
    faza = 1.8
    r150_base = (d150_rura - luz_150) / 2.0
    r150_tip = r150_base - zbieznosc / 2.0
    r150_10 = r150_tip + (r150_base - r150_tip) * ((wysokosc - faza) / (l150 - faza))

    r125_base = (d125_rura - luz_125) / 2.0
    r125_tip = r125_base - zbieznosc / 2.0
    r125_10 = r125_tip + (r125_base - r125_tip) * ((wysokosc - faza) / (l125 - faza))

    p150 = [
        (0.0, 0.0, r150_tip - 0.675, r150_tip - grubosc),
        (faza, 0.0, r150_tip, r150_tip - grubosc),
        (wysokosc, 0.0, r150_10, r150_10 - grubosc),
    ]
    p125 = [
        (0.0, 0.0, r125_tip - 1.0, r125_tip - grubosc),
        (faza, 0.0, r125_tip, r125_tip - grubosc),
        (wysokosc, 0.0, r125_10, r125_10 - grubosc),
    ]
    return [p150, p125]


def zbuduj_siatke_rury(profil, n_seg=180):
    """Buduje zamkniętą siatkę 2-manifold z normalnymi skierowanymi na zewnątrz bryły."""
    if len(profil) < 2:
        raise ValueError("Profil musi mieć co najmniej 2 stacje.")
    for i in range(len(profil)):
        z, _, r_out, r_in = profil[i]
        if r_out <= r_in or r_in <= 0.0:
            raise ValueError(f"Nieprawidłowe promienie w stacji {i}: r_out={r_out}, r_in={r_in}")
        if i > 0 and z <= profil[i - 1][0]:
            raise ValueError(f"Współrzędna z musi rosnąć ściśle monotonicznie (stacja {i}).")

    katy = [2.0 * math.pi * j / float(n_seg) for j in range(n_seg)]
    cos_t = [math.cos(a) for a in katy]
    sin_t = [math.sin(a) for a in katy]

    pier_out = []
    pier_in = []
    for z, cy, r_out, r_in in profil:
        pier_out.append([(r_out * cos_t[j], cy + r_out * sin_t[j], z) for j in range(n_seg)])
        pier_in.append([(r_in * cos_t[j], cy + r_in * sin_t[j], z) for j in range(n_seg)])

    trojkaty = []
    m = len(profil)
    for k in range(m - 1):
        o0, o1 = pier_out[k], pier_out[k + 1]
        i0, i1 = pier_in[k], pier_in[k + 1]
        for j in range(n_seg):
            j1 = (j + 1) % n_seg
            trojkaty.append((o0[j], o0[j1], o1[j1]))
            trojkaty.append((o0[j], o1[j1], o1[j]))
            trojkaty.append((i0[j], i1[j1], i0[j1]))
            trojkaty.append((i0[j], i1[j], i1[j1]))

    # Denko dolne (normalna -Z) i denko górne (normalna +Z).
    o_bot, i_bot = pier_out[0], pier_in[0]
    o_top, i_top = pier_out[m - 1], pier_in[m - 1]
    for j in range(n_seg):
        j1 = (j + 1) % n_seg
        trojkaty.append((i_bot[j], o_bot[j1], o_bot[j]))
        trojkaty.append((i_bot[j], i_bot[j1], o_bot[j1]))
        trojkaty.append((i_top[j], o_top[j], o_top[j1]))
        trojkaty.append((i_top[j], o_top[j1], i_top[j1]))

    return trojkaty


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


def zapisz_binary_stl(sciezka, trojkaty, naglowek):
    """Zapisuje trójkąty do standardowego binarnego pliku STL."""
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


def main():
    tu = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(description="Generator STL redukcji mimośrodowej 150/125 nypel–nypel")
    parser.add_argument("--d150", type=float, default=151.0, help="Średnica wewnętrzna rury spiro Ø150 (mm)")
    parser.add_argument("--d125", type=float, default=126.0, help="Średnica wewnętrzna rury w ścianie Ø125 (mm)")
    parser.add_argument("--mimosrod", type=float, default=12.5, help="Przesunięcie osi mimośrodu (mm)")
    parser.add_argument("--grubosc", type=float, default=2.4, help="Pozioma grubość ścianki (mm)")
    parser.add_argument("--n-seg", type=int, default=180, help="Liczba segmentów obwodu")
    parser.add_argument("--wyj", default=os.path.join(tu, "redukcja_150_125.stl"), help="Ścieżka wyjściowego STL redukcji")
    parser.add_argument("--bez-testowych", action="store_true", help="Nie generuj pierścieni testowych")
    args = parser.parse_args()

    profil = profil_redukcji(
        d150_rura=args.d150,
        d125_rura=args.d125,
        mimosrod=args.mimosrod,
        grubosc=args.grubosc,
    )
    trojkaty = zbuduj_siatke_rury(profil, n_seg=args.n_seg)
    naglowek = f"Redukcja mimosrodowa {args.d150:.1f}/{args.d125:.1f} nypel-nypel off={args.mimosrod:.1f}mm"
    zapisz_binary_stl(args.wyj, trojkaty, naglowek)
    print(f"zapisano {args.wyj}: {len(trojkaty)} trójkątów ({os.path.getsize(args.wyj)} B)")

    if not args.bez_testowych:
        sciezka_test = os.path.join(os.path.dirname(os.path.abspath(args.wyj)), "pierscienie_testowe_150_125.stl")
        t_test = []
        for p in profile_pierscieni_testowych(
            d150_rura=args.d150,
            d125_rura=args.d125,
            grubosc=args.grubosc,
        ):
            t_test.extend(zbuduj_siatke_rury(p, n_seg=args.n_seg))
        nagl_test = f"Pierscienie testowe {args.d150:.1f}/{args.d125:.1f} H=10mm PETG"
        zapisz_binary_stl(sciezka_test, t_test, nagl_test)
        print(f"zapisano {sciezka_test}: {len(t_test)} trójkątów ({os.path.getsize(sciezka_test)} B)")


if __name__ == "__main__":
    main()
