# Przedpokój: ustalenia

Oznaczenia wymiarów na rysunkach i w tabelach: TYLKO DUŻE LITERY.
Założenia domyślne: `wspolne/zasady.md`; różnice zapisujemy tutaj. Pomiary: `pomiary.md`. Źródła: `zrodla/`. Audyt: `audyt/v1.md`.

## Pomieszczenie
- Przedpokój A/P02 01 (rzut: `zrodla/rzut_z_zaznaczona_szafa.png`, szafa zaznaczona na zielono). Wymiary z rzutu poglądowe.
- Szafa w narożniku między drzwiami łazienki D2 a pionem EI60, obok drzwi wejściowych DM1, ze zintegrowanym szezlongiem
  oraz ukrytą komorą robota sprzątającego z funkcją mopowania (**MOVA Mobius 60**) na dole szafy wysokiej.
  Część szafy nad szezlongiem zasłania rozdzielnicę: zapewniony pełny dostęp przez drzwi F2.
- Układ modelu: ściana tylna (z = 0) = ściana z D2 i rozdzielnicą; ściana prawa (x = W) = ściana z DM1;
  pion w narożniku tylnej i prawej. Lewa i przednia ściana są umowne (przedpokój ciągnie się dalej).
  X w pomiarach od szczeliny D2; w modelu ta szczelina leży na x = XO = 1000.
- D2 (łazienka) otwiera się do przedpokoju (`do ok. 91,4°`), zawiasy od strony szafy; otwarte skrzydło dochodzi do narożnika
  szezlonga (nakleić przezroczysty odbojnik silikonowy na narożniku szezlonga; klamka na wysokości ok. 1000 mija głębię nad
  siedziskiem bezkolizyjnie). DM1 otwiera się do środka, zawiasy po stronie dalszej od szafy.
- Podłoga docelowa położona (płytki 60 × 60). Białe listwy przypodłogowe L 40 × 16 na ścianie tylnej za szafą (`X = 20–1100`)
  oraz na lewym boku pionu EI60 zostają zdjęte / przycięte do krawędzi zabudowy.
- Na czole pionu: domofon CAME (kabel ze ściany) i włącznik światła (puszka podtynkowa Ø60 pod dekielkiem malarskim —
  przed wierceniem w `F6` zdjąć dekielek i zmierzyć rzeczywisty środek `WL1, WL2`).

## Bryła i pionowość (aktualizacja po audycie v1, 2026-11-29)
- Wzór: `zrodla/wzor_zabudowy.jpg` (szezlong z tapicerowanym siedziskiem, wysoka szafa do sufitu, zaślepka na pionie
  z domofonem i włącznikiem, otwarta wnęka u dołu na wysokość 177 mm).
- **Idealna pionowość względem pochylonego pionu `EI60` (`B = 777` przy podłodze → `BG = 783` przy suficie, `PP-P1-06`):**
  wszystkie korpusy `SZ`, `PW`, `SD`, `SG` (głębokość `KD = 775`) ustawione są **idealnie w pionie** na stałym odsunięciu
  **`ODS = 8 mm`** od ściany tylnej (`przód korpusów ZK = 783 mm`, równo z górą pionu `BG = 783 mm`). Dzięki temu ciężka
  wysuwana taca i szuflady pracują poziomo, a między frontami `F4` i `F5` nie ma uskoku. Zaślepka `F6` na pionie `EI60`
  jest wyprowadzana do pionu warstwą kleju MS Polimer + twardych podkładek dystansowych u dołu (`~8 mm` u dołu → `~2 mm` u góry)
  i licowana do rzeczywistej płaszczyzny zamkniętych frontów ze spoczynkową szczeliną `TIP-ON` (`+2,5..3,0 mm`, czyli `z ≈ 803,5–804`).
- **Bezpieczny luz pod sufitem `LUZG = 4 mm` (`PP-P1-02`):** najniższy punkt sufitu w pokoju to `H = 2664` (`w linii frontów HF = 2668–2671`).
  Góra korpusów górnych `PW` i `SG` kończy się na **`YT = 2660`**, a góra frontów `F3`, `F5` i zaślepki `F6` na **`YFT = 2661`**
  — gwarantuje to min. `3 mm` luzu na całym łuku otwierania skrzydeł (do `z = 1358`) oraz równą szczelinę cieniową `7–10 mm` przy suficie.
