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
| 2026-12-12 | **`OKUCIA-01`** | `Allegro Smart!` (`18` opłaconych paczek + pozostałe paczkomatowe / kurier) + `IKEA Katowice` | `pralnia`, `garderoba`, `kuchnia`, `przedpokoj` | okucia Blum/Häfele + wygłuszenie + wentylacja `spiro` + profile LED + zamocowania + narzędzia + filament `PETG` | **`w realizacji (etapami)`** *(**Koszyki `1A–1E`, `1F-A`, `3-A`, `3-B`, `7` oraz `6` Paczkomat złożone `2026-12-12..14` = `18` opłaconych paczek, łącznie `~2 090–2 096 PLN`**: `1A–1E,1F-A,3,7` = `1 767,96 PLN` [`MEBLOART_EU` `245,85 PLN` + `fajneceny` `268,95 PLN` + `1D` `5` paczek `Smart!` `428,06 PLN` + `1E JSTPremium` `166,51 PLN` + `1F-A merkury_com_pl` `346,69 PLN` + `3-A bitmat_pl` `174,00 PLN` + `3-B KKM_Polska` `58,00 PLN` + `7 filament3d_pl` `79,90 PLN`] + `6` Paczkomat `~322–328 PLN` [`6-B www_yato_pl` z `6.11b` `~105–107 PLN`, `6-C craftmaster-pl` z gąbkami ściernymi pod `Smart! 0,00 PLN` `~50–54 PLN`, `6-C LeeBlanchard101` `77,99 PLN`, `6-D PURE_CHEMICAL` `29,98 PLN`, `6-D lopes1990` `33,49 PLN`, `6-D MagnesyHunter` `25,59 PLN`]; **`robocze w koszyku` (`1` paczka kurierska odroczona na jutro `2026-12-15` przez nieobecność):** `1F-B shop-line` `69,94 PLN`; pozostałe **`do kupienia`**: **dzisiaj do Paczkomatu `≤ 64 cm`** [`Koszyk 5` bez `5.3`/`5.14` + `6.2`, `6.5a`, `6.15`], **jutro `2026-12-15` do Paczkomatu po sprawdzeniu frezu prostego `Ø10 mm` i otwornic** [`6.3` + ew. `6.4` razem w `Smart!` oraz ew. `6.1a/b`] oraz **kurier od `2026-12-15`** [`Koszyk 2`, `Koszyk 4`, `5.3` `M8 × 1000 kl. 8.8`] = łącznie `~600–830 PLN` + `IKEA`: `~60–100 PLN`; komplet `100%` dla `PR+GD+KU` + większe paczki i `T60L7340`/`T60L7540` / `TIP-ON` / `Minifix B24` pod `PP`; bez zapasów poza dodanymi przez użytkownika; elementy z druku 3D i już posiadane odfiltrowane [w tym potwierdzone `2026-12-14` futerko `10 mm`, ostre krótkie wiertła i **piła kabłąkowa do metalu (`6.13`)**]; **wszystkie zawiasy i prowadniki dla `PP` oraz pozostałe pozycje typowe dla `PP` odroczone do zamówienia płyt `PP`**)* | orient. `~2 820–3 100 PLN` *(złożone `~2 090–2 096 PLN` + robocze kurier `69,94 PLN` + pozostałe `Allegro` `~600–830 PLN` + `IKEA` ok. `~60–100 PLN`)* | zakup etapami przez użytkownika (`18` paczek opłaconych; paczkomatowe z `5` i `6` na dziś gotowe na `2026-12-14`, natomiast `6.3`/`6.4` oraz paczki kurierskie `1F-B`, `2`, `4`, `5.3` odroczone na `2026-12-15`) | **poczwórny niezależny audyt GO/NO-GO (4/4: CNC + katalogi Blum/Fischer/Klimas/Alnor + weryfikacja wszystkich kart Allegro)** | [2026-12-12_allegro-ikea-katowice_pr-gd-ku-pp_okucia-materialy-narzedzia.md](2026-12-12_allegro-ikea-katowice_pr-gd-ku-pp_okucia-materialy-narzedzia.md) |
| 2026-11-29 *(rozkrój 2026-11-24)* | **`21928081`** ([link](https://centrum.meble.pl/rozkroj,r21928081)) | `centrum.meble.pl` | `kuchnia` | płyty 18 mm H3710 + okleina ABS 0,8 mm + CNC + ciągłość słojów `21a–22c` | **`złożone`** *(opłacone i potwierdzone `2026-11-29`; wariant `PREMIUM`; ciągłość usłojenia `NrF16`/`NrF17` zatwierdzona na rysunku sklepu bez nadania nowego ID rozkroju)* | bazowo `1 598,33 PLN` *(+ usługa usłojenia wg wyceny sklepu; odbiór Kraków `0,00 PLN`)* | `~13 dni rob.` *(podgląd do 22.01.2027)* | **21/21 + 173/173 CNC + 56/56 CAD (`NrF16`/`NrF17`)** | [2026-11-24_centrum-meble_kuchnia_21928081.md](2026-11-24_centrum-meble_kuchnia_21928081.md), [rysunek sklepu](2026-11-26_centrum-meble_kuchnia_21928081_uslojenie_sklep.png) |
| 2026-11-22 | **`21850722`** / zam. **`86253/26`** ([link](https://centrum.meble.pl/rozkroj,r21850722)) | `centrum.meble.pl` | `pralnia`, `garderoba` | płyty 18/16 mm + okleina + CNC + odpady | **`złożone`** *(opłacone 2026-11-22, `PREMIUM +standard`, z odpadami)* | `6 077,99 PLN` *(rozkrój `5 922,99` + odpady `5,00` + odbiór `150,00`)* | **odbiór `17.12.2026`** *(Kraków; podgląd do 20.01.2027)* | **85/85 + 620/620 + 6/6 dolnych kraw. PR (100% live DOM + wydruk + SVG)** | [2026-11-22_centrum-meble_pralnia-garderoba_21825702.md](2026-11-22_centrum-meble_pralnia-garderoba_21825702.md) |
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
