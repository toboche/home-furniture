# Rejestr zamówień (`wspolne/zamowienia/`)

Centralny katalog wszystkich zamówień (płyty z rozkrojem i CNC, okucia/akcesoria, blaty, fronty, oświetlenie) dla wszystkich pomieszczeń w repozytorium `home-furniture`.
Zaprojektowany tak, aby **użytkownik i każdy agent LLM** (w dowolnej rozmowie dla `pralnia/`, `garderoba/`, `przedpokoj/`, `kuchnia/` itd.) mógł w jednym miejscu sprawdzić: co już jest zamówione lub w koszyku, za ile, z jakim terminem, jakie były odstępstwa względem modeli oraz które rewizje zostały zastąpione.

---

## 1. Tabela zbiorcza zamówień

> **Zasada statusów:**
> - `do kupienia` — zweryfikowana lista zakupowa przygotowana do zamówienia / zakupu stacjonarnego przez użytkownika (przed opłaceniem)
> - `robocze w koszyku` — wprowadzone do koszyka u dostawcy, **nieopłacone** (czeka na potwierdzenie/płatność użytkownika)
> - `złożone` — opłacone / w realizacji u dostawcy
> - `dostarczone` — odebrane i zweryfikowane po dostawie
> - `zastąpione` — historyczna rewizja wycofana z koszyka i zastąpiona nowszym numerem (zostaje w tabeli dla pełnego śladu audytowego)

