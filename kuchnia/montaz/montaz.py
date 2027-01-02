"""Montaż kuchni krok po kroku: buduje jednoplikową stronę 3D montaz_3d.html z model.js i zatwierdzonej kolejności.
Uruchom z katalogu głównego: python3 kuchnia/montaz/montaz.py (po każdej zmianie model.js albo kolejności montażu).
Zatwierdzona kolejność (2026-12-29): WS → SO → Kanał → Okap → Półki/WSZ/F1 → Pręty M8 → Półka LED P1+P3.
Źródła: kuchnia/ustalenia.md, kuchnia/audyt/v9.md, kuchnia/komponenty.md, OKUCIA-01."""
import json
import os
import subprocess

TU = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(TU, '..', 'model.js')
WYJ = os.path.join(TU, 'montaz_3d.html')

# Kamery dopasowane do każdego etapu (widok od przodu-lewa omija ściankę na X=3206).
WS_KAM = {'cel': [3020, 2150, 180], 'oko': [1750, 2400, 1950]}
SO_KAM = {'cel': [2760, 2080, 160], 'oko': [1800, 2380, 2200]}
KANAL_KAM = {'cel': [2780, 2240, 140], 'oko': [1820, 2460, 1750]}
OKAP_KAM = {'cel': [2660, 1780, 160], 'oko': [1880, 1740, 1680]}
POLKA_KAM = {'cel': [1150, 1550, 240], 'oko': [2250, 2420, 2200]}

