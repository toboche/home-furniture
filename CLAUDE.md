# Instrukcje dla Claude w tym repozytorium

Projekty mebli na wymiar do mieszkania, po jednym katalogu na pomieszczenie (`pralnia/`, `garderoba/`, `kuchnia/`).
Struktura, reguły modelu i dodawanie pomieszczeń: `wspolne/STRUKTURA.md`. Założenia meblarskie: `wspolne/zasady.md`.
Składanie zamówień w `centrum.meble.pl` (instrukcja, limity, DOM/AJAX, usprawnienia): `wspolne/centrum_meble.md`. Centralny rejestr wszystkich zamówień i standard ich dokumentowania: `wspolne/zamowienia/README.md`.

## Zasady pracy
- Rozmowy po polsku. Kody wymiarów, formatek i frontów na rysunkach i w tabelach: TYLKO DUŻE LITERY, bez mieszania z małymi.
- Źródło prawdy to repozytorium: `ustalenia.md` (decyzje), `pomiary.md` (wymiary), `model.js` (geometria).
  Dokumenty w projekcie Claude mogą być nieaktualnymi kopiami; przy rozbieżności wygrywa repozytorium.
- Każda zmiana decyzji lub wymiaru trafia od razu do `ustalenia.md` (wpis z datą) albo `pomiary.md`
  (stara wartość do kolumny WCZEŚNIEJ), w tym samym commicie co zmiana modelu.
- Zmiany commitujemy i pushujemy na bieżąco, po każdej zakończonej zmianie, żeby użytkownik nie musiał pobierać plików.
- Wymiar, którego nie podał użytkownik, oznaczamy jako założenie i pytamy, zamiast zgadywać.
- **Okleina wszystkich widocznych krawędzi (`wspolne/zasady.md`):** każdy element musi być oklejony z każdej strony widocznej podczas użytkowania (w tym spody szafek wiszących `-Y`, krawędzie w szczelinach dylatacyjnych `≥ 2 mm`/uskokach, góry skrzynek szuflad `+Y` oraz krawędzie na podłodze). Przed zamówieniem płyt zawsze sprawdzić wszystkie `4` wąskie krawędzie każdej formatki w modelu 3D.
- **Konfirmaty obustronne na przegrodzie `18 mm` (`wspolne/zasady.md`):** zakaz projektowania przelotowych konfirmatów z obu stron wspólnej przegrody dla dwóch półek na tej samej wysokości (pierwsza zasłania otwory wejściowe drugiej; stosować mijankę, `Minifix`, podpórki lub łączniki od spodu).

## Pomieszczenia i gałęzie
- Pracuj tylko w katalogu pomieszczenia, o które chodzi w rozmowie, na gałęzi tego pomieszczenia
  (`garderoba/...`, `kuchnia/...`), z PR do `main`. Nie zmieniaj katalogów innych pomieszczeń.
- Zmiany w `wspolne/` (silnik widoku, pipeline, testy) rób osobnym PR na gałęzi `wspolne/...` i opisz w nim,
  które pomieszczenia dotyka. Nie dokładaj ich po cichu do zmian pomieszczenia.
- Pralnia jest przed zamówieniem: zmiany w niej tylko na wyraźną prośbę użytkownika.

## Po każdej zmianie modelu lub reguł
```
python3 wspolne/pipeline/run.py NAZWA                 # przelicza laczniki.gen.js i wyniki/
python3 wspolne/pipeline/run.py --wszystkie --sprawdz # wszystkie pomieszczenia zgodne z modelami
python3 wspolne/testy/scena.py NAZWA/index.html /tmp/s.json wspolne/testy/wzorce/NAZWA_scena.json
```
- Plików generowanych (`laczniki.gen.js`, `wyniki/`, wzorce scen) nie edytuj ręcznie; konflikt w nich rozwiązuj przeliczeniem.
- Sprawdź `wyniki/podsumowanie.json` (kolizje otworów = 0, liczby konfirmatów, kołków, zaślepek) i porównaj z `komponenty.md`.
- Zamierzona zmiana widoku: odśwież wzorzec (`scena.py NAZWA/index.html wspolne/testy/wzorce/NAZWA_scena.json`)
  i napisz w opisie commita, co się zmieniło.