- **Ślizgacze `Y0 = 2 mm` i realne luzy montażowe `LUZK = 4 mm` (`PP-P0-03`):**
  - Wszystkie 4 boki stojące na kafelkach (`SZBL`, `SZBP`, `SDBL`, `SDBP`) mają w modelu uwzględnione tworzywowowe ślizgacze `Y0 = 2 mm`
    oraz **dolne krawędzie oklejone obrzeżem ABS** (dodać ręcznie w kalkulatorze!).
  - Montaż od góry: najpierw korpusy górne (`PW`, `SG` na `2160–2660`) oraz `NS` (`434–2158`), potem dolne (`SD` wys. `2–2156`,
    `SZ` wys. `2–430`) wsuwane poziomo pod nie z realnym luzem **`4 mm`** (oraz `2 mm` luzu między górą `NS` `2158` a spodem `PWD` `2160`).
  - **Zero widocznych konfirmatów, gwintów i nieużywanych nawiertów (zarówno z zewnątrz, jak i przy otwartych szafkach/szufladach):**
    wszystkie widoczne boki korpusów (`SZBL`, `NSB-1`, `PWB-1` od strony `D2` oraz `SDBL` nad szezlongiem), sufit wnęki na buty (`SZD`)
    oraz wszystkie skrzynki szuflad `16 mm` (`SS`, `S1`, `S2`) łączone są **niewidocznymi złączami mimośrodowymi `Häfele Minifix 15` (`B24`)
    + kołkami drewnianymi `Ø8 × 30 mm`**, dzięki czemu w całym przedpokoju liczba widocznych łbów konfirmatów wynosi **`0`**. Pozostałe `73`
    konfirmaty `7 × 50` leżą wyłącznie na zakrytych licach międzykorpusowych (`PWB-2, SGB-1, SZBP, NSB-2`), od ściany/pionu i pod poduszką
    (ich łby na stykach pogłębić fazownikiem `Ø10–11` o `0,5–1,0 mm`). Sąsiednie moduły skręcane są nieprzelotowymi wkrętami `Ø4 × 30 mm`
    w pakiet `36 mm` od stron zakrytych (wnętrze `NS` i za szufladą `SS`), więc wewnątrz otwartej szafy `SD` nie wystaje żaden gwint ani tuleja.
- Fronty bez uchwytów, otwierane `TIP-ON` na zawiasach bez sprężyny **`Blum CLIP top 110° INSERTA 70T3590.TL` (`0 mm`)** (`PP-P0-01`).
  Kolor docelowy do decyzji (np. `Egger U702 ST9 Kaszmir` jak w pralni i garderobie).

### Szezlong SZ (X 20–540, w modelu x 1020–1540)
- Szerokość 520 (`WB = 484`), głębokość korpusu `775` (`z = 8–783`), wysokość `460` z poduszką `30` (`520 × 683 × 30`, `z = 118–801`).
- Samodzielny korpus na dwóch bokach `SZBL` i `SZBP` stojących na ślizgaczach `2 mm` (`y = 2–412`, wys. formatek `410`).
  Lewy widoczny bok `SZBL` na mimośrodach `Minifix 15` + kołkach (gniazda `SZD` od góry pod szufladą `SS`, sufit wnęki na buty `0–177` gładki).
- Boki `SZBP` i `SDBL` skręcone od wnętrza skrzyni szezlonga (za bokiem szuflady `SSB-2`) `4 wkrętami Ø4 × 30 mm` (nieprzelotowo w `36 mm`).
- Szuflada na buty `SS` + bezpośredni front laserowy `F1` (`177–430`, `517 × 253`, konstrukcja 3-ścienna bez podwójnego czoła `SSC-1`!):
  **`Blum MOVENTO 766H7000S` (`NL = 700, 60 kg`, pełna regulacja frontu 4D w prowadnicy i sprzęgłach)** + `T60L7340 (L1)` i wałek `T60.1125W` (`217 mm`).
  Wszystkie gniazda mimośrodów `Minifix 15` i otwory czołowe w `SSB-1`, `SSB-2` i `SSD` wierci CNC w `centrum.meble.pl`, a na tył laserowego frontu `F1` (`1,0 mm` bezspoinowe) osie przenosi się w 2 minuty znacznikami kołkowymi `Ø8 mm` (z ogranicznikiem `11 mm`).

