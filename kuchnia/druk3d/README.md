# Kuchnia: druk 3D redukcji mimośrodowej `150/125 mm` (`OKUCIA-01` poz. `4.6`)

Katalog zawiera gotowe pliki do druku z dostarczonego filamentu **`Devil Design PET-G Beżowy`** (`OKUCIA-01`, poz. `7.1`) na teksturowanej blasze `PEI` oraz skrypt generatora pozwalający przeliczyć średnicę po pomiarze suwmiarką.

## 1. Zawartość katalogu
- `redukcja_150_125.stl` — pełna redukcja mimośrodowa (asymetryczna) `150/125 mm` typu `nypel–nypel` (mimośród `12,5 mm`, płaska tylna ścianka od strony `KU-WST`, wysokość `140,8 mm`, obrys na stole `152,4 × 153,2 mm`, ścianka `2,4 mm`, masa **`~181,4 g`** `PET-G` przy `1,23 g/cm³` / `187,3 g` przy `1,27 g/cm³`, `1,23 MB`).
- `pierscienie_testowe_150_125.stl` — `2` współśrodkowe pierścienie kontrolne o wysokości `10 mm` (odpowiadają pierwszym `10 mm` obu króćców; `~15–20 min` druku, **`~24,2 g`** `PET-G` przy `1,23 g/cm³` / `25,0 g` przy `1,27 g/cm³`, promieniowy odstęp między pierścieniami `10 mm`).
- `redukcja_150_125.py` — parametryczny generator redukcji w czystym Pythonie (bez zewnętrznych bibliotek).
- `prowadnica_wiertla_8mm.stl` — nakładka kątowa `90°` `U` na krawędź płyty `18 mm` (szczelina `18,20 mm`, `76,0 × 34,2 × 105,0 mm`) pod `2×` łożysko **`SKF 608-2Z`** (`6.7`) + tuleja dystansowa `34,1 mm` obok na stole (`Ø21,75 / Ø17,00`, bryła pełna `~203 g`, przy `4–5` obrysach i `35–40%` wypełnienia realnie `~110–130 g`, `211 KB`).
- `cyrkiel_frezarka_fi160.stl` — uniwersalna płytka cyrkla pod stopę frezarki górnowrzecionowej (`Ø172,0 × 8,2 mm`, `6` fasolek `M4` z zagłębieniami pod łby od strony płyty, gniazdo kołka `Ø5,12 / Ø7,40 mm` w `R = 75,00 mm`, bryła pełna `~211 g`, przy `4–5` obrysach i `35–40%` wypełnienia realnie `~115–135 g`, `274 KB`).
- `tulejka_centrujaca_frez10.stl` — wyjmowana tulejka centrująca (`Ø27,84 / Ø10,18 × 10,0 mm`, **`~7,7 g`**, `141 KB`) do wyosiowania cyrkla na frezie prostym `Ø10,0 mm`.
- `przyrzady_kuchnia.py` — parametryczny generator powyższych `3` przyrządów w czystym Pythonie.

## 2. Kontrola wymiarów przed długim drukiem
1. **Domyślne średnice bazowe po kalibracji przymiarką `PET-G` (`+1,0 mm`):** `--d150 151,0 mm` i `--d125 126,0 mm` (wymiary nominalne rur: `WALTER spiro Ø150` oraz rura w `KU-WS`, `RU1 = 125 mm` wg `kuchnia/pomiary.md`).
   - pierścienie testowe (`H = 10,0 mm`): `OD 149,35 → 149,52 mm` i `124,45 → 124,62 mm`,
   - króćce pełnej redukcji: `OD 149,35 → 150,10 mm` (kołnierz `Ø152,40 mm`) i `124,45 → 125,20 mm` (kołnierz `Ø129,00 mm`).
2. **Najpierw wydrukuj `pierscienie_testowe_150_125.stl`** — to idealny pierwszy test przyczepności `PET-G` na teksturowanej blasze `PEI` i szybka przymiarka pasowania do obu rur przed `3–6`-godzinnym wydrukiem docelowym.
3. Jeśli zmierzona średnica wewnętrzna wymaga dalszej korekty (np. `121,8 mm` dla grubościennego PCV), wygeneruj nowe pliki jednym poleceniem:
   ```bash
   python3 kuchnia/druk3d/redukcja_150_125.py --d125 121.8
   ```
   Dostępne flagi: `--d150`, `--d125`, `--mimosrod`, `--grubosc`, `--n-seg`, `--wyj`, `--bez-testowych`.