KROKI = [
    dict(tytul='Przygotowanie formatek na stole', kamera=SO_KAM, nowe=[], opis=[
        'STOP PRZED SKRĘCENIEM WS i SO — oklejenie dolnych krawędzi (Y=1511 mm, 1,68 mb H3710): '
        'dokleić obrzeże ABS Egger H3710 ST12 23×0,8 mm (lub melaminę z klejem ~0,35 mm) na spody WSB-2 (300), SOB-1 (304), SOB-2 (304), WST (256), SOT (516) '
        '(+ opcjonalnie obwód WSZ 0,84 mb). UWAGA na luz 2,0 mm pod sufitem (KU9-07): przymierzyć na sucho goły bok WSB-2/SOB-1 na płytkach; '
        'jeśli luz < 1,5–2 mm, kleić ABS 0,8 mm tylko od przodu do 13 mm przed tyłem (z=13..304) albo zeszlifować ~0,8 mm z surowej góry.',
        'Sprawdzenie wycięć ręcznych (już wykonanych przez użytkownika): WSB-2 wycięcie U od tyłu (140 / R70 wokół Z=97), '
        'WST wycięcie 100 × 140 od prawej krawędzi (31 mm od góry), SOD wycięcie U otwarte OD TYŁU (170 / R85, środek 120 mm od tyłu — KU9-02!) '
        '+ podcięcie 25 × 25, SOP wycięcie U 170 od tyłu + podcięcie 25 × 25, SOT otwór Ø25 (X=2850, Y=2180).',
        'Do wykonania na stole (płyta podparta): otwór Ø160 w SOB-2 frezarką górnowrzecionową (frez Ø10) z cyrklem 3D '
        '(druk3d/cyrkiel_frezarka_fi160.stl + tulejka_centrujaca_frez10.stl, kołek Ø5 z 1D.10 w R=75 mm, z obu stron po ~3 mm — WYJĄĆ tulejkę przed włączeniem!).',
        'Poszerzenie przelotowych Ø5 → Ø7 (wiertło Maro 7 × 50 z 6.5a, łby pogłębić fazownikiem 10,4 mm z 6.5b o ~0,5 mm): '
        'SOB-2 10× (6× od WS pod SOT/SOW + 4× od SO pod WSD/WSS), SOT 3× (góra, od ściany), WSB-2 9× (od ścianki), WST 6× (od ściany) — razem 28×. '
        'NIE ruszać 24× ślepych Ø5 (SOB-1: 8×, SOB-2: 9×, WSB-2: 5×, SOT: 1×, SOP: 1× środek U170 — patrz 01B w instrukcja_ikea.html!), pilotów Ø3 ani krawędzi Ø4!',
        'Pogłębienie 8 otworów Ø8 × 35 → 85 mm w P1 i P3 długim wiertłem Drel Ø8 × 250 (6.2) w prowadnicy 3D '
        '(prowadnica_wiertla_8mm.stl z 2× SKF 608-2Z z 6.7; flaga z taśmy na 140,0 mm). Frezowanie rowków MasterLED 17,2 × 6 mm. '
        'Zabezpieczenie krawędzi wycięć przy okapie (SOD, SOP) silikonem lub lakierem.']),
    dict(tytul='Złożenie skrzyni otwartej WS (bez lewego boku)', kamera=WS_KAM,
         nowe=['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:'], wysun=420, ukryj=['Otwór wentylacji'], opis=[
        'Na podłodze, bez lewego boku (lewą ścianką będzie SOB-2): skręcić WST, WSB-2, WSD, WSS, WSW na konfirmatach 7 × 50 mm (1D.4).',
        'UWAGA: łby konfirmatów na zewnętrznym licu WSB-2 wpuścić ~0,5 mm poniżej lica (do ścianki po prawej zostaje tylko 2 mm luzu!).',
        'Zdjąć ramkę kratki wentylacyjnej KR w ściance po prawej — wystaje ok. 8 mm i zahaczyłaby o WSB-2 podczas wsuwania.']),
    dict(tytul='Ustawienie i wstępne zamocowanie WS (PRZED SO!)', kamera=WS_KAM, nowe=[],
         podswietl=['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:'], ukryj=['Otwór wentylacji'], opis=[
        'Kontrola przed montażem (KU9-07): sprawdzić poziomicą krawędź płytek, sufit (M=1156, luz 2 mm) i pion ścianki; '
        'ustawić tymczasową podporę na osłoniętym blacie na wysokości Y=1511.',
        'Wsunąć WS od przodu (-Z) po podporze: wycięcie U w WSB-2 (140 / R70) i wycięcie 100 × 140 w WST omijają wystającą rurę Ø130 (RU, Z=32..162, 115 mm ze ścianki), '
        'a WSS i WSW przechodzą pod i nad rurą.',
        'Mając swobodny dostęp z lewej (SO jeszcze nie ma!): zaznaczyć 4 otwory przez WST (górne na lewo od wycięcia 100 × 140), '
        'wysunąć WS, wywiercić H1=80–90 mm (płytki bez udaru wiertłem Bosch CYL-9 Ø8 × 250 z 6.3), osadzić 4× Fischer DuoPower 8 × 65 (5.1).',
        'Wsunąć WS ponownie i złapać wstępnie 4× wkrętem z pełnym gwintem Domax CPW 6,0 × 100 TX30 (5.2a) + podkładkami M6 DIN 9021 (5.2b) '
        'z ~1 obrotem luzu do regulacji przed spięciem z SO.']),
    dict(tytul='Złożenie szafki okapowej SO (na podłodze)', kamera=SO_KAM,
         nowe=['SOB-1', 'SOB-2', 'SOT:', 'SOW:'], wysun=420, ukryj=['Otwór wentylacji'], opis=[
        'Na podłodze: połączyć widoczny bok SOB-1 z SOT i SOW na mimośrodach Minifix 15 i kołkach bukowych z klejem Wikol, '
        'a prawy bok SOB-2 na konfirmatach 7 × 50 mm (1D.4, łby na zewnątrz wpuszczone ~0,5 mm).',
        'OBOWIĄZKOWE OSTRZEŻENIE TAK / NIE: w woreczku eMFAH (1D.3) ODRZUCIĆ dołączone długie trzpienie B34 i wkręcić WYŁĄCZNIE krótkie trzpienie Minifix B24 (1D.2)! '
        'Kołki wyłącznie Ø8 × 30 mm (1D.8) — NIE używać Ø8 × 40 (1D.16) ani Ø8 × 35 (1D.7)!',
        'Półki SOD, SOP i front F1 montujemy później — teraz składamy sam szkielet SO.']),
    dict(tytul='Powieszenie SO, spięcie z WS i kontrola pod P1+P3', kamera=SO_KAM, nowe=[],
         podswietl=['SOB-1', 'SOB-2', 'SOT:', 'SOW:'], opis=[
        'KU9-06 (KRYTYCZNE): PRZEŁOŻYĆ przewód zasilający okap wraz z przelotką Ø25 przez otwór Ø25 w SOT ZANIM dosuniesz SO do ściany!',
        'Dosunąć SO do WS na tymczasowej podporze (Y=1511) i spiąć 4 konfirmatami 7 × 50 (1D.4) SOB-2 → WSD i WSS od środka SO (łby wpuszczone 0,5 mm).',
        'KONTROLA KRYTYCZNA: zmierzyć od lewej ściany wnęki do zewnętrznego lica SOB-1 — musi być ≥ 2378,5 mm (lub przyłożyć na sucho P1 + P3 na płytkach)!',
        'Zaznaczyć/wywiercić 4× Fischer DuoPower 8 × 65 (5.1) przez SOT (2 ok. 40 mm pod SOW, 2 nad SOD ok. Y=1830 — ominąć pion rury X=2571–2741 '
        'i linię przewodu X=2850!), przykręcić 4× Domax CPW 6,0 × 100 (5.2a) + M6 DIN 9021 (5.2b), dociągnąć 4 wkręty WST, założyć z powrotem ramkę kratki KR.']),
    dict(tytul='Kanał okapu spiro Ø150 + redukcja 150/125 (PRZED okapem!)', kamera=KANAL_KAM,
         nowe=['Króciec', 'Przejście do pionu', 'Rura spiro', 'Kolano 90', 'Redukcja'], opis=[
        'KU9-01: kanał składamy PRZED okapem od prawej do lewej! Odtłuścić IPA (6.16) i owinąć Alubutylem 2 mm (3.1) rury oraz wydrukowaną redukcję 3D '
        'druk3d/redukcja_150_125.stl (płaska strona -Y do ściany głównej WST!).',
        '(1) Redukcja 150/125 wąskim końcem w rurę ze ścianki (+X, uszczelnienie FIXO 4.8 / ew. 1 zwój Scapa 2501 6.15); '
        '(2) poziom Ø150 (4.3) przez Ø160 w SOB-2 na szeroki króciec redukcji (w otworze Ø160 izolacja przerwana + płaski pasek EPDM 3.3; '
        'na górnym łuku pod SOW SAM Alubutyl 2 mm BEZ pianki 6 mm!).',
        '(3) Kolano 90° (4.4) w lewy koniec poziomu; (4) pion z parą kolan 15° (4.1) na mufie (4.2, obróconą w poziomie o ~20–30°) + krótki odcinek pod króciec '
        'wsunąć od dołu na kolano 90° (+Y).',
        'KU9-04: pion podtrzymać luźną taśmą perforowaną FIXO TMP (4.7) z paskiem EPDM (3.3), przykręconą do SOT wkrętami podkładkowymi Ø4,0 × 16 (5.7b) '
        'w strefie 16,5 mm za rurą (bez pianki K6s!).']),
    dict(tytul='Okap Ciarko DUO 55 od dołu (KU9-01, KU9-05)', kamera=OKAP_KAM,
         nowe=['Okap DUO 55'], opis=[
        'Odtłuścić korpus okapu IPA (6.16), nakleić pasy Alubutylu 2 mm (3.1) na płaskie ścianki (z dala od otworów wentylacyjnych, tabliczki i wkrętów).',
        'KU9-05: przykleić sfazowane dystanse boczne z litej gumy EPDM 3,0 mm 65 ShA (3.4, maks. 3–3,5 mm, aby okap wszedł w 516 mm światła SO).',
        'Wsunąć okap od dołu (+Y), trafiając króćcem Ø148,5 w wiszący odcinek rury Ø150. Przykręcić 4× wkrętem podkładkowym Ø4,0 × 20 (5.7a) '
        'z 4 wyciętymi podkładkami EPDM 3,0 mm (3.4) pod łbami w pilotach CNC Ø3 × 5.',
        'Dociągnąć taśmę pionu FIXO TMP. Styk króćca uszczelnić taśmą Scapa 2501 (6.15) + taśmą FIXO (4.8) — BEZ stalowej opaski FIXO (4.9) i BEZ blachowkrętów! '
        'Podłączyć zasilanie na Wago (L, N, PE) w puszce nad SOP.']),
    dict(tytul='Półki na podpórkach (SOD, SOP, WSP-1, WSP-2)', kamera=SO_KAM,
         nowe=['SOD:', 'SOP:', 'WSP-'], opis=[
        'OBOWIĄZKOWE OSTRZEŻENIE TAK / NIE: pod wyjmowaną półkę SOD nad okapem włożyć 4× PROSTE KOŁKI METALOWE Ø5 (1D.10 — BEZ łopatki i BEZ wkrętów, 7,5 mm luzu nad okapem)!',
        'KU9-02: wsunąć SOD od przodu na kołki 1D.10 wycięciem U otwartym OD TYŁU (170 / R85) wokół rury.',
        'Pod SOP, WSP-1 i WSP-2 włożyć 12× PODPÓREK ŁOPATKOWYCH Z OTWOREM (1D.11) i przykręcić je od spodu wkrętami Ø3,0 × 12 (5.11). '
        'W SOP ewentualnie poszerzyć wycięcie U o 15–20 mm w prawo po obróceniu pary kolan 15°.']),
    dict(tytul='Zaślepka skrzynki WSZ', kamera=WS_KAM,
         nowe=['Listwa oporowa', 'Zatrzask', 'WSZ:'], opis=[
        'Przymiarka na sucho: 2× krótkie zatrzaski ATM PG-040-T1 (1D.14, korpus 49 mm) pod WSW nad poziomą rurą Ø150 (~51,5 mm prześwitu).',
        'Przykleić listwę oporową 10 × 10 × 254 mm PET-G na WSS klejem Mamut (cofnięcie dopasowane do skoku zatrzasków).',
        'Przykręcić oba zatrzaski wkrętami Ø3,5 × 15 (5.5b) oraz linkę zabezpieczającą (1D.15) do spodu WSW (ochrona nad płytą grzewczą). Osadzić WSZ.']),
    dict(tytul='Front F1 (push-to-open)', kamera=SO_KAM,
         nowe=['F1:', 'Zawias'], opis=[
        'OBOWIĄZKOWE OSTRZEŻENIE TAK / NIE: ODRZUCIĆ prowadniki fasolkowe 173L6100 z pudełek pralni (1C.1)! '
        'W SOB-2 przykręcić WYŁĄCZNIE mimośrodowe prowadniki Blum 173H7100 (1B.5) wkrętami Ø4,0 × 16 mm (5.4) w pilotach CNC Ø3 × 12.',
        'Zawiasy Blum 70T3550.TL bez sprężyny (1A.2) przykręcić we front F1 wyłącznie krótkimi wkrętami Ø3,5 × 15 mm (5.5b).',
        'Krótki TIP-ON 956.1004 + adapter 956.1201 (1E.2) zamocować na wewnętrznym licu SOB-1 ok. Y=1850 (Ø3,5 × 15). '
        'Zapiąć F1 i wyregulować szczelinę na 2,0–2,5 mm (2,5–3 dla pewnego odbicia).']),
    dict(tytul='Pręty M8 pod półkę LED (P1, P3)', kamera=POLKA_KAM,
         nowe=['Pręt M8'], opis=[
        'Dociąć 8× 160 mm z prętów gwintowanych M8 OBOWIĄZKOWO KLASY 8.8 (5.3, NIE miękka 4.8!).',
        'Wywiercić Ø10 × 80 mm (3 w ścianie lewej Z=150, 400, 650; 5 w ścianie głównej X=550, 970, 1390, 1810, 2230 — skrajny prawy 148 mm na lewo od SOB-1). '
        'Startować bez udaru 4 mm nad płytkami, osłonić krawędź płytek!',
        'Ogrzać kotwę chemiczną 300 ml do 20–25°C i wyciskać stalowym wyciskaczem Yato YT-6753 (6.12). '
        'Osadzać pręty z P1/P3 jako szablonem (końce od strony półek owinięte taśmą), wyrównać górne lica P1 i P3 przed związaniem; po związaniu zdjąć półki.']),
    dict(tytul='Półki P1 i P3 + profile MasterLED (KU9-03)', kamera=POLKA_KAM,
         nowe=['P1:', 'P3:', 'Profil LED', 'Kołnierz profilu'], opis=[
        'KU9-03 (KRYTYCZNE): NIE wciskać profili MasterLED przed nasunięciem półek! Profil P3 wchodzi 48 mm w narożnik P1 i zablokowałby nasuwanie.',
        'Ułożyć kabel 24V w rowku P1 przy ścianie lewej, nasunąć P1 (-X na 3 pręty) i przykręcić od wnętrza słupka z piekarnikiem 3× wkrętem Ø4,0 × 40 (5.10) '
        'WYŁĄCZNIE dla X ≤ 335 mm od lewej ściany (poza rowkiem MasterLED X=352,3–369,5 mm!).',
        'Nasunąć P3 (-Z na 5 prętów), spiąć styk P1/P3 od spodu 2× łącznikiem płaskim 120 × 20 (5.13d + wkręty Ø3,5 × 12 z 5.8), zasilikonować styk P3/SOB-1.',
        'DOPIERO TERAZ od spodu wcisnąć docięte pod 45° (skrzynka uciosowa 3D + piła kabłąkowa) i polutowane cienkim przewodem 3-żyłowym profile MasterLED (2.1) '
        'z taśmą PAUTIX COB CCT 24V + mleczny klosz. Na końcu montażu kuchni: 6 frontów szuflad IKEA METOD (usłojenie 21a–21c, 22a–22c) + 6× gałki (S.2).']),
]