### Szafka nad szezlongiem NS (zasłania rozdzielnicę)
- **Głębokość `ZN = 100 mm` (`z = 0–100`, lico frontu `F2` na `z = 118`, `PP-P2-01`):** spełnia próg `≥ 100 mm` kalkulatora
  `centrum.meble.pl`, odblokowując pełne fabryczne nawierty CNC na `NSB-1`, `NSB-2`, `NSD` i `NSW` (w tym 8 pilotów `Ø3 × 12` pod zawiasy `F2` oraz mimośrody + kołki na `NSB-1`).
- Wysokość korpusu `434–2158` (`1724 mm`): `4 mm` luzu nad blatem szezlonga `SZW` (`430`) i `2 mm` pod dnem pawlacza `PWD` (`2160`).
  Drzwi `F2` (`517 × 1697`, `y = 461,5–2158,5`), zawiasy po lewej, **1 × długi `TIP-ON 956A1004 + 956A1201`** na `NSB-2` na `y ≈ 1125` (`PP-P1-05`).
- Bez pleców: kotwiona do ściany `4 stalowymi kątownikami 30 × 30 × 2 mm` z maskownicami (na `NSB-1` i z dala od pionu kablowego rozdzielnicy!)
  oraz spięta prawym bokiem `NSB-2` z `SDBL` (`4 × wkręt Ø4 × 30 mm` z wnętrza `NS` — nie przebija ścianki `SDBL`!). W razie występu blaszanej ramki rozdzielnicy (`2–3 mm`) podłożyć dystanse
  pod `NSB-2` powyżej/poniżej rozdzielnicy; drzwiczki rozdzielnicy otwierają się wewnątrz `NS` swobodnie do `> 100°`.

### Pawlacz PW nad szezlongiem
- Korpus `500` (`2160–2660`), front `F3` (`517 × 499,5`, `2161,5–2661`), zawiasy od D2, **1 × krótki `TIP-ON 956.1004`**, lewy bok `PWB-1` na mimośrodach + kołkach.
- **Zakaz wiercenia w ścianie nad rozdzielnicą (`X = 150–540`, `PP-P1-04`):** lewą stronę `PW` zakotwić w bezpiecznej strefie przy `D2`
  (`X ≈ 60–120`, po kontroli detektorem przewodów i grubości ścianki działowej łazienki!), a prawą stronę podwiesić `4 wkrętami Ø4 × 30 mm`
  przez `PWB-2 → SGB-1` do zakotwionego korpusu `SG`.

### Szafa wysoka SD + SG (X 540–1100, szerokość 560, wnętrze WT = 524)
- Korpus dolny `SD` (`y = 2–2156`, boki `SDBL` i `SDBP` wys. `2154` na ślizgaczach `2 mm`) oraz górny `SG` (`2160–2660`).
- Plecy `SDT` (`80–2138`, wys. `2058`): dół `80 mm` nad kafelkami, **dolna krawędź obowiązkowo oklejona ABS** (`Krawędź 2`, ochrona przed parą `100°C`!).
- Dół prawego boku `SDBP` ustabilizować na dokładnym świetle **`WT = 524,0 mm`** klejem MS Polimer z twardymi dystansami do boku pionu `EI60`
  (prowadnice kulkowe `H53` wymagają tolerancji rozstawu `+0,5 / −0,2 mm`!).
- Drzwi dolne `F4` (`557 × 1981,5`, `y = 177–2158,5`, po prawej **4 zawiasy o zerowym uskoku `Blum CLIP top 155° INSERTA 70T7590.TL` + klips ograniczający do `110°` (`70T7553.09`)** na wysokościach `cy = 277, 1167, 1612.5, 2058.5 mm` — 2. zawias przesunięty nad `SDP-2`, dzięki czemu cała strefa szuflad `638–1095` jest wolna od zawiasów i nie wymaga żadnych listew dystansowych!; **1 × długi `TIP-ON 956A1004 + 956A1201` na `SDBL` na `y = 1125`**), drzwi górne `F5` (`557 × 499,5`, `1 × krótki TIP-ON 956.1004`).

#### Komora robota MOVA Mobius 60 i wysuwana taca serwisowa (0–620 mm, po audycie v1)
- **Urządzenie:** **MOVA Mobius 60** (`stacja 416 × 467 × 589 mm`, robot `Ø350 × 89,5 mm`, masa zestawu z wodą `~25 kg`, z tacą `~33–35 kg`).
  Wyjazd na co dzień dołem przez prześwit **`0–177 mm` (`524 × 177`)** pod zamkniętymi drzwiami `F4` (pierwsze mapowanie uruchomić ze stacji wsuniętej w szafie).
