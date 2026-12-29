"""Montaż kuchni krok po kroku: buduje jednoplikową stronę 3D montaz_3d.html z model.js i listy kroków poniżej.
Uruchom z katalogu głównego: python3 kuchnia/montaz/montaz.py (po każdej zmianie model.js albo kolejności montażu).
Kolejność i warunki montażu: kuchnia/ustalenia.md (2026-11-24) i kuchnia/komponenty.md."""
import json
import os

TU = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(TU, '..', 'model.js')
WYJ = os.path.join(TU, 'montaz_3d.html')

# Każdy krok: tytuł, opis (lista punktów), nowe = prefiksy nazw elementów modelu pokazywanych w tym kroku,
# ukryj = prefiksy elementów chwilowo ukrytych (np. kratka), wysun = przesunięcie nowych elementów w z (mm), kamera.
SO_KAM = {'cel': [2780, 2080, 150], 'oko': [3900, 2500, 2300]}
POLKA_KAM = {'cel': [1100, 1550, 200], 'oko': [2200, 2500, 2200]}
KROKI = [
    dict(tytul='Przygotowanie formatek', kamera=SO_KAM, nowe=[], opis=[
        'Przed montażem, na stole, płyta podparta: otwór Ø160 w SOB-2 (frezarką z cyrklem 3D PETG z obu stron, środek nawiercony przez sklep), '
        'wycięcie U w WSB-2 (R70) i w SOP, wycięcie 100 × 140 w WST od prawej krawędzi, wycięcie i podcięcie 25 × 25 w SOD, '
        'podcięcie 25 × 25 w SOP, otwór Ø25 w SOT.',
        'Otwory konfirmatów Ø5 przelotowe poszerzyć do Ø7 (wiertło Maro 7 × 50 z 6.5a), łby pogłębić fazownikiem 10,4 mm (6.5b) ok. 0,5 poniżej lica.',
        'P1 i P3: otwory Ø8 × 35 pod pręty pogłębić do 85 długim wiertłem Ø8 × 250 (6.2) w prowadnicy kątowej 3D z 2 łożyskami SKF 608-2Z (6.7), wyfrezować rowki LED 17,2 × 6.',
        'Krawędzie wycięć przy okapie zabezpieczyć silikonem lub lakierem.']),
    dict(tytul='Pręty M8 pod półkę', kamera=POLKA_KAM, nowe=['Pręt M8'], opis=[
        'Pręty gwintowane M8 kl. 8.8 (8 × 160 mm z 5.3); otwory Ø10 × 80 w ścianie lewej (3) i głównej (5) wg karty kotwy; 4 mm nad płytkami: zaczynać bez udaru.',
        'Ogrzać kotwę chemiczną 300 ml do 20–25°C i wyciskać stalowym wyciskaczem Yato YT-6753 (6.12). Pręty w otworach półki, półka jako szablon: wsunąć w żywicę, końce od półki owinięte taśmą.',
        'P3 dopasować na równo z P1 przed związaniem żywicy; po związaniu półki zdjąć.']),
    dict(tytul='Półki P1 i P3 z LED', kamera=POLKA_KAM, nowe=['P1:', 'P3:', 'Profil LED', 'Kołnierz profilu'], opis=[
        'Na stole: profile MasterLED z taśmą wcisnąć w rowki od spodu (narożniki 90° cięte pod 45° w skrzynce uciosowej 3D piłą kabłąkową i lutowane cienkim przewodem 3-żyłowym).',
        'P1 nasunąć na pręty ze ściany lewej i przykręcić od wnętrza słupka z piekarnikiem 3 wkrętami Ø4,0 × 40 (5.10) wyłącznie dla x ≤ 335 mm od lewej ściany (poza rowkiem MasterLED 352,3–369,5 mm!).',
        'P3 nasunąć na pręty w kierunku ściany głównej, styk z P1 spiąć od spodu 2 łącznikami płaskimi 120 × 20 (5.13d, wkręty Ø3,5 × 12 z 5.8).']),
    dict(tytul='Złożenie szafki okapowej SO', kamera=SO_KAM, nowe=['SOB-1', 'SOB-2', 'SOT:', 'SOW:'], opis=[
        'Na podłodze: SOB-1 (widoczny bok) z SOT i SOW na mimośrodach Minifix i kołkach z klejem, SOB-2 na konfirmatach.',
        'UWAGA na paczki: w woreczku Minifix 15/18 (1D.3) odrzucić dołączone długie trzpienie B34 i wkręcić wyłącznie krótkie Minifix B24 (1D.2); kołki wyłącznie Ø8 × 30 mm (1D.8) — NIE używać 8 × 40 (1D.16) ani 8 × 35 (1D.7)!',
        'SOD, SOP i front jeszcze nie: półki są na podpórkach, front na końcu.']),
    dict(tytul='SO na ścianie', kamera=SO_KAM, nowe=[], podswietl=['SOT:'], opis=[
        'SO dosunąć do ściany głównej i P3, przykręcić przez SOT 4 kołkami Fischer DuoPower 8 × 65 (5.1) + wkrętami z pełnym gwintem Domax CPW Ø6,0 × 100 TX30 (5.2a) + podkładkami M6 DIN 9021 (5.2b), wiercenie h_1 = 80–90 mm (kafelki bez udaru wiertłem Bosch CYL-9 8 × 250 z 6.3): 2 ok. 40 pod wieńcem, 2 nisko nad miejscem SOD (Y ok. 1830), z dala od pionu rury.',
        'Wkręty wkręcać przed okapem i rurami (górny prawy jest za poziomą rurą).']),
    dict(tytul='Złożenie skrzyni WS', kamera=SO_KAM, nowe=['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:'], wysun=450,
         ukryj=['Otwór wentylacji'], opis=[
        'Na podłodze, bez lewego boku: WST, WSB-2, WSD, WSS, WSW na konfirmatach (w WSB-2 trzeba je wkręcić teraz, '
        'na miejscu do ścianki są tylko 2 mm). Przy cięciu WST podeprzeć płytę.',
        'Zdjąć ramkę kratki wentylacyjnej w ściance: wystaje ok. 8 i zahaczyłaby o WSB-2.']),
    dict(tytul='Wsunięcie WS i przykręcenie', kamera=SO_KAM, nowe=[], podswietl=['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:'],
         ukryj=['Otwór wentylacji'], opis=[
        'WS wsunąć od przodu wzdłuż SOB-2: WSB-2 mija rurę ze ścianki wycięciem U, WST wycięciem 100 × 140.',
        'Przymiarka: zaznaczyć 4 punkty przez WST, wysunąć WS, wywiercić h_1 = 80–90 mm (kafelki bez udaru Bosch CYL-9) i osadzić Fischer DuoPower 8 × 65 (5.1), wsunąć ponownie.',
        'WST przykręcić 4 wkrętami z pełnym gwintem Domax CPW Ø6,0 × 100 TX30 (5.2a) + podkładkami M6 DIN 9021 (5.2b) (górne na lewo od wycięcia, długim uchwytem do bitów), od wnętrza SO konfirmaty SOB-2 → WSD i WSS.',
        'Założyć z powrotem ramkę kratki (luz 6).']),
    dict(tytul='Okap DUO 55', kamera=SO_KAM, nowe=['Okap DUO 55'], opis=[
        'Na korpus okapu pasy Alubutylu 2 mm (z dala od otworów wentylacyjnych, tabliczki i punktów przykręcenia).',
        'Okap wsunąć od dołu między boki, przykręcić 4 wkrętami podkładkowymi Ø4,0 × 20 (5.7a) z dystansami i 4 podkładkami wyciętymi z litej gumy EPDM 3,0 mm 65 ShA (3.4) pod łbami.',
        'Przewód zasilający przez otwór Ø25 w SOT do puszki nad SOP, złączki Wago (L, N, PE).']),
    dict(tytul='Kanał okapu', kamera=SO_KAM, nowe=['Króciec', 'Przejście do pionu', 'Rura spiro', 'Kolano 90', 'Redukcja'], opis=[
        'Rura Ø150 na króciec: taśma samowulkanizująca Scapa 2501 (6.15) + taśma aluminiowa FIXO (4.8) — BEZ stalowej opaski zaciskowej (4.9) i BEZ blachowkrętów! Dalej 2 kolana 15° na mufie, pion, kolano 90°, poziom przez Ø160 w SOB-2, redukcja mimośrodowa (asymetryczna) 150/125 mm nypel–nypel z druku 3D PET-G (druk3d/redukcja_150_125.stl, płaską stroną do ściany głównej, oklejona z zewnątrz Alubutylem 2 mm i uszczelniona taśmą FIXO 4.8) wąskim końcem w rurę ze ścianki.',
        'Alubutyl 2 mm na blachę; na górnym łuku poziomej rury Ø150 pod wieńcem SOW zostawić sam Alubutyl 2 mm (bez pianki K6s 6 mm!). Pion na taśmie perforowanej FIXO TMP (4.7) z paskiem EPDM 3 mm, mocowanej do SOT wkrętami podkładkowymi Ø4,0 × 16 (5.7b).']),
    dict(tytul='Półki na podpórkach', kamera=SO_KAM, nowe=['SOD:', 'SOP:', 'WSP-'], opis=[
        'UWAGA: pod wyjmowaną półkę serwisową SOD nad okapem włożyć 4× proste kołki metalowe Ø5 mm (1D.10, bez dolnego ramienia i BEZ wkrętów, 7,5 mm luzu nad okapem); 12× podpórek łopatkowych z otworem (1D.11) włożyć wyłącznie pod SOP, WSP-1 i WSP-2.',
        'SOD wsunąć nad okapem bez wkrętów (wycięciem od przodu wokół rury), SOP wokół pionu, obie z luzem do rury.',
        'SOP, WSP-1 i WSP-2 przykręcić od spodu do podpórek wkrętami Ø3,0 × 12 (5.11).']),
    dict(tytul='Zaślepka skrzynki WSZ', kamera=SO_KAM, nowe=['Listwa oporowa', 'Zatrzask', 'WSZ:'], opis=[
        'Po rurze i redukcji: najpierw przymiarka na sucho 2 krótkich zatrzasków ATM PG-040-T1 (49 mm, 1D.14) nad rurą Ø150 przed wklejeniem listwy 10 × 10 PETG na WSS (Mamutem).',
        'Zatrzaski przykręcić pod WSW wkrętami Ø3,5 × 15 (5.5b), linka zabezpieczająca WSZ (1D.15) do spodu WSW. WSZ wstawić na listwę i docisnąć do zatrzasków.']),
    dict(tytul='Front F1', kamera=SO_KAM, nowe=['F1:', 'Zawias'], opis=[
        'UWAGA: NIE używać prowadników fasolkowych 173L6100 z pudełek zawiasów pralni (1C.1)! W SOB-2 wkręcić wyłącznie mimośrodowe prowadniki Blum 173H7100 (1B.5) wkrętami Ø4,0 × 16 mm (5.4), a zawiasy 70T3550.TL (1A.2) we front F1 krótkimi wkrętami Ø3,5 × 15 mm (5.5b).',
        'Krótki TIP-ON 956.1004 + adapter 956.1201 (1E.2) na SOB-1 ok. Y 1850. Front zapiąć na prowadniki, wyregulować: szczelina do korpusu 2,0 mm.']),
]