ZAWSZE = ['Ścianka', 'Kuchnia istniejąca', 'Instalacje']

HTML = r'''<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kuchnia: montaż 3D krok po kroku</title>
<style>
html,body{margin:0;height:100%;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--foreground,#1f1d1a);background:var(--background,#f4f1ea)}
#app{display:flex;height:100%}
#panel{width:380px;max-width:44vw;overflow:auto;padding:16px 18px;box-sizing:border-box;background:var(--card,#fbfaf6);border-right:1px solid var(--border,#ddd6c8)}
#view{flex:1;position:relative;min-width:0;min-height:240px;overflow:hidden;background:var(--background,#f4f1ea)}
#scene{display:block;width:100%;height:100%;touch-action:none;cursor:grab}
#scene.grabbing{cursor:grabbing}
h1{font-size:18px;font-weight:700;margin:0 0 4px}
.sub{font-size:13px;color:var(--muted-foreground,#6b665c);margin-bottom:10px;line-height:1.4}
.top-links{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.top-links a{font-size:12px;font-weight:600;color:var(--foreground,#1f1d1a);text-decoration:none;padding:4px 9px;border:1px solid var(--border,#c9c1b1);border-radius:6px;background:var(--content,#fff)}
ol{padding-left:22px;margin:8px 0 14px}
ol li{font-size:13.5px;padding:3px 0;cursor:pointer;color:var(--muted-foreground,#6b665c)}
ol li.on{color:var(--foreground,#1f1d1a);font-weight:700}
ol li.done{color:var(--foreground,#3d3a34);opacity:.82}
#nav{display:flex;gap:8px;margin:6px 0 12px}
button{font:inherit;font-size:14px;padding:6px 12px;border:1px solid var(--border,#c9c1b1);border-radius:8px;background:var(--content,#fff);color:var(--foreground,#1f1d1a);cursor:pointer}
button:disabled{opacity:.4;cursor:default}
#opis h2{font-size:15.5px;margin:0 0 6px}
#opis ul{padding-left:18px;margin:0}
#opis li{font-size:13.5px;line-height:1.5;margin-bottom:6px}
.leg{font-size:12px;color:var(--muted-foreground,#6b665c);margin-top:14px;line-height:1.6}
.sw{display:inline-block;width:11px;height:11px;border-radius:2px;vertical-align:-1px;margin-right:4px}
@media (max-width:720px){#app{flex-direction:column}#panel{width:auto;max-width:none;height:48%;border-right:0;border-bottom:1px solid var(--border,#ddd6c8)}}
</style></head><body>
<div id="app"><aside id="panel">
<h1>Kuchnia: montaż 3D krok po kroku</h1>
<div class="sub">Zatwierdzona kolejność (2026-12-29): WS → SO → Kanał → Okap → Półki/WSZ/F1 → Pręty M8 → Półka LED. Przeciągnij widok, by obrócić; prawy przycisk/Shift: przesuń; kółko/dwa palce: przybliżenie.</div>
<div class="top-links"><a href="instrukcja_ikea.html">Książeczka 2D (styl IKEA)</a></div>
<div id="nav"><button id="prev" type="button">Wstecz</button><button id="next" type="button">Dalej</button></div>
<div id="opis"></div>
<ol id="lista"></ol>
<div class="leg"><span class="sw" style="background:#f2a623"></span>nowe w tym kroku &nbsp; <span class="sw" style="background:#8b6a4f"></span>zamontowane &nbsp; <span class="sw" style="background:#c9c3b8"></span>istniejące<br>
Źródło: model.js i ustalenia.md w repozytorium (stan __STAN__). Elementy WS (krok 2) i SO (krok 4) pokazane przed dosunięciem. Silnik 3D offline (Canvas, bez CDN).</div>
</aside><div id="view"><canvas id="scene"></canvas></div></div>
<script>
__MODEL__
</script>
<script>
(function(){
var M=HF_MODEL, KROKI=__KROKI__, ZAWSZE=__ZAWSZE__, MM=0.001;
var BOARD=0x8b6a4f, NEW=0xf2a623, EXIST=0xc9c3b8;
var NEAR=0.05, FOV=40*Math.PI/180;
var LIGHT=norm([0.35,0.80,0.50]);

var cur=0;
var lista=document.getElementById('lista');
var opisEl=document.getElementById('opis');
var prevBtn=document.getElementById('prev');
var nextBtn=document.getElementById('next');
var viewEl=document.getElementById('view');
var canvas=document.getElementById('scene');
var ctx=canvas.getContext('2d');

function starts(n,list){for(var i=0;i<list.length;i++){if(n.indexOf(list[i])===0)return true;}return false;}
function escHtml(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function clamp(v,a,b){return v<a?a:(v>b?b:v);}
function add3(a,b){return [a[0]+b[0],a[1]+b[1],a[2]+b[2]];}
function sub3(a,b){return [a[0]-b[0],a[1]-b[1],a[2]-b[2]];}
function mul3(a,s){return [a[0]*s,a[1]*s,a[2]*s];}
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function norm(a){var l=Math.sqrt(dot(a,a));return l>1e-12?[a[0]/l,a[1]/l,a[2]/l]:[0,1,0];}
function hexRgb(h){return [(h>>16)&255,(h>>8)&255,h&255];}
function shadeRgba(rgb,factor,alpha){
  var r=Math.round(clamp(rgb[0]*factor,0,255));
  var g=Math.round(clamp(rgb[1]*factor,0,255));
  var b=Math.round(clamp(rgb[2]*factor,0,255));
  return alpha<0.999?'rgba('+r+','+g+','+b+','+alpha.toFixed(3)+')':'rgb('+r+','+g+','+b+')';
}

/* Najpierw budujemy listę kroków i podpinamy nawigację — bezwarunkowo */
KROKI.forEach(function(k,i){
  var li=document.createElement('li');
  li.textContent=k.tytul;
  li.onclick=function(){go(i);};
  lista.appendChild(li);
});
prevBtn.onclick=function(){go(cur-1);};
nextBtn.onclick=function(){go(cur+1);};
document.addEventListener('keydown',function(e){
  if(e.key==='ArrowRight')go(cur+1);
  else if(e.key==='ArrowLeft')go(cur-1);
});

/* Kamera sferyczna wokół punktu target */
var cam={target:[2.76,2.08,0.16],az:-0.42,el:0.15,dist:2.3};
function setCameraFromStep(k){
  var c=k.kamera;
  var t=[c.cel[0]*MM,c.cel[1]*MM,c.cel[2]*MM];
  var e=[c.oko[0]*MM,c.oko[1]*MM,c.oko[2]*MM];
  var d=sub3(e,t);
  var dist=Math.sqrt(dot(d,d));
  if(dist<0.05)dist=1.0;
  cam.target=t;
  cam.dist=clamp(dist,0.4,15.0);
  cam.el=Math.asin(clamp(d[1]/dist,-0.98,0.98));
  cam.az=Math.atan2(d[0],d[2]);
}
function cameraBasis(){
  var ce=Math.cos(cam.el),se=Math.sin(cam.el);
  var eye=[
    cam.target[0]+cam.dist*ce*Math.sin(cam.az),
    cam.target[1]+cam.dist*se,
    cam.target[2]+cam.dist*ce*Math.cos(cam.az)
  ];
  var forward=norm(sub3(cam.target,eye));
  var upHint=Math.abs(forward[1])>0.99?[0,0,-1]:[0,1,0];
  var right=norm(cross(forward,upHint));
  var up=cross(right,forward);
  return {eye:eye,forward:forward,right:right,up:up};
}
function toCam(p,b){
  var dx=p[0]-b.eye[0],dy=p[1]-b.eye[1],dz=p[2]-b.eye[2];
  return [
    dx*b.right[0]+dy*b.right[1]+dz*b.right[2],
    dx*b.up[0]+dy*b.up[1]+dz*b.up[2],
    dx*b.forward[0]+dy*b.forward[1]+dz*b.forward[2]
  ];
}
function clipPolyNear(pts){
  var out=[],n=pts.length;
  for(var i=0;i<n;i++){
    var a=pts[i],b=pts[(i+1)%n];
    var ia=a[2]>=NEAR,ib=b[2]>=NEAR;
    if(ia)out.push(a);
    if(ia!==ib){
      var t=(NEAR-a[2])/(b[2]-a[2]);
      out.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,NEAR]);
    }
  }
  return out;
}
function clipSegNear(a,b){
  var ia=a[2]>=NEAR,ib=b[2]>=NEAR;
  if(!ia&&!ib)return null;
  if(ia&&ib)return [a,b];
  var t=(NEAR-a[2])/(b[2]-a[2]);
  var mid=[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,NEAR];
  return ia?[a,mid]:[mid,b];
}

/* Budowa podzielonych geometrycznie łat (poprawne sortowanie malarza) */
function makeGridQuads(o,uVec,vVec,nu,nv,nrm){
  var quads=[];
  for(var i=0;i<nu;i++){
    var u0=i/nu,u1=(i+1)/nu;
    for(var j=0;j<nv;j++){
      var v0=j/nv,v1=(j+1)/nv;
      var p0=[o[0]+uVec[0]*u0+vVec[0]*v0,o[1]+uVec[1]*u0+vVec[1]*v0,o[2]+uVec[2]*u0+vVec[2]*v0];
      var p1=[o[0]+uVec[0]*u1+vVec[0]*v0,o[1]+uVec[1]*u1+vVec[1]*v0,o[2]+uVec[2]*u1+vVec[2]*v0];
      var p2=[o[0]+uVec[0]*u1+vVec[0]*v1,o[1]+uVec[1]*u1+vVec[1]*v1,o[2]+uVec[2]*u1+vVec[2]*v1];
      var p3=[o[0]+uVec[0]*u0+vVec[0]*v1,o[1]+uVec[1]*u0+vVec[1]*v1,o[2]+uVec[2]*u0+vVec[2]*v1];
      quads.push({pts:[p0,p1,p2,p3],n:nrm,c:[
        (p0[0]+p2[0])*0.5,(p0[1]+p2[1])*0.5,(p0[2]+p2[2])*0.5
      ]});
    }
  }
  return quads;
}
function subdivideEdge(a,b,maxLen){
  var d=sub3(b,a),len=Math.sqrt(dot(d,d));
  var seg=Math.max(1,Math.ceil(len/maxLen));
  var out=[];
  for(var i=0;i<seg;i++){
    var t0=i/seg,t1=(i+1)/seg;
    out.push([
      [a[0]+d[0]*t0,a[1]+d[1]*t0,a[2]+d[2]*t0],
      [a[0]+d[0]*t1,a[1]+d[1]*t1,a[2]+d[2]*t1]
    ]);
  }
  return out;
}

function buildBox(it){
  var x0=it.x*MM,y0=it.y*MM,z0=it.z*MM;
  var w=it.w*MM,h=it.h*MM,d=it.d*MM;
  var STEP=0.28;
  var nx=Math.max(1,Math.ceil(w/STEP));
  var ny=Math.max(1,Math.ceil(h/STEP));
  var nz=Math.max(1,Math.ceil(d/STEP));
  var faces=[];
  var defs=[
    {id:0,o:[x0,y0,z0+d],u:[w,0,0],v:[0,h,0],nu:nx,nv:ny,n:[0,0,1]},
    {id:1,o:[x0+w,y0,z0],u:[-w,0,0],v:[0,h,0],nu:nx,nv:ny,n:[0,0,-1]},
    {id:2,o:[x0+w,y0,z0+d],u:[0,0,-d],v:[0,h,0],nu:nz,nv:ny,n:[1,0,0]},
    {id:3,o:[x0,y0,z0],u:[0,0,d],v:[0,h,0],nu:nz,nv:ny,n:[-1,0,0]},
    {id:4,o:[x0,y0+h,z0+d],u:[w,0,0],v:[0,0,-d],nu:nx,nv:nz,n:[0,1,0]},
    {id:5,o:[x0,y0,z0],u:[w,0,0],v:[0,0,d],nu:nx,nv:nz,n:[0,-1,0]}
  ];
  defs.forEach(function(f){
    var qs=makeGridQuads(f.o,f.u,f.v,f.nu,f.nv,f.n);
    qs.forEach(function(q){q.fid=f.id;faces.push(q);});
  });
  var v=[
    [x0,y0,z0],[x0+w,y0,z0],[x0+w,y0+h,z0],[x0,y0+h,z0],
    [x0,y0,z0+d],[x0+w,y0,z0+d],[x0+w,y0+h,z0+d],[x0,y0+h,z0+d]
  ];
  var rawEdges=[
    [0,1,1,5],[1,2,1,2],[2,3,1,4],[3,0,1,3],
    [4,5,0,5],[5,6,0,2],[6,7,0,4],[7,4,0,3],
    [0,4,3,5],[1,5,2,5],[2,6,2,4],[3,7,3,4]
  ];
  var edges=[];
  rawEdges.forEach(function(e){
    var segs=subdivideEdge(v[e[0]],v[e[1]],STEP);
    segs.forEach(function(s){edges.push({a:s[0],b:s[1],f1:e[2],f2:e[3]});});
  });
  return {it:it,faces:faces,edges:edges,isBox:true};
}

function buildCyl(it){
  var r=it.r*MM,len=it.len*MM,half=len*0.5;
  var cx,cy,cz,rot='z';
  if(it.t==='cyl'){
    cx=it.cx*MM;cy=it.cy*MM;cz=(it.z+it.len*0.5)*MM;rot='z';
  }else{
    cx=it.px*MM;cy=it.py*MM;cz=it.pz*MM;
    if(it.ax==='x')rot='x';
    else if(it.ax==='z')rot='z';
    else if(it.rx)rot='rx';
    else rot='y';
  }
  var rx=it.rx||0,cosX=Math.cos(rx),sinX=Math.sin(rx);
  function xform(p){
    var x=p[0],y=p[1],z=p[2];
    if(rot==='x')return [-y+cx,x+cy,z+cz];
    if(rot==='z')return [x+cx,-z+cy,y+cz];
    if(rot==='rx')return [x+cx,y*cosX-z*sinX+cy,y*sinX+z*cosX+cz];
    return [x+cx,y+cy,z+cz];
  }
  function xnorm(n){
    var x=n[0],y=n[1],z=n[2];
    if(rot==='x')return norm([-y,x,z]);
    if(rot==='z')return norm([x,-z,y]);
    if(rot==='rx')return norm([x,y*cosX-z*sinX,y*sinX+z*cosX]);
    return norm([x,y,z]);
  }
  var nSeg=14;
  var nLen=Math.max(1,Math.ceil(len/0.25));
  var faces=[],edges=[];
  var rings=[];
  for(var li=0;li<=nLen;li++){
    var yl=-half+len*(li/nLen);
    var ring=[];
    for(var si=0;si<nSeg;si++){
      var a=2*Math.PI*si/nSeg;
      ring.push(xform([r*Math.cos(a),yl,r*Math.sin(a)]));
    }
    rings.push(ring);
  }
  for(var li=0;li<nLen;li++){
    for(var si=0;si<nSeg;si++){
      var s1=(si+1)%nSeg;
      var a=(si+0.5)*2*Math.PI/nSeg;
      var n=xnorm([Math.cos(a),0,Math.sin(a)]);
      var p0=rings[li][si],p1=rings[li][s1],p2=rings[li+1][s1],p3=rings[li+1][si];
      faces.push({pts:[p0,p1,p2,p3],n:n,c:[
        (p0[0]+p2[0])*0.5,(p0[1]+p2[1])*0.5,(p0[2]+p2[2])*0.5
      ]});
    }
  }
  var nBot=xnorm([0,-1,0]),nTop=xnorm([0,1,0]);
  var botPts=rings[0].slice().reverse();
  var topPts=rings[nLen].slice();
  faces.push({pts:botPts,n:nBot,c:xform([0,-half,0])});
  faces.push({pts:topPts,n:nTop,c:xform([0,half,0])});
  for(var si=0;si<nSeg;si++){
    var s1=(si+1)%nSeg;
    edges.push({a:rings[0][si],b:rings[0][s1],f1:-1,f2:-1});
    edges.push({a:rings[nLen][si],b:rings[nLen][s1],f1:-1,f2:-1});
  }
  return {it:it,faces:faces,edges:edges,isBox:false};
}

var W=M.room.W*MM,H=M.room.H*MM,ROOM_D=2.2;
var roomQuads=[];
makeGridQuads([0,0,-0.001],[W,0,0],[0,H,0],8,6,[0,0,1]).forEach(function(q){q.rgb=hexRgb(0xe3ded3);roomQuads.push(q);});
makeGridQuads([-0.001,0,0],[0,0,ROOM_D],[0,H,0],5,6,[1,0,0]).forEach(function(q){q.rgb=hexRgb(0xded9cd);roomQuads.push(q);});
makeGridQuads([0,0,0],[W,0,0],[0,0,ROOM_D],8,5,[0,1,0]).forEach(function(q){q.rgb=hexRgb(0xcfc8bb);roomQuads.push(q);});
var roomEdges=[
  [[0,0,0],[W,0,0]],
  [[0,0,0],[0,H,0]],
  [[0,0,0],[0,0,ROOM_D]]
];

var items=M.items.map(function(it){
  return (it.t==='cyl3'||it.t==='cyl')?buildCyl(it):buildBox(it);
});
var krokElem=items.map(function(obj){
  var n=obj.it.n,L=obj.it.layer;
  if(ZAWSZE.indexOf(L)>=0)return -1;
  for(var k=0;k<KROKI.length;k++){
    if(starts(n,KROKI[k].nowe))return k;
  }
  return 99;
});

var cssW=800,cssH=600,rafId=0;
function scheduleDraw(){
  if(rafId)return;
  rafId=requestAnimationFrame(function(){rafId=0;draw();});
}
function resize(){
  var w=Math.max(1,viewEl.clientWidth),h=Math.max(1,viewEl.clientHeight);
  var dpr=clamp(window.devicePixelRatio||1,1,2);
  cssW=w;cssH=h;
  canvas.width=Math.round(w*dpr);
  canvas.height=Math.round(h*dpr);
  ctx.setTransform(dpr,0,0,dpr,0,0);
  scheduleDraw();
}

function draw(){
  if(!ctx)return;
  var bg=getComputedStyle(viewEl).backgroundColor||'#f4f1ea';
  ctx.fillStyle=bg;
  ctx.fillRect(0,0,cssW,cssH);

  var b=cameraBasis();
  var focal=(cssH*0.5)/Math.tan(FOV*0.5);
  var cx=cssW*0.5,cy=cssH*0.5;
  function proj(pc){return [cx+(pc[0]/pc[2])*focal,cy-(pc[1]/pc[2])*focal];}

  var bgPolys=[];
  for(var ri=0;ri<roomQuads.length;ri++){
    var rq=roomQuads[ri];
    var pc=[];
    for(var j=0;j<rq.pts.length;j++)pc.push(toCam(rq.pts[j],b));
    var cp=clipPolyNear(pc);
    if(cp.length<3)continue;
    var zSum=0;
    for(var j=0;j<cp.length;j++)zSum+=cp[j][2];
    var ndotl=Math.max(0,dot(rq.n,LIGHT));
    var sh=0.86+0.14*ndotl;
    bgPolys.push({z:zSum/cp.length,pts:cp.map(proj),fill:shadeRgba(rq.rgb,sh,1)});
  }
  bgPolys.sort(function(a,c){return c.z-a.z;});
  for(var i=0;i<bgPolys.length;i++){
    var p=bgPolys[i].pts;
    ctx.beginPath();
    ctx.moveTo(p[0][0],p[0][1]);
    for(var j=1;j<p.length;j++)ctx.lineTo(p[j][0],p[j][1]);
    ctx.closePath();
    ctx.fillStyle=bgPolys[i].fill;
    ctx.fill();
    ctx.strokeStyle=bgPolys[i].fill;
    ctx.lineWidth=0.6;
    ctx.stroke();
  }
  ctx.strokeStyle='rgba(80,74,64,0.28)';
  ctx.lineWidth=1;
  for(var ei=0;ei<roomEdges.length;ei++){
    var re=roomEdges[ei];
    var seg=clipSegNear(toCam(re[0],b),toCam(re[1],b));
    if(!seg)continue;
    var s0=proj(seg[0]),s1=proj(seg[1]);
    ctx.beginPath();ctx.moveTo(s0[0],s0[1]);ctx.lineTo(s1[0],s1[1]);ctx.stroke();
  }

  var K=KROKI[cur];
  var drawList=[];
  for(var idx=0;idx<items.length;idx++){
    var obj=items[idx],it=obj.it,ks=krokElem[idx];
    var vis=(ks===-1)||(ks<=cur);
    if(K.ukryj&&starts(it.n,K.ukryj))vis=false;
    if(!vis)continue;

    var dz=(K.wysun&&ks===cur)?K.wysun*MM:0;
    var hex=it.c,alpha=1;
    if(ks===-1){
      if(it.layer==='Kuchnia istniejąca'){hex=EXIST;alpha=0.52;}
    }else{
      var nowy=(ks===cur)||(K.podswietl&&starts(it.n,K.podswietl));
      var plyta=/^(SO|WS|P1|P3|F1)/.test(it.n)&&!it.t;
      hex=nowy?NEW:(plyta?BOARD:it.c);
    }
    var rgb=hexRgb(hex);
    var frontFlags=[true,true,true,true,true,true];
    var opaque=alpha>=0.99;
    if(obj.isBox&&opaque){
      frontFlags=[false,false,false,false,false,false];
      var x0=it.x*MM,y0=it.y*MM,z0=it.z*MM+dz;
      var w=it.w*MM,h=it.h*MM,d=it.d*MM;
      var fCenters=[
        [x0+w*0.5,y0+h*0.5,z0+d],
        [x0+w*0.5,y0+h*0.5,z0],
        [x0+w,y0+h*0.5,z0+d*0.5],
        [x0,y0+h*0.5,z0+d*0.5],
        [x0+w*0.5,y0+h,z0+d*0.5],
        [x0+w*0.5,y0,z0+d*0.5]
      ];
      var fNormals=[[0,0,1],[0,0,-1],[1,0,0],[-1,0,0],[0,1,0],[0,-1,0]];
      for(var fi=0;fi<6;fi++){
        var viewDir=sub3(b.eye,fCenters[fi]);
        if(dot(fNormals[fi],viewDir)>-1e-6)frontFlags[fi]=true;
      }
    }

    var faces=obj.faces;
    for(var fi=0;fi<faces.length;fi++){
      var f=faces[fi];
      if(obj.isBox&&opaque&&!frontFlags[f.fid])continue;
      var fn=f.n;
      if(!opaque){
        var vc=sub3(b.eye,[f.c[0],f.c[1],f.c[2]+dz]);
        if(dot(fn,vc)<0)fn=[-fn[0],-fn[1],-fn[2]];
      }else if(!obj.isBox){
        var vc=sub3(b.eye,[f.c[0],f.c[1],f.c[2]+dz]);
        if(dot(fn,vc)<-0.12)continue;
      }
      var fpc=[];
      for(var j=0;j<f.pts.length;j++){
        var pt=f.pts[j];
        fpc.push(toCam([pt[0],pt[1],pt[2]+dz],b));
      }
      var clipped=clipPolyNear(fpc);
      if(clipped.length<3)continue;
      var zSum=0;
      for(var j=0;j<clipped.length;j++)zSum+=clipped[j][2];
      var ndotl=Math.max(0,dot(fn,LIGHT));
      var amb=0.93+0.07*fn[1];
      var sh=(0.60+0.40*ndotl)*amb;
      var fill=shadeRgba(rgb,sh,alpha);
      drawList.push({t:0,z:zSum/clipped.length,pts:clipped.map(proj),fill:fill,opaque:opaque});
    }

    var edgeColor=opaque?'rgba(58,52,44,0.48)':'rgba(58,52,44,0.22)';
    var edges=obj.edges;
    for(var ei=0;ei<edges.length;ei++){
      var e=edges[ei];
      if(obj.isBox&&opaque&&!frontFlags[e.f1]&&!frontFlags[e.f2])continue;
      var seg=clipSegNear(
        toCam([e.a[0],e.a[1],e.a[2]+dz],b),
        toCam([e.b[0],e.b[1],e.b[2]+dz],b)
      );
      if(!seg)continue;
      var zm=(seg[0][2]+seg[1][2])*0.5-0.004;
      drawList.push({t:1,z:zm,a:proj(seg[0]),b:proj(seg[1]),stroke:edgeColor});
    }
  }

  drawList.sort(function(a,c){return c.z-a.z;});
  ctx.lineJoin='round';
  for(var i=0;i<drawList.length;i++){
    var item=drawList[i];
    if(item.t===0){
      var pts=item.pts;
      ctx.beginPath();
      ctx.moveTo(pts[0][0],pts[0][1]);
      for(var j=1;j<pts.length;j++)ctx.lineTo(pts[j][0],pts[j][1]);
      ctx.closePath();
      ctx.fillStyle=item.fill;
      ctx.fill();
      if(item.opaque){
        ctx.strokeStyle=item.fill;
        ctx.lineWidth=0.6;
        ctx.stroke();
      }
    }else{
      ctx.beginPath();
      ctx.moveTo(item.a[0],item.a[1]);
      ctx.lineTo(item.b[0],item.b[1]);
      ctx.strokeStyle=item.stroke;
      ctx.lineWidth=0.9;
      ctx.stroke();
    }
  }
}

var ptrs=new Map();
var lastPinchDist=0,lastPinchMid=null;
function panCamera(dx,dy){
  var b=cameraBasis();
  var scale=cam.dist*0.0014;
  cam.target=add3(cam.target,add3(mul3(b.right,-dx*scale),mul3(b.up,dy*scale)));
}
canvas.addEventListener('contextmenu',function(e){e.preventDefault();});
canvas.addEventListener('pointerdown',function(e){
  canvas.setPointerCapture(e.pointerId);
  ptrs.set(e.pointerId,{x:e.clientX,y:e.clientY,btn:e.button,shift:e.shiftKey});
  if(ptrs.size===1)canvas.classList.add('grabbing');
  if(ptrs.size===2){
    var arr=Array.from(ptrs.values());
    lastPinchDist=Math.hypot(arr[1].x-arr[0].x,arr[1].y-arr[0].y);
    lastPinchMid=[(arr[0].x+arr[1].x)*0.5,(arr[0].y+arr[1].y)*0.5];
  }
});
canvas.addEventListener('pointermove',function(e){
  if(!ptrs.has(e.pointerId))return;
  var prev=ptrs.get(e.pointerId);
  var dx=e.clientX-prev.x,dy=e.clientY-prev.y;
  prev.x=e.clientX;prev.y=e.clientY;
  if(ptrs.size===1){
    if(prev.btn===2||e.shiftKey||prev.shift){
      panCamera(dx,dy);
    }else{
      cam.az-=dx*0.007;
      cam.el=clamp(cam.el+dy*0.007,-1.35,1.35);
    }
    scheduleDraw();
  }else if(ptrs.size===2){
    var arr=Array.from(ptrs.values());
    var dist=Math.hypot(arr[1].x-arr[0].x,arr[1].y-arr[0].y);
    var mid=[(arr[0].x+arr[1].x)*0.5,(arr[0].y+arr[1].y)*0.5];
    if(lastPinchDist>5&&dist>5)cam.dist=clamp(cam.dist*(lastPinchDist/dist),0.4,15.0);
    if(lastPinchMid)panCamera(mid[0]-lastPinchMid[0],mid[1]-lastPinchMid[1]);
    lastPinchDist=dist;
    lastPinchMid=mid;
    scheduleDraw();
  }
});
function endPtr(e){
  ptrs.delete(e.pointerId);
  if(ptrs.size<2){lastPinchDist=0;lastPinchMid=null;}
  if(ptrs.size===0)canvas.classList.remove('grabbing');
}
canvas.addEventListener('pointerup',endPtr);
canvas.addEventListener('pointercancel',endPtr);
canvas.addEventListener('wheel',function(e){
  e.preventDefault();
  cam.dist=clamp(cam.dist*Math.exp(e.deltaY*0.0012),0.4,15.0);
  scheduleDraw();
},{passive:false});

function go(i){
  cur=Math.max(0,Math.min(KROKI.length-1,i));
  var K=KROKI[cur];
  setCameraFromStep(K);
  opisEl.innerHTML='<h2>Krok '+(cur+1)+' z '+KROKI.length+': '+escHtml(K.tytul)+'</h2><ul>'+K.opis.map(function(t){return '<li>'+escHtml(t)+'</li>';}).join('')+'</ul>';
  [].forEach.call(lista.children,function(li,j){li.className=(j===cur?'on':(j<cur?'done':''));});
  prevBtn.disabled=cur===0;
  nextBtn.disabled=cur===KROKI.length-1;
  scheduleDraw();
}

window.addEventListener('resize',resize);
window.addEventListener('themechange',scheduleDraw);
if(typeof ResizeObserver!=='undefined')new ResizeObserver(resize).observe(viewEl);
go(0);
resize();
})();
</script></body></html>
'''


def main():
    model = open(MODEL, encoding='utf-8').read()
    stan = subprocess.run(['git', 'log', '-1', '--format=%cs %h', '--', MODEL], capture_output=True, text=True,
                          cwd=TU).stdout.strip() or 'bieżący'
    html = (HTML.replace('__MODEL__', model).replace('__KROKI__', json.dumps(KROKI, ensure_ascii=False))
            .replace('__ZAWSZE__', json.dumps(ZAWSZE, ensure_ascii=False)).replace('__STAN__', stan))
    open(WYJ, 'w', encoding='utf-8').write(html)
    print('zapisano', WYJ, len(KROKI), 'kroków')


if __name__ == '__main__':
    main()