## 3. Ustawienia slicera (`Devil Design PET-G` + teksturowana blacha `PEI`)
- **Przygotowanie blachy:** przetrzyj teksturowaną blachę `PEI` dostarczonym **`IPA 99,9%`** (`6.16`), **bez kleju**; wydruk zdejmuj dopiero po całkowitym ostygnięciu stołu.
- **Orientacja:** dokładnie tak jak w plikach `.stl` — redukcja pionowo (`Ø150` na dole), prowadnica wieżą w dół / szczękami `U` w górę, cyrkiel płasko (`z = 0` na stole, kieszenie otwarte do góry).
- **Podpory (`Supports`):** **`WYŁĄCZONE (OFF)`** dla wszystkich `4` plików — maks. kąt zwisu redukcji to `~34°` od pionu, a w prowadnicy `45°`.
- **Adhezja (`Brim`):** opcjonalnie zewnętrzny `4–5 mm` (przy pierścieniach testowych `0–4 mm`, między pierścieniami jest `10 mm` odstępu).
- **Dysza i warstwa:** dysza `0,4 mm`, warstwa `0,20 mm` (pierwsza warstwa `0,20–0,24 mm`, wolniej `25–30 mm/s`).
- **Obrysy (`Walls / Perimeters`) i wypełnienie:**
  - redukcja `150/125`: **`6` obrysów** (= lita, szczelna powietrznie ścianka `2,4 mm`, bez wypełnienia `zig-zag`),
  - przyrządy (`prowadnica_wiertla_8mm`, `cyrkiel_frezarka_fi160`, `tulejka_centrujaca_frez10`): **`4–5` obrysów**, wypełnienie **`35–40% gyroid`**.
- **Temperatury:** dysza `235–240°C`, stół `75–80°C`.
- **Chłodzenie wydruku:** wyłączone dla pierwszych `2–3` warstw, dalej `25–40%`.
- **Szew (`Seam`):** na redukcji `Scarf` lub `Aligned` po płaskiej tylnej stronie (`-Y`).

## 4. Montaż redukcji w skrzynce `KU-WS`
- Wsuwaj redukcję **`płaską ścianką (0°)` w stronę ściany głównej (`KU-WST`)**: króciec `Ø125` (`40 mm` do kołnierza oporowego) w rurę ze ścianki (`RU`), króciec `Ø150` (`38 mm`) w rurę `WALTER spiro Ø150` przechodzącą przez otwór `Ø160` w `KU-SOB-2`.
- Po dopasowaniu na sucho uszczelnij oba styki zbrojoną taśmą aluminiową **`FIXO`** (`4.8`), a cały korpus redukcji owiń z zewnątrz dostarczoną matą **`Bitmat AB-2 2 mm`** (`3.1`, docisnąć wałkiem — spina warstwy i zapewnia `100%` szczelności oraz tłumienie). Wewnątrz `KU-WS` **nie dawać pianki `6 mm`**.
- **Pamiętaj o temperaturze:** `Devil Design PET-G` ma `Tg = 80°C` (praca ciągła `65–70°C`), więc w `KU-WS` na końcu kanału ma duży zapas przy normalnym gotowaniu; wyłącznie w razie pożaru oleju na patelni stal ocynkowana jest niepalna (`A1`).

## 5. Użycie przyrządów w Kroku 1 kuchni (`KU-P1`, `KU-P3`, `KU-SOB-2`)

### Prowadnica wiertła `Ø8 mm` (`prowadnica_wiertla_8mm.stl`)
1. Wciśnij w gniazdo `Ø22,14 mm`: pierwsze łożysko **`SKF 608-2Z` (`6.7`)** do oporu na stożek `45°`, potem wydrukowaną **tuleję dystansową `34,1 mm`**, a na koniec drugie łożysko `608-2Z` (razem `48,1 mm` — tuleja rozpiera wyłącznie zewnętrzne bieżnie).
2. Naklej flagę z taśmy na długim wiertle **`Drel Ø8 × 250 mm` (`6.2`)** w odległości dokładnie **`140,0 mm`** od końca części roboczej (`85,0 mm` w płycie + `55,0 mm` odległości od stopek prowadnicy do wyjścia dolnego łożyska).
3. Nałóż prowadnicę szczękami `U` na krawędź `KU-P1` / `KU-P3`, **najpierw wsuń wiertło na sucho przez `2× 608-2Z` w otwór CNC `Ø8 × 35 mm`**, aby wycentrować przyrząd, dopiero potem zaciśnij prowadnicę ściskiem stolarskim i pogłębiaj partiami do flagi `140,0 mm` (często wycofując wióry).

### Cyrkiel do frezarki `Ø160 mm` (`cyrkiel_frezarka_fi160.stl` + `tulejka_centrujaca_frez10.stl`)
1. W `KU-SOB-2` **przewierć na wylot wiertłem `Ø5 mm`** istniejący nawiert środka CNC `Ø5 × 5 mm` (ten punkt leży w odpadającym krążku `Ø160`).
2. Włóż posiadany **frez prosty `Ø10,0 mm`** we frezarkę (nie włączaj!), nasuń **`tulejka_centrujaca_frez10.stl`** w otwór `Ø28,0 mm` cyrkla i na frez `Ø10,0 mm`, a następnie przykręć cyrkiel do stopy frezarki śrubami `M4` (łby chowają się w zagłębieniach `z = 4,2..8,2` od strony płyty).
3. **WYJMIJ TULEJKĘ CENTRUJĄCĄ przed włączeniem frezarki!**
4. W gniazdo `Ø5,12 / Ø7,40 mm` w `R = 75,00 mm` (od strony płyty) włóż stalowy kołek **`Ø5 mm` z paczki `1D.10`**, osadź kołek w przewierconym środku `KU-SOB-2` (na podkładce z odpadu) i wyfrezuj otwór **`Ø160,0 mm`** (`75 + 5 = 80 mm` promienia) **z obu stron płyty**, schodząc po **`~3 mm` na jedno przejście** (`KU-SOB-2` musi być podparta!).
