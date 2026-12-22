# Arculati irány – győri családi bölcsőde

*Munkaanyag, 2026-12-15. A honlap prototípusa (`honlap/index.html`) ezt az irányt használja.*

## Alapelv

**Barátságos, de nem gyerekes; megbízható, de nem intézményi.** A honlapot a szülő olvassa, nem a gyerek. Ezért a „gyerekes” jelek közül (szivárvány, sok szín, buborékbetű, rajzfigurák) egyiket sem használjuk. Helyettük: meleg, nyugodt színek, egy jellegzetes, letisztult illusztráció (ház kerttel, két világos ablak = két csoport), és sok levegő.

## Színek

| Szerep | Világos mód | Sötét mód | Használat |
|---|---|---|---|
| Alap (háttér) | `#ffffff` fehér | `#10232a` | oldal háttere |
| Fő szín – „barack” | `#ffd9c2` | `#1b3a44` | nagy színes sávok (hero, kiemelt szakaszok) |
| Kísérő – „mély folyó” | `#0f4c5c` | `#9fd3dc` | címek, logó, lábléc háttér (világos módban) |
| Kiemelő – „paradicsom” | `#e4572e` | `#ff7a52` | fő gomb (Előjelentkezés), fontos jelölések; csak kevés helyen |
| Szöveg | `#1d2a30` | `#eef4f5` | törzsszöveg |
| Halvány szöveg | `#55656c` | `#a9bcc1` | segédszöveg, űrlapsúgó |

A „mély folyó” Győr folyóira utal (Duna, Rába, Rábca), finoman, külön magyarázat nélkül. A barack meleg, otthonos, de nem rózsaszín vagy babakék, így nem „lányos” vagy „fiús”.

Kontraszt: a szöveg mindkét módban legalább 4,5:1. A kiemelő színen fehér szöveg csak 16 px fölött, félkövéren.

## Tipográfia

- **Címek (első változat, lásd a végleges finomítást lent):** Lexend 600 (Google Fonts, latin-ext, ő/ű betűkkel). Kerek, jól olvasható, barátságos, de felnőttes.
- **Törzsszöveg:** Nunito Sans 400/700. Puha, mobilon is jól olvasható.
- Méretek: cím 32–52 px (fluid), alcím 22–26 px, törzs 17 px, segédszöveg legalább 14 px. Sorhossz legfeljebb ~70 karakter.
- Nagybetűs, ritkított feliratokat nem használunk.

## Képi világ

- **Illusztráció:** egy egyszerű, sík, vektoros ház kerttel, két világos ablakkal (a két csoport), fával, kerítéssel. Ez a hero kép és a logó alapja is lehet.
- **Fotók (később):** valódi, természetes fényű fotók a csoportszobáról, a kertről, a nevelőkről. Arc nélküli gyerekfotók (kéz, hát, játék közben), vagy csak szülői hozzájárulással. Stock fotó helyett inkább kevesebb, de valódi kép.
- **A prototípusban:** a fotók helyén felirattal ellátott helykitöltő keret van („Fotó helye: csoportszoba”).
- **Ikonok:** vékony vonalas, egyszínű (mély folyó szín). Emoji nincs.

## Komponensek

- **Gomb:** lekerekített (12 px), legalább 48 px magas. Fő gomb: paradicsom háttér, fehér szöveg. Másodlagos: körvonalas, mély folyó szín.
- **Kártyák:** keret nélkül, halvány barack vagy fehér háttér, 16 px lekerekítés.
- **Űrlapmezők:** 16 px betű (iOS ne nagyítson), 48 px magas, jól látható fókusz.
- **Navigáció:** mobilon vízszintesen görgethető linksor a fejléc alatt, nem hamburger menü.

## Modern, high-tech irány (2026-12-15)