ZAWSZE = ['Ścianka', 'Kuchnia istniejąca', 'Instalacje']

HTML = r'''<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kuchnia: montaż krok po kroku</title>
<style>
html,body{margin:0;height:100%;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--foreground,#1f1d1a);background:var(--background,#f4f1ea)}
#app{display:flex;height:100%}
#panel{width:360px;max-width:42vw;overflow:auto;padding:16px 18px;box-sizing:border-box;background:var(--card,#fbfaf6);border-right:1px solid var(--border,#ddd6c8)}
#view{flex:1;position:relative;min-width:0;min-height:240px;overflow:hidden;background:var(--background,#f4f1ea)}
#scene{display:block;width:100%;height:100%;touch-action:none;cursor:grab}
#scene.grabbing{cursor:grabbing}
h1{font-size:18px;font-weight:600;margin:0 0 4px}
.sub{font-size:13px;color:var(--muted-foreground,#6b665c);margin-bottom:12px}
ol{padding-left:22px;margin:8px 0 14px}
ol li{font-size:14px;padding:3px 0;cursor:pointer;color:var(--muted-foreground,#6b665c)}
ol li.on{color:var(--foreground,#1f1d1a);font-weight:600}
ol li.done{color:var(--foreground,#3d3a34);opacity:.82}
#nav{display:flex;gap:8px;margin:6px 0 12px}
button{font:inherit;font-size:14px;padding:6px 12px;border:1px solid var(--border,#c9c1b1);border-radius:8px;background:var(--content,#fff);color:var(--foreground,#1f1d1a);cursor:pointer}
button:disabled{opacity:.4;cursor:default}
#opis h2{font-size:16px;margin:0 0 6px}
#opis ul{padding-left:18px;margin:0}
#opis li{font-size:14px;line-height:1.5;margin-bottom:6px}
.leg{font-size:12px;color:var(--muted-foreground,#6b665c);margin-top:14px;line-height:1.6}
.sw{display:inline-block;width:11px;height:11px;border-radius:2px;vertical-align:-1px;margin-right:4px}
@media (max-width:720px){#app{flex-direction:column}#panel{width:auto;max-width:none;height:46%;border-right:0;border-bottom:1px solid var(--border,#ddd6c8)}}
</style></head><body>
<div id="app"><aside id="panel">
<h1>Kuchnia: montaż krok po kroku</h1>
<div class="sub">SO, WS, półka LED. Przeciągnij widok, by obrócić; prawy przycisk lub Shift: przesuń; kółko lub dwa palce: przybliżenie.</div>
<div id="nav"><button id="prev" type="button">Wstecz</button><button id="next" type="button">Dalej</button></div>
<div id="opis"></div>
<ol id="lista"></ol>
<div class="leg"><span class="sw" style="background:#f2a623"></span>nowe w tym kroku &nbsp; <span class="sw" style="background:#8b6a4f"></span>zamontowane &nbsp; <span class="sw" style="background:#c9c3b8"></span>istniejące<br>
Źródło: model.js i ustalenia.md w repozytorium (stan __STAN__). Elementy WS w kroku 6 pokazane przed wsunięciem. Silnik 3D offline (Canvas, bez CDN).</div>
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
var cam={target:[2.78,2.08,0.15],az:0.48,el:0.18,dist:2.4};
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
  /* 6 ścian z normalnymi na zewnątrz */
  var defs=[
    {id:0,o:[x0,y0,z0+d],u:[w,0,0],v:[0,h,0],nu:nx,nv:ny,n:[0,0,1]},   /* przód +Z */
    {id:1,o:[x0+w,y0,z0],u:[-w,0,0],v:[0,h,0],nu:nx,nv:ny,n:[0,0,-1]}, /* tył -Z */
    {id:2,o:[x0+w,y0,z0+d],u:[0,0,-d],v:[0,h,0],nu:nz,nv:ny,n:[1,0,0]},/* prawa +X */
    {id:3,o:[x0,y0,z0],u:[0,0,d],v:[0,h,0],nu:nz,nv:ny,n:[-1,0,0]},    /* lewa -X */
    {id:4,o:[x0,y0+h,z0+d],u:[w,0,0],v:[0,0,-d],nu:nx,nv:nz,n:[0,1,0]},/* góra +Y */
    {id:5,o:[x0,y0,z0],u:[w,0,0],v:[0,0,d],nu:nx,nv:nz,n:[0,-1,0]}     /* dół -Y */
  ];
  defs.forEach(function(f){
    var qs=makeGridQuads(f.o,f.u,f.v,f.nu,f.nv,f.n);
    qs.forEach(function(q){q.fid=f.id;faces.push(q);});
  });
  var v=[
    [x0,y0,z0],[x0+w,y0,z0],[x0+w,y0+h,z0],[x0,y0+h,z0],
    [x0,y0,z0+d],[x0+w,y0,z0+d],[x0+w,y0+h,z0+d],[x0,y0+h,z0+d]
  ];
  /* każda krawędź ma indeksy dwóch sąsiednich ścian */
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
  /* denka walca + krawędzie denek */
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

  /* 1. Tło pokoju: ściana główna, ściana lewa, podłoga */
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

  /* 2. Elementy sceny */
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
      /* Wyznacz które ze 6 ścian pudełka są zwrócone do kamery */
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

  /* Sortowanie od najdalszych do najbliższych; krawędzie lekko przed ścianą */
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

/* Sterowanie kamerą (mysz + dotyk: obrót, przesunięcie, pinch-zoom) */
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
    import subprocess
    stan = subprocess.run(['git', 'log', '-1', '--format=%cs %h', '--', MODEL], capture_output=True, text=True,
                          cwd=TU).stdout.strip() or 'bieżący'
    html = (HTML.replace('__MODEL__', model).replace('__KROKI__', json.dumps(KROKI, ensure_ascii=False))
            .replace('__ZAWSZE__', json.dumps(ZAWSZE, ensure_ascii=False)).replace('__STAN__', stan))
    open(WYJ, 'w', encoding='utf-8').write(html)
    print('zapisano', WYJ, len(KROKI), 'kroków')


if __name__ == '__main__':
    main()
