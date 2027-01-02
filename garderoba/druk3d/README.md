# Garderoba: przyrządy i podkładki z druku 3D (`Blum MOVENTO`, `ODS = 5 mm`)

Katalog zawiera gotowe binarne pliki `.stl` do druku z dostarczonego filamentu **`Devil Design PET-G Beżowy`** (`OKUCIA-01`, poz. `7.1`) na teksturowanej blasze `PEI` oraz parametryczny skrypt generatora (`przyrzady_garderoba.py`, wyłącznie biblioteka standardowa Pythona).

Wszystkie `5` plików drukuje się **bez podpór (`Supports OFF`)**, dokładnie w orientacji zapisanej w pliku (`z = 0` płasko na stole). Zestaw obsługuje również późniejsze szuflady w przedpokoju (`PP`, te same wymiary `Blum MOVENTO` i `T51.7601`).

## 1. Zawartość katalogu

| Plik | Wymiary na stole (`X × Y × Z`) | Rozmiar | Masa `PET-G` (orient.) | Przeznaczenie |
|---|---|---:|---:|---|
| `wzornik_szuflady_movento.stl` | `56,0 × 27,0 × 54,0 mm` | `59 KB` | `~32–38 g` *(pełna `60,5 g`)* | Dwustronny (`L + P`) wzornik tylnych otworów **`Ø6 × 10 mm`** w krawędzi dna `S1D`/`S2D` (`11 mm` od boku, `7 mm` od spodu dna; `Option – no notching`) + schodki kalibracji ogranicznika głębokości: **`30,0 mm`** (pod `Ø6`) i **`10,0 mm`** (pod `Ø2,5`). |
| `szablon_prowadnic_movento_korpus.stl` | `112,0 × 77,0 × 17,0 mm` | `96 KB` | `~35–42 g` *(pełna `58,5 g`)* | Symetryczny (`L + P`) szablon narożny na półkę `NS-3` / `LS-3` pod prowadnice **`MOVENTO 760H5000S` / `760H6000S`**: oś wkrętów **`38,50 mm` nad półką** (wg `TD-132/1`), otwory `Ø2,65 mm` w **`40,5 / 58,5 / 90,5 mm`** od przodu (`58,5 mm` zaznaczone karbami = **`4.` otwór bloku / baza `37 mm` Blum**). |
| `szczelinomierze_2_0_i_2_5mm.stl` | `88,0 × 66,0 × 24,0 mm` | `20 KB` | `~22–26 g` | `2× 2,00 mm` (`2` karby na stopce, szczelina `SZCZ = 2,0 mm` wokół `GD-F1..F4`) + `2× 2,50 mm` (`3` karby, szczelina aktywacji `TIP-ON BLUMOTION`). Drukowane na boku dla dokładności `±0,05 mm` w osi XY. |
| `podkladki_scienne_U_5mm_x8.stl` | `160,0 × 84,0 × 5,0 mm` | `40 KB` | `~50–58 g` *(`80–100%`)* | `8 szt.` twardych podkładek dystansowych `U` **`5,00 mm`** (`ODS = 5 mm`) za plecy `NT`, `GNT`, `LT`, `GLT` pod wkręt `Domax CPW 6,0 × 100` (`5.2a`) i podkładkę `M6 DIN 9021` (`5.2b`). |
| `podkladki_scienne_U_4mm_6mm_korekta.stl` | `160,0 × 84,0 × 6,0 mm` | `74 KB` | `~48–57 g` *(`80–100%`)* | Zestaw korekcyjny na krzywiznę tynku: **`4 szt. × 4,00 mm`** (`1` karb na prawym boku) + **`4 szt. × 6,00 mm`** (`2` karby na prawym boku). |
| `przyrzady_garderoba.py` | — | — | — | Generator wszystkich `5` plików `.stl` z automatyczną kontrolą zamkniętej siatki `2-manifold`. |

Ponowne wygenerowanie:
```bash
python3 garderoba/druk3d/przyrzady_garderoba.py
```

## 2. Ustawienia slicera (`Devil Design PET-G` + teksturowana blacha `PEI`)
- **Przygotowanie stołu:** przetrzyj blachę `PEI` alkoholem **`IPA 99,9%`** (`6.16`), **bez kleju**; zdejmuj wydruki po całkowitym ostygnięciu.
- **Podpory (`Supports`):** **`WYŁĄCZONE (OFF)`** dla wszystkich `5` plików (otwory `Ø6,18` i `Ø2,65` są pionowe, brak zwisów).
- **Dysza / warstwa:** `0,4 mm`, warstwa `0,20 mm` (pierwsza warstwa `0,20–0,24 mm`, prędkość `25–30 mm/s`).
- **Obrysy i wypełnienie:**
  - `wzornik_szuflady_movento`, `szablon_prowadnic_movento_korpus`, `szczelinomierze_2_0_i_2_5mm`: **`4–5` obrysów**, **`35–40% gyroid`**,
  - `podkladki_scienne_U_5mm_x8`, `podkladki_scienne_U_4mm_6mm_korekta`: **`4` obrysy**, **`80–100%` wypełnienia** (muszą być twarde i niezgniatalne przy dociąganiu kotew `DuoPower 8×65`!).
- **Temperatury i nawiew:** dysza `235–240°C`, stół `75–80°C`, nawiew `OFF` na pierwszych `2–3` warstwach, potem `25–40%`.
- **Brim:** `0 mm` (lub opcjonalnie `3–4 mm` przy `szczelinomierze_2_0_i_2_5mm` dla pewności trzymania pionowych płytek).