- **Wysuwana taca stalowa (`z = 125–770`, dł. `645 mm`, góra blachy `y = 17,5 mm`, wysuw `+600 mm`, `PP-P0-04`):**
  - Prowadnice z mechaniczną blokadą *Lock-In / Lock-Out*: **`1 para Amix DB/53 BLOK 600`** (lub `SISO HD5300L-600` / `Accuride 5321`,
    dł. `600`, wysuw `+600`, wys. `53`, grubość `19,5–19,8 mm`, udźwig `100 kg`), przykręcone na `y = 13–66 mm` po `8–10 wkrętów` na stronę
    (w `SDBP`: `Ø4,0 × 16`; w `SDBL` przylegającym do `SZBP`: dłuższe **`Ø4,0 × 30 mm`** w pakiet płyt `36 mm`!).
  - **Prześwit pod ramą `Y_PRZESWIT = 10 mm`** (kompensuje sprężyste ugięcie prowadnic `4–7 mm` na pełnym wysuwie pod `35 kg` i mieści zakuwki nitów):
    1. **2 × kątownik `40 × 30 × 3 mm` (`dł. 600 mm`, ucięty na prosto 1:1 z prowadnicą!):** kończy się na `z = 725 mm`, co automatycznie
       odsłania przednie dźwignie zwalniające *Lock-In / Lock-Out* bez wycinania karbu oraz pozwala swobodnie odgiąć przednie `45 mm` blachy!
       Kątownik łączyć z wewnętrzną szyną prowadnicy **śrubami `M4 × 10` z niskim łbem płaskim (`wys. łba ≤ 1,3–1,5 mm`, od wnętrza szyny)** z nakrętkami po stronie tacy;
    2. **4 × płaskownik poprzeczny `30 × 3 mm` (`dł. 468 mm`, z zapasem na promień wewnętrzny kątownika i tolerancję szyn):** ułożone na `y = 13–16 mm`
       **końcami opartymi po `21 mm` NA dolnych półkach kątowników** (`y = 10–13 mm`), znitowane z półkami kątowników;
    3. **Blacha ocynkowana `1,5 mm` (`470 × 645 mm`, góra na `y = 17,5 mm`):** przynitowana od góry **nitami zrywalnymi stożkowymi (wpuszczanymi) `Ø4`**
       do płaskowników (zakuwki pod spodem wiszą w strefie `10 mm` nad kafelkami!). Przednie `45 mm` blachy (`z = 725–770`) odgiąć łagodnie w dół do `~3–4 mm` nad płytkami jako zintegrowany najazd dla robota.
  - **Pozycjonowanie stacji i pełne otwarcie pokrywy zbiorników (`PP-P1-03`):** stacja ustalona odbojnikami na **`x = 1595–2011`** (`47 mm` luzu
    do otwartych drzwi `F4` i zawiasów `70T3590.TL`) oraz **`z = 235–702`** (`zadokowany robot kończy się na z ≈ 725`, `45 mm` przed końcem tacy!).
    Po wysunięciu tacy o `+600 mm` tył wieży stacji staje na **`z = 835 mm` — aż `52 mm` przed przednią krawędzią półki `SDP-1` (`z = 783 mm`)**,
    dzięki czemu tylno-zawiasowa pokrywa zbiorników odchyla się swobodnie za pion (`> 105°`) i nie opada na dłonie przy wyjmowaniu zbiornika `5,5 l`!
- **Izolacja wilgoci, wentylacja i zasilanie 230V:**
  - Półka szczelna **`SDP-1` (`620–638 mm`, `13,5 mm` nad stacją `606,5`)** z **miękką samoprzylepną uszczelką szczotkową włosową `4–5 mm`** na przedniej
    krawędzi (nie stosować twardej uszczelki gumowej D/P, która zablokowałaby `2,5 mm` skoku wyzwalania `TIP-ON` w `F4`!).
  - Wpuszczana aluminiowa **kratka wentylacyjna `60 × 250 mm`** w `SDBL` nad szezlongiem (`środek y = 565, z = 500`, nawiert `Ø5 × 5`;
    nie zasłaniać poduszką wyższą niż `y = 530`!).
  - Gniazdko natynkowe 230V IP44 na `SDT` za stacją (`z = 26–78`, zasilane przewodem `3 × 1,5 mm²` wyprowadzonym krótką bruzdą spod rozdzielnicy
    w `NS` przez uszczelniony otwór `Ø12` w `NSB-2/SDBL` na `y = 545, z = 55`). Klips podtrzymujący kabel zasilający stacji (`dł. fabryczna 1,8 m`)
    zamontować pod `SDP-1` **w połowie głębokości szafy (`z ≈ 400`)** z wolną pętlą **`85–95 cm`** (`PP-P1-03`).

