# Zbiorczy rejestr zakupów: okucia, materiały, wygłuszenie, wentylacja, LED, druk 3D i narzędzia (`PR`, `GD`, `KU`, `PP`)

Dokument centralny dla użytkownika oraz agentów pracujących przy pokojach `pralnia/` (`PR`), `garderoba/` (`GD`), `kuchnia/` (`KU`) i `przedpokoj/` (`PP`).
Zawiera stan na dzień **`2026-12-12`**: co zostało już kupione/posiadane, co powstaje na drukarce 3D użytkownika, co znajduje się na aktywnej liście zakupowej (`Allegro Smart!`, `IKEA Katowice`, `Castorama / Leroy Merlin Katowice`, `Lidl`) oraz jakie pozycje z `przedpokoj/` czekają na etap zamawiania płyt `PP`.

Powiązane dokumenty:
- Rejestr główny wszystkich zamówień: [wspolne/zamowienia/README.md](README.md)
- Zamówienia płyt CNC (w realizacji): [21850722 (`PR + GD`, zam. `86253/26`)](2026-11-22_centrum-meble_pralnia-garderoba_21825702.md) oraz [21928081 (`KU`)](2026-11-24_centrum-meble_kuchnia_21928081.md)

---

## 1. Metadane, kanały zakupu i słownik statusów

| Pole | Wartość |
|---|---|
| **ID wpisu w rejestrze** | **`OKUCIA-01`** |
| **Data utworzenia** | **`2026-12-12`** |
| **Podstawa w repozytorium** | Gałąź `main`, commit `073b9c8` (po opłaceniu płyt `PR + GD` w `21850722`, opłaceniu płyt `KU` w `21928081` oraz po audytach `kuchnia/audyt/v9.md` i `przedpokoj/audyt/v2.md`) |
| **Zakres pomieszczeń** | **`PR` (`100%` montażowe)**, **`GD` (`100%` montażowe)**, **`KU` (`100%` montażowe)**, **`PP` (wspólne większe paczki + wybrane okucia `TIP-ON` / `T60` z wyprzedzeniem; wszystkie zawiasy i prowadniki `PP` w `6C`)** |
| **Kanały zakupu** | `Allegro Smart!` (12 skonsolidowanych podkoszyków u sprzedawców `≥ 45 PLN`), `IKEA Katowice` (`al. Roździeńskiego 95`), opcjonalna rezerwa `Castorama / LM` i `Lidl` |
| **Orientacyjna wartość puli `do kupienia`** | **`~2 812–3 204 PLN`** *(w tym `Allegro Smart!` `~2 752–3 104 PLN` + `IKEA Katowice` ok. `~60–100 PLN`, zależnie od opcji koronki `Ø160`, płyty `EPDM` i wyboru gałek)* |
| **Tryb składania** | Użytkownik składa zamówienia samodzielnie krok po kroku wg poniższych koszyków *(automatyczne dodawanie przez przeglądarkę zablokowane przez antybota `DataDome`)* |

### Zasady przyjęte z użytkownikiem
1. **Brak zapasowych okuć:** liczone jest czyste zużycie netto bez zapasowych frontów `PR-F8` i `PR-F10` oraz bez zapasowego `TIP-ON` w `KU`. Większe opakowania łączników (`100`/`400`/`500 szt.`) kupowane są celowo jako wspólna pula pod `PR + GD + KU + PP`.
2. **Bez elementów już posiadanych:** odfiltrowane są wszystkie pozycje zadeklarowane jako będące już w domu (sekcja 3).
3. **Dodatkowo potwierdzone w posiadaniu użytkownika:** `cienki przewód 3-żyłowy LED`, `sterownik CCT`, `kotwa chemiczna w kartuszu 300 ml` (z dyszami), `otwornica Ø25 mm`, `wiertło Ø10 mm`, brzeszczoty Bosch do drewna/płyty, wkręty `Simet W40`, lutownica + cyna, tarcze do metalu oraz pełny zestaw bitów (w tym `PH2`, `TX20`, `TX30`, `PZ2`, `PZ3`, `HEX 4 mm`).
4. **Druk 3D z `PETG Beżowy` na teksturowanej blasze `PEI`:** przyrządy warsztatowe i wybrane elementy montażowe (sekcja 4) zastępują drogie wzorniki i otwornicę `Ø160`.
5. **Gałki i uchwyty IKEA:** kupowane stacjonarnie w `IKEA Katowice`; cała reszta skonsolidowana na `Allegro Smart!`, aby nie jeździć po sklepach.

### Słownik statusów pozycji
- **`do kupienia`** — pozycja zweryfikowana, z dobranym wariantem i ilością, czeka na zakup przez użytkownika.
- **`złożone`** — opłacone u dostawcy, w drodze / w realizacji.
- **`dostarczone`** — odebrane lub kupione stacjonarnie, dostępne na budowie.
- **`posiadane`** — urządzenie, materiał lub narzędzie już w posiadaniu użytkownika (nie kupować ponownie).
- **`druk 3D własny`** — element wykonywany przez użytkownika na drukarce 3D z kupowanego filamentu `Devil Design PET-G Beżowy`.
- **`odroczone (etap płyt PP)`** — okucia i materiały specyficzne wyłącznie dla `PP`, odkładane do wdrożenia `przedpokoj/audyt/v2.md` i zamówienia płyt `PP` (chyba że zostaną dorzucone przy okazji u tego samego sprzedawcy).

---

## 2. Indeks dla agentów per pomieszczenie (`PR`, `GD`, `KU`, `PP`)

> Ta sekcja pozwala agentowi pracującemu wyłącznie nad jednym pomieszczeniem szybko sprawdzić, co jest już pokryte w puli wspólnej, co ma użytkownik, co powstaje z druku 3D, a czego jeszcze brakuje.

### `PR` — Pralnia (`pralnia/` — `100%` pokrycia montażowego, płyty `21850722` w realizacji)
- **`do kupienia` (`Allegro Smart!` / `IKEA`):**
  - Zawiasy i prowadniki Blum: `13× 71B3590` (Koszyk 1C) + **`13× 173H7100` z mimośrodem** (Koszyk 1B, zamiast fasolkowych `173L6100`), `2× 79B9590` (Koszyk 1A), `2× 173H7130` (Koszyk 1B), `9× 70T3553` `86°` (Koszyk 1B). *(Fronty zapasowe `PR-F8` i `PR-F10` wyłączone z zakupów zgodnie z decyzją użytkownika).*
  - Łączniki z puli wspólnej (Koszyk 1D): **`154×`** konfirmat `7×50` *(zawiera już `13` ręcznych Wariant B: `PR-KP1`, `PR-KP2`, `PR-KP3`, `PR-LF6`)*, `26×` zaślepka `ABS 14 mm Egger U702 ST9 Kaszmir`, **`14×`** kołek bukowy `Ø8×40` (**skrócić o `2–3 mm` przed wklejeniem**, bo gniazda `20 + 20 = 40 mm` mają `0 mm` luzu na klej; `28` otworów, w tym `12` ręcznych Wariant B).
  - Drobne okucia (Koszyk 1D, 6): `16×` podpórka kołkowa `Ø5`, **`8 kpl.` złączy śrubowych `Ø8 / M6 × 30–40 mm` (`31–40 mm`, pod pakiet `36 mm` — `1D.12`, NIE `30 mm`!)**, `6×` magnes neodymowy `Ø10×3` do `PR-KT1A`/`PR-KT1B`/`PR-KT1C` (`6.14`).
  - Wentylacja (Koszyk 4): wspólna rura `spiro Ø125` `1 m` (`~278 mm` w `PR-F6`/`PR-PT3`).
  - Zamocowania i kątowniki (Koszyk 5): `12×` **`Fischer DuoPower 8×65` + wkręty `6×90 mm`** (ściana betonowa oraz pustak `PR-PB2`/`PR-PB3` wiercony **bez udaru** wiertłem `Bosch CYL-9 Ø8`), wkręty `Ø4,0×16` (prowadniki w pilotach `Ø3×12`), `Ø4,0×30` stożkowe (pasy na dolnych szafkach), `Ø3,5×12` i `Ø3,5×16` (kątowniki), `Ø3,5×30` (`4 szt.` listwa `PR-LF6 → PR-F6`), kątowniki stalowe ocynkowane **magnetyczne** (`9× 25×25` pod `PR-KT1A`/`PR-KT1B`/`PR-KT1C`, `3× 25×25` + `1× 40×40` pod `PR-F6`).
  - Uchwyty (`IKEA Katowice`): `4 op. = 8 szt.` (`7 szt.` na `PR-F1..F5, F7, F9` + `1` wolny) `GUBBARP 116 mm biały` (`003.364.32`).
  - Narzędzia brakujące (Koszyk 6): **otwornica bimetalowa `Volkers BiM Ø127 mm` + adapter `HEX DR-25-325`** (`PR-F6`, `PR-PT3`), `Bosch CYL-9 Ø8`, sednik `Forstner Bosch Ø10` (`Ø10×3` pod magnesy), wiertło stopniowe `7×50` (z ogranicznikiem na `18 mm`) + pogłębiacz `10,4 mm`, znaczniki kołkowe `Ø8`, `2` ściski jednoręczne `300 mm` + `4` narożne `90°`, biały młotek gumowy, przystawka kątowa `90°` + przedłużka `150 mm`, **wzmocniony wyciskacz `300 ml`** (pod `Mamuta`/akryl/silikon).
- **`druk 3D własny` (`PETG Beżowy`):** klocek podporowy `70 × 205 × 23,0 mm` pod `PR-PP1`, `3×` języczek do wyciągania `PR-KT1A`/`PR-KT1B`/`PR-KT1C`, szablon kołków `Ø8` na `608ZZ` (Wariant B), szablon uchwytów `96 mm`, podkładki ścienne `5,0 mm` (`PR-NWT`) i `3,0 mm` (`PR-L1T`/`PR-L2T`, `PR-PB2`/`PR-PB3`), kliny poziomujące `1–3 mm`.
- **`posiadane`:** kratka wentylacyjna (`Ø123 → Ø125`), klej `Wikol`, `Mamut`, biały akryl, silikon bezbarwny, gniazda/puszki/pierścień `Ø60`/`Simet W40`/`Wago`, otwornica `Ø68` (`PR-L1B2`), pralka, suszarka, kuweta, brzeszczoty Bosch do drewna/płyty (`PR-KP1`), krótkie wiertła z ogranicznikami (w tym `Ø4 mm` pod Wariant B), pełny zestaw bitów (`PH2`, `TX20`, `TX30`, `PZ2`, `PZ3`, `HEX 4 mm`), tarcze do metalu.

### `GD` — Garderoba (`garderoba/` — `100%` pokrycia montażowego, płyty `21850722` w realizacji)
- **`do kupienia` (`Allegro Smart!`):**
  - Zawiasy i `TIP-ON` drzwi (Koszyk 1B, 1E): `4× Blum 70T3790.TL` + `4× 173H7100` (`GD-F1`/`GD-F2`), `4× 70T3553` `86°`, **`2 kpl.` długich `TIP-ON 956A1004 + 956A1201`** *(w przegrodzie `GD-GNP` adaptery obu stron rozsunąć o `ΔY ≥ 30 mm`!)*.
  - Szuflady `GD-SZ1` i `GD-SZ2` (Koszyk 1B, 1C, 1D, 1F): `1 kpl. MOVENTO 760H5000S` (`NL=500`), `1 kpl. MOVENTO 760H6000S` (`NL=600`), `2 kpl. T60L7340` (`L1`, `0–20 kg`), `1×` wałek `T60.1125W` (`267 + 609 = 876 mm ≤ 1125 mm`), **obowiązkowo `2 pary` sprzęgieł `L + P` (`2× T51.7601L` + `2× T51.7601R`)** w Koszyku 1B (obie oferty prowadnic `1C.2` i `1D.1` nie zawierają sprzęgieł!), mocowanych do dna `16 mm` bezpiecznymi wkrętami **`Ø3,5 × 15 mm`** (`5.5`).
  - Łączniki, podkładki i drążki (Koszyk 1D, 1F, 5): `117×` konfirmat `7×50`, `34×` konfirmat `5×40` (skrzynki `16 mm`), `6×` zaślepka `ABS 14 mm U702 ST9`, `55×` kątownik komandorek `Kaszmir`, `3` odcinki drążka `Ø25 mm` (`876 mm` `GD-L` + `2 × 534 mm` `GD-N1`/`GD-N2` z puli `2 × 1,5 m`) + `6` rozetek, `4×` zatrzask magnetyczny (`GD-NO-1`/`GD-NO-2`, `1D.13`), `4×` kątownik `20×20`, `~8×` **`Fischer DuoPower 8×65` + wkręty `6×90 mm`**, wkręty `4,0×16`, `3,5×16`, `4,0×30` stożkowe + **podkładkowe `4,0×30` (`5.6`) z podkładkami poszerzanymi `M4 DIN 9021` (`5.12`)** pod fronty `GD-F3`/`GD-F4`, akryl beżowy `Soudal` (`2 tuby`).
  - Wentylacja i narzędzia (Koszyk 4, 6): tuleja `60–80 mm` z rury `spiro Ø125` + taśma alu + **`Volkers BiM Ø127 mm` + adapter `HEX`** (`GD-GLB1`), pogłębiacz `10,4 mm` (licowanie `34` konfirmatów `5×40`), przystawka kątowa `90°` + przedłużka `150 mm`, **wzmocniony wyciskacz `300 ml`**.