- Środowisko bez internetu nie wczyta Three.js z CDN: widok sprawdzaj testem `scena.py` (atrapa Three.js),
  a użytkownika poproś o obejrzenie strony.

## Nowe pomieszczenie
Kroki w `wspolne/STRUKTURA.md`, punkt 7: kopia `szablon/`, pomiary, pusty pokój, koncepcja, konstrukcja, przeliczenie,
wzorzec sceny, PR.

## Prowadzenie montażu mebli (obowiązkowe ostrzeżenia w trakcie składania)
Wszystkie `33` paczki z Allegro (`OKUCIA-01`), płyty `21850722` (`PR + GD`) oraz płyty `21928081` (`KU`) są dostarczone (`2026-12-29`). **Użytkownik NIE segregował ani nie odkładał nadmiarowych/kolidujących elementów przy rozpakowywaniu — wymaga, aby agent ostrzegał go o nich bezpośrednio w tym kroku montażu, w którym dany element trafia do ręki.** Pełne szczegóły w końcowej sekcji `ustalenia.md` każdego pokoju oraz w `wspolne/zamowienia/2026-12-12_allegro-ikea-katowice_pr-gd-ku-pp_okucia-materialy-narzedzia.md`:
1. **Płyty `21850722` (`PR + GD`):** `92 szt.` kaszmirowych `18 mm U702 ST9` to cała `PR` (`56 szt.`, w tym **`2` wycięte fronty alternatywne/zapasowe `PR-F8` `439×493,5` i `PR-F10` `609×1737` — odłożyć, nie mają kupionych zawiasów!**) oraz wszystkie korpusy i `4` fronty `GD` (`36 szt.`, w tym czoła szuflad `GD-F3`/`GD-F4`); `10 szt.` białych `16 mm W960 SM` bez okleiny to **wyłącznie wewnętrzne skrzynki szuflad `GD-SZ1` i `GD-SZ2`**.
2. **Kołki bukowe `Ø8` (w paczce `Global-service` są `3` rozmiary!):** w `PR` używać **wyłącznie `Ø8 × 35 mm`** (`1D.7`, bez docinania); w `KU` i `PP` **wyłącznie `Ø8 × 30 mm`** (`1D.8`); nadmiarową paczkę **`100× Ø8 × 40 mm` (`1D.16`, dorzuconą do progu `Smart!`) bezwzględnie odrzucić — przebije/zablokuje gniazda CNC!**
3. **Trzpienie `Minifix` (`KU`, `PP`):** w paczce `eMFAH` (`1D.3`) są puszki `15/18` razem z długimi trzpieniami **`B34` — dołączone `B34` ODRZUCIĆ!** Wkręcać **wyłącznie krótkie trzpienie `Minifix B24` (`Ø5 × 11 mm`) z osobnej paczki `DrewmaxPulawy` (`1D.2`)**.
4. **Prowadniki zawiasów Blum (`PR`, `GD`, `KU`):** zawiasy `71B3590` z `fajneceny` (`1C.1`) przyszły z prowadnikami fasolkowymi **`173L6100` — ODŁOŻYĆ JE!** We wszystkich pokojach przykręcać **wyłącznie prowadniki mimośrodowe `173H7100` (`0 mm`) z `MEBLOART_EU` (`1B.5`)** (oraz `2× 173H7130` `3 mm` z `1B.4` tylko na `PR-F6`) wkrętami **`Ø4,0 × 16 mm`** (`5.4`) w pilotach CNC `Ø3 × 12 mm`.
5. **Krytyczne wkręty i podpórki:** w płycie `16 mm` (`GD-S1D`/`GD-S2D` pod sprzęgła `T51.7601`) i we froncie `KU-F1` (`70T3550.TL`) używać **wyłącznie krótkich `Ø3,5 × 15 mm`** (`5.5b`, żeby nie przebić lica!); fronty `GD-F3`/`GD-F4` mocować wkrętami **podkładkowymi `Ø4,0 × 30` (`5.6b`) + podkładkami `M4 DIN 9021` (`5.12`)**; nad okapem `KU-SOD` wkładać **`4×` proste kołki metalowe `Ø5` (`1D.10`, bez dolnej łopatki i wkrętów)**, a pod `KU-SOP`/`KU-WSP-1/2` **`12×` podpórki łopatkowe z otworem (`1D.11` + `Ø3,0 × 12`)**; do kotew ściennych `Fischer DuoPower 8 × 65` (`5.1`) stosować **wyłącznie wkręty z pełnym gwintem bez frezu `Domax CPW 6,0 × 100 mm TX30` (`5.2a`) + podkładki `M6 DIN 9021` (`5.2b`)**.
6. **Ręczne doklejenie brakujących obrzeży przed złożeniem modułów (`KU`, `PR`, opcjonalnie `GD-SZ1/2`):**
   - **`KU` (`H3710 ST12`):** przed skręceniem/zawieszeniem `WS` i `SO` okleić dolne krawędzie (`-Y`, `Y = 1511`): `WSB-2` (`300`), `SOB-1` (`304`), `SOB-2` (`304`), `WST` (`256`), `SOT` (`516`) = **`1,68 mb`** *(+ opcjonalnie obwód `WSZ` = `0,84 mb`)*. **UWAGA na luz `2,0 mm` pod sufitem (`KU9-07`):** przymierzyć na sucho goły bok `WSB-2`/`SOB-1` na płytkach; jeśli luz `< 1,5–2 mm`, kleić `ABS 0,8 mm` tylko od przodu do `13 mm` przed tylną krawędzią (`z = 13..304`, przed płytkami!) albo zeszlifować `~0,8 mm` z surowej góry.
   - **`PR` (`U702 ST9`):** przed montażem szafki wiszącej nad suszarką (`Y = 1743`, szczelina `30 mm`) okleić dolne krawędzie `PR-NWB-1` i `PR-NWB-2` (`2 × 635 mm = 1,27 mb`, ew. `+ 570 mm` spód `PR-NWT`).
   - **`GD-SZ1/2` (`16 mm W960 Biały`):** opcjonalnie okleić **wyłącznie górne krawędzie (`+Y`)** `2× S1B` + `2× S1C` + `2× S2B` + `2× S2C` = `4,81 mb`. **ZAKAZ oklejania dolnych krawędzi `S1B`/`S2B` pod prowadnice `MOVENTO` (`13 mm` podcięcia)!** *(Wszystkie kaszmirowe korpusy `18 mm` `GD` są już w 100% oklejone.)*
7. **Kolizja dostępu konfirmatów w dostarczonym `GD-NP` (`NS-1 ↔ NS-4`, `NS-2 ↔ NS-5`):** przykręcić **najpierw** lewą połowę (`NS-1/2/3 + NK`) na `12×` konfirmatach `7 × 50` z prawego lica `+X` przegrody `NP` (dobrze zlicować `6` łbów `NS-1/2` na `-0,5 mm` pod krawędzie `NS-4/5`). W `NS-4` i `NS-5` (rozpoznawane po przesuniętym boku `25 mm` od okleiny → do `NP`; symetryczne `50 mm` → do `NB-2`) wkręcić konfirmaty normalnie od `NB-2` (`3+3`) i `NT` (`3+3`), **`6` zablokowanych otworów `NP → NS-4/5` pominąć** (w korpusie `N` idzie **`79×`** zamiast `85×` konfirmatów `7×50`), a od spodu przy `NP` przykręcić po **`2–3×` komandorek `Kaszmir U702` (`1D.9`) + `Ø3,5 × 15` (`5.5b`)** na **`~160` i `~430 mm` od tyłu**.