#### Pełnoszerokościowe 3-ścienne szuflady wewnętrzne S1+F7 i S2+F8 oraz strefa kurtek (638–2138 mm)
- **Zero listew dystansowych (`pełne światło LW = WT = 524 mm`):** dzięki przesunięciu 2. zawiasu `F4` na `y = 1167 mm` (nad półkę `SDP-2`) oraz zastosowaniu na `F4` zawiasów o zerowym uskoku **`Blum 70T7590.TL` (`155°` + ogranicznik `110°` `70T7553.09` przed domofonem na `F6`)**, prowadnice `MOVENTO` przykręcane są bezpośrednio do ścianek `SDBL` i `SDBP`, a obie szuflady zyskują `+25 mm` szerokości (`F7, F8: 518 mm` symetrycznie w świetle `524 mm`).
- **Konstrukcja 3-ścienna bez podwójnej płyty z przodu (`+19,5%` pojemności!):** fronty wewnętrzne **`F7` (`518 × 223`, `y = 642–865`)** oraz **`F8` (`518 × 186`, `y = 887–1073`)** są oklejone na 4 krawędziach obrzeżem `ABS 0,8 mm` (co w `centrum.meble.pl` odblokowuje fabryczne nawierty CNC na plecach frontów!) i stanowią **bezpośrednią przednią ściankę szuflady** (eliminując zbędne czoła `S1C-1` i `S2C-1`!). Boki skrzynek idą na pełną wysokość aż do górnej krawędzi frontów (`HSK1 = 211`, `HSK2 = 172`), wnętrze wydłuża się z `658` do `674 mm`, a łączna pojemność obu szuflad rośnie z `87,8 l` do **`104,9 l` (`+17,1 l`)**!
- **Podwójny tryb otwierania i 100% gładkie wnętrze:** obie szuflady mają jednocześnie **`Blum TIP-ON BLUMOTION L1 (T60L7340)` + wałek `257 mm`** ORAZ symetryczne szczeliny chwytowe po **`22 mm`** (`865–887` i `1073–1095`), a dzięki mimośrodom `Minifix 15` i kołkom wszystkie 5 powierzchni wewnętrznych szuflad nie ma ani jednego wkrętu czy zaślepki!

## Skrzynki szuflad (Blum MOVENTO 766H7000S + TIP-ON BLUMOTION, NL = 700 mm, 60 kg)
Wszystkie 3 szuflady korzystają z uniwersalnych prowadnic **`Blum MOVENTO 766H7000S`** + **`TIP-ON BLUMOTION L1 (T60L7340)` + wałek `T60.1125W`** (`SKW = LW − 42`,
`DB = 690`, `REC = 13`, `YPOD = 16`, górne krawędzie boków i tylników `16 mm` oklejone `ABS 0,8 mm W960`, **złącza niewidoczne `Minifix 15` (`Ø15 × 13`) + kołki `Ø8 × 30`**;
2 otwory `Ø6 × 10` w tylnej krawędzi dna wiercone ze wzornikiem `Blum T65.1000.02`; przy montażu kontrolować miarką światło `LW` w tolerancji `+1,5 / −0,0 mm`):

| SKRZYNKA | FRONT | PRZEDZIAŁ (WYS.) | WYS. BOKU | WNĘTRZE (SZER. × WYS. × GŁĘB.) | OKUCIA |
|---|---|---|---|---|---|
| SS (szezlong, `LW = 484`, 3-ścienna) | `F1` (`517 × 253`, laser 1,0, bezpośr.) | 195–412 (217) | 190 | 442 × 161 × 674 (`48,0 l`) | `766H7000S` + `T60L7340` + wałek `217` |
| S1 (szafa dół, `LW = 524`, 3-ścienna) | `F7` (`518 × 223`, ABS 0,8, bezpośr.) | 638–885 (247) | 211 | 482 × 182 × 674 (`59,1 l`) | `766H7000S` + `T60L7340` + wałek `257` (bez dystansów!) |
| S2 (szafa góra, `LW = 524`, 3-ścienna) | `F8` (`518 × 186`, ABS 0,8, bezpośr.) | 885–1095 (210) | 172 | 482 × 143 × 674 (`46,5 l`) | `766H7000S` + `T60L7340` + wałek `257` (bez dystansów!) |