## 3. Instrukcja użycia na złożonych już pudłach `GD-SZ1` / `GD-SZ2`

### Krok A — Tylne otwory `2× Ø6 × 10 mm` pod haki prowadnic (`wzornik_szuflady_movento.stl`)
1. Przed pierwszym wierceniem ustaw ogranicznik głębokości na wiertle **`Ø6 mm`**: oprzyj czubek wiertła na płaskim stole tuż obok wzornika (`y = 0`), a ogranicznik dociśnij do **schodka `30,0 mm`** w środkowym wycięciu płetwy (`20,0 mm` przelot wzornika + `10,0 mm` głębokość w tylnej krawędzi dna `S1D`/`S2D`).
2. Odwróć złożoną skrzynkę dnem do góry. Wsuń płetwę wzornika w `13 mm` podcięcie pod dno (`y = 12,0` przylega płasko do spodu dna `S1D`/`S2D`, ścianka `z = 20,0` do tylnej krawędzi dna — nie ma kolizji ze schodkiem `30 mm`!).
3. Dociśnij lewe lico wzornika (`x = 0`) do wewnętrznego lica lewego boku `S1B`/`S2B` i wywierć otwór `Ø6 × 10 mm` przez lewą tuleję (`11 mm` od boku, `7 mm` od spodu dna). Następnie przesuń wzornik do prawego boku (`x = 56` przy prawym boku) i wywierć prawy otwór przez prawą tuleję.

### Krok B — Sprzęgła `Blum T51.7601L` i `T51.7601R` (przód skrzynki `16 mm`, wariant 4-ścienny `D1–D4`)
- W złożonej 4-ściennej skrzynce (`czoło stoi na dnie, dno do końca boków`) sprzęgła `T51.7601L/R` **bazują się same w przednich narożnikach** pod dnem: dociśnij bok sprzęgła do wewnętrznego lica `S1B`/`S2B`, a przedni zaczep do przedniej krawędzi dna `S1D`/`S2D` (zgodnie z rys. `D1–D4` instrukcji `Blum T65.1000.02` i `TD-132/1` str. 19 `1a` — **nie wiercić skośnych otworów `75°`!**).
- Ustaw ogranicznik na wiertle `Ø2,5 mm` na **półce `10,0 mm`** wzornika (środkowe wycięcie po stronie `y = 19..27`), nawierć pionowo (`90°`) po `2` piloty pod dnem przez otwory sprzęgła i przykręć **WYŁĄCZNIE krótkimi wkrętami `Ø3,5 × 15 mm` (`5.5b`)** — NIE `3,5 × 16` ani `4,0 × 16`!

### Krok C — Prowadnice korpusowe `MOVENTO 760H5000S` (`N`) i `760H6000S` (`L`) (`szablon_prowadnic_movento_korpus.stl`)
> **Ważna korekta względem karty technicznej `Blum MOVENTO TD-132/1` (str. 5, 13, 17):**
> 1. **Wysokość osi wkrętów nad półką `NS-3` / `LS-3` (`Y = 876 mm`) wynosi `38,50 mm` (`Y = 914,5 mm`)** — `21 mm` w katalogu to wymiar poziomy (`SKW = LW − 42`), a pionowa wysokość linii wkrętów to **`min. 38 mm`** (oś wkrętów leży `9,5 mm` nad spodem dna `S1D`/`S2D`, które w `model.js` wypada `29,0 mm` nad półką → `29,0 + 9,5 = 38,5 mm`).
> 2. **Głębokość pozioma dla frontu wpuszczanego `18 mm` z `TIP-ON BLUMOTION` (`TD-132/1` str. 13 i 17):** przedni blok szyny `760H` ma `4` otwory co `9 mm`. Bazowy wymiar `37 mm` Blum (dla `X = 18 mm` + `TIP-ON BLUMOTION`: optymalnie **`58,5 mm`**, zakres `57,5–60,5 mm`) dotyczy **`4.` otworu przedniego bloku**, natomiast **`2.` otwór wypada `18 mm` bliżej przodu (`40,5 mm`)**!

1. Szablon jest **symetryczny (`77,0 mm = 2 × 38,50 mm`)** — na lewym i prawym boku wystarczy go obrócić o `180°`. Oprzyj długą krawędź na półce `NS-3` / `LS-3`, a występ oporowy `12 mm` o przednią krawędź boku (`NB-1`/`NP` lub `LB1`/`LB2`, strona występu skierowana do płyty boku).
2. Nawierć `3` płytkie piloty wiertłem `Ø2,5 mm` (możesz użyć półki `10 mm` na wzorniku):
   - **`40,5 mm`** (`2.` otwór przedniego bloku szyny),
   - **`58,5 mm`** *(karby na górnej i dolnej krawędzi szablonu — **`4.` otwór = główna baza Blum**)*,
   - **`90,5 mm`** (otwór `+32 mm` w drugim bloku szyny).
3. Przykręć szyny wkrętami **`Ø3,5 × 16 mm` (`5.5a`)** *(w `18 mm` przegrodzie `NP` w `N` zwróć uwagę, by nie wkręcać z drugiej strony — druga połowa `N` nie ma szuflady)*. Pozostałe wkręty tylnej strefy szyny (dla `NL 500`: `+206 / +224 / +256 mm` od `58,5 mm`; dla `NL 600`: dodatkowo tylny otwór `**` na `~388 mm`) wkręć na wprost przez zamontowaną, wypoziomowaną szynę. **BEZ zderzaka `298.7600`!**