A felhasználó kérésére a honlap modernebb, látványosabb lett, a színek és betűk változatlanok:
- **Sötét kékeszöld (#0b2f38) hero, fejléc és lábléc**, barack fényudvarral és finom pontrácsos textúrával. A világos szakaszok fehérek és halvány barackok.
- **Telefonos mockup** a heróban: a napi visszajelzés mintája (kitalált adatokkal, jelölve). A felhasználó döntése szerint lesz szülői app; a mockupot a kiválasztott app valódi képernyőjére kell cserélni.
- **Bento-rács** a fő érvekhez, a két csoport 8–8 helyének pöttyös ábrájával.
- **Élő napirend:** a mostani időpont szerint kiemeli, mi történne a csoportban (hétköznap 7 és 17 óra között).
- **Interaktív beszoktatás:** fülek, folyamatjelző sáv, az első 10 munkanap naptára.
- **Kereshető GYIK** és **háromlépéses előjelentkezés** folyamatjelzővel.
- A mozgás finom (lebegő telefon, beúszó üzenetek), `prefers-reduced-motion` esetén kikapcsol.

## Végleges arculati finomítás (2026-12-15)

A cél: a honlap és az arculat úgy hasson, mint egy designstúdió munkája.
- **Tipográfia:** címek **Fraunces** (karakteres, szerkesztőségi hangulatú serif, dőlt kiemeléssel), szöveg **Figtree**. A Lexend és a Nunito Sans helyett.
- **Logó:** kisbetűs „babszem” szóvédjegy Fraunces betűvel, előtte barack bab zöld hajtással. A bab-forma a visszatérő arculati elem (pl. a hero mögött).
- **Illusztrációk:** egységes, sík stílusú saját illusztrációk (két ház 8–8 gyerekkel, naptár, app, csoportszoba, kert, alvósarok, étkezés, portré-helyőrzők) a fotók helyén, amíg nincsenek valódi fotók.
- **Kivett elemek:** pöttyös szakaszcímkék, fénypacák és pontrács, szaggatott fotókeretek, bento-rács; helyettük váltakozó kép–szöveg sorok, vékony elválasztó vonalak, nagy szerkesztőségi idézet.
- **Gombok:** teljesen lekerekített (pill) formák; a fő gomb paradicsom (#ff6a3d).
- **Megosztható változat:** `honlap/site/index.html` – önálló HTML-fájl teljes fejléccel (leírás, Open Graph, favicon), bármely statikus tárhelyre feltölthető.

## Gyerekközpontú prémium irány (2026-12-15, aktuális)

A felhasználó kérése: látványosabb, modern és minőségi, de gyerekközpontú; azt a benyomást keltse, hogy a gyerekek fejlődésére tudatosan, magas színvonalon figyelő bölcsődéről van szó. **A „régóta működő” benyomást csak kidolgozottsággal és szakmai tartalommal keltjük, valótlan állítással nem** (nincs alapítási év, kitalált vélemény, díj).
- **Világos, napfényes alap:** fehér fejléc, ég–barack átmenetes hero, napsárga (#ffc85c), menta, barack és égkék szakaszok, hullámos szakaszhatárok. A sötét kékeszöld csak a ritmust adó szakaszokban (alapelvek, beszoktatás, előjelentkezés, lábléc).
- **Mesekönyv-minőségű hero-illusztráció:** félbevágott ház két csoportszobával (mesélő nevelő, játszó és festő gyerekek), kert hintával (finoman leng), homokozó, felhők; lebegő „sziget”.
- **Új tartalom:** hat fejlődési terület („Amiben később segít” sorral), öt szakmai alapelv (saját kisgyermeknevelő, gondozás mint nevelés, szabad játék és mozgás, fejlődési napló, kapcsolat a családdal), bizalmi sáv.
- **Logó:** barack-narancs bab zöld hajtással, kisbetűs „babszem” Fraunces felirat.

## Rajzolt, mozgó illusztrációk (2026-12-15, aktuális)

- **Rajzolt hatás:** közös SVG-szűrő (enyhe remegés, „kézzel húzott” kontúr), tusszerű körvonal (#2b3a40) minden formán, satírozott árnyék, pöttyös tapéta- és cserépminta, papírszemcse.
- **Nyitókép:** cseréptető, téglakémény, kerek padlásablak a bab-logóval; bal szobában függöny, könyvespolc, gyermekrajzok, mesét olvasó kisgyermeknevelő két kisgyermekkel, kockatorony, cserepes növény; jobb szobában festőállvány, kis asztal festő kisgyermekekkel, zsírkrétás poharak, mobildísz, futónövény; a kertben gyümölcsfa madárodúval, hinta, homokozó vödörrel és lapáttal, kerítés, virágok, fűcsomók, kőlapos ösvény; a háttérben távoli dombok és torony.
- **Mozgás:** forgó napsugarak, úszó felhők, repülő madarak, két pillangó, kéményfüst, lengő hinta és mobildísz, integető kisgyermek, pislogó szemek, lebegő szívek, „zzz” a pihenősaroknál, lebegő rajzolt díszek (csillag, szív, levél, csiga, bab) a szakaszokban, rugalmas ikonmozgás és kártyaemelés egérrel. `prefers-reduced-motion` esetén minden animáció kikapcsol.

## Végleges irány: „Babszem, ami kicsírázik” (2026-12-21)

**Indok:** a korábbi Fraunces + barack/terrakotta + krém, az egyszavas dőlt kiemelések, a pöttyös címkék és a sok egyforma kártya a generált oldalak tipikus jegyei voltak, a sok szétszórt animáció pedig zajos. Az új irány egyetlen erős ötletre épül, minden más csendes.

**Központi elem:** a nyitóképen egy nagy tarkabab kicsírázik (a hajtás vonalként megrajzolódik, a levelek kibomlanak, a nap felkel) – ez az egyetlen betöltéskori animáció, és akkor indul, amikor a kép láthatóvá válik. Széles képernyőn (≥1240 px) a hajtás vékony indaként görgetés közben végignő a bal margón, szakaszonként egy-egy levéllel. Minden más mozgás csak a látogató műveletére válaszol (fülek, GYIK, űrlap).

| Szerep | Érték |
|---|---|
| Papír | `#FFFFFF` (sötét: `#0E1D17`) |
| Borsóköd (szakaszok) | `#EEF5E9` (sötét: `#13271E`) |
| Erdőzöld tinta, sötét sávok | `#17352B` |
| Babzöld (hajtás, ikonok, fókusz) | `#4E9A57` |
| Napsárga (fő gomb, sötét felirattal) | `#F6C343` |
| Tarkabab-rózsa (bab, meleg pontok) | `#EFA3B0` |
| Égkék (csak illusztráció) | `#9CC9E8` |

- **Betűk:** címek **Gabarito** 700–800, szűk betűköz; szöveg **Figtree** 18 px. Mindkettő tartalmazza az ő/ű betűket (latin-ext).
- **Logó:** kisbetűs „babszem” Gabarito 800, előtte rózsaszín bab babzöld hajtással.
- **Szerkezet:** balra zárt, levegős; nyitott listák és vonalak kártyarács helyett; számozás csak valódi sorrendnél (beszoktatás, napirend, előjelentkezés lépései); nincs egyszavas kiemelés, nincs díszítő címke.
- **Illusztrációk:** letisztult, kevés színű vektorrajzok (bab, ház két csoportszobával, a csapatnál a bab három növekedési szakasza a fotók helyén).
- **Minőségi alap:** sötét mód, látható billentyűzetfókusz, nyílbillentyűs fülek, csökkentett mozgás tiszteletben tartása; telefonon, tableten, asztali gépen ellenőrizve.
- A szülői app prototípusa (`app.html`) még a korábbi színeket használja; az app saját sessionben készül.

### Bővítés: kommunikáció és látványosabb oldal (2026-12-22)

- **Nyitókép:** teljes szélességű égbolt–domb háttér (rétegzett zöld dombok, fák), a kicsírázó bab körül négy lebegő szülő–nevelő üzenetkártya, amelyek a csírázás után sorban felbukkannak.
- **Mozgó értéksáv** az erdőzöld sávban (egérrel megáll, csökkentett mozgásnál áll).
- **Új kommunikációs szakasz:** idézetkártya, egy napot végigkövető beszélgetés (szülő és kisgyermeknevelő két oldalon, középen időpont és csatorna: személyesen / appban), amely láthatóvá váláskor üzenetenként jelenik meg; négy kapcsolattartási forma; szülői app.
- **Fejlődési területek:** színes csempék (rózsa, ég, nap, borsó árnyalatok) nagy ikonokkal.
- **Napirend:** napív, a nap az aktuális időpontnak megfelelő helyen; zárva tartáskor hold.
- **Beszoktatás:** illusztráció, amelyben lépésenként a szülő távolodik, a kisgyermeknevelő belép.

## Kézzel rajzolt mesekönyv (2026-12-22, AKTUÁLIS – felülírja a fenti irányokat)

**Indok:** a lapos vektorrajzok egyszerűnek, a sima, gyurmaszerű 3D-s képek gépinek hatottak. Az oldal most úgy néz ki, mint egy akvarellel és színes ceruzával rajzolt képeskönyv.

- **Központi kép:** kert, amelyben egy óriási tarkabab hajtásán kis ház áll; kisgyermekek hintáznak, kockáznak, a kisgyermeknevelővel öntözik a babot. Betöltéskor a babszemből kb. tíz másodperc alatt, egyetlen folyamatos mozdulattal nő ki a növény: a ceruzavonal fut elöl, az akvarell követi, a levelek összehajtva indulnak és lassan nyílnak ki, a ház vázlatból festődik ki; utána a kert finoman mozog (papírkivágásos mesefilm: minden figura egyszer rajzolódik meg, és a kész rajzok mozognak, ezért a vonalak nem remegnek; a figurák a `kepek/figurak.webp` lapon vannak). Az előjelentkezésnél ugyanez a kert este látható. A honlap a készülék sötét módjától függetlenül mindig világos (felhasználói döntés alapján).
- **Rajzstílus:** egyenetlen akvarellfolt, a szélén összegyűlő festékkel; formát követő ceruzasatír; változó vastagságú, néhol duplán húzott ceruzavonal; a szín és a vonal szándékosan nem fedi pontosan egymást; papírszemcse. A ruhák csíkosak, pöttyösek, a levelek erezettek.
- **Képek (`honlap/kepek/`):** nyitókép nappal és este, hat fejlődési terület, kommunikáció, növekedés, babaház-metszet, a beszoktatás négy jelenete, három nevelőalak a fotók helyén, akvarellfoltok a kártyák mögé, papírszemcse. Saját készítésűek, nem képügynökségi anyagok.
- **Felületek:** krémszínű papír (`#FDF8EE`), zsályás szakaszháttér (`#F1F1DD`), kártyák helyett akvarellfoltok és kézzel húzott keretek.
- **Betűk:** címek **Grandstander** (kézírásos hatású, ő/ű betűkkel), szöveg **Figtree**.
- **Változatlan színek:** erdőzöld `#17352B`, babzöld `#4E9A57`, napsárga `#F6C343`, tarkabab-rózsa `#EFA3B0`.
- **Mozgás:** a nyitókép megállítható gombbal; csökkentett mozgásnál állókép; a képek láthatóvá váláskor rugalmasan a helyükre érkeznek.
- **Kerülendő:** mérgező növény vagy gomba, létra tetején vagy este egyedül lévő gyermek ábrázolása.

## Névötletek

Szempontok: rövid, kimondható, könnyen megjegyezhető; nem gyerekes; nem ütközik a győri és környékbeli bölcsődék nevével; jól hangzik „…Családi Bölcsőde” formában; elérhető domain legyen.

**Győrben és környékén már használt nevek** (a kutatás alapján, `research_notes/Győri bölcsődepiac kutatás/`, `reports/Győri nem önkormányzati bölcsődék és fenntartóik.md`): Égig Érő Fa (Nefelejcs, „Andi Nana”), Kölyökvár (Törpike, Csiperke), Kölyökcentrum, Szülők Háza (Csupaszív, Csupaszín, Szívünk Melege), Mesélő Jelek, Lila Pillangó, Tündérmese, Tündérvilág, Pöttömfalva, Labdarózsa, Kiscsillag, Kacagó Lurkók, Csemete-kert, Mackó Kuckó, Tábita (Babóca, Bogyó, Napocska), Bodza, Tündérkert, Napraforgó, Nyuszi, Csiribiri, Csigabiga. A javaslatok ezért kerülik a *tündér, kölyök, mackó, csillag, kert*, illetve a virág- és állatneveket.

| # | Név | Miért | Megjegyzés |
|---|---|---|---|
| 1 | **Kishajó Családi Bölcsőde** | Győr a folyók városa; a hajó biztonságot és közös utat jelent | első munkanév, elvetve |
| 2 | **Mákszem Családi Bölcsőde** | „kicsi, mint a mákszem”; magyaros, meleg, nem becézgető | |
| 3 | **Fészek Családi Bölcsőde** | otthon, biztonság, kis közösség | máshol az országban lehet hasonló nevű intézmény |
| 4 | **Kavics Családi Bölcsőde** | egyszerű, természetes, a folyópartra utal | |
| 5 | **Apró Lépések Családi Bölcsőde** | az első lépések, a fokozatos beszoktatás | hosszabb, de beszédes |

**Az ütközésvizsgálat korlátja:** csak a győri és agglomerációs nyilvántartási adatokkal vetettem össze. A végső döntés előtt ellenőrizni kell: a SZÁP országos szolgáltatói nyilvántartást, a cégnévütközést (e-cegjegyzek.hu), a védjegyeket (SZTNH, e-kutatás), a .hu domain elérhetőségét, valamint a Facebook- és Instagram-nevet.

### Második kör és rövidlista (2026-12-15)

A felhasználó az első ötöt elvetette, és tíz újabbat kért: Kis Kikötő, Két Ablak, Lámpás, Zugoly, Gombolyag, Papírhajó, Hinta, Babszem, Kerekecske, Bukfenc. (A Ringató és a Bóbita szándékosan kimaradt: az egyik ismert országos márka, a másik nagyon gyakori bölcsőde- és óvodanév.)

**Rövidlista:** Babszem, Gombolyag, Bukfenc. Logó- és fejlécvázlat: `honlap/nevek.html`.

| Név | Logóötlet | Szlogenötlet | Fő kockázat |
|---|---|---|---|
| Babszem | sötét bab zöld hajtással | „Kicsi csoport, nagy figyelem.” | hangzásban közel a Babóca (Rábapatona) névhez |
| Gombolyag | fonalgombolyag kifutó szállal | „Ahol minden szál összefut.” | hosszabb, három szótag |
| Bukfenc | gördülő ív labdával | „Bátor kis lépések, minden nap.” | mozgásközpontú, torna- és játszóházak is használják |

## Nyitott döntések

- ~~Végső név~~ **Eldöntve (2026-12-15): Babszem Családi Bölcsőde.** A honlap és a logóvázlat ezt használja. Még ellenőrizni: országos SZÁP-nyilvántartás, cégnév, védjegy (SZTNH), .hu domain, Facebook/Instagram-név.
- Logó: a babvázlat (sötét bab zöld hajtással) grafikusi finomítása.