## Ręczne uzupełnienia w kalkulatorze `centrum.meble.pl` (poza `kalkulator_nawierty.csv`)
1. **Dodatkowe krawędzie okleiny `ABS 0,8 mm` na płytach `18 mm`:**
   - `SZBL`, `SZBP` (`775 × 410`, CSV: `4`) → **dodać Krawędź `3`** (dół `775 mm`),
   - `SZW` (`775 × 520`, CSV: `2`) → **dodać Krawędź `3`** (lewy widoczny bok od D2, `775 mm`),
   - `PWB-1`, `PWB-2` (`775 × 500`, CSV: `4`) → **dodać Krawędź `3`** (dół widoczny od spodu nad NS, `775 mm`),
   - `SDBL`, `SDBP` (`2154 × 775`, CSV: `1`) → **dodać Krawędź `4`** (dół przy kafelkach `775 mm`),
   - `SDT` (`2058 × 524`, CSV: `brak`) → **dodać Krawędź `2`** (dolna krawędź `y = 80` w komorze robota, `524 mm`),
   - `F7` (`518 × 223`, CSV: `brak`) oraz `F8` (`518 × 186`, CSV: `brak`) → **zaznaczyć wszystkie 4 krawędzie `ABS 0,8 mm`** (nie `1,0 mm`, żeby zachować aktywne `Wręgowanie i nawierty` na plecach!).
2. **Górne krawędzie skrzynek `16 mm` (`W960 SM`):** w `SSB, SSC, S1B, S1C, S2B, S2C` zaznaczyć **Krawędź `1`** (górna dłuższa krawędź w układzie `kalkulator_nawierty_16mm.csv`) jako `ABS 0,8 mm`.
3. **Szablony frontów zewnętrznych (`1,0 mm klejenie bezspoinowe`, puszka `BLUM 35mm inserta`, odl. `22,5 mm`):**
   - `F2` (`517 × 1697`, `Front lewy`, 4 zawiasy): `x1 = 100`, `x2 = 100`, `x3 = ręcznie 599`, `x4 = ręcznie 599`,
   - `F3` (`517 × 499,5`, `Front lewy`, 2 zawiasy): `x1 = 100`, `x2 = 100`,
   - `F4` (`557 × 1981,5`, `Front prawy`, 4 zawiasy, przesunięte nad `SDP-2`!): **`x1 = 100` (od góry), `x2 = 100` (od dołu), `x3 = ręcznie 546` (od góry), `x4 = ręcznie 990` (od dołu)**,
   - `F5` (`557 × 499,5`, `Front prawy`, 2 zawiasy): `x1 = 100`, `x2 = 100`,
   - `F1, F6`: `Formatka bez nawiertów`, 4 krawędzie `1,0 mm klejenie bezspoinowe`.

## Etapy
1. Wymiary: GOTOWE (2026-11-12; do potwierdzenia przed wierceniem w F6: rzeczywisty środek puszki włącznika `WL1, WL2` pod dekielkiem)
2. Bryła i integracja robota MOVA Mobius 60: GOTOWE (2026-11-29)
3. Konstrukcja, taca wysuwana, skrzynki szuflad z frontami wewnętrznymi i formatki: GOTOWE (2026-11-29)
4. Niezależny audyt inżyniersko-stolarski (`audyt/v1.md`) i wdrożenie wszystkich poprawek `P0–P2`: GOTOWE (2026-11-29)
5. Wybór docelowego koloru płyt (np. `Egger U702 ST9 Kaszmir`) i złożenie zamówienia: DO ZROBIENIA

