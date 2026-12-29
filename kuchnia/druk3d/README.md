# Kuchnia: druk 3D redukcji mimośrodowej `150/125 mm` (`OKUCIA-01` poz. `4.6`)

Katalog zawiera gotowe pliki do druku z dostarczonego filamentu **`Devil Design PET-G Beżowy`** (`OKUCIA-01`, poz. `7.1`) na teksturowanej blasze `PEI` oraz skrypt generatora pozwalający przeliczyć średnicę po pomiarze suwmiarką.

## 1. Zawartość katalogu
- `redukcja_150_125.stl` — pełna redukcja mimośrodowa (asymetryczna) `150/125 mm` typu `nypel–nypel` (mimośród `12,5 mm`, płaska tylna ścianka od strony `KU-WST`, wysokość `140,8 mm`, obrys na stole `151,4 × 152,2 mm`, ścianka `2,4 mm`, masa **`~180 g`** `PET-G`, `1,23 MB`).
- `pierscienie_testowe_150_125.stl` — `2` współśrodkowe pierścienie kontrolne o wysokości `10 mm` (odpowiadają pierwszym `10 mm` obu króćców; `~15–20 min` druku, **`~24 g`** `PET-G`, promieniowy odstęp między pierścieniami `10 mm`).
- `redukcja_150_125.py` — parametryczny generator w czystym Pythonie (bez zewnętrznych bibliotek).

## 2. Kontrola wymiarów przed długim drukiem
1. **Zmierz suwmiarką średnicę wewnętrzną** obu rur:
   - rury `WALTER spiro Ø150` (domyślnie `150,0 mm`),
   - rury wychodzącej ze ścianki w `KU-WS` (`RU1 = 125 mm` wg `kuchnia/pomiary.md`).
2. **Najpierw wydrukuj `pierscienie_testowe_150_125.stl`** — to idealny pierwszy test przyczepności `PET-G` na teksturowanej blasze `PEI` i szybka przymiarka pasowania do obu rur przed `3–6`-godzinnym wydrukiem docelowym.
3. Jeśli zmierzona średnica wewnętrzna różni się od `125,0 mm` (np. `121,8 mm` dla grubościennego PCV), wygeneruj nowe pliki jednym poleceniem:
   ```bash
   python3 kuchnia/druk3d/redukcja_150_125.py --d125 121.8
   ```
   Dostępne flagi: `--d150`, `--d125`, `--mimosrod`, `--grubosc`, `--n-seg`, `--wyj`, `--bez-testowych`.

## 3. Ustawienia slicera (`Devil Design PET-G` + teksturowana blacha `PEI`)
- **Przygotowanie blachy:** przetrzyj teksturowaną blachę `PEI` dostarczonym **`IPA 99,9%`** (`6.16`), **bez kleju**; wydruk zdejmuj dopiero po całkowitym ostygnięciu stołu.
- **Orientacja:** dokładnie tak jak w pliku `.stl` — pionowo, szerszym końcem `Ø150` na stole.
- **Podpory (`Supports`):** **`WYŁĄCZONE (OFF)`** — maksymalny kąt zwisu na kołnierzu `Ø125` wynosi `~34°` od pionu.
- **Adhezja (`Brim`):** opcjonalnie zewnętrzny `4–5 mm` (przy pierścieniach testowych `0–4 mm`, między pierścieniami jest `10 mm` odstępu).
- **Dysza i warstwa:** dysza `0,4 mm`, warstwa `0,20 mm` (pierwsza warstwa `0,20–0,24 mm`, wolniej `25–30 mm/s`).
- **Obrysy (`Walls / Perimeters`):** **`6`** (= lita, szczelna powietrznie ścianka `2,4 mm` z samych obrysów koncentrycznych, bez wypełnienia `zig-zag`).
- **Temperatury:** dysza `235–240°C`, stół `75–80°C`.
- **Chłodzenie wydruku:** wyłączone dla pierwszych `2–3` warstw, dalej `25–40%`.
- **Szew (`Seam`):** `Scarf` lub `Aligned` ustawiony po płaskiej tylnej stronie (`-Y`).

## 4. Montaż w skrzynce `KU-WS`
- Wsuwaj redukcję **`płaską ścianką (0°)` w stronę ściany głównej (`KU-WST`)**: króciec `Ø125` (`40 mm` do kołnierza oporowego) w rurę ze ścianki (`RU`), króciec `Ø150` (`38 mm`) w rurę `WALTER spiro Ø150` przechodzącą przez otwór `Ø160` w `KU-SOB-2`.
- Po dopasowaniu na sucho uszczelnij oba styki zbrojoną taśmą aluminiową **`FIXO`** (`4.8`), a cały korpus redukcji owiń z zewnątrz dostarczoną matą **`Bitmat AB-2 2 mm`** (`3.1`, docisnąć wałkiem — spina warstwy i zapewnia `100%` szczelności oraz tłumienie). Wewnątrz `KU-WS` **nie dawać pianki `6 mm`**.
- **Pamiętaj o temperaturze:** `Devil Design PET-G` ma `Tg = 80°C` (praca ciągła `65–70°C`), więc w `KU-WS` na końcu kanału ma duży zapas przy normalnym gotowaniu; wyłącznie w razie pożaru oleju na patelni stal ocynkowana jest niepalna (`A1`).
