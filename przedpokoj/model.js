/* ========================================================================
   PRZEDPOKÓJ (A/P02 01): DANE MODELU 3D (wszystko w milimetrach)
   Ściana tylna (z = 0) = ściana z drzwiami łazienki D2 i rozdzielnicą. Ściana prawa (x = W) = ściana z drzwiami
   wejściowymi DM1. W narożniku tylnej i prawej ściany: pion EI60 (odchylony: 777 przy podłodze, 783 przy suficie).
   Lewa ściana i ściana przednia są umowne (przedpokój ciągnie się dalej; modelujemy tylko fragment przy szafie).
   Układ: X od lewej ku prawej, Y od podłogi w górę, Z od ściany z D2 w głąb przedpokoju.
   X w pomiarach liczony od szczeliny przy ościeżnicy D2 (od strony szafy); w modelu to x = XO.
   Wymiary z pomiary.md (najmniejsze odczyty). Opis formatu ITEMS: wspolne/STRUKTURA.md, punkt 4.
   ======================================================================== */
var HF_MODEL=(function(){
'use strict';
/* pomiary (pomiary.md) */
var A=1100;            /* ściana od szczeliny D2 do narożnika z pionem */
var B=777, BG=783;     /* wysięg pionu od ściany z D2: przy podłodze / przy suficie */
var C=428;             /* czoło pionu: od krawędzi 1 (narożnik pionu) do ściany z DM1 */
var F=1235;            /* od czoła pionu do przeciwległej ściany */
var H=2664;            /* wysokość pokoju, najmniejsza (zakres 2664–2669) */
var HF=2668;           /* wysokość w linii frontów, najmniejsza (2668–2671) */
var OC=120;            /* od krawędzi 2 do ościeżnicy DM1 */
var DR1=800, DR2=2030, DR5=3;   /* D2: szerokość i wysokość skrzydła, szczelina od strony szafy */
var D=187, E=350, G=933, K=1000, RZ1=10;   /* rozdzielnica: od szczeliny D2, szerokość z ramką, dół od podłogi, wysokość, wysięg drzwiczek */
var DF1=245, DF2=1474, DF3=30;  /* otwór na kabel domofonu: środek od krawędzi 1, od podłogi, promień */
var DF4=183, DF5=1365;          /* domofon: lewy dolny róg od krawędzi 1, od podłogi */
var WL1=298, WL2=1214, WL3=70;  /* włącznik: środek od krawędzi 1, od podłogi, ramka (ok.) */

/* założenia i decyzje po audycie v1 (ustalenia.md, 2026-11-29) */
var XO=1000;           /* położenie szczeliny D2 w modelu (umowny kawałek przedpokoju na lewo od D2) */
var P=18;              /* płyta korpusów i frontów */
var Y0=2;              /* ślizgacze tworzywowe 2 mm pod bokami stojącymi na kafelkach (SZBL, SZBP, SDBL, SDBP) */
var LUZG=4;            /* bezpieczny luz pod najniższym punktem sufitu H = 2664 (audyt PP-P1-02: było 1) */
var LUZK=4;            /* realny luz wsuwania korpusu dolnego SD pod zamontowany górny SG (audyt PP-P0-03: było 2) */
var KD=775;            /* głębokość korpusów SZ, PW, SD, SG */
var ODS=BG-KD;         /* stałe odsunięcie 8 mm od ściany tylnej: wszystkie korpusy stoją idealnie w pionie,
                          a ich przód ZK = 783 licuje z górą pochylonego pionu BG = 783 (audyt PP-P1-06) */
var ZK=ODS+KD;         /* przód korpusów: 783 */
var ZF=ZK+P;           /* płaszczyzna frontów i zaślepki w modelu: 801 (ze szczeliną spoczynkową TIP-ON ~803,5) */
var YT=H-LUZG;         /* góra korpusów górnych PW i SG: 2660 (4 mm poniżej najniższego sufitu H = 2664) */
var YFT=YT+1;          /* góra frontów F3, F5 i zaślepki F6: 2661 (3 mm luzu nawet pod H = 2664 na łuku otwierania, 7 mm w linii HF = 2668) */
var YP=YT-500;         /* podział góra / dół (spód pawlacza PW i szafy górnej SG): 2160 */
var YD=YP-LUZK;        /* góra korpusu szafy dół SD: 2156 (4 mm luzu wsuwania pod SG razem ze ślizgaczami Y0 = 2!) */
var XS0=XO+20;         /* szezlong: 20 od szczeliny D2 */
var XS1=XS0+520;       /* szezlong szerokość 520 → x = 1540 */
var XT0=XS1;           /* szafa wysoka od boku szezlonga */
var XT1=XO+A;          /* przylega do boku pionu: x = 2100 (szerokość 560) */
var YN=177;            /* dolna krawędź frontów F1 i F4: wnęka na buty pod SZ i wyjazd robota pod F4 (0–177) */
var YB=412, YS=430, YC=460;     /* szezlong: spód blatu, góra blatu, góra poduszki (30) */
var YNS0=YS+4, YNS1=YP-2;       /* szafka NS: 434–2158 (4 mm luzu nad SZW i 2 mm pod PWD pod łby konfirmatów, audyt PP-P0-03) */
var ZN=100;            /* szafka nad szezlongiem NS: korpus 100 mm (≥ 100 mm limitu CNC w centrum.meble.pl, audyt PP-P2-01; lico F2 na 118) */
var XZ0=XO+A+1.5;      /* zaślepka F6: 3 mm od frontu F4 (zaczyna się 1,5 za narożnikiem pionu) */
var XZ1=XO+A+C-2;      /* zaślepka F6: 2 mm od ściany z DM1 */
var DMW=900, DMH=2000; /* DM1 w świetle (ZAŁOŻENIE, nominalnie 90/200) */

var W=XO+A+C, DD=B+F;  /* umowny pokój: 2528 × 2012 */
var WB=XS1-XS0-2*P;    /* wnętrze szezlonga, szafki nad szezlongiem i pawlacza: 484 */
var WT=XT1-XT0-2*P;    /* wnętrze szafy wysokiej: 524 */

/* Komora robota MOVA Mobius 60 na dole szafy wysokiej SD (po audycie v1, 2026-11-29):
   - stacja MOVA Mobius 60: 416 × 467 × 589 mm (wieża 410 + rampa 57), robot Ø350 × 89,5 mm;
   - prowadnice kulkowe z mechaniczną blokadą Lock-In / Lock-Out: Amix DB/53 BLOK 600 (lub SISO HD5300L-600 / Accuride 5321,
     dł. 600, wysuw +600, wys. 53, grubość montażowa 20,0 mm/stronę, udźwig 100 kg), montowane na y = 13–66 mm (111 mm poniżej F4);
   - prześwit pod ramą tacy Y_PRZESWIT = 10 mm (kompensuje ugięcie prowadnic 4–7 mm przy wysuwie 35 kg i mieści zakuwki nitów Ø4):
     kątowniki boczne 40 × 30 × 3 ucięte na prosto na 600 mm (z = 125–725, bez wycinania karbu: odsłaniają dźwignie Lock-In/Out
     oraz pozwalają odgiąć przednie 45 mm blachy z = 725–770 w dół jako łagodny najazd!), na ich dolnych półkach (y = 10–13)
     oparte 4 poprzeczne płaskowniki 30 × 3 (dł. 468, z zapasem na promień wewnętrzny kątownika, y = 13–16), na górze blacha
     ocynkowana 1,5 mm (470 × 645, y = 16–17,5, z = 125–770);
   - stacja ustawiona na x = 1595–2011 (47 mm luzu od otwartych na 90–110° drzwi F4 i zawiasów 70T3590.TL), z = 235–702
     (po wysunięciu +600 tył wieży staje na z = 835, czyli 52 mm przed półką SDP-1 na z = 783 — klapa zbiorników odchyla się
     swobodnie za pion > 105° bez opierania o SDP-1, audyt PP-P1-03);
   - półka stała szczelna SDP-1: 620–638 (13,5 mm luzu nad stacją 606,5; z miękką uszczelką szczotkową 4–5 mm do F4);
   - plecy SDT od y = 80 do 2138 (oklejone ABS na dolnej krawędzi y = 80 od strony komory robota). */
var YSDT=80;           /* dół pleców SDT: 80 nad podłogą */
var YKR=620;           /* spód półki szczelnej SDP-1 nad komorą robota (620–638) */
var KR_Y=565, KR_Z=500, KR_W=250, KR_H=60;   /* kratka wentylacyjna w SDBL: środek (y, z), kołnierz 250 × 60 */
var PRZ_Y=545, PRZ_Z=55;                     /* przepust Ø12 pod przewód 230V z NS do komory robota przez NSB-2 i SDBL */

/* Taca wysuwana i stacja MOVA Mobius 60 */
var ZT0=125, TDL=645, WYSUW=600;   /* taca z = 125–770 (13 mm za zamkniętymi F4 na z = 783), skok wysuwu +600 */
var H53_G=20, H53_H=53;            /* przestrzeń boczna pod Amix DB/53 BLOK 600 (19,8 mm) / Accuride 5321 */
var KAT_W=30, KAT_H=40, KAT_G=3;   /* kątownik boczny 40 × 30 × 3 (z wycięciem przednim 45 mm na dźwignię blokady) */
var BL_G=1.5, Y_PRZESWIT=10;       /* 10 mm nad płytkami → półka kątownika 10–13, żebra poprzeczne 13–16, blacha 16–17,5 */
var Y_BL=Y_PRZESWIT+2*KAT_G+BL_G;  /* 17,5 mm (góra blachy) */
var ST_X=XT0+P+37, ST_Z=235;       /* MOVA Mobius 60: x = 1595–2011, z = 235–702 (wysunięta: 835–1302, 52 mm przed SDP-1!) */
var ST_W=416, ST_HW=589, ST_DW=410, ST_DR=57, ST_HR=32;
var ROB_R=175, ROB_H=89.5;

/* zawiasy: Blum CLIP top bez sprężyny INSERTA (70T3590.TL 110°, a w F4 zawias o zerowym uskoku 70T7590.TL 155° + ogr. 110°),
   środek puszki 22,5 od krawędzi frontu */
function zawiasyY(nazwa,fx,fw,cys,strona,z){
  var x=(strona==='lewa')?fx+5:fx+fw-40;
  return cys.map(function(cy){
    return {n:'Zawias: '+nazwa+' ('+strona+')',layer:'Zawiasy',x:x,y:cy-17.5,z:z+1,w:35,h:35,d:11,c:0x2b3034};
  });
}
function zawiasyN(nazwa,fx,fy,fw,fh,strona,n,z){
  var cys=[];
  for(var i=0;i<n;i++) cys.push(fy+100+i*(fh-200)/(n-1));
  return zawiasyY(nazwa,fx,fw,cys,strona,z);
}

var BOK=0xcdbb95, TYL=0x9c8b6e, POL=0xe6d7b8, FR=0x2f9e8f, SKR=0xc9a227;

/* Skrzynki szuflad Blum MOVENTO 766H7000S (klasa 60 kg, NL 700): płyta 16, SKW = LW − 42, DB = NL − 10 = 690,
   REC = 13, YPOD = 16 (29 mm do spodu dna ≥ 28,5 mm katalogu Blum), nad skrzynką min. 7 mm.
   - Szuflada zewnętrzna szezlonga SS ma osobne czoło SSC-1 za frontem laserowym F1 (1,0 mm bezspoinowe).
   - Szuflady wewnętrzne S1 i S2 w SD mają konstrukcję 3-ścienną (bez zbędnej podwójnej ścianki C-1!):
     oklejone obrzeżem ABS 0,8 mm fronty F7 i F8 SĄ przednią ścianką szuflady (łączone na Minifix 15 + kołki + zaczepy
     T51.7601), a dzięki zawiasom F4 o zerowym uskoku 155° (70T7590.TL + ogr. 110°) i przesunięciu 2. zawiasu nad SDP-2
     (cy = 1167) nie wymagają żadnych listew dystansowych po prawej stronie (pełna szerokość WT = 524!). */
var G16=16, REC=13, YPOD=16, SKL=690;
function skrzynka(kod,opis,xl,lw,y0,h,cof,bezCzola){
  cof=cof||0;
  var yb=y0+YPOD, x0=xl+5, ow=lw-10, sk=ow-2*G16, z0=ZK-cof-SKL;
  var out=[
    {n:kod+'B-1: '+opis+': bok lewy',layer:'Skrzynki szuflad',x:x0,y:yb,z:z0,w:G16,h:h,d:SKL,c:SKR},
    {n:kod+'B-2: '+opis+': bok prawy',layer:'Skrzynki szuflad',x:x0+ow-G16,y:yb,z:z0,w:G16,h:h,d:SKL,c:SKR},
    {n:kod+'D: '+opis+': dno',layer:'Skrzynki szuflad',x:x0+G16,y:yb+REC,z:z0,w:sk,h:G16,d:SKL,c:SKR}
  ];
  if(bezCzola){
    out.push({n:kod+'C: '+opis+': tył skrzynki',layer:'Skrzynki szuflad',x:x0+G16,y:yb+REC+G16,z:z0,w:sk,h:h-REC-G16,d:G16,c:SKR});
  }else{
    out.push(
      {n:kod+'C-1: '+opis+': czoło skrzynki',layer:'Skrzynki szuflad',x:x0+G16,y:yb+REC+G16,z:z0+SKL-G16,w:sk,h:h-REC-G16,d:G16,c:SKR},
      {n:kod+'C-2: '+opis+': tył skrzynki',layer:'Skrzynki szuflad',x:x0+G16,y:yb+REC+G16,z:z0,w:sk,h:h-REC-G16,d:G16,c:SKR}
    );
  }
  return out;
}

/* Szuflady wewnętrzne S1 i S2 w SD (między SDP-1 góra 638 a SDP-2 spód 1095, łącznie 457 mm):
   obie na pełną szerokość szafy (bez dystansów!) z 3-ścienną skrzynką (F7 i F8 są bezpośrednio przednią ścianką!),
   wyposażone w TIP-ON BLUMOTION L1 (T60L7340 + wałek 257 mm) ORAZ symetryczne szczeliny 22 mm na palce:
   - S1 (dolna): przedział 638–885 (247), boki skrzynki HSK1 = 211 (654–865, równo z górą F7!), front F7 (518 × 223, 642–865);
   - S2 (górna): przedział 885–1095 (210), boki skrzynki HSK2 = 172 (901–1073, równo z górą F8!), front F8 (518 × 186, 887–1073);
   - SS (szezlong): przedział 195–412 (217), skrzynka HSK_SS = 190 (211–401, 11 mm luzu pod SZW). */
var YS1=YKR+P, YS2=885;                     /* S1: 638–885 (247), S2: 885–1095 (210) */
var HSK1=211, HSK2=172, HSK_SS=190;         /* boki S1 i S2 na pełną wysokość do górnej krawędzi F7 i F8! */
var YF7=YS1+4, HF7=223;                     /* F7: 642–865 (4 mm nad SDP-1, 22 mm szczeliny pod F8) */
var YF8=YS2+2, HF8=186;                     /* F8: 887–1073 (22 mm szczeliny nad F7 i 22 mm pod SDP-2) */
var YPK=1113;                               /* góra półki stałej SDP-2 (1095–1113), strefa kurtek 1113–2138 */
var COF=24;                                 /* tylne lico F7/F8 na z = 759 (przód 777, 6 mm za zamkniętym F4; w głębi 733 mm ≥ 703) */

/* Pomocnicze budowanie tacy i stacji (zadokowana oraz wysunięta +600 mm w wariancie serwisowym) */
function tacaIStacja(dz,warstwaTaca,warstwaRobot,wysunieta){
  var xl=XT0+P, xr=XT1-P, xKatL=xl+H53_G, xKatR=xr-H53_G;
  var xBl=xKatL+KAT_G+4, wBl=(xKatR-KAT_G-4)-xBl;   /* blacha 470 × 645 (zapas na tolerancję szyn i promień kątownika) */
  var xPrib=xKatL+KAT_G+5, wPrib=(xKatR-KAT_G-5)-xPrib; /* 4 płaskowniki 468 × 30 × 3 oparte końcami po 21 mm na półkach kątowników */
  var suf=wysunieta?' (wysunięta +'+WYSUW+' mm)':'';
  var out=[
    /* całe kątowniki ucięte na prosto na dł. 600 mm (z = 125–725): odsłaniają dźwignię Lock-In/Out i pozwalają odgiąć przód blachy */
    {n:'Kątownik boczny tacy 40 × 30 × 3 (dł. 600), lewy'+suf+': ramię pionowe',layer:warstwaTaca,x:xKatL,y:Y_PRZESWIT,z:ZT0+dz,w:KAT_G,h:KAT_H,d:600,c:0x9aa5ad},
    {n:'Kątownik boczny tacy 40 × 30 × 3 (dł. 600), lewy'+suf+': półka dolna',layer:warstwaTaca,x:xKatL+KAT_G,y:Y_PRZESWIT,z:ZT0+dz,w:KAT_W-KAT_G,h:KAT_G,d:600,c:0x9aa5ad},
    {n:'Kątownik boczny tacy 40 × 30 × 3 (dł. 600), prawy'+suf+': ramię pionowe',layer:warstwaTaca,x:xKatR-KAT_G,y:Y_PRZESWIT,z:ZT0+dz,w:KAT_G,h:KAT_H,d:600,c:0x9aa5ad},
    {n:'Kątownik boczny tacy 40 × 30 × 3 (dł. 600), prawy'+suf+': półka dolna',layer:warstwaTaca,x:xKatR-KAT_W,y:Y_PRZESWIT,z:ZT0+dz,w:KAT_W-KAT_G,h:KAT_G,d:600,c:0x9aa5ad},
    {n:'Płaskownik poprzeczny oparty na kątownikach 30 × 3 (1)'+suf,layer:warstwaTaca,x:xPrib,y:Y_PRZESWIT+KAT_G,z:ZT0+110+dz,w:wPrib,h:KAT_G,d:30,c:0x7f8c96},
    {n:'Płaskownik poprzeczny oparty na kątownikach 30 × 3 (2)'+suf,layer:warstwaTaca,x:xPrib,y:Y_PRZESWIT+KAT_G,z:ZT0+260+dz,w:wPrib,h:KAT_G,d:30,c:0x7f8c96},
    {n:'Płaskownik poprzeczny oparty na kątownikach 30 × 3 (3)'+suf,layer:warstwaTaca,x:xPrib,y:Y_PRZESWIT+KAT_G,z:ZT0+410+dz,w:wPrib,h:KAT_G,d:30,c:0x7f8c96},
    {n:'Płaskownik poprzeczny oparty na kątownikach 30 × 3 (4, przód)'+suf,layer:warstwaTaca,x:xPrib,y:Y_PRZESWIT+KAT_G,z:ZT0+560+dz,w:wPrib,h:KAT_G,d:30,c:0x7f8c96},
    {n:'Blacha ocynkowana tacy 1,5 mm ('+wBl+' × '+TDL+', góra na 17,5 mm, nity wpuszczane od góry)'+suf,layer:warstwaTaca,x:xBl,y:Y_PRZESWIT+2*KAT_G,z:ZT0+dz,w:wBl,h:BL_G,d:TDL,c:0xb8c2cc},
    {n:'Stacja MOVA Mobius 60: wieża ze zbiornikami 5,5 l / 4,0 l i MopSwap ('+ST_W+' × '+ST_HW+' × '+ST_DW+')'+suf,layer:warstwaRobot,x:ST_X,y:Y_BL,z:ST_Z+dz,w:ST_W,h:ST_HW,d:ST_DW,c:0x2b2d30},
    {n:'Stacja MOVA Mobius 60: rampa najazdowa ('+ST_W+' × '+ST_HR+' × '+ST_DR+')'+suf,layer:warstwaRobot,x:ST_X,y:Y_BL,z:ST_Z+ST_DW+dz,w:ST_W,h:ST_HR,d:ST_DR,c:0x3d4147},
    {t:'cyl3',n:'Robot odkurzająco-mopujący MOVA Mobius 60 (Ø350 × 89,5)'+suf,layer:warstwaRobot,ax:'y',px:ST_X+ST_W/2,py:Y_BL+14+ROB_H/2,pz:ST_Z+ST_DW-95+dz,r:ROB_R,len:ROB_H,c:0x1f2124}
  ];
  if(wysunieta){
    out.push(
      {n:'Szyna teleskopowa Amix DB/53 BLOK 600 wysunięta, lewa',layer:warstwaTaca,x:xl,y:16,z:ZT0+300,w:13,h:45,d:600,c:0x6b7b8c},
      {n:'Szyna teleskopowa Amix DB/53 BLOK 600 wysunięta, prawa',layer:warstwaTaca,x:xr-13,y:16,z:ZT0+300,w:13,h:45,d:600,c:0x6b7b8c},
      {n:'Zbiornik wody wyjmowany pionowo z góry stacji (tył wieży na z = 835, 52 mm przed półką SDP-1)',layer:warstwaRobot,x:ST_X+35,y:Y_BL+ST_HW+15,z:ST_Z+35+dz,w:165,h:250,d:190,c:0x3b82f6,o:0.55}
    );
  }
  return out;
}

var ITEMS=[
  /* ===== Pomieszczenie ===== */
  {n:'Pion EI60 (wysięg '+B+' przy podłodze, '+BG+' przy suficie; czoło '+C+')',layer:'Pion',x:XO+A,y:0,z:0,w:C,h:H,d:B,c:0xd9d4ca},
  {n:'Rozdzielnica z ramką ('+E+' × '+K+', od '+G+'; drzwiczki wystają '+RZ1+', zawiasy po prawej)',layer:'Osprzęt',x:XO+D,y:G,z:0,w:E,h:K,d:RZ1,c:0xb0b4b8},
  {n:'Listwa przypodłogowa L 40 × 16 na lewo od szafy (za szafą zdjęta)',layer:'Osprzęt',x:XO-200,y:0,z:0,w:220,h:40,d:16,c:0xf4f4f4,o:0.8},

  /* ===== Szezlong SZ (x 1020–1540), boki stoją na ślizgaczach Y0 = 2 mm (wys. boków 410, góra blatu 430):
     otwarta wnęka na buty 0–177, dno SZD, szuflada SS + F1 (MOVENTO 766H7000S + TIP-ON BLUMOTION), blat, poduszka. ===== */
  {n:'SZBL: Szezlong: bok lewy (od D2, stoi na ślizgaczach 2 mm)',layer:'Ścianki boczne',x:XS0,y:Y0,z:ODS,w:P,h:YB-Y0,d:KD,c:BOK},
  {n:'SZBP: Szezlong: bok prawy (stoi na ślizgaczach 2 mm, skręcony z SDBL)',layer:'Ścianki boczne',x:XS1-P,y:Y0,z:ODS,w:P,h:YB-Y0,d:KD,c:BOK},
  {n:'SZW: Szezlong: blat (pod poduszką)',layer:'Półki',x:XS0,y:YB,z:ODS,w:XS1-XS0,h:P,d:KD,c:POL},
  {n:'SZD: Szezlong: dno szuflady nad wnęką (177–195)',layer:'Półki',x:XS0+P,y:YN,z:ODS,w:WB,h:P,d:KD,c:POL},
  {n:'SZT: Szezlong: tył',layer:'Ścianki tylne',x:XS0+P,y:YN+P,z:ODS,w:WB,h:YB-YN-P,d:P,c:TYL,o:0.9},
  {n:'F1: Szuflada szezlonga (517 × 253), TIP-ON BLUMOTION',layer:'Fronty',x:XS0+1.5,y:YN,z:ZK,w:XS1-XS0-3,h:YS-YN,d:P,c:FR,o:0.55},
  {n:'Poduszka siedziska (30)',layer:'Tapicerka',x:XS0,y:YS,z:ZN+P,w:XS1-XS0,h:YC-YS,d:ZF-ZN-P,c:0x2b2b2b},

  /* ===== Szafka nad szezlongiem NS: korpus 100 mm (pełne CNC ≥ 100 mm), y = 434–2158 (luzy 4 mm nad SZW i 2 mm pod PWD) ===== */
  {n:'NSB-1: Nad szezlongiem: bok lewy',layer:'Ścianki boczne',x:XS0,y:YNS0,z:0,w:P,h:YNS1-YNS0,d:ZN,c:BOK},
  {n:'NSB-2: Nad szezlongiem: bok prawy (przepust Ø12 na y 545, z 55 do komory robota)',layer:'Ścianki boczne',x:XS1-P,y:YNS0,z:0,w:P,h:YNS1-YNS0,d:ZN,c:BOK},
  {n:'NSD: Nad szezlongiem: dno',layer:'Półki',x:XS0+P,y:YNS0,z:0,w:WB,h:P,d:ZN,c:POL},
  {n:'NSW: Nad szezlongiem: wieniec',layer:'Półki',x:XS0+P,y:YNS1-P,z:0,w:WB,h:P,d:ZN,c:POL},
  {n:'F2: Drzwi nad szezlongiem (517 × 1697), zawiasy od D2, 1 × TIP-ON 956A1004 na y 1125',layer:'Fronty',x:XS0+1.5,y:YC+1.5,z:ZN,w:XS1-XS0-3,h:YP-1.5-(YC+1.5),d:P,c:FR,o:0.55},

  /* ===== Pawlacz PW nad szezlongiem: 2160–2660 (4 mm pod H = 2664), front F3 517 × 500 ===== */
  {n:'PWB-1: Pawlacz: bok lewy',layer:'Ścianki boczne',x:XS0,y:YP,z:ODS,w:P,h:YT-YP,d:KD,c:BOK},
  {n:'PWB-2: Pawlacz: bok prawy',layer:'Ścianki boczne',x:XS1-P,y:YP,z:ODS,w:P,h:YT-YP,d:KD,c:BOK},
  {n:'PWD: Pawlacz: dno',layer:'Półki',x:XS0+P,y:YP,z:ODS,w:WB,h:P,d:KD,c:POL},
  {n:'PWW: Pawlacz: wieniec górny',layer:'Półki',x:XS0+P,y:YT-P,z:ODS,w:WB,h:P,d:KD,c:POL},
  {n:'PWT: Pawlacz: tył',layer:'Ścianki tylne',x:XS0+P,y:YP+P,z:ODS,w:WB,h:YT-YP-2*P,d:P,c:TYL,o:0.9},
  {n:'F3: Pawlacz (517 × 499,5), zawiasy od D2, TIP-ON 956.1004',layer:'Fronty',x:XS0+1.5,y:YP+1.5,z:ZK,w:XS1-XS0-3,h:YFT-YP-1.5,d:P,c:FR,o:0.55},

  /* ===== Szafa wysoka, część dolna SD (y = 2–2156, 4 mm luzu wsuwania pod SG = 2160):
     komora robota 0–620 z wysuwaną tacą (wyjazd 0–177 pod F4), półka szczelna SDP-1 (620–638),
     szuflady wewnętrzne S1+F7 (638–903) i S2+F8 (903–1095), półka SDP-2 (1095–1113), strefa kurtek 1113–2138 ===== */
  {n:'SDBL: Szafa dół: bok lewy (stoi na ślizgaczach 2 mm; kratka wentylacyjna 60 × 250 nad szezlongiem)',layer:'Ścianki boczne',x:XT0,y:Y0,z:ODS,w:P,h:YD-Y0,d:KD,c:BOK},
  {n:'SDBP: Szafa dół: bok prawy (przy pionie, stoi na ślizgaczach 2 mm)',layer:'Ścianki boczne',x:XT1-P,y:Y0,z:ODS,w:P,h:YD-Y0,d:KD,c:BOK},
  {n:'SDW: Szafa dół: wieniec górny',layer:'Półki',x:XT0+P,y:YD-P,z:ODS,w:WT,h:P,d:KD,c:POL},
  {n:'SDT: Szafa dół: tył (od 80 nad podłogą do wieńca SDW; dolna krawędź oklejona ABS)',layer:'Ścianki tylne',x:XT0+P,y:YSDT,z:ODS,w:WT,h:YD-P-YSDT,d:P,c:TYL,o:0.9},
  {n:'SDP-1: Szafa dół: półka stała szczelna nad komorą robota (620–638)',layer:'Półki',x:XT0+P,y:YKR,z:ODS+P,w:WT,h:P,d:KD-P,c:POL},
  {n:'SDP-2: Szafa dół: półka stała nad szufladami (1095–1113)',layer:'Półki',x:XT0+P,y:YPK-P,z:ODS+P,w:WT,h:P,d:KD-P,c:POL},
  {t:'cyl3',n:'Drążek na kurtki Ø25 (oś 2088, 50 pod wieńcem)',layer:'Wyposażenie',ax:'x',px:(XT0+XT1)/2,py:YD-P-50,pz:(ODS+P+ZK)/2,r:12.5,len:WT,c:0x9aa5ad},
  {n:'F4: Szafa dół: jedne drzwi (557 × 1981,5; prześwit 0–177 na wyjazd robota), 4 × Blum 155° zero-uskoku (cy 277, 1167, 1612.5, 2058.5), TIP-ON 956A1004',layer:'Fronty',x:XT0+1.5,y:YN,z:ZK,w:XT1-XT0-3,h:YP-1.5-YN,d:P,c:FR,o:0.55},
  /* Pełnoszerokościowe fronty wewnętrzne szuflad S1 i S2 (będące bezpośrednio przednią ścianką 3-ściennych skrzynek!) */
  {n:'F7: Front szuflady wewnętrznej dolnej S1 (518 × 223; bezpośrednia ścianka przednia, TIP-ON BLUMOTION + 22 mm szczeliny)',layer:'Fronty',x:XT0+P+3,y:YF7,z:ZK-COF,w:WT-6,h:HF7,d:P,c:FR,o:0.75},
  {n:'F8: Front szuflady wewnętrznej górnej S2 (518 × 186; bezpośrednia ścianka przednia, TIP-ON BLUMOTION + 22 mm szczeliny)',layer:'Fronty',x:XT0+P+3,y:YF8,z:ZK-COF,w:WT-6,h:HF8,d:P,c:FR,o:0.75},

  /* Osprzęt i prowadnice stałe komory robota (bez listew dystansowych szuflad — pełna szerokość WT = 524!) */
  {n:'Kratka wentylacyjna komory robota w SDBL ('+KR_W+' × '+KR_H+', nad szezlongiem; wycięcie ok. 225 × 48)',layer:'Osprzęt',x:XT0-2,y:KR_Y-KR_H/2,z:KR_Z-KR_W/2,w:P+4,h:KR_H,d:KR_W,c:0xd4d8dd},
  {n:'Gniazdko natynkowe 230V IP44 dla stacji (na SDT za stacją, zasilane z rozdzielnicy; klips pętli 90 cm na z 400)',layer:'Osprzęt',x:XT0+P+20,y:510,z:ODS+P,w:65,h:65,d:52,c:0xe58a2b},
  {t:'cyl3',n:'Przepust kablowy Ø12 z szafki NS do komory robota (y '+PRZ_Y+', z '+PRZ_Z+')',layer:'Osprzęt',ax:'x',px:XT0,py:PRZ_Y,pz:PRZ_Z,r:6,len:2*P+2,c:0x2b3034},
  {n:'Odbojnik TIP-ON 956A1004 + adapter 956A1201 drzwi F4 (na SDBL nad półką SDP-2, y 1125)',layer:'Osprzęt',x:XT0+P,y:1120,z:ZK-76,w:15,h:15,d:76,c:0x5a6068},
  {n:'Prowadnica kulkowa Amix DB/53 BLOK 600 (Lock-In/Out, 100 kg), lewa (stała szyna na SDBL, y 13–66)',layer:'Taca wysuwana',x:XT0+P,y:Y_PRZESWIT+KAT_G,z:ZT0,w:19.8,h:H53_H,d:600,c:0x5a6570},
  {n:'Prowadnica kulkowa Amix DB/53 BLOK 600 (Lock-In/Out, 100 kg), prawa (stała szyna na SDBP, y 13–66)',layer:'Taca wysuwana',x:XT1-P-19.8,y:Y_PRZESWIT+KAT_G,z:ZT0,w:19.8,h:H53_H,d:600,c:0x5a6570},

  /* ===== Szafa wysoka, część górna SG (2160–2660): bez półki ===== */
  {n:'SGB-1: Szafa góra: bok lewy',layer:'Ścianki boczne',x:XT0,y:YP,z:ODS,w:P,h:YT-YP,d:KD,c:BOK},
  {n:'SGB-2: Szafa góra: bok prawy (przy pionie)',layer:'Ścianki boczne',x:XT1-P,y:YP,z:ODS,w:P,h:YT-YP,d:KD,c:BOK},
  {n:'SGD: Szafa góra: dno',layer:'Półki',x:XT0+P,y:YP,z:ODS,w:WT,h:P,d:KD,c:POL},
  {n:'SGW: Szafa góra: wieniec górny',layer:'Półki',x:XT0+P,y:YT-P,z:ODS,w:WT,h:P,d:KD,c:POL},
  {n:'SGT: Szafa góra: tył',layer:'Ścianki tylne',x:XT0+P,y:YP+P,z:ODS,w:WT,h:YT-YP-2*P,d:P,c:TYL,o:0.9},
  {n:'F5: Szafa góra (557 × 499,5), zawiasy po prawej, TIP-ON 956.1004',layer:'Fronty',x:XT0+1.5,y:YP+1.5,z:ZK,w:XT1-XT0-3,h:YFT-YP-1.5,d:P,c:FR,o:0.55},

  /* ===== Zaślepka na czole pionu F6: przyklejona w pionie (2661), otwory pod domofon i dystans włącznika ===== */
  {n:'F6: Zaślepka na czole pionu (424,5 × 2661), klejona w pionie, bez zawiasów',layer:'Fronty',x:XZ0,y:0,z:ZK,w:XZ1-XZ0,h:YFT,d:P,c:FR,o:0.55},
  {t:'cyl',n:'Otwór Ø60 na kabel domofonu w zaślepce (DF1, DF2)',layer:'Otwory w zaślepce',cx:XO+A+DF1,cy:DF2,z:ZK-0.5,r:DF3,len:P+1,c:0x15181b},
  {t:'cyl',n:'Otwór Ø68 pod pierścień dystansowy Simet PD60×30 włącznika w zaślepce (WL1, WL2)',layer:'Otwory w zaślepce',cx:XO+A+WL1,cy:WL2,z:ZK-0.5,r:34,len:P+1,c:0x15181b},
  {n:'Domofon na zaślepce (DF4, DF5; 125 × 165 założone)',layer:'Osprzęt',x:XO+A+DF4,y:DF5,z:ZF,w:125,h:165,d:25,c:0xf4f4f4},
  {n:'Włącznik światła na zaślepce (WL1, WL2; ramka ok. 82)',layer:'Osprzęt',x:XO+A+WL1-41,y:WL2-41,z:ZF,w:82,h:82,d:12,c:0xc8a46a}
];

/* Taca i stacja w pozycji zadokowanej oraz w wariancie wysuniętym (+600 mm na przedpokój) */
ITEMS=ITEMS
  .concat(tacaIStacja(0,'Taca wysuwana','Robot i stacja',false))
  .concat(tacaIStacja(WYSUW,'Taca wysunięta (serwis)','Taca wysunięta (serwis)',true));

/* Skrzynki szuflad: szezlong SS (4-ścienna za frontem laserowym F1); szafa: 3-ścienne S1 (638–885) i S2 (885–1095) z bezpośrednimi frontami F7/F8 */
ITEMS=ITEMS
  .concat(skrzynka('SS','Szuflada szezlonga',XS0+P,WB,YN+P,HSK_SS,0,false))
  .concat(skrzynka('S1','Szafa: szuflada wewnętrzna 1 (dolna)',XT0+P,WT,YS1,HSK1,COF,true))
  .concat(skrzynka('S2','Szafa: szuflada wewnętrzna 2 (górna)',XT0+P,WT,YS2,HSK2,COF,true));

/* Zawiasy: F2, F3, F5 -> Blum 70T3590.TL (110°); F4 -> Blum 70T7590.TL (155° zero-uskoku + ogr. 110°), 2. zawias na y = 1167 nad SDP-2! */
ITEMS=ITEMS
  .concat(zawiasyN('nad szezlongiem',XS0+1.5,YC+1.5,XS1-XS0-3,YP-1.5-(YC+1.5),'lewa',4,ZN))
  .concat(zawiasyN('pawlacz',XS0+1.5,YP+1.5,XS1-XS0-3,YFT-YP-1.5,'lewa',2,ZK))
  .concat(zawiasyY('szafa dół',XT0+1.5,XT1-XT0-3,[277,1167,1612.5,2058.5],'prawa',ZK))
  .concat(zawiasyN('szafa góra',XT0+1.5,YP+1.5,XT1-XT0-3,YFT-YP-1.5,'prawa',2,ZK));

return {
  title:'Przedpokój 3D',
  room:{W:W,D:DD,H:H},
  wallThickness:100,
  openings:[
    {wall:'tyl',pos:XO-DR1-2*DR5,w:DR1+2*DR5,y:0,h:DR2+DR5},   /* D2 (łazienka), w świetle ok. skrzydło + szczeliny */
    {wall:'prawa',pos:B+OC,w:DMW,y:0,h:DMH}                  /* DM1 (wejście), wymiar w świetle założony */
  ],
  views:{iso:[3.9,2.7,4.3],front:[1.5,1.4,5.0],top:[1.5,5.8,1.1],left:[-3.2,1.5,1.0]},
  conceptLayers:[],
  hiddenLayers:[],
  fixedLayers:['Pion','Osprzęt','Robot i stacja','Taca wysuwana'],
  boardLayers:['Półki','Ścianki boczne','Ścianki tylne','Fronty','Skrzynki szuflad'],
  boardColor:{hex:0xeeece5,label:'fronty na razie białe (kolor do decyzji)'},
  variants:[{
    id:'variantWysuw',
    label:'Wysuń tacę ze stacją (+600 mm do obsługi wody; ukrywa F4)',
    layer:'Taca wysunięta (serwis)',
    apply:function(on,h){
      function inF4(it){if(it.layer!=='Zawiasy'||!it.w)return false;var cx=it.x+it.w/2,cy=it.y+it.h/2;return cx>=XT0+1.5&&cx<=XT1-1.5&&cy>=YN&&cy<=YP-1.5;}
      h.pick.forEach(function(m){var it=m.userData.info;
        if((it.layer==='Fronty'&&/^F4:/.test(it.n))||inF4(it)){m.visible=on?false:h.layerOn(it.layer);}
        if(it.layer==='Robot i stacja'){m.visible=on?false:h.layerOn(it.layer);}
        if(it.layer==='Taca wysuwana'&&!/stała szyna/.test(it.n)){m.visible=on?false:h.layerOn(it.layer);}
      });
      (h.layers['Numeracja frontów']||[]).forEach(function(sp){var it=sp.userData.item;
        if(it&&/^F4:/.test(it.n))sp.visible=on?false:h.layerOn('Numeracja frontów');});
      h.variantItems.forEach(function(m){m.visible=on;});
    }
  }],
  items:ITEMS
};
})();