## Dziennik zmian
- 2026-11-12..13: pomiary, bryła wstępna, montaż od góry, szezlong w linii frontów, szuflady wewnętrzne za F4.
- 2026-11-29: integracja stacji **MOVA Mobius 60** na wysuwanej tacy u dołu szafy `SD` (`Opcja 2A`) oraz wdrożenie poprawek audytu `audyt/v1.md`:
  - pionowe ustawienie korpusów na `ODS = 8` (`ZK = 783 = BG`), bezpieczny luz sufitowy `LUZG = 4`, ślizgacze `Y0 = 2` i luzy montażowe `LUZK = 4`, powiększenie `NS` do `ZN = 100` (pełne CNC w `centrum.meble.pl`);
  - wymiana zawiasów na `Blum 70T3590.TL` (`0 mm`, bez sprężyny, INSERTA), dodanie oklejonych frontów wewnętrznych `F7` i `F8` pod zaczepy `T51.7601` w `S1`/`S2`, ujednolicenie prowadnic `766H7000S` i pełnych listew dystansowych `25 × 42 × 700`, pojedyncze `TIP-ON 956A1004` na `y = 1125`;
  - dopracowanie tacy pod stację: prowadnice z blokadą `Amix DB/53 BLOK 600` (`100 kg`), wycięcia `45 × 40` na dźwignie *Lock-In/Out*, prześwit `10 mm` nad kafelkami (4 płaskowniki oparte na półkach kątowników + nity wpuszczane od góry), wysunięcie stacji na `ST_Z = 235` (`52 mm` przed `SDP-1` po wysuwie dla swobodnego otwarcia pokrywy zbiorników) i pętla kabla `90 cm` na `z = 400`.
- 2026-12-12: w centralnym rejestrze `../wspolne/zamowienia/2026-12-12_allegro-ikea-katowice_pr-gd-ku-pp_okucia-materialy-narzedzia.md` (`OKUCIA-01`, `status: w realizacji etapami` — aktualny status każdej pozycji w rejestrze `OKUCIA-01`) udokumentowano podział okuć i materiałów dla `PP` przed wdrożeniem `audyt/v2.md` i zamówieniem płyt:
  - **`do kupienia` teraz we wspólnych paczkach z wyprzedzeniem:** `2 kpl.` długi `TIP-ON 956A1004 + 956A1201` (`PP-F2`, `PP-F4`), `2 kpl.` krótki `TIP-ON 956.1004 + 956.1201` (`PP-F3`, `PP-F5`), **`2 kpl.` jednostka `Blum T60L7340` (`L1`, `0–20 kg` dla `PP-S1`/`PP-S2`) + `1 kpl.` `Blum T60L7540` (`L3`, `15–40 kg` dla ciężkiej szuflady na buty `PP-SS`)**, `1×` wałek `T60.1125W` (wystarcza `1 szt.` na wszystkie `3` szuflady `PP`: `217 + 257 + 257 = 731 mm`, zamiast `3 szt.` z `komponenty.md`), wspólne paczki `Minifix B24` (`77 szt.`), puszek `Minifix 15/18` (`29 szt.`), kołków `Ø8 × 30` (`58 szt.` wg `otwory.json`), konfirmatów `7 × 50` (`73 szt.`), drążek `Ø25` (`524 mm` z `2. rury 1,5 m` + `2` rozetki), wkręty `4,0 × 16` / `4,0 × 30` / `3,5 × 16` / `3,5 × 15`, `Fischer DuoPower 8 × 65` + **wkręty z pełnym gwintem `Domax CPW 6,0 × 100 mm TX30` + podkładki `M6 DIN 9021`** *(dla `ODS = 8 mm`; przed wierceniem w ściance łazienki zmierzyć grubość w `PP-D2`)*, akryl beżowy;
  - **weryfikacja katalogowa Blum do `PP2-03` (`audyt/v2.md`):** dla prowadnic `NL 350–750 mm` kod `T60L7340` TO jednostka `L1` (`0–20 kg`), kod `T60L7140` z `PP2-03` dotyczy krótkich szuflad `S1` (`NL 270–320 mm`) i nie pasuje do `NL = 700 mm`, a jednostka `L3` (`15–40 kg`, `NL 350–750 mm`, w tym `766H7000S`) to **`T60L7540`** (zastosowana pod `PP-SS`);
  - **`posiadane`:** robot `MOVA Mobius 60`, kratka wentylacyjna `60 × 250 mm` (`PP-SDBL`), pierścień dystansowy + `Simet W40` + otwornica `Ø68` (`PP-F6`), gniazdko IP44 / osprzęt / `Wago`, `Mamut`, `Wikol`, silikon;
  - **`druk 3D własny` (`Devil Design PET-G Beżowy`):** wzornik `Blum T65.1000.02`, podkładki ścienne `2–8 mm`, płaskie ślizgacze `2,0 mm`;
  - **`odroczone (etap płyt PP)`:** `8× Blum 70T3590.TL`, `4× Blum 70T7590.TL` + `4×` ogranicznik (`70T7553` `110°` lub `70T7553.09` `92°` wg `PP2-02`), `12×` prowadnik `Blum 173H7100` (`0 mm` do wszystkich zawiasów `PP`), `3 kpl. MOVENTO 766H7000S` *(ze sprzęgłami `T51.7601` w zestawie)*, puszki `Minifix 15/16 mm` (`262.26.031`, `48 szt.`; sprawdzić próbnie głębokość `Ø15 × 13 mm` vs `12,5 mm`) + zaślepki `Ø17 mm`, **`4×` stalowy kątownik montażowy `30 × 30 × 2 mm` z maskownicą (`PP-NS` do muru, z krótszymi kołkami np. `Fischer DuoPower 8×40 S` pod cienką ściankę działową, gdzie `t_fix = 2 mm`)**, **`1×` silikonowy odbojnik ścienny drzwi wejściowych `PP-D2`**, **`listwa progowa 3–8 mm` przed tacą `MOVA` (`PP2-08`)**, **`przewód 3 × 1,5 mm²` + mini-korytko (`PP-SDT`)**, elementy tacy `MOVA` (`Amix DB/53 BLOK 600`, profile, blacha, śruby niskie `M4×10`, nity stożkowe, odbojniki), uszczelka szczotkowa `4–5 mm`, dławik `Ø12` + klips, poduszka siedziska `520 × 683 × 30`.