- **`druk 3D własny` (`PETG Beżowy`):** wzornik `Blum T65.1000.02` do `MOVENTO`, szczelinomierze `2,0` i `2,5 mm`, **podkładki ścienne `5,0 mm` (`ODS = 5 mm`, plus kilka `4 / 6 mm` na krzywiznę tynku)**, płaskie ślizgacze `2,0 mm`.
- **`posiadane`:** kratka wentylacyjna do `GD-GLB1`, gniazdo/puszka/pierścień `Ø60`/`Simet W40`/`Wago`, otwornica `Ø68` (`GD-LB2`), `Mamut`, silikon bezbarwny, krótkie wiertła z ogranicznikami (w tym `Ø2,5` i `Ø6 mm` pod haki `MOVENTO`), pełny zestaw bitów (`PH2`, `TX20`, `TX30`, `PZ2`, `PZ3`, `HEX 4 mm`), tarcze do metalu.

### `KU` — Kuchnia (`kuchnia/` — `100%` pokrycia montażowego, płyty `21928081` w realizacji)
- **`do kupienia` (`Allegro Smart!` / `IKEA`):**
  - Front `KU-F1` i korpusy (Koszyk 1A, 1B, 1D, 1E): `3× Blum 70T3550.TL` (wkrętami **`Ø3,5 × 15 mm`** z `5.5`), `3× 173H7100` (wkrętami `Ø4,0 × 16`), `1 kpl.` krótki `TIP-ON 956.1004 + 956.1201` (`1E`), `4×` trzpień `Minifix B24` + `4×` puszka `Minifix 15/18` + `4×` kołek `Ø8×30` + `28×` konfirmat `7×50` (`1D`), **`16×` stalowa podpórka płaska „łopatkowa” `Ø5 mm` Z OTWOREM NA WKRĘT, bez dolnego ramienia** (`12` przykręcanych od spodu `Ø3,0×12` do `KU-SOP`/`KU-WSP-1`/`KU-WSP-2` + `4` luzem pod `KU-SOD`, `1D.11`), `2×` krótki `PUSH TO OPEN` (`≤ 47 mm`) + `1×` linka `20 cm` (`KU-WSZ`, `1D.14–15`).
  - LED (Koszyk 2, 6): `5×` profil `MasterLED` czarny wpuszczany `1 m` `12 mm` (z kloszem i `2` zaślepkami w komplecie; `KU-P3` `2 008,9 mm` łączony z `3` kawałków z puli `5 × 1 m` lub zatrzymany `9 mm` wcześniej, `29 mm` przed `KU-SOB-1`) + piłka ręczna do metalu `300 mm` (`6.13`); narożniki `90°` pod `KU-P1` lutowane posiadanym cienkim przewodem `3-żyłowym`, lutownicą i cyną.
  - Wygłuszenie okapu i izolacja (Koszyk 3, 6): **`12 szt.`** `Bitmat AB-2 2 mm`, `2 szt.` `Bitmat K6s 6 mm` *(na górnym łuku poziomej rury `Ø150` pod wieńcem `KU-SOW` zostawić sam `Alubutyl 2 mm` bez pianki `6 mm` wg `KU9-08`!)*, `1 rolka` taśma mikroguma `EPDM 4×30 mm`, **`1 arkusz` lita płyta gumowa `EPDM KKM SEALS 3,0 mm, 65 ShA`** (`KU9-05` dystanse + **`4` wycięte podkładki pod łby `4,2×19`**), `1 szt.` `Scapa 2501` (`6.15`), `1 szt.` `IPA 99,9%` (`6.16`).
  - Kanał okapu `spiro Ø150` (Koszyk 4): `2×` kolano `15° Ø150 WALTER` + `1–2×` mufa `Ø150 WALTER`, **`1 m` rury `spiro Ø150`** (`~78–90 cm` wg bilansu `model.js` — pion docinać na końcu po przymiarce kolan!), `1×` kolano `90° Ø150` z uszczelką (z oferty `FirmaWalter`), **`1×` stalowa ocynkowana redukcja mimośrodowa (asymetryczna) `spiro 150/125`** (przed montażem zmierzyć suwmiarką rurę w ściance `KU`), **taśma perforowana stalowa `17×0,6 mm`** (`KU9-04`), taśma alu zbrojona.
  - Mocowanie półki `KU-P1`/`KU-P3`, wkręty i narzędzia (Koszyk 5, 6): `2× 1 m` pręt `M8 kl. 8.8`, `8×` **`Fischer DuoPower 8×65` + wkręty `6×90 mm`**, **`2×` wąski łącznik płaski `120×20 mm`** pod `KU-P3`/`KU-P1`, wkręty `Ø4,0×16`, `Ø4,2×19 PH2` podkładkowe, `Ø3,5×16`, `Ø3,5×15`, `Ø3,5×12`, `Ø3,0×12`, **`Ø4,0×40` (`3× KU-P1` wyłącznie dla `z ≤ 735 mm`, poza rowkiem LED `z = 753–777 mm`!)**, długie wiertła `300 mm` (`Ø8×300`), `Bosch CYL-9 Ø8`, **wzmocniony wyciskacz `300 ml`** (pod posiadaną kotwę chemiczną `300 ml`).
  - Gałki (`IKEA Katowice`): `6×` wybrana gałka do `KU-FM1..KU-FM6` (śruba `M4` pod `18 mm`).
- **`druk 3D własny` (`PETG Beżowy`):** prowadnica kątowa `90°` z `2` łożyskami `608ZZ` pod otwory `Ø8×85` w `KU-P1`/`KU-P3`, cyrkiel do frezarki pod otwór `Ø160 mm` w `KU-SOB-2`, **dedykowana skrzynka uciosowa `45°` pod profil `MasterLED`**, listwa oporowa `10×10×254 mm` z fasolkami za `KU-WSZ`, przelotka kablowa `Ø25 mm` w `KU-SOT`, szablon do gałek.
- **`posiadane`:** okap `Ciarko DUO 55`, taśma `PAUTIX COB CCT 24V 10 mm` + **sterownik `CCT` + zasilacz + cienki przewód `3-żyłowy LED`**, szuflady `IKEA MAXIMERA` *(sprawdzić w pudełkach obecność szyn korpusowych, eurowkrętów `126887` i `12` zaczepów frontów — jeśli szyny są już w szafkach `METOD`, potrzebne tylko `12` zaczepów pod `KU-FM1..6`)*, kotwa chemiczna **`300 ml`** z dyszami, **otwornica `Ø25 mm`** (`KU-SOT`), **wiertło `Ø10 mm`** (start bez udaru `4 mm` nad płytkami pod `M8`), `Wikol`, `Mamut`, silikon, wałek dociskowy, frezarka + frez prosty, szlifierka kątowa + tarcze do metalu, **lutownica + cyna**, pełny zestaw bitów (`PH2`, `TX20`, `TX30`, `PZ2`, `PZ3`, `HEX 4 mm`), nożyce do blachy, `Wago`.

### `PP` — Przedpokój (`przedpokoj/` — projekt przed `audyt/v2`, płyty jeszcze niezamówione)
- **`do kupienia` teraz z wyprzedzeniem (wspólne koszyki `1B`, `1D`, `1E`, `1F`, `5`):**
  - `1×` wałek `T60.1125W` (`217 + 257 + 257 = 731 mm ≤ 1125 mm` — wystarcza `1 szt.` zamiast `3` wpisanych w `przedpokoj/komponenty.md`!) — Koszyk 1B.
  - Z puli hurtowej (Koszyk 1D): `77×` trzpień `Minifix B24`, `29×` puszka `Minifix 15/18`, `73×` konfirmat `7×50`, `58×` kołek `Ø8×30` (wg `otwory.json`).
  - `TIP-ON` drzwi (Koszyk 1E): `2 kpl.` długi `956A1004 + 956A1201` (`PP-F2`, `PP-F4`), `2 kpl.` krótki `956.1004 + 956.1201` (`PP-F3`, `PP-F5`).
  - Szuflady `PP-SS`, `PP-S1`, `PP-S2` (Koszyk 1F): **`2 kpl.` `Blum T60L7340` (`L1`, `0–20 kg`, `PP-S1`/`PP-S2`) + `1 kpl.` `Blum T60L7540` (`L3`, `15–40 kg` pod ciężką szufladę na buty `PP-SS`)** + drążek `Ø25 mm` `524 mm` z drugiej rury `1,5 m` i `2` rozetki *(sprzęgła `T51.7601` są w komplecie z `766H7000S` w `PP.4`)*.
  - Wkręty i kołki (Koszyk 5): `Ø4,0×16`, `Ø3,5×16`, `Ø3,5×15`, `Ø4,0×30` stożkowe, `~12×` **`Fischer DuoPower 8×65` + wkręty `6×100 mm`** *(dla `ODS = 8 mm`; przed wierceniem w ściance łazienki zmierzyć grubość w `PP-D2`!)*, akryl beżowy.
- **`druk 3D własny` (`PETG Beżowy`):** wzornik `Blum T65.1000.02`, podkładki ścienne `8,0 mm` (`ODS = 8 mm`, zakres `2–8 mm`), płaskie ślizgacze `2,0 mm`.
- **`posiadane`:** robot `MOVA Mobius 60`, kratka wentylacyjna `60×250 mm` (`PP-SDBL`), pierścień dystansowy + `Simet W40` + otwornica `Ø68` (`PP-F6`), gniazdko IP44 / osprzęt / `Wago`, `Mamut`, `Wikol`, silikon.
- **`odroczone (etap płyt PP)` (tabela 6C):** `8× Blum 70T3590.TL` (`PP-F2`, `PP-F3`, `PP-F5`), `4× Blum 70T7590.TL` + `4×` ogranicznik (`70T7553` `110°` lub `70T7553.09` `92°` wg `PP2-02`), `12×` prowadnik `Blum 173H7100` (`0 mm`), `3 kpl. MOVENTO 766H7000S` (`NL=700`, `60 kg`, ze sprzęgłami `T51.7601` w zestawie), `~50–100 szt.` puszki `Minifix 15/16 mm` (`262.26.031`) + zaślepki `Ø17 mm`, **`4×` stalowy kątownik montażowy `30×30×2 mm` z maskownicą (`PP-NS` do muru)**, **`1×` silikonowy odbojnik ścienny drzwi wejściowych `PP-D2`**, **`listwa progowa 3–8 mm` przed tacą `MOVA` (`PP2-08`)**, **`przewód 3×1,5 mm²` + mini-korytko (`PP-SDT`)**, komplet materiałów tacy `MOVA`, uszczelka szczotkowa `4–5 mm` (`530 mm`), dławik `Ø12` + klips, poduszka siedziska `520×683×30`.

---

## 3. Wykaz rzeczy już posiadanych (`status: posiadane`)

