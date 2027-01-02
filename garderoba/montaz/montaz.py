"""Montaż garderoby krok po kroku: buduje jednoplikową stronę 3D montaz_3d.html z model.js (11 kroków).
Uruchom z katalogu głównego: python3 garderoba/montaz/montaz.py (po każdej zmianie model.js albo kolejności montażu).
Źródła: garderoba/ustalenia.md, garderoba/pomiary.md, garderoba/komponenty.md, OKUCIA-01."""
import json
import os
import subprocess

TU = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(TU, '..', 'model.js')
WYJ = os.path.join(TU, 'montaz_3d.html')

ALL_KAM = {'cel': [920, 1260, 680], 'oko': [3150, 2400, 3250]}
SZ_KAM = {'cel': [760, 980, 760], 'oko': [2150, 1780, 2150]}
N_KAM = {'cel': [1260, 1080, 300], 'oko': [2250, 1850, 2750]}
GN_KAM = {'cel': [1260, 2240, 300], 'oko': [2250, 2520, 2450]}
L_KAM = {'cel': [480, 1080, 960], 'oko': [3050, 1980, 2750]}
GL_KAM = {'cel': [420, 2260, 980], 'oko': [2450, 2550, 2150]}
INST_KAM = {'cel': [420, 1320, 1020], 'oko': [3350, 1650, 2650]}
NO_KAM = {'cel': [1260, 320, 280], 'oko': [2100, 980, 2150]}
DR_KAM = {'cel': [860, 1880, 650], 'oko': [2650, 2200, 2650]}

UKRYJ_SZ = ['S1B-', 'S1D:', 'S1C-', 'S2B-', 'S2D:', 'S2C-']

