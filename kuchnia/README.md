# Kuchnia
Uzupełnienie istniejącej kuchni (płyta Egger H3710 Orzech Carini naturalny): półka z LED na płytkach (P1, P3, płyta 18 mm, na prętach M8),
szafka okapowa SO z okapem Ciarko Design DUO 55 i frontem F1 (push-to-open), wąska otwarta szafka WS ze skrzynką na rurę okapu.
Brakujące fronty szuflad istniejącej kuchni (IKEA METOD): `zamowienie/` (lista, rysunek dopasowania usłojenia do maila).

Pliki: `pomiary.md`, `ustalenia.md`, `model.js`, `reguly.py`, `index.html` (widok 3D), `wyniki/` (generowane:
`formatki.csv`, nawierty do kalkulatora, arkusz PDF, `kuchnia_3d.html`). Okucia i zakupy: `komponenty.md`. Weryfikacja przed zamówieniem: `weryfikacja.md`.
Audyty: `audyt/v1.md`–`v9.md` (stan wdrożenia w `ustalenia.md`). Wycena: `zamowienie/wycena.md`. Parametry zamówienia (słoje, okleina, F1): `zamowienie.md`; prompt agenta: `zamowienie/prompt_agenta_zamowienie.md`.
Druk 3D: `druk3d/` (`redukcja_150_125.stl`, `pierscienie_testowe_150_125.stl`, `prowadnica_wiertla_8mm.stl`, `cyrkiel_frezarka_fi160.stl`, `tulejka_centrujaca_frez10.stl`, generatory `.py` oraz instrukcja `druk3d/README.md`).
Przeliczenie: `python3 wspolne/pipeline/run.py kuchnia` (z katalogu głównego).
Montaż krok po kroku (Wariant A, 12 kroków, zatwierdzona kolejność `2026-12-29`: `WS → SO → Kanał → Okap → Półki/WSZ/F1 → Pręty M8 → Półka LED P1+P3`, offline bez CDN):
- książeczka wizualna 2D w stylu IKEA (HTML + SVG, do druku/PDF i na telefon): `montaz/instrukcja_ikea.html`, generowana przez `python3 kuchnia/montaz/instrukcja_ikea.py`,
- interaktywny podgląd 3D krok po kroku (Canvas): `montaz/montaz_3d.html`, generowany przez `python3 kuchnia/montaz/montaz.py`.