| Kategoria | Pozycja posiadana przez użytkownika | Pokoje | Status |
|---|---|---|---|
| **AGD i roboty** | Robot sprzątający `MOVA Mobius 60`, okap `Ciarko DUO 55`, taśma `PAUTIX COB CCT 24V 10 mm` + **sterownik `CCT`** + zasilacz + **cienki przewód `3-żyłowy LED`**, szuflady `IKEA MAXIMERA` *(sprawdzić w pudełkach szyny korpusowe, eurowkręty `126887` i `12` zaczepów frontów — jeśli szyny są już w szafkach `METOD`, potrzebne tylko `12` zaczepów)*, pralka, suszarka, kuweta | `PR`, `KU`, `PP` | **`posiadane`** |
| **Chemia montażowa** | Kotwa chemiczna **`300 ml`** z dyszami, klej do drewna `Wikol` D3, klej hybrydowy `Mamut`, silikon bezbarwny, akryl biały (do białych ścian w `PR`) | `PR`, `GD`, `KU`, `PP` | **`posiadane`** |
| **Wentylacja i elektryka** | Wszystkie kratki wentylacyjne (`PR`, `GD`, `PP`), pierścień dystansowy do puszki `Ø60`, wkręty `Simet W40`, gniazda, puszki natynkowe, złączki `Wago` | `PR`, `GD`, `KU`, `PP` | **`posiadane`** |
| **Elektronarzędzia i lutowanie** | Wkrętarka, młotowiertarka + wiertła `SDS+` do żelbetu, wyrzynarka + brzeszczoty Bosch do drewna/płyty, frezarka górnowrzecionowa + frez prosty, szlifierka kątowa, **lutownica + cyna**, drukarka 3D z teksturowaną blachą `PEI` | wszystkie | **`posiadane`** |
| **Osprzęt i narzędzia ręczne** | Otwornice **`Ø25 mm`** i **`Ø68 mm`**, **wiertło `Ø10 mm`** (start bez udaru `4 mm` nad płytkami w `KU`), krótkie wiertła do drewna z ogranicznikami (`Ø2,5`, `Ø4`, `Ø6`, `Ø7 mm`), **pełny zestaw bitów (`PH2`, `HEX 4 mm`, `TX20`, `TX30`, `PZ2`, `PZ3`)**, **tarcze do cięcia metalu do szlifierki kątowej**, nożyce do blachy, pilnik, `2` ściski stolarskie, wałek dociskowy, nóż, odkurzacz, pompka, poziomica laserowa krzyżowa, suwmiarka, kątownik stolarski, miarka, prosta listwa, detektor przewodów | wszystkie | **`posiadane`** |

---

## 4. Przyrządy i elementy z własnego druku 3D (`status: druk 3D własny`)

- **Materiał:** `Devil Design PET-G 1,75 mm Beige / Beżowy` (Koszyk 7).
- **Ustawienia druku:** teksturowana blacha `PEI` przetarta alkoholem `IPA 99,9%` **bez kleju rozdzielającego**; dysza `235°C`, stół `75–80°C`, nawiew `30–50%`, wolniejsza 1. warstwa (`25–30 mm/s`), `4` obrysy.

| Typ | Element / przyrząd 3D | Pokoje i kody | Zalecane parametry / rola | Status |
|---|---|---|---|---|
| Przyrząd | **Prowadnica kątowa `90°` pod długie wiertło `Ø8`** | `KU` (`KU-P1`, `KU-P3`) | Nakładka `U` na krawędź `18 mm` wys. `55–60 mm` z gniazdami na `2×` łożysko `608ZZ` (`Ø8,00 mm`) w osi `9,0 mm` — pogłębianie `8` otworów z `35` na `85 mm` bez przebicia ścianki `5 mm` | **`druk 3D własny`** |
| Przyrząd | **Samocentrujący szablon do kołków `Ø8`** | `PR` (`PR-KP1`, `PR-KP2`, `PR-KP3`) | Z łożyskiem `608ZZ` pod `12` ręcznych otworów `Ø8×22` (Wariant B) | **`druk 3D własny`** |
| Przyrząd | **Cyrkiel do frezarki górnowrzecionowej** | `KU-SOB-2` (`Ø160`) | Adapter do stopy frezarki pod jedyny duży otwór `Ø160 mm` (`PR`/`GD` `Ø127` tnie koronka `Volkers BiM`) | **`druk 3D własny`** |
| Przyrząd | **Dedykowana skrzynka uciosowa `45°` pod profil `MasterLED`** | `KU` (`KU-P1`, `KU-P3`) | Dopasowane gniazdo na przekrój `16,9 × 5,5 mm` z kołnierzem `23,6 mm` i szczelinami prowadzącymi brzeszczot pod kątem `45°` i `90°` | **`druk 3D własny`** |
| Przyrząd | **Wzornik `Blum T65.1000.02` + szczelinomierze `2,0 / 2,5 mm`** | `GD` (`GD-SZ1`, `GD-SZ2`), `PP` (`PP-SS`, `PP-S1`, `PP-S2`) | Gotowe modele STL do `MOVENTO` (`Ø6×10` w tyle dna i sprzęgła `T51.7601`) + dystanse szczelin frontów | **`druk 3D własny`** |
| Przyrząd | **Szablon narożny do uchwytów / gałek** | `PR` (`96 mm`), `KU-FM1..KU-FM6` | Powtarzalne trasowanie otworów pod `GUBBARP 116` i gałki `METOD` | **`druk 3D własny`** |
| Montaż | **Twarde podkładki ścienne `U` pod wkręt `Ø6`** | `PR` (`3` i `5 mm`), **`GD` (`5,0 mm` pod `ODS = 5 mm` + kilka `4 / 6 mm`)**, `PP` (`8,0 mm` pod `ODS = 8 mm`, `2–8 mm`) | `PETG`, `4` obrysy, `80–100%` wypełnienia — nie zgniatają się przy dociąganiu kotew `DuoPower` | **`druk 3D własny`** |
| Montaż | **Podkładki poziomujące `1–3 mm` i ślizgacze `2,0 mm`** | `PR-L1`/`PR-RD`, `GD`, `PP-SZ`/`PP-SD` | Stała grubość pod stopy korpusów | **`druk 3D własny`** |
| Montaż | **Klocek podporowy `70 × 205 × 23,0 mm`** | `PR-PP1` | `PETG`, `4` obrysy, `35–40% gyroid`, klejony `Mamutem` na gzymsie | **`druk 3D własny`** |
| Montaż | **`3×` języczki `PR-KT1A/B/C`, listwa `KU-WSZ` `10×10×254 mm`, przelotka `Ø25` `KU-SOT`** | `PR`, `KU` | Listwa `KU-WSZ` z fasolkami pod regulację skoku kliku; przelotka z `PETG` lub `TPU` | **`druk 3D własny`** |

> **Czego NIE drukować:** kątowników nośnych półek `GD` (kupujemy komandorki `Kaszmir`), podpórek półek `KU` przy parze/cieple okapu (kupujemy stalowe podpórki łopatkowe `Ø5 mm` z otworem) oraz izolatorów drgań okapu (`KU9-05`, wymagana lita guma `EPDM 65 ShA`).

---

## 5. Korekty techniczne i katalogowe względem plików `komponenty.md`

1. **Wkręty do prowadników Blum w pilotach CNC `Ø3,0 × 12 mm`:** dla wszystkich pokojów (`PR`, `GD`, `KU`, `PP`) stosujemy **`Ø4,0 × 16 mm` PZ2 stożkowe** (w otworze `Ø3,0` wkręt `Ø3,5 × 15` z `komponenty.md` ma zbyt mały zarys gwintu). Natomiast w `16 mm` dnie `GD-S1D`/`GD-S2D` (sprzęgła `T51.7601`) i w `KU-F1` (`70T3550.TL`) stosujemy bezpieczne **`Ø3,5 × 15 mm`**.
2. **Łączenie boków `PR` (`36 mm`), kołki `Ø8 × 40` i fronty `GD-F3`/`GD-F4`:** do pakietów `18 + 18 = 36 mm` (`PR-L2B-2 ↔ PR-NWB-1`, `PR-NWB-2 ↔ PR-KB3`) kupujemy złącza śrubowe `Ø8 / M6` o zakresie **`30–40 mm` (`31–40 mm`)** (nie `30 mm`); kołki `Ø8 × 40` w `PR` skracamy przed klejeniem o `2–3 mm` (`gniazda CNC 20 + 20 = 40 mm`); we frontach `GD-F3`/`GD-F4` stosujemy **wkręty podkładkowe/talerzykowe `4,0 × 30` z podkładkami `M4 DIN 9021`** (płaski łeb i pełne `13 mm` gwintu we froncie).
3. **Kotwienie do ścian `Fischer DuoPower 8 × 65`:** zgodnie z kartą techniczną `Fischer` (`l_v ≥ 65 + 6 + t_fix`) kupujemy same koszulki `8 × 65` oraz oddzielne wkręty **`6 × 90 mm`** (`KU`, `PR`, `GD`) i **`6 × 100 mm`** (`PP` przy `ODS = 8 mm`).
4. **Drzwi wpuszczane `GD-F1` / `GD-F2`:** odbojniki zmienione z krótkich `956.1004` na **długie `956A1004 + 956A1201`** (`ΔY ≥ 30 mm` między stronami w `GD-GNP`). Trzpienie Häfele `Minifix 15` obowiązkowo model **`B24` (`Ø5 × 11 mm`)**, nigdy `B34`.
5. **Korekta katalogowa Blum do `PP2-03` i wybór `L3` pod `PP-SS`:**
   - dla `NL 350–750 mm` (w tym `766H7000S` `NL=700`) **`T60L7340` TO jednostka `L1` (`0–20 kg`)**, a **`T60L7540` TO jednostka `L3` (`15–40 kg`)**; kod `T60L7140` z `audyt/v2.md` dotyczy krótkich szuflad `S1` (`NL 270–320 mm`) i nie pasuje do `NL = 700 mm`.
   - w `OKUCIA-01` kupujemy **`4 kpl. T60L7340` (`L1`: `2 GD + 2 PP-S1/S2`) + `1 kpl. T60L7540` (`L3`: ciężka szuflada na buty `PP-SS`)**.
6. **Optymalizacja wałków `T60.1125W` i drążków `Ø25 mm`:** `1` wałek obsługuje `PP` (`731 mm`), `1` wałek `GD` (`876 mm`) — łącznie **`2 szt.`**. Drążki w paczkomacie `Smart!`: **`2 × 1,5 m`** (`1490 mm`) + `4` osobne rozety (= `8 rozet`).
7. **Wibroizolacja i kanał okapu (`KU`):** lita guma **`EPDM KKM SEALS 3,0 mm, 65 ShA`** (dystanse + `4` podkładki pod łby `Ø4,2 × 19 PH2`); pion `Ø150` na **taśmie perforowanej stalowej `17 × 0,6 mm`** z paskiem `EPDM`; `3` wkręty `4,0 × 40` w `KU-P1` wyłącznie dla **`z ≤ 735 mm`** (poza rowkiem LED); rura `1 m` `spiro Ø150` wystarcza na styk (`~78–90 cm`, docinana na końcu po przymiarce kolan).
8. **Otwornice:** zamiast słabego zestawu `Vorfal` kupujemy **bimetalową `Volkers BiM Ø127 mm` + adapter `HEX DR-25-325`** (pod `3× Ø127` w `PR` i `GD`), bo `Ø25` i `Ø68` użytkownik już ma, a `Ø160` wytnie frezarką z cyrklem 3D (lub opcjonalnie koronką `Volkers BiM Ø160 mm`). Kątowniki `PR` wyłącznie ze stali ocynkowanej magnetycznej.

---

## 6. Kompletny manifest zakupowy

### 6A. Zakupy na `Allegro Smart!` (12 skonsolidowanych podkoszyków — u każdego sprzedawcy `≥ 45 PLN`)

> **Zasada składania koszyków (ważne przy kartach `/produkt/`):** przy wielopozycyjnych podkoszykach (`1B`, `1D`, `3`, `4`, `5`, `6`) nie klikaj „Kup teraz” bezpośrednio na domyślnej ofercie z ogólnego linku `/produkt/`, żeby nie rozbić drobnicy po `3–25 PLN` na wielu sprzedawców bez darmowej dostawy. Wejdź w **„Wszystkie przedmioty sprzedającego”** u jednego wybranego sklepu i dodaj wszystkie pozycje tego podkoszyka z jego oferty, aby cały podkoszyk przekroczył `45 PLN Smart!`.