KROKI = [
    dict(tytul='Przygotowanie formatek i otworów', kamera=ALL_KAM, nowe=[], opis=[
        'Segregacja wspólnej dostawy 21850722: 92 szt. kaszmirowych 18 mm U702 ST9 = 56 szt. pralni (PR-, w tym 2 zapasowe fronty PR-F8 i PR-F10 bez zawiasów — odłożyć!) '
        'oraz 36 szt. garderoby (GD-: korpusy N, GN, L, GL i 4 fronty GD-F1..GD-F4); 10 szt. białych 16 mm W960 SM bez okleiny = WYŁĄCZNIE skrzynki szuflad GD-SZ1 i GD-SZ2!',
        'Poszerzenie przelotowych Ø5 → Ø7 (Maro 7 × 50 z 6.5a) + fazownik 10,4 mm (6.5b) wyłącznie w 10 formatkach N i GN (111×): '
        'N (79×): NB-1 21× (od zewn.), NB-2 15× (od zewn.), NP 12× wyłącznie na prawym licu (+X; 6× otworów na lewym licu -X dla NS-4/5 POMINĄĆ — zasłonięte przez NS-1/2!), NT 24× (od ściany), NW 7× (od góry); '
        'GN (32×): GNB-1 8×, GNB-2 8×, GND 7× (od dołu), GNG 7× (od góry), GNT 2× (od ściany). '
        'NIE poszerzać 34× Ø5 w białych skrzynkach 16 mm (S1/S2 — konfirmaty 5 × 40, tylko lekkie sfazowanie łba!) ani środków Ø5×5 w LB2/GLB1, pilotów Ø3 i krawędzi Ø4!',
        'Wycięcia narożników wokół gzymsu/rury: LB1 (184 × 335) i LB2 (129 × 335). Otwór Ø127 mm w GLB1: uwaga na trzpień HEX 11 mm '
        'vs futerko wkrętarki 10 mm — wiercić w młotowiertarce z uchwytem SDS+ 13 mm BEZ UDARU!',
        'Przewód wentylacyjny dociąć na 573 mm od ściany tylnej (3 mm przed GLB1). Otwór Ø66–68 w LB2 trasować dopiero po przymiarce na sucho! '
        'Zdjąć lub osłonić oczko w suficie (L1=1131, L2=1000).']),
    dict(tytul='Skrzynki szuflad GD-SZ1 i GD-SZ2 (16 mm, poza garderobą)', kamera=SZ_KAM,
         nowe=['S1B-', 'S1D:', 'S1C-', 'S2B-', 'S2D:', 'S2C-'], opis=[
        'Zalecane oklejenie przed złożeniem (opcjonalnie): białe płyty 16 mm W960 są bez okleiny — można okleić białym obrzeżem z klejem '
        '(4,81 mb) WYŁĄCZNIE górne krawędzie (+Y) ścianek S1B-1/2, S1C-1/2, S2B-1/2, S2C-1/2. ZAKAZ oklejania dolnych krawędzi boków S1B/S2B pod MOVENTO (13 mm podcięcia)!',
        'Składane na rozgrzewkę poza garderobą z 10 białych formatek 16 mm W960 SM: WYŁĄCZNIE konfirmaty 5 × 40 mm (5.15, 34 szt.) '
        'z licowaniem łbów pogłębiaczem 10,4 mm (6.5b) — NIE używać konfirmatów 7 × 50 (1D.4)!',
        'Wariant Blum bez podcięć tyłu (czoło i tył na dnie): wywiercić 2× Ø6 × 10 mm w tylnej krawędzi dna (7 mm nad spodem dna / 20 mm nad dołem boków, '
        '11 mm od wewnętrznego lica boku, wzornik 3D garderoba/druk3d/wzornik_szuflady_movento.stl — schodek 30 mm pod Ø6 i 10 mm pod Ø2,5).',
        'OBOWIĄZKOWE OSTRZEŻENIE TAK / NIE: sprzęgła MOVENTO T51.7601L/R (1B.6/1B.7) oprzeć w przednich narożnikach pod dnem (wariant 4-ścienny D1–D4, '
        '2 pionowe wkręty 90° bez wiercenia 75°) i przykręcać WYŁĄCZNIE krótkimi wkrętami Ø3,5 × 15 mm (5.5b) — NIE 3,5 × 16 ani 4,0 × 16!',
        'Dociąć wałek synchronizacji Blum T60.1125W (1B.3): 267 mm dla SZ1 oraz 609 mm dla SZ2 (razem 876 mm ≤ 1125 mm).']),
    dict(tytul='Korpus dolny N (na wprost, 0–2120)', kamera=N_KAM,
         nowe=['NB-1:', 'NB-2:', 'NP:', 'NT:', 'NW:', 'NS-', 'NK:'], ukryj=UKRYJ_SZ, opis=[
        'Skręcić na środku pustego pokoju na 79× konfirmat 7 × 50 mm (1D.4; zamiast 85 szt.) + 4–6× komandorek Kaszmir U702 (1D.9 + Ø3,5×15 z 5.5b) pod NS-4 i NS-5 przy NP.',
        'KOLEJNOŚĆ NA NP (KOLIZJA NS-1/NS-4 i NS-2/NS-5): najpierw przykręcić do NP lewą połowę (NS-1, NS-2, NS-3, NK = 12× konfirmat od prawego lica +X), licując na płasko (-0,5 mm) 6 łbów NS-1 i NS-2, bo przykryją je krawędzie NS-4/NS-5!',
        'NS-4 i NS-5 (bok przesunięty 25 mm od okleiny skierować do NP, bok symetryczny 50 mm do NB-2): przykręcić konfirmatami do NB-2 (3+3) i NT (3+3); 6 zablokowanych konfirmatów w NP pominąć i podeprzeć półki od spodu przy NP po 2–3× komandorkami Kaszmir 1D.9 (~160 i ~430 mm od tyłu, poza osłoną NO-2 i otworami Ø4×35).',
        'Postawić (przekątna boku 2197 < sufit 2586), dosunąć do ściany tylnej z twardymi podkładkami dystansowymi 5 mm PET-G (ODS=5 mm; luz 3 mm do pionu, 4 mm do prawej ściany) i zakotwić przez NT: Fischer DuoPower 8 × 65 (5.1) + Domax CPW 6,0 × 100 TX30 (5.2a) + M6 DIN 9021 (5.2b).',
        'Nakleić 6× zaślepki ABS 14 mm Kaszmir 5981 BS (1D.6) na 6 widocznych łbów konfirmatów w przegrodzie NP (połączenia NP → NK i NP → NS-3).']),
    dict(tytul='Korpus górny GN (2120–2582, PRZED korpusem L!)', kamera=GN_KAM,
         nowe=['GNB-1:', 'GNB-2:', 'GND:', 'GNG:', 'GNP:', 'GNT:'], ukryj=UKRYJ_SZ, opis=[
        'Złożyć POZA garderobą na konfirmatach 7 × 50 mm (1D.4, 32 szt.) — korpus ma 462 × 571 mm i przechodzi przez drzwi 694 mm.',
        'Wnieść i podnieść na wieniec NW ZANIM powstanie korpus dolny L (wtedy jest miejsce na manewr; luz pod sufitem 4 mm).',
        'Skręcić przez dno GND w wieniec NW 6× wkrętem stożkowym Ø4,0 × 30 (5.6a, z dala od konfirmatów) i zakotwić GNT do ściany przez podkładki 5 mm (5.1 + 5.2a + 5.2b).']),
    dict(tytul='Korpus dolny L (po lewej, BEZ KONFIRMATÓW — na miejscu!)', kamera=L_KAM,
         nowe=['LB1:', 'LB2:', 'LT:', 'LW:', 'LK:', 'LS-', 'Wycięcie w LB'], ukryj=UKRYJ_SZ, opis=[
        'Wstawić LB1 (wycięcie 184 × 335) i LB2 (wycięcie 129 × 335) nad gzymsem. Po przymiarce LB2 na sucho wytrasować nad puszką Ø60 i wyciąć otwór Ø66–68 na Simet PD60!',
        'Wsunąć od pokoju LT, LS-1..LS-3, LK, LW i połączyć ~38 łącznikami narożnymi Kaszmir U702 (1D.9) od środka wkrętami Ø3,5 × 15 (5.5b, adapter kątowy 90° 6.11a).',
        'OBOWIĄZKOWE OSTRZEŻENIE: w przedziałach 243–244 mm przykręcić połówkę łącznika do półki PRZED wsunięciem; wszystkie 6 łączników przy LK NA GÓRZE LK '
        '(pod LK pracuje SZ2/F4!), 2 łączniki LS-1 ↔ LT NA GÓRZE LS-1 (pod LS-1 nie ma LT!), pod LS-1 przy bokach poza wycięciami (X ≥ 189), '
        'pod LW z dala od rozet drążka (X=363). Zakotwić LT przez podkładki 5 mm.']),
    dict(tytul='Korpus górny GL (2120–2582, BEZ KONFIRMATÓW — kolejność a→b→c→d!)', kamera=GL_KAM,
         nowe=['GLD:', 'GLB1:', 'GLB2:', 'GLT:', 'GLG:'], ukryj=UKRYJ_SZ + ['Wycięcie w LB'], opis=[
        'Składany na miejscu z pojedynczych płyt na ~16 łącznikach Kaszmir U702 (1D.9 + Ø3,5 × 15 z 5.5b) w ŚCISŁEJ KOLEJNOŚCI:',
        '(a) GLD położyć na LW i przykręcić 4× Ø4,0 × 30 (5.6a); (b) postawić GLB1 i GLB2 na bokach L i połączyć łącznikami NA GÓRZE GLD;',
        '(c) wsunąć GLT, skręcić łącznikami z bokami/GLD i zakotwić do ściany przez twarde podkładki 5 mm (5.1 + 5.2a + 5.2b);',
        '(d) włożyć wieniec GLG z wcześniej przykręconymi połówkami łączników POD GLG i dokręcić do boków oraz GLT.']),
    dict(tytul='Instalacje: wentylacja GLB1 + gniazdo wpuszczane LB2', kamera=INST_KAM,
         nowe=['Tuleja Ø125', 'Kratka wentylacyjna'], podswietl=['Gniazdko'], ukryj=UKRYJ_SZ + ['Wycięcie w LB'], opis=[
        'Wentylacja w GLB1: wsunąć tuleję ze spiro Ø125 (4.5, dł. 60–80 mm) przez otwór Ø127 w GLB1 w docięty przewód za szczeliną 3 mm, '
        'uszczelnić taśmą alu FIXO (4.8) / opaską (4.9), założyć kratkę prostokątną od strony otwartych półek.',
        'Gniazdo w LB2: pierścień dystansowy z tworzywa samogasnącego Simet PD60 dociąć na ~21 mm (grubość LB2 18 + szczelina 3) i przykręcić do puszki Ø60 w ścianie '
        'wkrętami do tworzyw Simet W40 (Ø3,2 × 40 — NIE śruby metryczne M3!).',
        'Narożniki mostka mechanizmu dodatkowo przykręcić do LB2. Podłączenie przewodów wykonuje elektryk.']),
    dict(tytul='Zdejmowane osłony przewodów wodnych NO-1, NO-2', kamera=NO_KAM,
         nowe=['NO-1:', 'NO-2:', 'Kątownik osłony', 'Zatrzask magnetyczny'], ukryj=UKRYJ_SZ + ['Wycięcie w LB'], opis=[
        'Bez konfirmatów — pełny dostęp serwisowy do przewodów wodnych R1 i R2 (55 mm od tylnej ściany).',
        'Na dole: po 2 białe zatrzaski magnetyczne (1D.13) przykręcone na bokach NB-1, NP, NB-2 za osłoną (Y ok. 40 mm) + stalowe blaszki na tylnym licu NO-1 i NO-2.',
        'U góry: po 2 kątowniki stalowe 20 × 20 (5.13c) pod półkami NS-1 i NS-4 od strony pokoju (wkręty Ø3,5 × 15 z 5.5b).']),
    dict(tytul='Prowadnice MOVENTO, szuflady SZ1/SZ2 i fronty F3/F4', kamera=SZ_KAM,
         nowe=['F3:', 'F4:'], podswietl=UKRYJ_SZ, ukryj=['Wycięcie w LB'], opis=[
        'Prowadnice MOVENTO 760H5000S (1C.2 w N) i 760H6000S (1D.1 w L): wg TD-132/1 oś wkrętów 38,5 mm nad półką NS-3 / LS-3 '
        '(min. 38 mm; wymiar 21 mm jest poziomy!), a baza 37 mm Blum (4. otwór przedniego bloku szyny!) na 57,5–59,0 mm od przodu '
        '(szablon 3D garderoba/druk3d/szablon_prowadnic_movento_korpus.stl: 40,5 mm = 2. otwór, 58,5 mm = 4. otwór, 90,5 mm = +32 mm; BEZ zderzaka 298.7600!).',
        'Założyć jednostki TIP-ON BLUMOTION L1 (T60L7340 z 1F.1), adaptery T60.000D i docięte wałki T60.1125W (267 mm w SZ1, 609 mm w SZ2). Włożyć skrzynki SZ1/SZ2.',
        'OBOWIĄZKOWE OSTRZEŻENIE TAK / NIE: fronty chowane GD-F3 i GD-F4 przykręcać przez otwory regulacyjne Ø6–8 od środka skrzynki WYŁĄCZNIE wkrętami PODKŁADKOWYMI Ø4,0 × 30 (5.6b) '
        '+ podkładkami poszerzanymi M4 DIN 9021 (5.12) — NIE stożkowymi 5.6a! Wyregulować szczelinę 2,0–2,5 mm.',
        'UWAGA UŻYTKOWA: nie otwierać SZ1 i SZ2 jednocześnie — kolidują w narożniku już przy 25 mm wysuwu drugiej szuflady!']),
    dict(tytul='Drążki na kurtki Ø25 mm (3 szt., oś Y=2037)', kamera=DR_KAM,
         nowe=['Drążek na'], ukryj=['Wycięcie w LB'], opis=[
        'Dociąć 3 odcinki rury Ø25 mm z puli 2 × 1,5 m (1F.3a): 534 mm (N połowa lewa), 534 mm (N połowa prawa) oraz 876 mm (L wzdłuż ściany).',
        'Oś drążków: Y=2037 mm (65 mm pod spodem wieńców NW i LW), w połowie głębokości przedziałów (w L na X=363 mm).',
        'OBOWIĄZKOWE OSTRZEŻENIE: wszystkie 6 rozet odlewanych Shop Line (1F.3a–b) przykręcać wkrętami Ø3,5 × 16 mm (5.5a) zamiast krótkich wkrętów z woreczka!']),
    dict(tytul='Fronty górne chowane GD-F1 i GD-F2', kamera=GN_KAM,
         nowe=['F1:', 'F2:', 'Zawias wpuszczany'], ukryj=['Wycięcie w LB'], opis=[
        'OBOWIĄZKOWE OSTRZEŻENIE TAK / NIE: ODRZUCIĆ prowadniki fasolkowe 173L6100 z pudełek pralni (1C.1)! '
        'W GNB-1 i GNB-2 przykręcić WYŁĄCZNIE mimośrodowe 173H7100 (1B.5) wkrętami Ø4,0 × 16 (5.4) w pilotach CNC Ø3 × 12 (57 mm od krawędzi).',
        'Na wszystkie 4 zawiasy wpuszczane Blum 70T3790.TL INSERTA bez sprężyny (1B.1) założyć 4× ogranicznik kąta otwarcia 86° (70T3553 z 1B.2) — po 2 na F1 i F2!',
        'Długie TIP-ON 956A1004 + adaptery 956A1201 (1E.1) przykręcić po obu stronach przegrody GNP cofnięte o 40 mm od przodu i OBOWIĄZKOWO rozsunięte w pionie o ΔY ≥ 30 mm '
        '(wkręty Ø3,5 × 15 z 5.5b). Wyregulować szczelinę 2,0 mm.',
        'Wykończenie po montażu: akryl (5.14) do szczelin przy ścianach dobierać na żywo do ścinka U702 (NIE brać Soudal Beżowy 137684 — wysycha na różowo/łososiowo!).']),
]