| Data | ID / Numer | Sklep / Dostawca | Pomieszczenia | Kategoria | Status | Kwota brutto | Planowana wysyłka / dostawa | Audyt | Szczegóły i manifest |
|---|---|---|---|---|---|---:|---|---|---|
| 2026-12-12 | **`OKUCIA-01`** | `Allegro Smart!` (`33` dostarczone paczki) + `Leroy Merlin` / lokalne `spiro` / `IKEA Katowice` | `pralnia`, `garderoba`, `kuchnia`, `przedpokoj` | okucia Blum/Häfele + wygłuszenie + wentylacja `spiro` + profile LED + zamocowania + narzędzia + filament `PETG` | **`w realizacji (etapami)`** *(**`33` paczki z Allegro `dostarczone` `2026-12-29` (opłacone `2026-12-12..15`) = `~3 067–3 073 PLN`**: `1A–1E, 1F-A, 3-A, 3-B, 7` [`12` paczek `1 767,96 PLN`] + `6-B/C/D` [`6` paczek `~322–328 PLN`] + `9` paczek Paczkomat rano `2026-12-15` [`459,75 PLN`] + **`6` paczek wieczorem `2026-12-15` = `516,96 PLN`** [`shop-line` `69,94 PLN`, `lvt_oswietlenie` `71,94 PLN`, `FirmaWalter` `252,15 PLN` z `2× mufa` bez `4.6`, `wentylacja24_pl` `52,53 PLN`, `StaloweABC` `27,91 PLN`, `Aleksandra4172` `42,49 PLN`]; **`robocze w koszyku`: `0 PLN`**; pozostałe **`do kupienia`**: `S.3` otwornica `BiM Ø127 mm` [zakup stacjonarny `2026-12-29` w `Leroy Merlin`, zastępuje `6.1a/b` online] + `4.6` redukcja mimośrodowa `150/125` [poza `FirmaWalter` i poza `Onninen` — `Onninen` odrzucony, wymaga zakupu `> 1 400 PLN`; lokalnie `SPIRUR` / `Atest` / `Projekt Wentylacja`, `Iglotech` / `Ampar-Silesia`, `OBI Przybysz 125/150` / `Allegro Dalap 317` lub druk `3D PET-G` `0 PLN`] + **odłożone na po montażu mebli (`2026-12-29`)**: `IKEA Katowice` `S.1+S.2` oraz akryl `5.14`; komplet `100%` dla `PR+GD+KU` + większe paczki i `T60L7340`/`T60L7540` / `TIP-ON` / `Minifix B24` pod `PP`; **wszystkie zawiasy i prowadniki dla `PP` oraz pozostałe pozycje typowe dla `PP` odroczone do zamówienia płyt `PP`**)* | orient. `~3 145–3 360 PLN` *(dostarczone `~3 067–3 073 PLN` + otwornica `LM` `~88–175 PLN` + `4.6` `0–45 PLN` + po montażu `IKEA`/akryl `~60–125 PLN`)* | `33` paczki z Allegro `dostarczone` (`2026-12-29`); dziś: otwornica `Ø127` w `Leroy Merlin` + redukcja `4.6`; `S.1`, `S.2` i `5.14` po montażu mebli | **poczwórny niezależny audyt GO/NO-GO (4/4: CNC + katalogi Blum/Fischer/Klimas/Alnor + weryfikacja wszystkich kart Allegro)** | [2026-12-12_allegro-ikea-katowice_pr-gd-ku-pp_okucia-materialy-narzedzia.md](2026-12-12_allegro-ikea-katowice_pr-gd-ku-pp_okucia-materialy-narzedzia.md) |
| 2026-11-29 *(rozkrój 2026-11-24)* | **`21928081`** ([link](https://centrum.meble.pl/rozkroj,r21928081)) | `centrum.meble.pl` | `kuchnia` | płyty 18 mm H3710 + okleina ABS 0,8 mm + CNC + ciągłość słojów `21a–22c` | **`złożone`** *(opłacone i potwierdzone `2026-11-29`; wariant `PREMIUM`; ciągłość usłojenia `NrF16`/`NrF17` zatwierdzona na rysunku sklepu bez nadania nowego ID rozkroju)* | bazowo `1 598,33 PLN` *(+ usługa usłojenia wg wyceny sklepu; odbiór Kraków `0,00 PLN`)* | `~13 dni rob.` *(podgląd do 22.01.2027)* | **21/21 + 173/173 CNC + 56/56 CAD (`NrF16`/`NrF17`)** | [2026-11-24_centrum-meble_kuchnia_21928081.md](2026-11-24_centrum-meble_kuchnia_21928081.md), [rysunek sklepu](2026-11-26_centrum-meble_kuchnia_21928081_uslojenie_sklep.png) |
| 2026-11-22 | **`21850722`** / zam. **`86253/26`** ([link](https://centrum.meble.pl/rozkroj,r21850722)) | `centrum.meble.pl` | `pralnia`, `garderoba` | płyty 18/16 mm + okleina + CNC + odpady | **`dostarczone`** *(potwierdzone `2026-12-29`; opłacone `2026-11-22`, `PREMIUM +standard`, z odpadami: `92 szt.` `U702 ST9 Kaszmir 18 mm` [`56 PR + 36 GD`] + `10 szt.` `W960 SM Biały 16 mm` [skrzynki `GD-SZ1`/`GD-SZ2`])* | `6 077,99 PLN` *(rozkrój `5 922,99` + odpady `5,00` + odbiór `150,00`)* | **`dostarczone` (`2026-12-29`)** *(plan. odbiór `17.12.2026`, podgląd do `20.01.2027`)* | **85/85 + 620/620 + 6/6 dolnych kraw. PR (100% live DOM + wydruk + SVG)** | [2026-11-22_centrum-meble_pralnia-garderoba_21825702.md](2026-11-22_centrum-meble_pralnia-garderoba_21825702.md) |
| 2026-11-22 | ~~`21825702`~~ ([link](https://centrum.meble.pl/rozkroj,r21825702)) | `centrum.meble.pl` | `pralnia`, `garderoba` | płyty 18/16 mm + okleina + CNC | `zastąpione` przez `21850722` *(usunięte z koszyka; dodano okleinę dolnych krawędzi 6 formatek pralni — sekcja 8)* | `5 924,63 PLN` | — | 85/85 + 620/620 *(przed sekcją 8)* | historia w [2026-11-22_centrum-meble_pralnia-garderoba_21825702.md](2026-11-22_centrum-meble_pralnia-garderoba_21825702.md) |
| 2026-11-21 | ~~`21811821`~~ | `centrum.meble.pl` | `pralnia`, `garderoba` | płyty 18/16 mm + okleina + CNC | `zastąpione` przez `21825702` *(usunięte z koszyka)* | `5 924,63 PLN` | — | 84/85 *(1 błąd: `GD-S2D` #3 `x=357→417`)* | historia w [2026-11-22_centrum-meble_pralnia-garderoba_21825702.md](2026-11-22_centrum-meble_pralnia-garderoba_21825702.md) |

---

## 2. Jak dodawać kolejne zamówienia (standard dla ludzi i agentów LLM)

1. **Konwencja nazwy pliku:**
   ```
   YYYY-MM-DD_<dostawca>_<pomieszczenia>_<id-lub-temat>.md
   ```
   Przykłady:
   - `2026-11-22_centrum-meble_pralnia-garderoba_21825702.md`
   - `2026-11-25_blum-okucia_pralnia-garderoba_01.md`
   - `2026-11-28_centrum-meble_przedpokoj_21910042.md`
   - `2026-12-01_centrum-meble_kuchnia_21920510.md`
2. **Wymagane sekcje w pliku zamówienia:**
   1. **Metadane zlecenia** (numer, link, status, ważność, kwota brutto/netto, planowana wysyłka, commit/gałąź bazowa z repozytorium).
   2. **Rozbicie kosztów i materiałów** (dokładnie z koszyka / faktury / podsumowania dostawcy).
   3. **Sumy kontrolne vs repozytorium** (liczby pozycji, sztuk, m², wierceń lub okuć porównane z `wyniki/podsumowanie.json` / `komponenty.md`).
   4. **Kontrole i audyt** (co zweryfikowano przed dodaniem do koszyka i po audycie końcowym).
   5. **Wykaz odstępstw względem repozytorium i ocena wpływu** (pogrupowane per pomieszczenie, z listą prac ręcznych po dostawie).
   6. **Historia rewizji i poprawek** (jeśli zamówienie zastępuje wcześniejszy draft/rozkrój — dokładnie co i dlaczego zmieniono).
   7. **Kompletny manifest pozycji** (kody `DUŻYMI LITERAMI` z prefiksami pomieszczeń przy zamówieniach wspólnych: `PR-`, `GD-`, `PP-`, `KU-`).
3. **Aktualizacje po utworzeniu lub zmianie zamówienia:**
   - Dopisz lub zaktualizuj wiersz w tabeli w `wspolne/zamowienia/README.md`.
   - Jeśli zmieniasz istniejący rozkrój/koszyk na nowy numer ID: oznacz stary wiersz jako `zastąpione`, dodaj nowy jako aktualny i opisz powód zmiany w historii rewizji.
   - Dopisz krótki wpis z datą i linkiem do pliku w `<pomieszczenie>/ustalenia.md` dla każdego pomieszczenia objętego zamówieniem.
   - Zacommituj i wypchnij od razu na `main`.
4. **Instrukcje techniczne konkretnych sklepów:**
   - Kalkulator rozkroju i CNC `centrum.meble.pl`: [wspolne/centrum_meble.md](../centrum_meble.md).