#### Koszyk 1A — `Oficjalny sklep Blum` (`Smart!`, suma `~62,08 PLN ≥ 45 PLN`)
| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 1A.1 | **Blum `79B9590`** zawias równoległy `95°` CLIP top BLUMOTION `INSERTA` (`PR-F5 ↔ PR-F6`) | `PR` | `2 szt.` | `41,92 PLN` | `do kupienia` | [Blum 79B9590 INSERTA](https://allegro.pl/produkt/zawias-meblowy-wpuszczany-blum-1-x-1-mm-c45a2748-854e-4d2e-8851-faca09f0a6a2) |
| 1A.2 | **Blum `70T3550.TL`** zawias `110°` nakładany **bez sprężyny** na wkręty (`KU-F1`; kliknąć przez „Wszystkie przedmioty sprzedającego” u `Oficjalnego sklepu Blum` po `~6,72 PLN/szt.`, by przekroczyć `45 PLN Smart!` bez zawiasów `PP`; link zapasowy u `MEBLOART_EU` `6,38 PLN/szt.` obok) | `KU` | `3 szt.` | `~20,16 PLN` | `do kupienia` | [Blum 70T3550.TL (zapas. MEBLOART_EU)](https://allegro.pl/produkt/zawias-blum-clip-top-70t3550-tl-110-nakladany-986f6c86-a5d4-4321-b1c7-73235656eb14) |

*(Alternatywa: jeśli wolisz zostawić `70T3550.TL` w Koszyku 1B u `MEBLOART_EU`, dobierz w `1A` u `Oficjalnego sklepu Blum` np. `2×` prowadnik `173H7130` po `~3,32 PLN` = `48,56 PLN`.)*

#### Koszyk 1B — `MEBLOART_EU` (`Smart!`, suma `~190,59–201,19 PLN ≥ 45 PLN`)
| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 1B.1 | **Blum `70T3790.TL`** zawias `110°` wpuszczany **bez sprężyny** `INSERTA` (`GD-F1`, `GD-F2`) | `GD` | `4 szt.` | `44,24 PLN` | `do kupienia` | [Blum 70T3790.TL](https://allegro.pl/oferta/blum-70t3790-clip-top-zawias-110-wpuszczany-12379174557) |
| 1B.2 | **Blum `70T3553`** ogranicznik kąta otwarcia `86°` (`9 PR + 4 GD`) | `PR`, `GD` | `13 szt.` | `27,17 PLN` | `do kupienia` | [Blum 70T3553 86°](https://allegro.pl/produkt/blum-ogranicznik-kata-otwarcia-86-70t3553-761a9840-be1a-452b-a64a-93ff8aaae0e6) |
| 1B.3 | **Blum `T60.1125W`** wałek synchronizacji `1125 mm` (`1× GD` + `1× PP`) | `GD`, `PP` | `2 szt.` | `35,30 PLN` | `do kupienia` | [Blum T60.1125W](https://allegro.pl/oferta/blum-t60-1125w-tip-on-reling-synchronizacji-szary-17737355009) |
| 1B.4 | **Blum `173H7130`** prowadnik `3 mm` z mimośrodem na wkręty (`PR-F6`; wybrać z oferty `MEBLOART_EU`, ew. bezpośrednia karta `do_mebli`) | `PR` | `2 szt.` | `~6,64 PLN` | `do kupienia` | [Blum 173H7130 3 mm](https://allegro.pl/produkt/prowadnik-krzyzakowy-z-regulacja-mimosrodowa-blum-173h7130-3mm-869c0b27-882f-4547-bfac-c243c7ef00f6) |
| 1B.5 | **Blum `173H7100`** prowadnik `0 mm` **z mimośrodem `±2 mm`** na wkręty (`13 PR + 4 GD + 3 KU = 20 szt.` co do sztuki, zamiast fasolkowych z `1C.1`; dodać bezpośrednio w sklepie `MEBLOART_EU` po `~2,98 PLN/szt.`, link obok prowadzi do `MarketStolarski`; `12 szt.` do `PP` odroczone w `6C`) | `PR`, `GD`, `KU` | `20 szt.` | `~49,00–59,60 PLN` | `do kupienia` | [Blum 173H7100 (link ref. 10 szt.)](https://allegro.pl/oferta/clip-prowadnik-0-mm-stalowy-wkrety-spax-12782774862) |
| 1B.6 | **Blum `T51.7601L`** sprzęgło `MOVENTO` **LEWE** z regulacją boczną (`GD-SZ1`, `GD-SZ2`; potwierdzono na żywo brak sprzęgieł w pudełkach `760H5000S` i `760H6000S` — zakup obowiązkowy u `MEBLOART_EU`) | `GD` | `2 szt.` | `~14,12 PLN` | `do kupienia` | [Blum T51.7601L lewe](https://allegro.pl/produkt/blum-t51-7601-movento-sprzeglo-z-regulacja-lewe-9739cc4c-ff5e-4082-8d46-b61738868fc4) |
| 1B.7 | **Blum `T51.7601R`** sprzęgło `MOVENTO` **PRAWE** z regulacją boczną (`GD-SZ1`, `GD-SZ2`; zakup obowiązkowy u `MEBLOART_EU` po `~7,06 PLN/szt.`; w `PP.4` sprzęgła są już w zestawie) | `GD` | `2 szt.` | `~14,12 PLN` | `do kupienia` | [Blum T51.7601R prawe](https://allegro.pl/produkt/blum-t51-7601-movento-sprzeglo-z-regulacja-prawe-6ad7e889-9442-401e-8e99-1b8a594e3538) |

#### Koszyk 1C — `fajneceny` (`Smart!`, suma `~278,86–294,15 PLN ≥ 45 PLN`)
| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 1C.1 | **Blum `71B3590`** sam zawias `110°` CLIP top BLUMOTION `INSERTA` (`kod 9002617768039`, `PR-F1..PR-F4`, `PR-F7`, `PR-F9`; dołączone przez sprzedawcę prowadniki fasolkowe `173L6100` odłożyć, montować mimośrodowe `173H7100` z `1B.5`!) | `PR` | `13 szt.` | `168,87 PLN` | `do kupienia` | [Blum 71B3590 INSERTA](https://allegro.pl/produkt/blum-zawias-71b3590-clip-top-blumotion-inserta-9749b69e-d957-40d9-896b-62123c057b2f) |
| 1C.2 | **Blum `MOVENTO 760H5000S`** (`NL=500 mm`, `40 kg`, L+P) dla `GD-SZ1` *(uwaga: domyślny link kieruje czasem na `550 mm` za `125,28 PLN` — ręcznie wybrać wariant **`500 mm`** u `fajneceny` za `109,99 PLN`)* | `GD` | `1 kpl.` | `109,99–125,28 PLN` | `do kupienia` | [Blum MOVENTO 760H5000S](https://allegro.pl/produkt/prowadnica-blum-movento-760h5000s-40kg-cichy-domyk-514032e5-fb72-4b73-a059-460e05abcc8a) |

#### Koszyk 1D — Hurtownia stolarska (`DrewmaxPulawy` / 1 wspólny sprzedawca okuć meblowych, `Smart!`, suma `~378,72–403,72 PLN ≥ 45 PLN`)
*(Wszystkie pozycje `1D.2–1D.15` dodać z „Wszystkie przedmioty sprzedającego” u **JEDNEGO** sprzedawcy okuć meblowych `Smart!` — np. `DrewmaxPulawy`, sprawdzając także `Minifix 16 mm` oraz `MOVENTO 766H7000S` na etap `PP` — aby uniknąć osobnych kosztów wysyłki za drobnice po `2,50–15 PLN`.)*

| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 1D.1 | **Blum `MOVENTO 760H6000S`** (`NL=600 mm`, `40 kg`, L+P, bez sprzęgieł w pudełku) dla `GD-SZ2` | `GD` | `1 kpl.` | `166,05 PLN` | `do kupienia` | [Blum MOVENTO 760H6000S](https://allegro.pl/produkt/blum-760h6000s-prowadnica-movento-600mm-40kg-3c677c92-eb0f-4076-9e4b-7786f15acce0) |
| 1D.2 | **Trzpień Häfele `Minifix B24`** Euro `Ø5 × 11 mm` (`262.27.029`; `4 KU + 77 PP = 81 szt.`) | `KU`, `PP` | `1 op. (100 szt.)` | `39,00 PLN` | `do kupienia` | [Trzpień Häfele Minifix B24 100 szt.](https://allegro.pl/oferta/trzpien-minifix-surowy-b24-5-11mm-hafele-100szt-18053443809) |
| 1D.3 | **Puszka Häfele `Minifix 15` do płyty `18 mm`** (`262.26.034`; `4 KU + 29 PP = 33 szt.`; u `DrewmaxPulawy` także `50 szt.` za `17 PLN`) | `KU`, `PP` | `1 op. (100 szt.)` | `17,00–32,00 PLN` | `do kupienia` | [Puszka Häfele Minifix 15/18 100 szt.](https://allegro.pl/oferta/zlacze-mimosrodowe-minifix-hafele-zlaczka-15mm-zestaw-100szt-17905249526) |
| 1D.4 | **Konfirmat `7 × 50 mm`** (`154 PR + 117 GD + 28 KU + 73 PP = 372 szt.` netto) | `PR`, `GD`, `KU`, `PP` | `4 op. (400 szt.)` | `~48,00 PLN` | `do kupienia` | [Konfirmat 7x50 mm 100 szt.](https://allegro.pl/produkt/konfirmat-7-mm-x-50-mm-100-szt-e6cde96e-34c3-4be8-8341-994bc69a0ee1) |
| 1D.5 | **Konfirmat `5 × 40 mm`** (`GD-S1*`, `GD-S2*`: `34 szt.`) | `GD` | `1 op. (100 szt.)` | `7,99 PLN` | `do kupienia` | [Konfirmat 5x40 mm 100 szt.](https://allegro.pl/produkt/konfirmat-5-mm-x-40-mm-100-szt-efa0be20-e68c-4823-94b9-7339dbf14765) |
| 1D.6 | **Zaślepki ABS `14 mm` Egger `U702 ST9 Kaszmir`** (`26 PR + 6 GD = 32` widoczne łby) | `PR`, `GD` | `2 listki (50 szt.)` | `7,98 PLN` | `do kupienia` | [Zaślepki ABS 14 mm Kaszmir U702 ST9](https://allegro.pl/oferta/zaslepki-mebl-samoprzylepne-abs-14mm-kaszmir-u702-st9-egger-17682318995) |
| 1D.7 | **Kołki bukowe `Ø8 × 40 mm`** (`14 szt.` netto `PR`: `28` otworów `Ø8 × 20` — **skrócić każdy kołek o `2–3 mm` przed wklejeniem**, ponieważ `20 + 20 = 40 mm` zostawia `0 mm` luzu na klej!) | `PR` | `1 op. (100 szt.)` | `~8,30 PLN` | `do kupienia` | [Kołki bukowe 8x40 mm 100 szt.](https://allegro.pl/produkt/kolki-meblowe-montazowe-drewniane-bukowe-8x40mm-100-szt-19785929-5ff4-4aea-a0b7-c4fe1c2761b5) |
| 1D.8 | **Kołki bukowe `Ø8 × 30 mm`** (`4 KU + 58 PP = 62 szt.` wg `otwory.json`) | `KU`, `PP` | `1 op. (100 szt.)` | `8,29 PLN` | `do kupienia` | [Kołki bukowe 8x30 mm 100 szt.](https://allegro.pl/produkt/kolki-meblowe-montazowe-drewniane-bukowe-8x30mm-100-szt-54a2be8f-87b6-4338-93a9-8dad28320313) |
| 1D.9 | **Kątownik meblowy „komandorek” `Kaszmir`** (`55 GD` + ew. półki; *uwaga: do kotwienia `PP-NS` do muru użyć stalowych kątowników z `6C`*) | `GD`, `PP` | `1 op. (100 szt.)` | `24,22 PLN` | `do kupienia` | [Kątownik komandorek Kaszmir 100 szt.](https://allegro.pl/oferta/katownik-komandorek-kaszmir-plastikowy-100szt-18263045122) |
| 1D.10 | **Podpórka półki kołkowa metalowa `Ø5 mm`** | `PR` (`16 szt.`) | `1 op. (20 szt.)` | `2,49 PLN` | `do kupienia` | [Podpórka kołkowa 5 mm 20 szt.](https://allegro.pl/produkt/fi-5mm-podporka-kolkowa-metalowa-pod-polke-wspornik-20-sztuk-854eda5c-2b4e-424e-b869-64cfd328a475) |
| 1D.11 | **Stalowa podpórka półki płaska „łopatkowa” `Ø5 mm` Z OTWOREM NA WKRĘT, bez dolnego ramienia** (`KU`: `16 szt.` — oś otworu CNC `3,0 mm` pod półką, `0 mm` dolnej płetwy nad okapem `Ciarko DUO 55`! Wybrać w hurtowni `1D` wariant **z fabrycznym otworem na wkręt `Ø3,0 × 12 mm`** dla `12` pkt. `KU-SOP`, `KU-WSP-1`, `KU-WSP-2` [pod `KU-SOD` `4 szt.` wchodzą luzem bez wkrętów]) | `KU` (`16 szt.`) | `1 op. (50–100 szt., min. 20 szt.)` | `~8,00–12,00 PLN` | `do kupienia` | [Podpórki półki fi 5 z otworem](https://allegro.pl/listing?string=podp%C3%B3rka%20p%C3%B3%C5%82ki%20fi%205%20z%20otworem) |
| 1D.12 | **Złącza meblowe śrubowe `Ø8 mm / M6` o zakresie `30–40 mm` (`31–40 mm`, do pakietu boków `18 + 18 = 36 mm`)** (`PR`: `8 kpl.` na styki `PR-L2B-2 ↔ PR-NWB-1` i `PR-NWB-2 ↔ PR-KB3` w strefie `z = 210–550 mm` — **NIE kupować krótkich `30 mm`!** Wybrać małą paczkę `20–100 szt.` u sprzedawcy `1D`) | `PR` | `1 op. (20–100 kpl.)` | `~9,00–15,00 PLN` | `do kupienia` | [Złącze śrubowe fi 8 M6 31-40 mm](https://allegro.pl/produkt/zlacze-meblowe-srubowe-fi8-31-40-nikiel-do-laczenia-plyt-meblowych-100szt-25ea76b7-15cc-4318-8f55-b8cdb01b482e) |
| 1D.13 | **Zatrzaski magnetyczne meblowe z blaszkami** (`GD-NO-1`, `GD-NO-2`) | `GD` | `1 kpl. (4 szt.)` | `~12,00 PLN` | `do kupienia` | [Zatrzask magnetyczny 4 szt.](https://allegro.pl/produkt/zatrzask-magnetyczny-do-szafek-neodymowy-magnes-4-szt-6f6e6b54-6910-4eec-86e7-cdc454bab0a8) |
| 1D.14 | **Odbojnik magnetyczny `PUSH TO OPEN` krótki** (`≤ 47 mm`, `KU-WSZ`) | `KU` | `2 szt.` | `13,40 PLN` | `do kupienia` | [Odbojnik PUSH TO OPEN krótki](https://allegro.pl/produkt/odbojnik-magnetyczny-push-to-open-krotki-bezuchwytowe-otwieranie-bialy-b766a962-f806-4fc9-bc90-36278c36001a) |
| 1D.15 | **Linka / ogranicznik otwarcia `20 cm`** (`KU-WSZ` nad płytą) | `KU` | `1 szt.` | `~7,00 PLN` | `do kupienia` | [Ogranicznik otwarcia 20 cm](https://allegro.pl/produkt/ogranicznik-otwarcia-szafki-tworzywo-d8ae274e-3cdb-49c4-9fa3-54db18d28bfb) |

#### Koszyk 1E — `JSTPremium` (`Smart!`, suma `~158,04–166,04 PLN ≥ 45 PLN`)
| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 1E.1 | **Blum `TIP-ON` DŁUGI biały `956A1004` + `956A1201`** (`2× GD-F1/F2`, `2× PP-F2/F4`; w przegrodzie `GD-GNP` adaptery lewych i prawych drzwi **rozsunąć w pionie o `ΔY ≥ 30 mm`**, aby wkręty `16 mm` z obu stron się minęły!) | `GD`, `PP` | `4 kpl.` | `93,04 PLN` | `do kupienia` | [Blum TIP-ON długi 956A1004 + 956A1201](https://allegro.pl/produkt/blum-zestaw-tip-on-956a1004-956a1201-bialy-764d8b71-6cb8-497f-981f-5aa2fd2c54ae) |
| 1E.2 | **Blum `TIP-ON` KRÓTKI biały `956.1004` + `956.1201`** (`1× KU-F1`, `2× PP-F3/F5`) | `KU`, `PP` | `3 kpl.` | `~65,00–73,00 PLN` | `do kupienia` | [Blum TIP-ON krótki 956.1004 + 956.1201](https://allegro.pl/produkt/tip-on-956-1004-adapter-956-1201-blum-krotki-bialy-192fd501-c805-4c03-a701-ccc4bb68b1ec) |

#### Koszyk 1F — Jednostki `TIP-ON BLUMOTION` (`4× L1 + 1× L3`) oraz drążki szafowe `Ø25 mm` (`Smart!`, suma `~400,64–425,37 PLN`)
*(Uwaga: `1F.1` + `1F.2` kupić razem u jednego sprzedawcy Blum [`≥ 350 PLN Smart!`], a `1F.3` u sprzedawcy akcesoriów szafowych [`≥ 50 PLN Smart!`].)*

| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 1F.1 | **Blum `T60L7340`** jednostka `TIP-ON BLUMOTION L1` (`0–20 kg`, `NL 350–750 mm`, z zabierakami i `2× T60.000D`: `2× GD-SZ1/GD-SZ2` + `2× PP-S1/PP-S2`) | `GD` (`2`), `PP` (`2`) | `4 kpl.` | `271,64 PLN` | `do kupienia` | [Blum T60L7340 L1](https://allegro.pl/produkt/prowadnica-dolnego-montazu-blum-tip-on-blumotion-do-legrabox-movento-fb845afc-b312-4ad1-b3e1-ae1d4018b132) |
| 1F.2 | **Blum `T60L7540`** jednostka `TIP-ON BLUMOTION L3` (`15–40 kg`, `NL 350–750 mm` — kompatybilna z `MOVENTO 766H7000S NL=700`: `1×` ciężka szuflada na buty `PP-SS`; dodać z oferty tego samego sprzedawcy Blum co `1F.1`) | `PP` (`1`) | `1 kpl.` | `~79,00–88,73 PLN` | `do kupienia` | [Blum T60L7540 L3 15-40 kg](https://allegro.pl/produkt/prowadnica-blum-tip-on-blumotion-l3-obciazenie-15-40-kg-7fa25e65-65ba-4e0e-a549-8c15ffbf026c) |
| 1F.3 | **Drążek szafowy `Ø25 mm` chrom `1,5 m` (`1490 mm`) + `2` rozety** + **`4` osobne rozety** (`= 3 mb` i `8 rozet`, u jednego sprzedawcy za `≥ 45 PLN Smart!`) | `GD` (`3`), `PP` (`1`) | `2 zest. + 4 roz.` | `~50,00–65,00 PLN` | `do kupienia` | [Drążek 25 mm 1,5 m + 2 rozety](https://allegro.pl/produkt/drazek-meblowy-25mm-do-szafy-1-5m-2-rozety-chrom-6be5a491-f735-4835-8ad4-619a090612c3) |

#### Koszyk 2 — `lvt_oswietlenie` (`Smart!`, suma `56,95 PLN ≥ 45 PLN`)
| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 2.1 | **Profil wpuszczany `MasterLED` czarny `1 m`, `12 mm` + klosz mleczny + `2` zaślepki w komplecie** (`KU-P1` `359,7 + 627,6 mm` na `1` odcinku, `KU-P3` `2 008,9 mm` składany z `3` kawałków z puli `5 × 1 m` albo zatrzymany `9 mm` wcześniej, `29 mm` przed `KU-SOB-1`) | `KU` (`KU-P1`, `KU-P3`) | `5 szt.` | `56,95 PLN` | `do kupienia` | [Profil MasterLED czarny 1 m 12 mm](https://allegro.pl/produkt/profil-do-led-masterled-wpuszczany-czarny-1-m-12-mm-klosz-mleczny-eb8577b7-0702-4672-a683-335ed40c7f5b) |

*(Usunięto klikane złączki kątowe `COB 10 mm`: ich obudowa `~12,2 × 5,0 mm` nie mieści się pod kloszem wpuszczanego profilu `7,0 mm` [`~3,8 mm` światła]. Oba narożniki `90°` pod `KU-P1` połączyć przez **lutowanie krótkich mostków z posiadanego cienkiego przewodu `3-żyłowego`** posiadaną lutownicą i cyną, z cienkim paskiem izolacji pod lutem na dnie aluminiowego profilu.)*

#### Koszyk 3 — Wygłuszenie okapu (`bitmat_pl`, `Smart!` `202,11 PLN ≥ 45 PLN`) + lita guma `EPDM 3 mm` (`KKM SEALS`, suma łączna `~231,11–261,11 PLN`)
| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 3.1 | **Mata butylowa Alubutyl `Bitmat AB-2` `2,0 mm`** (`25 × 50 cm` z rolki w 1 kawałku = `1,5 m²`, z zapasem na zakładki; `bitmat_pl`) | `KU` | `12 szt.` | `117,36 PLN` | `do kupienia` | [Bitmat AB-2 mata 2 mm](https://allegro.pl/oferta/bitmat-ab2-mata-wygluszajaca-butylowa-1m2-2mm-tlumienie-wibracji-drgan-13182271394) |
| 3.2 | **Pianka kauczukowa `Bitmat K6s` `6 mm`** (`50 × 100 cm` = `1,0 m²`; `bitmat_pl`; *uwaga wg `kuchnia/audyt/v9.md`: nad poziomą rurą `Ø150` pod wieńcem `KU-SOW` jest `8 mm` prześwitu, więc na górnym łuku odcinka poziomego zostawić sam `Alubutyl 2 mm` bez pianki `6 mm`!*) | `KU` | `2 szt.` | `47,66 PLN` | `do kupienia` | [Bitmat K6s pianka 6 mm](https://allegro.pl/produkt/pianka-bitmat-k6s-pianka-tlumiaca-6-mm-50x100-cm-wygluszajaca-szum-a703894b-e275-4f2c-9390-140290642094) |
| 3.3 | **Taśma samoprzylepna mikroguma `EPDM Bitmat` `4 × 30 mm × 10 m`** (`bitmat_pl`) | `KU` (`KU-SOB-2`, `KU-SOP`, `KU-WSB-2`, pion) | `1 rolka` | `37,09 PLN` | `do kupienia` | [Taśma EPDM Bitmat 4x30 mm](https://allegro.pl/produkt/tasma-izolacyjna-bitmat-epdm-4-mm-x-30-mm-x-10-m-8d482416-e879-43d0-a193-028bf8ccc53b) |
| 3.4 | **Płyta gumowa LITA `EPDM KKM SEALS` `3,0 mm`, `65 ShA`** (`KU9-05` `4` dystanse między okapem a bokami + wyciąć **`4` małe podkładki pod łby wkrętów okapu `5.7`**; wariant `50 × 120 cm` za `59,00 PLN` sam osiąga `Smart! ≥ 45 PLN`, alternatywnie `30 × 100 cm` za `29,00 PLN + dostawa`) | `KU` | `1 arkusz` (`30×100` lub `50×120 cm`) | `29,00–59,00 PLN` | `do kupienia` | • [Lita guma EPDM 3 mm 30x100 cm (29 PLN)](https://allegro.pl/produkt/plyta-gumowa-epdm-kkm-seals-3-mm-30x100-cm-2436716c-0797-44fd-b7c3-f5493e96de55)<br>• [Lita guma EPDM 3 mm 50x120 cm (59 PLN Smart!)](https://allegro.pl/produkt/plyta-gumowa-kkm-seals-epdm-3-mm-120-cm-czarna-ae2e78a9-77cf-4006-8f07-bfebbd0cbc6c) |

*(Uwaga: `Scapa 2501` i `IPA 99,9%` zostały przeniesione do Koszyka 6, aby nie szły jako paczki `< 45 PLN` — opcjonalnie odtłuszczacz w sprayu i taśmy można też dobrać bezpośrednio w sklepie `bitmat_pl`.)*

#### Koszyk 4 — Wentylacja `spiro Ø150` i `Ø125` (1 hurtownia HVAC na `Allegro Smart! ≥ 45 PLN`, np. `FirmaWalter`, suma `~234,00–267,85 PLN`)
*(Wszystkie elementy wentylacji `4.1–4.8` dodać z „Wszystkie przedmioty sprzedającego” w **JEDNYM sklepie HVAC `Smart!`** — np. `FirmaWalter`, również `4.4` i `4.6`, aby uniknąć osobnych paczek poniżej `45 PLN`.)*

| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 4.1 | **Kolano tłoczone `15° Ø150` z uszczelką EPDM `WALTER`** | `KU` | `2 szt.` | `56,58 PLN` | `do kupienia` | [Kolano 15° fi 150 WALTER](https://allegro.pl/produkt/kolano-z-uszczelka-15st-150-ocynk-spiro-walter-79632907-0ec6-41fb-8874-b1f46d4d66e0) |
| 4.2 | **Mufa `Ø150` ocynk `WALTER`** (`1 szt.` między kolanami `15°` + krótki pierścień z rury `spiro Ø150` na króciec okapu wg `kuchnia/komponenty.md`, lub `2 szt.` mufy dla maksymalnego skrócenia króćca) | `KU` | `1–2 szt.` | `9,84–19,68 PLN` | `do kupienia` | [Mufa fi 150 WALTER](https://allegro.pl/produkt/mufa-zlaczka-mufowa-150-ocynk-spiro-walter-bcbc7f4b-18ff-4459-be8a-4db50bebd77a) |
| 4.3 | **Rura `spiro` sztywna ocynk `Ø150 mm`, `1 m`** (`nasadka na króciec ~65 mm + pion ~460–520 mm + poziom ~250–312 mm = ~775–897 mm` z `1000 mm` — wystarcza z zapasem `~10–22 cm`; **najdłuższy odcinek pionowy docinać na końcu po przymiarce kolan!**) | `KU` | `1 szt.` | `31,99 PLN` | `do kupienia` | [Rura spiro fi 150 mm 1 m](https://allegro.pl/oferta/rura-spiro-150-mm-1-mb-sztywna-kanal-wentylacyjny-wentylacyjna-16054780142) |
| 4.4 | **Kolano tłoczone `90° Ø150` z uszczelką EPDM** *(wybrać z oferty tego samego sprzedawcy HVAC co `4.1–4.3`, tj. `FirmaWalter`, zamiast osobnej oferty `_WENTHOUSE` za `40 PLN < 45 PLN`!)* | `KU` | `1 szt.` | `38,99–43,00 PLN` | `do kupienia` | [Kolano 90° fi 150 z uszczelką](https://allegro.pl/produkt/kolano-wentylacyjne-wenthouse-150-mm-z-uszczelka-90st-5197b535-5a0a-4c47-8c22-7fefb59c19e5) |
| 4.5 | **Rura `spiro` sztywna ocynk `Ø125 mm`, `1 m`** (`PR` `~278 mm` + tuleja `GD-GLB1` `60–80 mm`) | `PR`, `GD` | `1 szt.` | `~27,50 PLN` | `do kupienia` | [Rura spiro fi 125 mm 1 m](https://allegro.pl/produkt/rura-spiro-125-mm-1-mb-sztywna-kanal-wentylacyjny-wentylacyjna-087973b2-7c20-459d-9c5d-50a982bd1307) |
| 4.6 | **Redukcja mimośrodowa (asymetryczna / boczna) STALOWA OCYNKOWANA `spiro 150/125 mm`** (`nypel–nypel`, np. `Alnor RSLL-150-125` z uszczelkami EPDM lub `RSL-150-125`, z jedną płaską ścianką przesuwającą oś o `12,5 mm` — **NIE symetryczna `RPC` i NIE plastik `PCV`!** Przed montażem zmierzyć suwmiarką rurę w ściance `KU` [`Ø125 wewn.` vs `PCV Ø125 zewn.`]) | `KU` (`KU-WS`) | `1 szt.` | `~25,00–45,00 PLN` | `do kupienia` | [Redukcja 150/125 asymetryczna ocynk — oferty Allegro](https://allegro.pl/listing?string=redukcja%20150%20125%20asymetryczna%20ocynk) |
| 4.7 | **Taśma perforowana montażowa stalowa `17 × 0,6 mm` (`25 m`)** (`KU9-04`) | `KU` | `1 rolka` | `21,50 PLN` | `do kupienia` | [Taśma perforowana 17x0,6 mm](https://allegro.pl/produkt/tasma-perforowana-montazowa-0-6x17mm-25m-spiro-381b065e-8a52-4c44-b03c-22254ed435a7?fromVariant=11042929053) |
| 4.8 | **Taśma aluminiowa zbrojona `48 mm × 50 m`** | `KU`, `GD` | `1 rolka` | `22,60 PLN` | `do kupienia` | [Taśma aluminiowa zbrojona 48 mm](https://allegro.pl/produkt/tasma-aluminiowa-montazowa-zbrojona-samoprzylepna-tafs-48-mm-50-mb-fixo-e17fdc10-94f4-419d-8fbb-6f0f7cd26ee9) |

#### Koszyk 5 — Zamocowania, kołki `DuoPower 8×65` + wkręty `6×90`/`6×100`, wkręty `3,5×15` i podkładkowe `4×30`, `M4 DIN 9021`, pręty `M8 kl. 8.8`, kątowniki i akryl (1 hurtownia zamocowań na `Allegro Smart! ≥ 45 PLN`, suma `~235,16–276,28 PLN`)
*(Wszystkie pozycje `5.1–5.14` dodać u **JEDNEGO** dużego sprzedawcy zamocowań `Smart!`, wchodząc w jego sklep z oferty `5.1`, `5.2` lub `5.4`.)*

| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 5.1 | **Kołki rozporowe `Fischer DuoPower 8 × 65 mm` (same koszulki `538251`)** (`12 PR + ~8 GD + 8 KU + ~12 PP = 40 pkt.` + `10` zapasu) | wszystkie | `1 op. (50 szt.)` | `~24,38–32,00 PLN` | `do kupienia` | [Fischer DuoPower 8x65 50 szt.](https://allegro.pl/produkt/kolek-rozporowy-duopower-8x65-mm-op-50-szt-1e3e4540-0ec2-4029-bc82-553723bc73a9) |
| 5.2 | **Wkręty do kołków `8 × 65`: `Ø6,0 × 90 mm` (`KU`, `PR`, `GD`) + `Ø6,0 × 100 mm` (`PP` przy `ODS = 8 mm`)** *(wg karty technicznej `Fischer`: minimalna długość = `65 + 6 + grubość pleców z dystansem`; przed wierceniem w ściance łazienki zmierzyć grubość w `PP-D2`!)* | wszystkie | `50 szt. 6×90 + 50 szt. 6×100` | `~30,00–38,00 PLN` | `do kupienia` | • [Wkręty talerzowe Klimas WKCP 6x90 50 szt.](https://allegro.pl/produkt/wkrety-ciesielskie-wkret-met-wkcp-06090-6x90-mm-50-szt-b9ce3e2c-0c64-4b4a-bb04-a70b246322f7)<br>• [Wkręty talerzowe Klimas WKCP 6x100 50 szt.](https://allegro.pl/produkt/wkrety-do-drewna-klimas-wkret-met-6-x-100-mm-50-szt-6b52d1b2-75d8-448d-9b10-8389f86181ba) |
| 5.3 | **Pręt gwintowany `M8` klasa `8.8` ocynk, `1 m`** (wybrać wariant `M8 kl. 8.8`; `8` szpilek po `160 mm`) | `KU` (`KU-P1`, `KU-P3`) | `2 szt.` | `~20,00–28,00 PLN` | `do kupienia` | [Pręt gwintowany M8 kl. 8.8 1 m](https://allegro.pl/produkt/pret-gwintowany-1m-m8-kl-8-8-ocynk-20x1000mm-pelny-gwint-3c14353d-d861-4db5-aa94-db6bc883b5f2) |
| 5.4 | **Wkręty `Ø4,0 × 16 mm` PZ2 stożkowe** (prowadniki Blum w pilotach CNC `Ø3×12`) | wszystkie | `1 op. (500 szt.)` | `~18,00 PLN` | `do kupienia` | [Wkręty 4,0x16 mm 500 szt.](https://allegro.pl/oferta/wkrety-do-drewna-4x16mm-500-szt-wkrety-hartowane-pelny-gwint-marcopol-17873870337) |
| 5.5 | **Wkręty `Ø3,5 × 16 mm` (`500 szt.`) + `Ø3,5 × 15 mm` (`50–100 szt.`)** (`3,5 × 16` na komandorki/rozety/`TIP-ON`/`MOVENTO`; **`3,5 × 15`** obowiązkowo pod sprzęgła `T51.7601` na dnie `16 mm` w `GD` oraz zawiasy `70T3550.TL` w `KU-F1`) | wszystkie | `500 + 50–100 szt.` | `~22,00–26,00 PLN` | `do kupienia` | • [Wkręty 3,5x16 mm 500 szt.](https://allegro.pl/produkt/wkrety-do-drewna-marcopol-3-5-x-16-mm-500-szt-290c139d-2850-4331-afb2-938a9f39201d)<br>• [SPAX 3,5x15 mm 50 szt.](https://allegro.pl/produkt/spax-wkrety-uniwersalne-do-drewna-3-5x15-sztuk-50-4e977b5f-bcf8-432b-a485-67f1f93c720b) |
| 5.6 | **Wkręty `Ø4,0 × 30 mm` stożkowe `TX20` (`500 szt.`) + `Ø4,0 × 30 mm` PODKŁADKOWE/TALERZYKOWE (`100 szt.`)** (stożkowe na styki `18+18=36 mm`; **podkładkowe płaskie pod podkładki `5.12` we frontach `GD-F3`/`GD-F4`** — płaski spód, pełne `13 mm` we froncie `18 mm` bez wystawania stożka) | `PR`, `GD`, `PP` | `500 + 100 szt.` | `~27,98 PLN` | `do kupienia` | • [Wkręty 4,0x30 mm stożkowe 500 szt.](https://allegro.pl/produkt/wkrety-do-drewna-wkret-met-4-x-30-mm-500-szt-kmwht-torx-50241ec5-9b42-4536-bb48-92715b4833c6)<br>• [Wkręty podkładkowe 4,0x30 100 szt.](https://allegro.pl/produkt/wkrety-do-drewna-global-service-4-x-30-mm-100-szt-878399e9-dc3d-4361-9e46-62ffb9380f75) |
| 5.7 | **Wkręty z łbem podkładkowym `Ø4,2 × 19 mm` (`PH2`)** (`4×` okap przez `EPDM 3 mm` + `4` podkładki pod łby wycięte z arkusza `EPDM 3.4` + taśma perforowana `4.7`) | `KU` | `1 op. (100 szt.)` | `~11,00 PLN` | `do kupienia` | [Wkręty podkładkowe 4,2x19 mm](https://allegro.pl/produkt/wkret-z-lbem-podkladkowym-talerzykowym-4-2x19-100-sztuk-do-drewna-a4230541-18c7-47a6-a8d7-9439671e9cc3) |
| 5.8 | **Wkręty stożkowe `Ø3,5 × 12 mm`** (kątowniki na `18 mm` plecach, `2×` łącznik płaski `KU-P1`/`KU-P3`) | `PR`, `KU` | `1 op. (100 szt.)` | `~8,00 PLN` | `do kupienia` | [Wkręty 3,5x12 mm 100 szt.](https://allegro.pl/produkt/wkrety-do-drewna-3-5-x-12-mm-100-szt-ada6d9b7-e556-483c-971c-d0174b2e4d2a) |
| 5.9 | **Wkręty stożkowe `Ø3,5 × 30 mm`** (`PR-LF6 → PR-F6`) | `PR` | `1 op. (100 szt.)` | `~9,00 PLN` | `do kupienia` | [Wkręty 3,5x30 mm 100 szt.](https://allegro.pl/produkt/wkrety-do-drewna-3-5-x-30-mm-100-szt-c56cd281-1abc-4ed6-a552-b81cc73043dd) |
| 5.10 | **Wkręty stożkowe `Ø4,0 × 40 mm`** (`3× KU-P1` przez bok słupka `KU-SOB-2` — **wkręcać wyłącznie dla `z ≤ 735 mm`, poza rowkiem `MasterLED` `z = 753–777 mm`!**) | `KU` | `1 op. (100 szt.)` | `~12,00 PLN` | `do kupienia` | [Wkręty 4,0x40 mm 100 szt.](https://allegro.pl/produkt/wkrety-ciesielskie-do-drewna-4x40-pz-stozek-100szt-58c653c3-2478-4b5c-bad7-d7cb55a941a0) |
| 5.11 | **Wkręty do drewna stożkowe `Ø3,0 × 12 mm`** (przykręcenie od spodu `12` podpórek łopatkowych `KU-SOP`, `KU-WSP-1`, `KU-WSP-2`) | `KU` | `1 op. (100–200 szt.)` | `~6,00–9,50 PLN` | `do kupienia` | [Wkręty Klimas Wkręt-Met 3×12 mm 100 szt.](https://allegro.pl/produkt/wkrety-do-drewna-klimas-wkret-met-3-x-12-mm-100-szt-50a93525-a876-4bf0-b654-55af30e3434d) |
| 5.12 | **Podkładki poszerzane `M4 DIN 9021`** (`Ø4,3 × 12 × 1,0 mm`, ocynk lub A2 — obowiązkowe pod wkręty podkładkowe `4 × 30` z `5.6` w otworach regulacyjnych `Ø6–8 mm` czół szuflad `16 mm`, chroniące przed przebiciem lica frontów `GD-F3` i `GD-F4`) | `GD` (`10+ szt.`) | `1 op. (25–100 szt., min. 20 szt.)` | `~5,00–8,00 PLN` | `do kupienia` | [Podkładka poszerzana M4 DIN 9021 25 szt.](https://allegro.pl/produkt/podkladka-powiekszona-m4-poszerzana-plaska-din-9021-ocynk-ocynkowana-25szt-a116e27a-2084-4768-98e3-8fa74de63127) |
| 5.13 | **Kątowniki stalowe ocynkowane MAGNETYCZNE w małych paczkach + wąski łącznik płaski `120 × 20 mm`** (`1 op. 20 szt. 25×25`, `1–2 szt. 40×40`, `1 op. 10 szt. 20×20` + `2 szt.` wąski łącznik płaski `120 × 20 × 2,0 mm` lub `35–40 × 100–120 mm` pod styk `KU-P3 / KU-P1`) | `PR`, `GD`, `KU` | komplet | `~18,00–25,00 PLN` | `do kupienia` | • [Kątownik 25x25 ocynk 20 szt.](https://allegro.pl/produkt/katownik-25x25mm-ocynk-bialy-20szt-622ab144-0317-49af-9b95-e12ed47c3008)<br>• [Kątownik 40x40](https://allegro.pl/produkt/katownik-montazowy-40x40x40-mm-ciesielski-lacznik-budowlany-stalowy-ocynk-e6128c1e-ea18-444f-a1b8-35e4c9655f2c)<br>• [Kątownik 20x20 10 szt.](https://allegro.pl/produkt/katownik-montazowy-lacznik-20x20x20-kpl-10-sztuk-e7a7607e-6fe4-47ee-8ddd-66fa0c69f166)<br>• [Łącznik płaski meblowy 120x20 mm](https://allegro.pl/produkt/lacznik-plaski-krzeslowy-meblowy-120x20-1szt-lr5-a65ea2ab-9a02-4c63-ac44-597d1b6a083d) |
| 5.14 | **Akryl malarski beżowy `Soudal 280 ml`** (szczeliny `U702 Kaszmir`) | `GD`, `PP` | `2 tuby` | `23,80 PLN` | `do kupienia` | [Soudal Akryl Beżowy 280 ml](https://allegro.pl/produkt/soudal-akryl-bezowy-sciany-sufity-uniwersalny-280ml-4f0ca521-4a35-4bc1-8e9e-43effbdd6054) |

#### Koszyk 6 — Narzędzia, otwornica `Volkers BiM Ø127`, wyciskacz `300 ml`, wiertła, `608ZZ`, ściski, młotek, piłka i chemia (1–2 duże sklepy narzędziowe na `Allegro Smart! ≥ 45 PLN`, suma `~445,71–609,25 PLN`)
*(Pozycje `6.1–6.16` skompletować u **1–2 dużych sprzedawców narzędziowo-budowlanych `Smart! ≥ 45 PLN`**, zamiast kupować drobne akcesoria osobno z pojedynczych kart `/produkt/`.)*

| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 6.1 | **Otwornica bimetalowa `Volkers BiM Ø127 mm` (`49,40 PLN`) + adapter z wiertłem prowadzącym `Volkers DR-25-325 HEX` (`~24,00–28,00 PLN`)** *(do `3× Ø127` w `PR-F6`, `PR-PT3`, `GD-GLB1`; `Ø25` i `Ø68` użytkownik już ma; `Ø160` w `KU-SOB-2` frezarką z cyrklem 3D — lub opcjonalnie dorzucić koronkę `Volkers BiM Ø160 mm` `+61,75 PLN` na ten sam adapter)* | `PR`, `GD` *(opc. `KU`)* | `1 zestaw` | `73,40–139,15 PLN` | `do kupienia` | • [Otwornica Volkers BiM 127 mm](https://allegro.pl/produkt/otwornica-volkers-127-mm-e0e79b91-05ea-4c0c-9764-bb92d60876c9)<br>• [Adapter Volkers DR-25-325 HEX](https://allegro.pl/produkt/adapter-volkers-do-otwornic-bi-metalowych-z-uchwytem-hex-9-4-mm-6190a591-e620-4c39-b29b-d14d11deb3d5)<br>• [Opcja: Volkers BiM 160 mm](https://allegro.pl/produkt/otwornica-volkers-160-mm-d4bf8080-e92f-4aa9-bfec-51bd19e64d7b) |
| 6.2 | **Zestaw długich wierteł do drewna `Ø3–12 × 300 mm`** (zawiera `Ø8×300 mm`) | `KU` | `1 kpl. (7 szt.)` | `23,17 PLN` | `do kupienia` | [Wiertła długie 300 mm 7 szt.](https://allegro.pl/produkt/wiertla-do-drewna-zestaw-7-szt-3-12-300mm-dlugie-12a75f26-1efb-400f-99f5-6358a1ae33c6) |
| 6.3 | **Wiertło bezudarowe `Bosch CYL-9 MultiConstruction Ø8 mm`** (pustak `PR`, płytki `KU`) | `PR`, `KU` | `1 szt.` | `32,00 PLN` | `do kupienia` | [Bosch CYL-9 MultiConstruction 8 mm](https://allegro.pl/produkt/bosch-jedno-wiertlo-do-wszystkiego-8mm-x-250mm-ade77a20-0bcf-49f3-9867-0a7990b2f9d4) |
| 6.4 | **Wiertło Forstnera (sednik) `Bosch Ø10 mm`** (`PR-KT1A`/`PR-KT1B`/`PR-KT1C` gniazda `Ø10×3`) | `PR` | `1 szt.` | `25,00 PLN` | `do kupienia` | [Sednik Forstner Bosch 10 mm](https://allegro.pl/produkt/bosch-wiertlo-do-drewna-frez-sednik-forstner-10mm-2609255284-f87da2a4-fac2-42a4-a607-c55e8c8f21d0) |
| 6.5 | **Wiertło stopniowe do konfirmatów `7 × 50 mm`** + **Pogłębiacz stożkowy HSS `10,4 mm` 3-ostrzowy** *(przy poszerzaniu przelotów `Ø5 → Ø7` stosować ogranicznik na `18 mm`; `13` ręcznych otworów `Ø4 × 35` w `PR` Wariant B wiercić zwykłym wiertłem `Ø4 mm`!)* | wszystkie | `1 + 1 szt.` | `~49,00 PLN` | `do kupienia` | • [Wiertło do konfirmatów 7x50](https://allegro.pl/produkt/wiertlo-szlifowane-do-konfirmatow-7x50-konfirmatu-7-0x50-18c5b3f7-2ab4-4f42-a9cc-1d5ca0cbd3ae)<br>• [Pogłębiacz HSS 10,4 mm](https://allegro.pl/produkt/poglebiacz-stozkowy-wiertlo-stozkowe-hss-3-ostrza-10-4-mm-do-drewna-stali-845f3e10-d026-4b23-b85a-1a6f0a8b8c08) |
| 6.6 | **Znaczniki kołkowe `Ø8 mm Wolfcraft`** (`PR` Wariant B, `PP-F1`) | `PR`, `PP` | `1 kpl. (4 szt.)` | `8,80 PLN` | `do kupienia` | [Znaczniki Wolfcraft 8 mm](https://allegro.pl/produkt/wolfcraft-znaczniki-do-kolkow-drewnianych-8-mm-do-mebli-polek-4-szt-2912000-dafce90f-627c-4c79-9ed5-3dcc0dc50de0) |
| 6.7 | **Łożyska kulkowe `608ZZ` (`8 × 22 × 7 mm`)** (tuleje prowadzące `Ø8,00 mm` do szablonów 3D) | `KU`, `PR` | `3 szt.` | `8,25 PLN` | `do kupienia` | [Łożysko kulkowe 608ZZ](https://allegro.pl/produkt/lozysko-kulkowe-abc-608zz-8x22x7-mm-do-osi-8-mm-c2d08135-269c-46a9-a23c-ab547c65ae8d) |
| 6.8 | **Ścisk stolarski jednoręczny `300 mm`** *(uzupełnia 2 posiadane do 4 szt.)* | wszystkie | `2 szt.` | `~70,00–130,00 PLN` | `do kupienia` | [Ścisk jednoręczny Wolfcraft 300 mm](https://allegro.pl/produkt/scisk-stolarski-jednoreczny-pro-max-300-mm-3071000-wolfcraft-d71f95d8-5c3f-4b34-997a-66724445f261) |
| 6.9 | **Ściski narożne kątowe `90°` (`16–18 mm`)** | wszystkie | `1 kpl. (4 szt.)` | `~25,00–48,00 PLN` | `do kupienia` | [Ściski narożne 90° 4 szt.](https://allegro.pl/produkt/scisk-stolarski-katowy-metalowy-krzyzowy-do-mebli-narozny-imadlo-90-st-4szt-8f10e1ec-eeaf-4e59-9aeb-7a66596aace7) |
| 6.10 | **Młotek gumowy BIAŁY `0,5 kg`** | wszystkie | `1 szt.` | `24,39 PLN` | `do kupienia` | [Młotek gumowy biały 0,5 kg](https://allegro.pl/produkt/mlotek-gumowy-bialy-0-5kg-1187ab87-e2d9-4142-866a-8e56080fc52f) |
| 6.11 | **Przystawka kątowa `90°` + przedłużka `150 mm`** *(jeśli brak w domu)* | `PR`, `GD` | `1 kpl.` | `~28,00 PLN` | `do kupienia` | [Przystawka kątowa + przedłużka](https://allegro.pl/produkt/przystawka-katowa-do-wiertarki-i-elastyczna-przedluzka-do-bitow-1-4-cala-150-mm-dc0482a2-0141-491f-8764-d13b72ebb194) |
| 6.12 | **Wzmocniony wyciskacz (pistolet) do kartuszy `300 ml`** (pod posiadaną kotwę chemiczną `300 ml` w `KU`, klej `Mamut`, akryl i silikon) | wszystkie | `1 szt.` | `~33,21–43,00 PLN` | `do kupienia` | • [Wyciskacz wzmocniony Yato YT-6753 300 ml](https://allegro.pl/produkt/wyciskacz-do-mas-wzmocniony-300-ml-yt-6753-yato-1322f56d-a715-4fd7-a24e-0cf939d0ffc0)<br>• [Wolfcraft MG 200 ERGO](https://allegro.pl/produkt/uniwersalny-wyciskacz-silikonu-na-tuby-310ml-wolfcraft-mg200-ergo-4352000-e607b3be-d8ef-4b00-b936-99c3c38902e4) |
| 6.13 | **Ręczna piłka do metalu `300 mm`** *(lub brzeszczot do aluminium `Bosch T127D` / `T118A` do posiadanej wyrzynarki)* do czystego docięcia pod kątem `45°` pięciu czarnych profili aluminiowych `MasterLED` w drukowanej skrzynce uciosowej 3D (bez topienia aluminium tarczą szlifierki) | `KU` (`KU-P1`, `KU-P3`) | `1 szt.` | `~15,00–20,00 PLN` | `do kupienia` | [Piłka ręczna do metalu 300 mm](https://allegro.pl/produkt/pila-reczna-do-metalu-kuznia-6d0cc0f9-7a91-451e-a69d-ac0da65d0dcf) |
| 6.14 | **Magnesy neodymowe `Ø10 × 3 mm` N38** (`PR-KT1A`/`PR-KT1B`/`PR-KT1C`: `6 szt.`) | `PR` | `1 op. (10 szt.)` | `~10,00 PLN` | `do kupienia` | [Magnes neodymowy 10x3 mm 10 szt.](https://allegro.pl/produkt/magnes-neodymowy-walcowy-10x3-mm-n38-mocny-okragly-10-szt-fba49032-36b4-4489-be59-9bb3d28c3098) |
| 6.15 | **Taśma samowulkanizująca `PIB Scapa 2501` `19 mm × 3 m`** (króciec okapu `KU`) | `KU` | `1 szt.` | `7,50 PLN` | `do kupienia` | [Scapa 2501 taśma PIB](https://allegro.pl/produkt/tasma-izolacyjna-scapa-samowulkanizujaca-2501-19mm-3m-8c3f5f00-fb0b-468f-bb41-c09182e7bf61) |
| 6.16 | **Alkohol izopropylowy `IPA 99,9%` `500 ml`** (odtłuszczanie pod `Alubutyl` + teksturowana blacha `PEI`) | `KU`, druk 3D | `1 szt.` | `12,99 PLN` | `do kupienia` | [Alkohol izopropylowy IPA 500 ml](https://allegro.pl/produkt/alkohol-izopropylowy-pure-chemical-99-9-500-ml-44451337-f5ed-4cff-b500-b892f7cd891d) |

#### Koszyk 7 — Filament do druku 3D (`filament3d_pl`, `Smart!`, suma `79,90 PLN ≥ 45 PLN`)
| Lp. | Produkt i zastosowanie | Pokoje | Ilość | Cena orient. | Status | Link |
|---|---|---|---:|---:|---|---|
| 7.1 | **Filament `Devil Design PET-G 1,75 mm 1 kg Beige / Beżowy`** | wszystkie (sekcja 4) | `1 szpula (1 kg)` | `79,90 PLN` | `do kupienia` | [Devil Design PET-G Beżowy 1 kg](https://allegro.pl/produkt/filament-petg-devil-design-1-75-mm-1000-g-bezowy-ac516ec9-b65b-4cbf-b338-e2df405127e8) |

---

### 6B. Zakupy stacjonarne Katowice (`IKEA Katowice` obowiązkowo; `Castorama / LM` i `Lidl` wyłącznie opcjonalnie)
*(Zgodnie z decyzją użytkownika drobnica śrubowa, podkładki `DIN 9021`, małe paczki kątowników, łączniki płaskie `120 × 20 mm` i wentylacja są w całości skonsolidowane w koszykach `Allegro Smart!` w `6A` — nie trzeba jeździć po dodatkowe sklepy.)*

| Lp. | Sklep | Pozycje do zakupu | Pokoje | Ilość | Status |
|---|---|---|---|---:|---|
| S.1 | `IKEA Katowice` (`al. Roździeńskiego 95`) | Uchwyty **`GUBBARP 116 mm` biały** (`003.364.32`, rozstaw `96 mm`) | `PR` (`PR-F1..F5, F7, F9`) | `4 op. (8 szt.)` | `do kupienia` |
| S.2 | `IKEA Katowice` (`al. Roździeńskiego 95`) | Wybrane **gałki** do frontów `METOD` (`KU-FM1..KU-FM6`, upewnić się że śruba `M4` pasuje do `18 mm`; przed wyjazdem sprawdzić w domu obecność wszystkich zaczepów frontów w posiadanych szufladach `IKEA MAXIMERA`) | `KU` | `6 szt.` | `do kupienia` |
| S.3 | `Castorama` (`al. Roździeńskiego 198`) / `LM` (`188B`) | **Czysto opcjonalna rezerwa stacjonarna** *(nie trzeba jechać — wszystko dodane do `6A`)*: rury `spiro Ø150` (`1 m`) + `Ø125` (`1 m`) bez wgnieceń, kątowniki, podkładki `M4 DIN 9021`, łączniki płaskie, drążki `Ø25`, biały młotek gumowy, akryl beżowy dobrany do próbki `U702` | `PR`, `GD`, `KU`, `PP` | j.w. | `rezerwa opcjonalna` *(w `6A`)* |
| S.4 | `Lidl` | **Czysto opcjonalna rezerwa stacjonarna:** ściski jednoręczne `300 mm` `Parkside` (jeśli akurat dostępne lokalnie taniej — alternatywa dla `6.8`) | wszystkie | `2 szt.` | `rezerwa opcjonalna` *(w `6A`)* |

---

### 6C. Pozycje wyłącznie dla `PP` (`status: odroczone (etap płyt PP)`)
*(Odkładane do wdrożenia `przedpokoj/audyt/v2.md` i zamówienia płyt `PP`; dotyczy to wszystkich zawiasów `PP`, ich prowadników `173H7100`, prowadnic `766H7000S`, puszek `16 mm`, elementów tacy i wykończenia `PP`.)*

| Lp. | Produkt i zastosowanie (`przedpokoj/komponenty.md` + `audyt/v2.md`) | Ilość | Status | Link referencyjny Allegro |
|---|---|---:|---|---|
| PP.1 | **Blum `70T3590.TL`** zawias `110°` nakładany **bez sprężyny** `INSERTA` (`PP-F2`: `4`, `PP-F3`: `2`, `PP-F5`: `2`) | `8 szt.` | `odroczone (etap płyt PP)` | [Blum 70T3590.TL INSERTA](https://allegro.pl/produkt/blum-70t3590-tl-clip-top-zawias-110-nakladany-ins-8e3ce88c-7341-46c8-aef6-62a6d613ab31) |
| PP.2 | **Blum `70T7590.TL`** zawias `155°` o zerowym uskoku **bez sprężyny** `INSERTA` (`PP-F4`) + ogranicznik kąta (`70T7553` `110°` lub `70T7553.09` `92°` wg decyzji `PP2-02`) | `4 kpl.` | `odroczone (etap płyt PP)` | [Ogranicznik Blum 70T7553 110°](https://allegro.pl/produkt/ogranicznik-1-x-1-cm-3e136017-7325-4a62-83b1-2a92a076ad4d) |
| PP.3 | **Prowadnik `Blum 173H7100`** (`0 mm` z mimośrodem na wkręty `Ø4,0 × 16`, do wszystkich `12` zawiasów `PP`) | `12 szt.` | `odroczone (etap płyt PP)` | [Blum 173H7100 10 szt.](https://allegro.pl/oferta/clip-prowadnik-0-mm-stalowy-wkrety-spax-12782774862) |
| PP.4 | **Blum `MOVENTO 766H7000S`** (`NL=700 mm`, `60 kg`, w poniższej ofercie już ze sprzęgłami `T51.7601` w cenie!) | `3 kpl.` | `odroczone (etap płyt PP)` | [Blum MOVENTO 766H7000S 700 mm](https://allegro.pl/produkt/prowadnica-blum-movento-dolnego-montazu-700-mm-5e3f2834-a337-4101-ab2f-39757b9104c4) |
| PP.5 | **Puszki Häfele `Minifix 15` do płyty `16 mm`** (`262.26.031`, skrzynki `PP-SS`, `PP-S1`, `PP-S2`) + **zaślepki mimośrodów `Ø17 mm`** (`6× kaszmir + 12× W960`) *(przed zamówieniem płyt `PP` sprawdzić na próbie głębokość `Ø15 × 13 mm` z `otwory.json` vs katalogowe `12,5 mm` w płycie `16 mm`)* | `48 szt.` (`50–100`) + `18 szt.` | `odroczone (etap płyt PP)` | — |
| PP.6 | **Wysuwana taca pod stację `MOVA Mobius 60`:** prowadnice `Amix DB/53 BLOK 600` (`1 para`), kątownik `40×30×3` dł. `600` (`2 szt.`), płaskownik `30×3` dł. `468` (`4 szt.`), blacha ocynk `1,5 mm` `470×645` (`1 szt.`), śruby niskie `M4×10` + nakrętki (`12 kpl.`), nity stożkowe `Ø4×8–10` (`24 szt.`), odbojniki (`4 szt.`) | `1 zestaw` | `odroczone (etap płyt PP)` | — |
| PP.7 | **Wykończenie, elektryka i mocowanie `PP`:** **`4×` stalowy kątownik montażowy `30 × 30 × 2 mm` z maskownicą** (kotwienie bezplecowej szafki `PP-NS` do muru zamiast plastikowych komandorków), **`1×` silikonowy odbojnik ścienny** pod drzwi wejściowe `PP-D2` (na narożnik szezlonga), **`listwa progowa 3–8 mm` (guma/aluminium)** przed wysuwaną tacą `MOVA` (`PP2-08`), **`przewód 3 × 1,5 mm²` + mini-korytko** (zasilanie gniazda `IP44` na `PP-SDT` spod rozdzielnicy w `PP-NS`), miękka uszczelka szczotkowa `4–5 mm` (`530 mm` na `PP-SDP-1`), dławik gumowy `Ø12 mm` + klips kabla (`PP-SDBL`), poduszka siedziska na wymiar `520×683×30 mm` (`PP-SZW`) | `1 zestaw` | `odroczone (etap płyt PP)` | — |

---

## 7. Sumy kontrolne łączników wspólnych vs `wyniki/podsumowanie.json` i `komponenty.md`

| Element wspólny | `PR` | `GD` | `KU` | `PP` | Suma zapotrzebowania netto | Zakup w `OKUCIA-01` | Zapas po całości |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Konfirmat `7 × 50 mm`** | `154` *(zawiera już `13` szt. Wariantu B)* | `117` | `28` | `73` | **`372 szt.`** | **`400 szt.`** (`4 × 100`) | `+28 szt.` |
| **Konfirmat `5 × 40 mm`** | `0` | `34` | `0` | `0` | **`34 szt.`** | **`100 szt.`** | `+66 szt.` |
| **Zaślepki ABS `14 mm` `U702 ST9`** | `26` | `6` | `0` | `0` | **`32 szt.`** | **`50 szt.`** (`2 × 25`) | `+18 szt.` |
| **Kołki bukowe `Ø8 × 40 mm`** | `14` *(`28` otworów, w tym `12` otw. Wariantu B)* | `0` | `0` | `0` | **`14 szt.`** | **`100 szt.`** | `+86 szt.` |
| **Kołki bukowe `Ø8 × 30 mm`** | `0` | `0` | `4` | `58` | **`62 szt.`** | **`100 szt.`** | `+38 szt.` |
| **Trzpień Häfele `Minifix B24`** | `0` | `0` | `4` | `77` | **`81 szt.`** | **`100 szt.`** | `+19 szt.` |
| **Puszka Häfele `Minifix 15/18`** | `0` | `0` | `4` | `29` | **`33 szt.`** | **`100 szt.`** *(lub `50`)* | `+67 szt.` *(lub `17`)* |
| **Prowadnik `Blum 173H7100` (`0 mm` z mimośrodem)** | `13` (`w 1B`) | `4` (`w 1B`) | `3` (`w 1B`) | `0` *(`12 odroczone`)* | **`20 szt.`** *(teraz)* | **`20 szt.`** (`2 × 10 szt.` w `1B`) | `0 szt.` |
| **Wałek synchronizacji `Blum T60.1125W`** | `0` | `876 mm` | `0` | `731 mm` | **`1 607 mm`** (`1 + 1` odcinek) | **`2 × 1 125 mm`** | odpad cięcia |
| **Drążek `Ø25 mm` chrom + rozety** | `0` | `876 + 534 + 534` | `0` | `524` | **`2 468 mm` + `8 rozet`** | **`2 × 1 500 mm` + `8 rozet`** | odpad cięcia |