- 2026-12-29: wszystkie `33` paczki `OKUCIA-01` z `Allegro` mają status **`dostarczone`** (akryl `5.14` odłożony na czas po montażu mebli — unikać różowawego `Soudal Beżowy 137684`, dobierać na żywo do `U702`). **Obowiązkowe ostrzeżenia w trakcie montażu `PP`:**
  - z woreczka `Minifix 15/18` (`1D.3`) **odrzucić długie trzpienie `B34`** — wkręcać wyłącznie krótkie **`Minifix B24`** (`1D.2`);
  - używać wyłącznie kołków bukowych **`Ø8 × 30 mm`** (`1D.8`, `58 szt.`) — **NIE mylić** z zapasem `Ø8 × 40` (`1D.16`) ani z kołkami `Ø8 × 35` (`1D.7`) dla `PR`;
  - pod ciężką szufladę na buty **`PP-SS`** założyć jednostkę **`Blum T60L7540` (`L3`, `15–40 kg`)**, a `2× T60L7340` (`L1`, `0–20 kg`) pod `PP-S1` / `PP-S2`;
  - rozety drążka `Ø25` przykręcać wkrętami **`Ø3,5 × 16`** (`5.5a`);
  - przed wierceniem `Fischer DuoPower 8 × 65` + `Domax CPW 6,0 × 100` (`ODS = 8 mm`) w ściance łazienki **zmierzyć jej grubość w `PP-D2`** (pod cienką ściankę przy `PP-NS` krótkie kołki np. `8 × 40 S`).
- 2027-01-02: **audyt widocznych krawędzi przed zamówieniem płyt `PP` (`wspolne/zasady.md`) — 2 braki do dodania przy zamawianiu w `centrum.meble.pl` (i aktualizacji `przedpokoj/reguly.py` w PR zamówieniowym `PP`):**
  1. **`PP-NSB-1` i `PP-NSB-2`** (`1724 × 100 mm`): dodać okleinę `ABS 0,8 mm` na **dolnej krawędzi `100 mm` (`+ 1SZ dół`)** — między blatem szezlonga `SZW` (`Y = 430`) a `NS` (`Y = 434`) jest `4 mm` szczeliny poza poduszką (`z = 0..100`), widocznej bezpośrednio przy drzwiach wejściowych `D2`!
  2. **`PP-SGB-1` i `PP-SGB-2`** (`775 × 500 mm`): dodać okleinę `ABS 0,8 mm` na **dolnej krawędzi `775 mm` (`+ 1DL dół`)** — między `SD` (`Y = 2156`) a `SG` (`Y = 2160`) jest `4 mm` szczeliny dylatacyjnej (analogicznie jak ma już sąsiedni pawlacz `PP-PWB`).
  *(Pozostałe dolne krawędzie na podłodze, dół pawlacza `PWB` oraz górne krawędzie `1DL (góra)` skrzynek szuflad `16 mm` `SS`, `S1`, `S2` są już uwzględnione w `przedpokoj/wyniki/formatki.csv`.)*



