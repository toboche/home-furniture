# Garderoba (A/P02 07)
Stan (2026-11-19): wymiary potwierdzone w pomieszczeniu, gotowe do zamówienia; przekazanie do zamówienia: `zamowienie.md`.

- `ustalenia.md`: założenia, plan pracy, decyzje
- `pomiary.md`: wymiary z natury (najmniejsze odczyty) z kodami; szkic kodów: `zrodla/szkic_pomiarow.svg`
- `index.html`: model 3D (z katalogu repozytorium); `wyniki/garderoba_3d.html`: to samo w jednym pliku
- Wersja online: https://claude.ai/artifact/6a4SiyispMMPnFrgEY48Me
- `wyniki/`: formatki (18 i 16 mm), nawierty do kalkulatora, arkusz nawiertów, podsumowanie
- `zamowienie.md`: co zamówić, z których plików, co dopisać ręcznie i na co uważać
- `weryfikacja.md`: pomiary weryfikacyjne przed zamówieniem (lista z wymaganymi wartościami)
- `komponenty.md`: okucia (zawiasy, TIP-ON, MOVENTO, konfirmaty, drążki); `sprawdz_szuflady.js`: kontrola kolizji przy otwieraniu szuflad
- `model.js`: dane modelu (stałe z pomiarów na początku pliku), `reguly.py`: reguły dla skryptów
- `zrodla/`: rzut architektoniczny (z dawnym układem łazienki, do pominięcia) i zdjęcia
- `montaz/`: montaż krok po kroku (Wariant A, 11 kroków, offline bez CDN):
  - `montaz/instrukcja_ikea.html` (książeczka wizualna 2D w stylu IKEA HTML + SVG z lokalnymi checkboxami inwentarza, generowana przez `python3 garderoba/montaz/instrukcja_ikea.py`),
  - `montaz/montaz_3d.html` (interaktywny podgląd 3D Canvas, generowany przez `python3 garderoba/montaz/montaz.py`)
- `druk3d/`: przyrządy i podkładki z druku 3D (`wzornik_szuflady_movento.stl`, `szablon_prowadnic_movento_korpus.stl`, `szczelinomierze_2_0_i_2_5mm.stl`, `podkladki_scienne_U_5mm_x8.stl`, `podkladki_scienne_U_4mm_6mm_korekta.stl`, generator `przyrzady_garderoba.py` i instrukcja `druk3d/README.md`)

Założenia domyślne (płyta, okleina, złącza, sklep): `wspolne/zasady.md`.