ZAWSZE_WARSTWY = ['Pion i gzyms']
ZAWSZE_NAZWY = ['Rura wystająca', 'Przewód wentylacyjny', 'Przewód wodny', 'Gniazdko', 'Lampa']

HTML = r'''<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Garderoba: montaż 3D krok po kroku</title>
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
<h1>Garderoba: montaż 3D krok po kroku</h1>
<div class="sub">N, GN, L (bez konfirmatów), GL (bez konfirmatów), MOVENTO SZ1/SZ2, F1–F4. Przeciągnij widok, by obrócić; prawy przycisk/Shift: przesuń; kółko/dwa palce: przybliżenie.</div>
<div class="top-links"><a href="instrukcja_ikea.html">Książeczka 2D (styl IKEA)</a></div>
<div id="nav"><button id="prev" type="button">Wstecz</button><button id="next" type="button">Dalej</button></div>
<div id="opis"></div>
<ol id="lista"></ol>
<div class="leg"><span class="sw" style="background:#f2a623"></span>nowe w tym kroku &nbsp; <span class="sw" style="background:#c5beb2"></span>płyta U702 18 mm &nbsp; <span class="sw" style="background:#eceae4"></span>skrzynki W960 16 mm<br>
Źródło: model.js i ustalenia.md w repozytorium (stan __STAN__). Obrys przerywany z przodu oznacza otwór drzwiowy (694 × 2014). Silnik 3D offline (Canvas, bez CDN).</div>
</aside><div id="view"><canvas id="scene"></canvas></div></div>
<script>
__MODEL__
</script>
<script>
(function(){
var M=HF_MODEL, KROKI=__KROKI__, ZAWSZE_W=__ZAWSZE_W__, ZAWSZE_N=__ZAWSZE_N__, MM=0.001;
var BOARD=0xc5beb2, BOX16=0xf1efe9, NEW=0xf2a623;
var NEAR=0.05, FOV=40*Math.PI/180;
var LIGHT=norm([0.40,0.78,0.48]);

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

var cam={target:[0.92,1.26,0.68],az:0.65,el:0.30,dist:3.6};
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

var W=M.room.W*MM,H=M.room.H*MM,ROOM_D=M.room.D*MM;
var roomQuads=[];
makeGridQuads([0,0,-0.001],[W,0,0],[0,H,0],6,6,[0,0,1]).forEach(function(q){q.rgb=hexRgb(0xe3ded3);roomQuads.push(q);});
makeGridQuads([-0.001,0,0],[0,0,ROOM_D],[0,H,0],5,6,[1,0,0]).forEach(function(q){q.rgb=hexRgb(0xded9cd);roomQuads.push(q);});
makeGridQuads([0,0,0],[W,0,0],[0,0,ROOM_D],6,5,[0,1,0]).forEach(function(q){q.rgb=hexRgb(0xcfc8bb);roomQuads.push(q);});
var roomEdges=[
  [[0,0,0],[W,0,0]],
  [[0,0,0],[0,H,0]],
  [[0,0,0],[0,0,ROOM_D]],
  [[W,0,0],[W,0,ROOM_D]],
  [[0,0,ROOM_D],[W,0,ROOM_D]],
  [[W,0,0],[W,H,0]]
];
var doorEdges=[];
if(M.openings&&M.openings.length){
  var op=M.openings[0];
  var x0=op.pos*MM,x1=(op.pos+op.w)*MM,yh=op.h*MM;
  doorEdges.push([[x0,0,ROOM_D],[x0,yh,ROOM_D]]);
  doorEdges.push([[x0,yh,ROOM_D],[x1,yh,ROOM_D]]);
  doorEdges.push([[x1,yh,ROOM_D],[x1,0,ROOM_D]]);
}

var items=M.items.map(function(it){
  return (it.t==='cyl3'||it.t==='cyl')?buildCyl(it):buildBox(it);
});
var krokElem=items.map(function(obj){
  var n=obj.it.n,L=obj.it.layer;
  if(ZAWSZE_W.indexOf(L)>=0||starts(n,ZAWSZE_N))return -1;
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
  if(doorEdges.length){
    ctx.save();
    ctx.setLineDash([5,4]);
    ctx.strokeStyle='rgba(120,90,50,0.45)';
    ctx.lineWidth=1.2;
    for(var di=0;di<doorEdges.length;di++){
      var de=doorEdges[di];
      var dseg=clipSegNear(toCam(de[0],b),toCam(de[1],b));
      if(!dseg)continue;
      var ds0=proj(dseg[0]),ds1=proj(dseg[1]);
      ctx.beginPath();ctx.moveTo(ds0[0],ds0[1]);ctx.lineTo(ds1[0],ds1[1]);ctx.stroke();
    }
    ctx.restore();
  }

  var K=KROKI[cur];
  var drawList=[];
  for(var idx=0;idx<items.length;idx++){
    var obj=items[idx],it=obj.it,ks=krokElem[idx];
    var vis=(ks===-1)||(ks<=cur);
    if(K.ukryj&&starts(it.n,K.ukryj))vis=false;
    if(!vis)continue;

    var hex=it.c,alpha=(typeof it.o==='number')?it.o:1;
    if(ks===-1){
      alpha=1;
    }else{
      var nowy=(ks===cur)||(K.podswietl&&starts(it.n,K.podswietl));
      var isCut=(it.layer==='Wycięcia');
      var isBox16=(it.layer==='Skrzynki szuflad');
      var isBoard=(it.layer==='Ścianki boczne'||it.layer==='Ścianki tylne'||it.layer==='Półki'||it.layer==='Fronty');
      if(isCut){
        hex=0xd23c3c;alpha=0.55;
      }else if(nowy){
        hex=NEW;alpha=(it.layer==='Fronty')?0.82:1;
      }else if(isBox16){
        hex=BOX16;alpha=1;
      }else if(isBoard){
        hex=BOARD;alpha=(it.layer==='Fronty')?0.78:1;
      }
    }
    var rgb=hexRgb(hex);
    var frontFlags=[true,true,true,true,true,true];
    var opaque=alpha>=0.99;
    if(obj.isBox&&opaque){
      frontFlags=[false,false,false,false,false,false];
      var x0=it.x*MM,y0=it.y*MM,z0=it.z*MM;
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
        var vc=sub3(b.eye,f.c);
        if(dot(fn,vc)<0)fn=[-fn[0],-fn[1],-fn[2]];
      }else if(!obj.isBox){
        var vc=sub3(b.eye,f.c);
        if(dot(fn,vc)<-0.12)continue;
      }
      var fpc=[];
      for(var j=0;j<f.pts.length;j++)fpc.push(toCam(f.pts[j],b));
      var clipped=clipPolyNear(fpc);
      if(clipped.length<3)continue;
      var zSum=0;
      for(var j=0;j<clipped.length;j++)zSum+=clipped[j][2];
      var ndotl=Math.max(0,dot(fn,LIGHT));
      var amb=0.93+0.07*fn[1];
      var sh=(0.60+0.40*ndotl)*amb;
      var fill=shadeRgba(rgb,sh,alpha);
      var isSurface=(it.n.indexOf('Kratka wentylacyjna')===0||it.n.indexOf('Gniazdko')===0);
      var zBias=(ks===-1&&it.layer==='Pion i gzyms')?0.20:(isSurface?-0.06:0);
      drawList.push({t:0,z:zSum/clipped.length+zBias,pts:clipped.map(proj),fill:fill,opaque:opaque});
    }

    var edgeColor=opaque?'rgba(58,52,44,0.48)':'rgba(58,52,44,0.24)';
    var edges=obj.edges;
    for(var ei=0;ei<edges.length;ei++){
      var e=edges[ei];
      if(obj.isBox&&opaque&&!frontFlags[e.f1]&&!frontFlags[e.f2])continue;
      var seg=clipSegNear(toCam(e.a,b),toCam(e.b,b));
      if(!seg)continue;
      var isSurfaceE=(it.n.indexOf('Kratka wentylacyjna')===0||it.n.indexOf('Gniazdko')===0);
      var zBiasE=(ks===-1&&it.layer==='Pion i gzyms')?0.20:(isSurfaceE?-0.06:0);
      var zm=(seg[0][2]+seg[1][2])*0.5-0.004+zBiasE;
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
    html = (HTML.replace('__MODEL__', model)
            .replace('__KROKI__', json.dumps(KROKI, ensure_ascii=False))
            .replace('__ZAWSZE_W__', json.dumps(ZAWSZE_WARSTWY, ensure_ascii=False))
            .replace('__ZAWSZE_N__', json.dumps(ZAWSZE_NAZWY, ensure_ascii=False))
            .replace('__STAN__', stan))
    open(WYJ, 'w', encoding='utf-8').write(html)
    print('zapisano', WYJ, len(KROKI), 'kroków')


if __name__ == '__main__':
    main()
