# Założenia wspólne dla wszystkich pomieszczeń

Wartości domyślne przyjęte w pralni. Nowe pomieszczenie zaczyna od nich; każdą różnicę zapisuje
w swoim `ustalenia.md` (tam jest źródło prawdy dla pomieszczenia).

## Oznaczenia
- Kody wymiarów, formatek i frontów na rysunkach i w tabelach: TYLKO DUŻE LITERY (A, GZ1, F5, KB2).
- Wymiary w mm. Kody są lokalne dla pomieszczenia; przy wspólnym zamówieniu prefiks (np. `GD-F1`).
- Układ współrzędnych modelu: X od lewej ściany ku prawej, Y od podłogi w górę, Z od tylnej ściany ku wejściu.

## Materiał i sklep
- Płyta Egger 18 mm cięta na wymiar w centrum.meble.pl (w pralni: U702 ST9 Kaszmir na wszystkie elementy, od 2026-11-19; wcześniej W1200 ST9 Biały porcelanowy).
  Inna grubość (np. 16 mm na boki skrzynek szuflad) tylko tam, gdzie wymaga tego okucie; osobna lista formatek.
- Zamówienie: wszystkie elementy z nawiertami. Wymiary formatek podawane z okleiną.
- Okleina: fronty bezspoinowa 1 mm, pozostałe widoczne krawędzie ABS. **Każdy element musi być oklejony z każdej strony widocznej podczas normalnego użytkowania** — dotyczy to nie tylko krawędzi przednich (`+Z`), lecz także: **(a)** dolnych krawędzi (`-Y`) boków i pleców szafek wiszących / podwieszanych (nad blatem, nad pralką/suszarką, bez pełnego dna nakładanego), **(b)** krawędzi w szczelinach dylatacyjnych `≥ 2 mm` i uskokach między modułami, **(c)** bocznych krawędzi przy drzwiach i zakończeniach zabudowy, **(d)** górnych krawędzi (`+Y`) ścianek wewnętrznych skrzynek szuflad widocznych po wysunięciu (bez oklejania dolnych krawędzi boków szuflad pod prowadnice `MOVENTO`), oraz **(e)** wszystkich dolnych krawędzi stojących na kafelkach/podłodze (ochrona przed wilgocią). Nigdy nie zostawiać surowej płyty wiórowej na ekspozycji wzrokowej ani nad źródłami pary/wody.
- Kalkulator sklepu wierci Ø5 w powierzchni i Ø4 w krawędzi; Ø7 w powierzchni nie do zamówienia,
  otwory pod konfirmaty poszerza się samodzielnie. Puszki zawiasów Ø35 wybierane w kalkulatorze (szablony frontów).
- Otwory większe (np. kratka, gniazdko) wycina się samodzielnie; sklep robi tylko nawiert środka Ø5 x 5.

## Konstrukcja
- Moduły korpusów stykają się bez przerw; fronty mają 3 mm odstępu między sobą.
- Złącza korpusu: konfirmaty 7 x 50, łby wpuszczone na równo z licem; zaślepki w kolorze płyty tylko na widocznych łbach. **Zakaz projektowania przelotowych konfirmatów z obu stron w tę samą przegrodę `18 mm` dla dwóch półek na tej samej wysokości** — pierwsza zamontowana półka fizycznie zasłania otwory wejściowe konfirmatów drugiej półki, więc samo przesunięcie otworów w osi głębokości `Z` nie rozwiązuje problemu (stosować mijankę wysokości, mimośrody `Minifix` z kołkami, podpórki albo łączniki od spodu).
- Plecy z tej samej płyty 18 mm, wpuszczone między boki, równo z tylną krawędzią.
- Fronty 18 mm, nakładane. Zawiasy Blum CLIP top BLUMOTION (soft-close), puszka Ø35 22,5 mm od krawędzi frontu.
- Wysokie szafki: pod sufitem luz na wsunięcie modułu (w pralni projekt 3 mm poniżej najniższego punktu sufitu).
- Mocowanie do ściany: wkręty przez plecy, głowice w otwartych szafkach pod zaślepkami.

## Proces
1. Pomiary (`pomiary.md`, zdjęcia z wymiarem w nazwie pliku).
2. Wizualizacja pustego pokoju, potrzeby, koncepcja.
3. Konstrukcja w `model.js`, reguły w `reguly.py`, przeliczenie `python3 wspolne/pipeline/run.py NAZWA`.
4. Zestawienie okuć, instrukcja montażu.
5. Ręczna, niezależna weryfikacja wymiarów i składania przed zamówieniem — **w tym obowiązkowy audyt wszystkich `4` wąskich krawędzi każdej formatki w modelu 3D (`-Y`, `+Y`, `±X`, `±Z`) pod kątem ekspozycji wzrokowej (szczeliny `≥ 2 mm`, spody szafek wiszących, góry skrzynek szuflad) i wilgoci oraz sprawdzenie dostępności wkręcania każdego konfirmatu w kolejności składania (brak zasłonięcia lica wejściowego przez inną formatkę tego samego modułu)**; drobne poprawki od razu w modelu i ustaleniach.
