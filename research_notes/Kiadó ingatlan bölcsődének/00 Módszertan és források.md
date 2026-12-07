# Módszertan és források – kiadó ingatlan családi bölcsődének

Gyűjtés dátuma: **2026. december 7.** Kapcsolatfelvétel, regisztráció, űrlapkitöltés nem történt. A hirdetők nevét és telefonszámát szándékosan nem rögzítettük, csak a hirdetés linkjét és az iroda által adott hivatkozási számot (ha van).

## Mi volt elérhető automatikusan

| Forrás | Eredmény | Hogyan használtuk |
|---|---|---|
| ingatlan.com (és angol tükre, realestatehungary.hu) | **403 – letiltja** az automatikus lekérést (curl és külön lekérő ügynök is) | Keresőkivonatokból és aggregátorokon (Albifigyelő) keresztül azonosított hirdetések: ingatlan.com/35668501, /35671038, /35678969; a révfalui listaoldal kivonata (Damjanich u. 155 m², 234 m² és 280 m² nagytelkes házak) |
| jofogas.hu | 429/202 – letiltja | Csak keresőkivonat (ménfőcsanaki 200 m²-es ház, régi) |
| ingatlannet.hu, ingatlanbazar.hu (lista), duna.house, cdc.hu, gyorilakasok.hu, maxapro.hu | 403/404 | Keresőkivonatok; az ingatlanbazar egyedi hirdetésoldal elérhető volt |
| **waa2.hu** (aggregátor: ingatlan.com, jófogás, irodák stb. hirdetéseit gyűjti) | Elérhető | Fő forrás. Városrészenként (Ménfőcsanak, Révfalu, Bácsa, Kisbácsa, Sárás, Pinnyéd) az összes kiadó találat, 80–900 m² közötti házak és nem lakóingatlanok teljes leírása. A képek URL-jében lévő dátum (ÉÉ-HH-NN) a feltöltés napját mutatja, ezt használtuk a hirdetés korának becslésére. |
| **albifigyelo.hu** (aggregátor, utolsó ~30 nap) | Elérhető | Feladási dátum és **eredeti forráslink** (ingatlan.com-azonosító, otthontérkép-, ingatlanbazar-, koltozzbe-link). Győr teljes kiadó kínálata (16 oldal) átnézve. |
| ingatlantajolo.hu / otthonterkep.hu (azonos adatbázis) | Elérhető | Adatlapok (fűtés, állapot, típus, teljes leírás) |
| megveszlak.hu | Elérhető | Győri kiadó házak és városrészenként ház/iroda/üzlethelyiség/intézmény keresés; adatlapok |
| oc.hu (Otthon Centrum) | Elérhető | Győrben 0 kiadó ház, 4 üzleti ingatlan (egyik sem a célkörzetekben) |
| koltozzbe.hu, ingatlanok.hu | Részben | Bácsai 85 m²-es házrész megerősítése |
| Facebook | Nem néztük | Nyilvánosan, bejelentkezés nélkül nem kereshető érdemben |

## Korlátok
- Az ingatlan.com a legnagyobb portál; az ott lévő, de aggregátorba nem került hirdetéseket (pl. a 234 m²-es és 280 m²-es révfalui nagytelkes házak) csak keresőkivonatból ismerjük: azonosító, utca és dátum nélkül. **Ezeket kézzel, böngészőben érdemes ellenőrizni.**
- A „feladási dátum” aggregátoronként eltér (waa2 képfeltöltés, Albifigyelő feladás); több hirdetés hónapok óta újra és újra felkerül (pl. ménfőcsanaki 116 m²-es ház szeptember–november között 5 példányban).
- A szintek, fürdőszobák, kertméret sokszor hiányzik a hirdetésből – a táblázatban „?” jelöli.
- A bérleti díjnál üzleti ingatlanoknál az ÁFA (27%) gyakran külön jön; ahol a hirdetés nem írja, „ÁFA?” jelölést tettünk.
- Szitásdomb nem szerepelt a megadott körzetek között, de Révfalu és Kisbácsa között fekszik, és két releváns hirdetés ott volt, ezért **külön jelölve** felvettük.

## Értékelési szempontok (1–5 pont)
5 = egyszintes vagy nagy földszintű ház, ≥200 m² bekeríthető kert, 2 fürdő vagy szeparálható rész, üzleti használat valószínű – 4 egységig bővíthető; 4 = 3 egység reális; 3 = 2–3 egység, jelentős kérdőjelekkel; 2 = legfeljebb 2 egység vagy lényeges hiány; 1 = nem alkalmas.

Egységszám-becslés: csoportszoba ≥3 m²/gyerek (5 gyereknél ≥15 m², gyakorlatban 18–25 m² pihenéssel), emeleten legfeljebb 1 egység (5 gyerek, 2 felnőtt), legfeljebb 3 egység közös konyhával/fürdővel, a 4. egységhez külön konyha + fürdő. Kert: 10 m²/gyerek → 2 egység 100 m², 3 egység 150 m², 4 egység 200 m².

## Kiegészítés – mélykutatás (2026. dec. 7., második kör)
A felhasználó kérésére újra átnéztük az ingatlan.com, az ingatlanbazar és a Jófogás kínálatát. A headless böngészős lekérést a munkakörnyezet engedélyezési szabálya letiltotta, ezért a portálok bot-védelmét nem kerültük meg. A módszer és az eredmény: `Mélykutatás - ingatlan.com, ingatlanbazar, Jófogás.md`.
