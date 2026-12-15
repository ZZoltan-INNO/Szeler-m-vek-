# Babszem szülői app – műszaki terv (MVP)

*Munkaanyag, 2026-12-15. **Döntés (felhasználó, 2026-12-15): legyen Android- és iPhone-verzió is**, azaz az app a Google Play-ben és az App Store-ban is megjelenik. Alapja: `honlap/app-mvp.md` (funkciók), `honlap/app.html` (UX-prototípus), `honlap/DESIGN.md` (arculat). A **⚑** jelű pontokban a fenntartónak kell döntenie, ezeket még nem tekintem eldöntöttnek.*

**Tesztváltozat (2026-12-15):** a `demo/` mappában kitalált adatokkal kipróbálható app van, szerver nélkül: Androidra telepíthető APK és böngészős változat iPhone-ra. Leírás: `demo/README.md`.

## 1. Architektúra röviden

```
 Szülő: iPhone-app (App Store) ───┐
 Szülő: Android-app (Google Play) ┤                       ┌─ Postgres (EU) + sorszintű jogosultság (RLS)
 Nevelői tablet (app vagy web) ───┼─ HTTPS ─ API/Auth ────┼─ Auth: e-mailes kód/link, jelszó + TOTP
 Vezetői nézet (böngésző) ────────┘   (EU-régió)          ├─ Ütemezett feladatok: törlés, napi összesítő
                                                          └─ Push: APNs (Apple) + FCM (Google); EU-s e-mail
```

- **Egy kódbázis, három kimenet:** ugyanaz a TypeScript-frontend fut iPhone-appként, Android-appként és böngészőben (webapp). Javaslat: webes keretrendszer (React vagy Svelte) + **Capacitor**, amely a webes kódot natív iOS- és Android-appba csomagolja, és natív funkciókat ad hozzá (push, Face ID / ujjlenyomat, biztonságos tároló). A vezetői nézet asztali böngészőben is megy, a nevelői tableten pedig ugyanaz az app fut (⚑ Android- vagy iPad-tablet).
- **Arculat:** a `DESIGN.md` szerint (Fraunces + Figtree, kékeszöld/barack/paradicsom, világos és sötét mód), appikon a bab-logóból.
- **Backend:** menedzselt Postgres EU-s régióban, a jogosultságot az adatbázis érvényesíti (RLS), nem csak a kliens. Szerveroldali logika csak ott, ahol kell: push küldése, törlési és megőrzési feladatok, meghívók.
- **Offline-tűrés a tableten:** a nevelői rögzítés helyben (IndexedDB) sorba áll, és a kapcsolat visszatérésekor szinkronizálódik. A bölcsődei Wi-Fi kiesése ne akassza meg a munkát.
- **Tárhely:** minden személyes adat (adatbázis, mentések, naplók) EU-s adatközpontban. A statikus frontendfájlok nem tartalmaznak személyes adatot, de a hozzáférési naplók (IP-cím) miatt ezek is EU-s tárhelyre kerüljenek.

## 2. Adatmodell (MVP)

Csak az van benne, ami a napi visszajelzéshez kell. Nincs benne: lakcím, TAJ, születési hely, egészségügyi adat, fotó.

| Tábla | Fő mezők | Megjegyzés |
|---|---|---|
| `group` (csoport) | id, név | 2 rekord |
| `child` (gyerek) | id, utónév, becenév (opc.), group_id, születési hónap (opc.), aktív-tól, aktív-ig | vezetéknév sem kell az apphoz; a születési hónap csak az életkor-kijelzéshez |
| `person` (felhasználó) | id, megjelenített név, e-mail, szerep (`parent` / `staff` / `lead`), aktív | a jelszó és a TOTP-titok az auth-rendszerben, nem itt |
| `guardian` (szülő–gyerek) | person_id, child_id, kapcsolat (opc.) | egy gyereknek több szülője lehet; ebből jön, mit lát a szülő |
| `staff_group` (nevelő–csoport) | person_id, group_id | a helyettes mindkét csoporthoz tartozik |
| `entry` (bejegyzés) | id, child_id, típus (`arrive`, `leave`, `meal`, `sleep_start`, `sleep_end`, `diaper`, `mood`, `note`), időpont, érték (pl. étkezés + mennyiség 0–4, hangulat), szöveg (max. ~300 karakter), rögzítette, létrehozva, módosítva, törölve | egy koppintás több gyerekre = több sor, közös `batch_id`-vel |
| `message` (üzenet) | id, child_id, küldő, szöveg, elküldve, olvasva | gyerekenkénti szál: a szülő(k) és a gyerek csoportjának nevelői látják |
| `absence` (hiányzás) | id, child_id, nap(ok), megjegyzés (opc.), bejelentette, létrehozva | ok megadása nem kötelező; a felületen figyelmeztetés: egészségügyi adatot ne írjon ide |
| `push_subscription` | person_id, végpont, kulcsok, eszköz címke | Web Push feliratkozás eszközönként |
| `audit_log` | időpont, ki, művelet, tábla, rekord-id, eltérés röviden | csak hozzáfűzés; lásd 6. pont |

**Egészségügyi adat:** az MVP-ben nincs rá mező. Ha később mégis kell (allergia, gyógyszer), külön táblába kerül, csak a vezető és a csoport nevelői olvashatják, minden olvasás naplózott, és külön DPIA-pontot kap. ⚑

## 3. Szerepkörök és jogosultságok

| Szerep | Olvas | Ír |
|---|---|---|
| **Szülő** | a saját gyereke(i) bejegyzései, üzenetszála, hiányzásai | üzenet a saját gyereke szálába; hiányzás bejelentése; saját push-beállítás |
| **Nevelő** | a saját csoportja(i) gyerekei, bejegyzései, üzenetei, hiányzásai | bejegyzés a saját csoportja gyerekeinek; a saját bejegyzését aznap javíthatja vagy törölheti (naplózva); üzenet |
| **Vezető** | minden | gyerek, szülő, nevelő felvétele, inaktiválása, törlése; hozzáférések; export; javítás bármely bejegyzésben (naplózva) |

- Az ellenőrzés az adatbázis szintjén (RLS-szabályok) történik, ezekhez automatikus tesztek készülnek („Lili szülője nem látja Bence bejegyzését”, „az 1. csoport nevelője nem ír a 2. csoportba”).
- A gyerek távozásakor (`aktív-ig`) a szülő még a megőrzési idő végéig olvashatja a korábbi napokat, új bejegyzés nem jöhet.

## 4. Bejelentkezés

- **Szülő:** jelszó nélküli belépés e-mailben: a levélben egy 6 jegyű kód **és** egy belépési link is van. Natív appban a kód a megbízhatóbb (a link csak akkor nyitja meg az appot, ha az univerzális/app-linkek jól be vannak állítva, és a levelezőprogram nem nyitja meg a saját böngészőjében); a link a böngészős használathoz marad. A vezető meghívót küld a szerződéskötéskor megadott e-mail-címre. A munkamenet a telefonon hosszú életű (pl. 90 nap), az app Face ID-val / ujjlenyomattal zárható, és a vezető bármikor visszavonhatja. A kódok és linkek egyszer használhatók, 15 percig érvényesek.
- **Személyzet (nevelő, vezető):** jelszó + kétlépcsős azonosítás (TOTP-alkalmazás, pl. Google/Microsoft Authenticator). A vezető fiókjánál a kétlépcsős kötelező.
- **Csoporttablet:** a tablet a munkanap elején a nevelő fiókjával lép be (jelszó + TOTP), utána a nap folyamán egy rövid PIN-nel oldható fel, és munkaidő végén automatikusan kilép. Így látszik, ki rögzített, és nem kell napközben kódokat gépelni. ⚑ (alternatíva: közös „csoportfiók” a tableten, de akkor elvész, hogy ki rögzített)
- **E-mail-küldés:** EU-s levelezőszolgáltatón keresztül (pl. Brevo vagy Mailjet), saját domainről, SPF/DKIM beállítással, hogy a belépési link ne a spamben landoljon.

## 5. Push-értesítés

- **Natív push az áruházi appokban:** iPhone-on az Apple (APNs), Androidon a Google (FCM) küldi ki. A szerver az eszköz push-azonosítóját tárolja (`push_subscription` tábla). Böngészőben használóknak Web Push (VAPID) marad.
- **Az értesítés szövege nem tartalmaz személyes adatot** (pl. „Új bejegyzés érkezett” vagy „Új üzenet a nevelőtől”, gyereknév nélkül), mert a push-üzenetek az Apple és a Google szerverein mennek át. A tartalmat az app a megnyitáskor tölti be. Az FCM és az APNs adatfeldolgozóként a DPIA-ba kerül.
- A szülő állíthatja: minden bejegyzésről / csak üzenetről és a nap végi összefoglalóról / semmiről. Alapbeállítás: üzenet + nap végi összefoglaló, hogy ne legyen zavaró.
- Ha nincs push (pl. nem telepítette), a nap végi összefoglaló e-mailben is kérhető (ez egyben a B-terv is).

## 6. Adatmegőrzés, törlés, naplózás

| Adat | Megőrzés (javaslat ⚑) | Hogyan |
|---|---|---|
| Bejegyzések, üzenetek, hiányzások | a gyerek távozása után 6 hónap | éjszakai ütemezett törlés; előtte a szülő exportálhatja (PDF/CSV) |
| Szülői fiók | a gyerek adataival együtt törlődik | |
| Személyzeti fiók | a munkaviszony vége után azonnal inaktiválva, 30 nap után törölve | a bejegyzéseken a név helyett „volt munkatárs” marad |
| Napló (`audit_log`) | 1 év | csak hozzáfűzés, a vezető olvashatja, senki nem módosíthatja |
| Mentések | 14–30 napos görgetett mentés, EU-ban | törléskor a mentésekből a lejárattal tűnik el; ezt a tájékoztatóban le kell írni |

- **Naplózva:** belépés és sikertelen belépés, meghívás, jogosultság-változás, gyerek/szülő/nevelő felvétele és törlése, bejegyzés javítása és törlése, export. A sima olvasást az MVP nem naplózza soronként (később az egészségügyi mezőnél kell).
- **Érintetti jogok:** a vezetői felületen egy gombbal: a gyerek összes adatának exportja (hozzáférési jog) és törlése (törlési jog), mindkettő naplózva.
- **Fontos:** az app összesítője csak segédlet. A jogszabály szerinti igénybevevői nyilvántartást és jelenléti nyilvántartást (KENYSZI és a szakmai dokumentáció) nem az app váltja ki; ha az app adatai alapján töltik, azt külön kell rögzíteni.

## 7. Áruházi megjelenés (App Store, Google Play)

| Teendő | Részletek |
|---|---|
| **Fejlesztői fiók a fenntartó nevére** | Apple Developer Program szervezetként (99 USD/év; nonprofitoknak bizonyos országokban díjmentesség kérhető, ezt meg kell nézni) és Google Play Console szervezetként (egyszeri 25 USD). Mindkettőhöz **D-U-N-S szám** kell, ennek kiadása 1–3 hét is lehet, **ezért ezt azonnal el kell indítani.** |
| **Szervezeti, ne magánszemélyes Google-fiók** | az új magánszemélyes Google Play-fiókoknál élesítés előtt legalább 12 tesztelőnek 14 napig zárt tesztben kell használnia az appot; a szervezeti fiókra ez nem vonatkozik |
| **Megjelenési mód** | App Store: „nem listázott” (unlisted) terjesztés kérhető, így az app csak közvetlen linkkel érhető el, keresésben nem jelenik meg. Google Play: nyilvános listázás, de belépés nélkül nem használható. ⚑ |
| **Felülvizsgálat** | az Apple és a Google is kipróbálja: demófiók kell **kitalált** gyerekkel és bejegyzésekkel. Első beküldéskor elutasítással is számolni kell (pl. „túl kevés funkció” vagy hiányos adatkezelési adatlap), ezért a beküldés legkésőbb T−4 héten történjen. |
| **Kötelező elemek** | adatkezelési tájékoztató linkje; App Store „adatvédelmi címkék” és Google Play „adatbiztonsági” adatlap kitöltése; **fióktörlés az appon belül** (Apple-követelmény); az app a szülőknek szól, nem a „Gyerekek” kategóriába kerül |
| **Build** | iOS-buildhez Mac vagy felhős build-szolgáltatás kell; aláírási kulcsok a fenntartó fiókjában, nem a repóban |
| **Frissítések** | minden natív frissítés újabb áruházi felülvizsgálat (általában 1–2 nap); kis javításoknál ez lassabb, mint egy webapp |

## 8. Biztonság

- HTTPS mindenhol, HSTS; titkosítás tároláskor (a menedzselt szolgáltatások alapból adják).
- Titkos kulcsok csak a szolgáltató titokkezelőjében, **soha nem a (nyilvános) repóban**; a repóban csak `.env.example` lesz, kitalált értékekkel.
- Függőségfrissítés és automatikus tesztek CI-ban; induláskor rövid külső biztonsági átnézés (RLS-szabályok, auth-folyamat).
- A nevelői tableten képernyőzár, eszközkezelés (elveszett tablet távoli kiléptetése a vezetői felületről).

## 9. Technológiai utak összevetése

| | **A) Supabase (Frankfurt)** | **B) Firebase (EU-régió)** | **C) Saját Node.js + Postgres EU-s felhőn** |
|---|---|---|---|
| Mi ez | Menedzselt Postgres + auth + realtime + szerverfüggvények, AWS Frankfurt | Google Firestore + Firebase Auth + Cloud Functions, `europe-west3` (Frankfurt) | Saját API (pl. Node/Fastify) + Postgres, pl. Hetzner (DE) vagy Scaleway (FR), menedzselt adatbázissal |
| Jogosultság | Postgres RLS, SQL-ben tesztelhető | Firestore Security Rules | saját kódban, mindent nekünk kell megírni |
| Bejelentkezés | e-mail link, jelszó, TOTP beépítve | e-mail link, jelszó beépítve; TOTP-hez Identity Platform kell | saját vagy külön könyvtár (több munka, több hibalehetőség) |
| Backendmunka (MVP) | ~2 hét | ~2–3 hét | ~4–5 hét |
| Havi üzemeltetés | ~25 USD (Pro csomag; az ingyenes csomag inaktivitáskor leáll, élesben nem jó) + e-mail (ingyenes keret elég) | 0–10 USD (használatarányos, ennél a méretnél kevés) | ~10–30 EUR szerver + adatbázis, **plusz** rendszergazdai idő (frissítés, mentés, felügyelet) |
| Adatvédelem | adat EU-ban, de a szolgáltató amerikai cég: adatfeldolgozói szerződés + EU–USA adattovábbítási garanciák a DPIA-ban | adat EU-ban, de a Firebase Auth egyes adatait az USA-ban is kezelheti, amerikai cég; ugyanez a DPIA-teendő, kicsit gyengébb pozícióból | EU-s szolgáltatónál a legtisztább (nincs USA-s anyacég), de a biztonság teljesen a mi felelősségünk |
| Bezártság (lock-in) | alacsony: szabványos Postgres, nyílt forráskódú, később saját szerverre költöztethető | magas: Firestore-specifikus adatmodell és szabályok | nincs |
| Fő kockázat | USA-s szolgáltató; a havidíj fix | lock-in; a dokumentumalapú adatmodell a jelenléti és összesítő lekérdezéseknél nehézkesebb | hosszabb fejlesztés, és tartósan kell valaki, aki üzemelteti |

**Mobilapp-technológia (a backendtől független döntés):**

| | **Capacitor** (webes kód natív csomagban) | **React Native / Expo** | **Flutter** |
|---|---|---|---|
| Kód | egy kódbázis: iOS, Android **és** böngésző (vezetői nézet) | iOS + Android; a webes vezetői nézet részben külön | iOS + Android; a web gyengébb |
| A prototípus újrahasznosítása | nagy (HTML/CSS alapú) | közepes (újra kell írni a felületet) | kicsi |
| Natív érzet | jó, ha gondosan készül | nagyon jó | nagyon jó |
| Apple-felülvizsgálati kockázat | közepes: a „csak becsomagolt weboldal” típusú appokat elutasíthatják; ellensúlyozza a natív push, a Face ID, az offline működés | alacsony | alacsony |
| Többletidő a PWA-hoz képest | +1–2 hét | +2–3 hét | +3–4 hét |

**Javaslat: Supabase Frankfurt (A) + Capacitor.** A határidőhöz ez a legrövidebb út Android- és iPhone-apphoz, a vezetői nézet ugyanabból a kódból böngészőben is fut. Ha a fejlesztő React Native-ben otthonosabb, az Expo is jó választás ugyanazzal a backenddel.

**Backend: A) Supabase Frankfurt.** Ennél a mérethez (16 gyerek, ~30 szülő, 3–5 munkatárs) ez adja a legrövidebb utat a nyitásig, a jogosultságot az adatbázis érvényesíti (gyerekadatnál ez a legfontosabb), a TOTP és az e-mail link beépített, és mivel szabványos Postgres, ha a DPIA vagy a jogász az USA-s szolgáltatót nem fogadja el, a kód nagy része megtartható, és át lehet költözni a C) útra (EU-s szolgáltatónál saját üzemeltetésű Postgres). A Firebase-t nem javaslom backendnek: a lock-in és az auth-adatok helye miatt rosszabb az adatvédelmi pozíció, a megtakarítás pedig havi néhány ezer forint.

## 10. Költség nagyságrendje

| Tétel | Egyszeri | Havi |
|---|---|---|
| Backend (Supabase Pro, EU) | – | ~10 000 Ft |
| E-mail-küldés (EU-s szolgáltató, ingyenes vagy legkisebb csomag) | – | 0–10 000 Ft |
| Frontend-tárhely (EU, statikus; a böngészős változathoz) | – | 0–3 000 Ft |
| Apple Developer Program (szervezet) | – | 99 USD/év (~3 000 Ft/hó) |
| Google Play Console (szervezet) | 25 USD | – |
| Felhős iOS/Android-build (ha nincs Mac) | – | 0–10 000 Ft |
| Domain (a honlapé, aldomain pl. `app.`) | – | – |
| Nevelői tabletek (⚑ csoportonként 1 + 1 tartalék?) | ~80–150 ezer Ft/db | – |
| Fejlesztés (6–7 hét az iOS- és Android-app miatt, egy tapasztalt fejlesztő) | ⚑ a fejlesztőtől függ; szabadúszó óradíjjal nagyságrendileg 2–5 M Ft | – |
| Külső biztonsági átnézés, DPIA jogászi átnézése | ⚑ árajánlat szerint | – |
| Karbantartás, frissítések | – | néhány óra/hó |

**Üzemeltetés összesen: nagyságrendileg havi 15–35 ezer Ft**, a fejlesztés és az eszközök egyszeri költségén felül.

## 11. Ütemterv (T = nyitás napja)

Az áruházi appok miatt a fejlesztés kb. 6–7 hét, és az áruházi felülvizsgálatra is idő kell. Ha a nyitás 2027. április eleje, akkor **a fejlesztésnek legkésőbb 2027. január elején el kell indulnia, a D-U-N-S számot és a fejlesztői fiókokat pedig még decemberben kérvényezni kell.**

| Mikor | Lépés |
|---|---|
| T−15 hét | Döntések (fejlesztő, technológia); D-U-N-S szám, Apple- és Google-fejlesztői fiók igénylése a fenntartó nevére; EU-s fiókok; DPIA indítása; adatfeldolgozói szerződések |
| 1. fejlesztési hét | Adatbázis-séma, RLS-szabályok és tesztjeik; bejelentkezés (e-mail link, jelszó + TOTP); vezetői felület: csoport, gyerek, szülő, nevelő felvétele, meghívó |
| 2. hét | Nevelői tablet-nézet a prototípus alapján: csoport egy képernyőn, többes kijelölés, érkezés/távozás, evés, alvás, pelenka, hangulat, megjegyzés; offline sor |
| 3. hét | Szülői nézet: mai idővonal és összesítő, korábbi napok; élő frissítés |
| 4. hét | Üzenetek, hiányzás-bejelentés; natív push (APNs, FCM); nap végi összefoglaló e-mail |
| 5. hét | Vezetői nézet (jelenlét, hiányzások, hozzáférések), napló, export, ütemezett törlés, fióktörlés az appban |
| 6. hét | iOS- és Android-csomag: Face ID / ujjlenyomat, ikon, indítóképernyő, áruházi adatlapok, demófiók; első belső tesztverzió (TestFlight, Google Play belső teszt) |
| 7. hét | Tartalék: hibajavítás, akadálymentesség, teljesítmény, sötét mód, biztonsági átnézés javításai |
| Teszt 1. hét (T−4) | Belső teszt kitalált adatokkal, minden szerepkörrel és eszközzel (iPhone, Android, tablet); **beküldés áruházi felülvizsgálatra** |
| Teszt 2. hét | Próbanap a nevelőkkel (valós ritmus, kitalált gyerekekkel); külső biztonsági átnézés |
| Teszt 3. hét | Javítások; adatkezelési tájékoztató és DPIA lezárása; döntés: indulhat-e, vagy B-terv (ha az áruházi jóváhagyás csúszik: a böngészős változat ugyanabból a kódból; ha az egész nem stabil: napi e-mail) |
| T−2 hét | Az appok elérhetők az áruházakban; szülői meghívók a szerződéskötéskor; telepítés a nyílt napon |
| T | Élesítés; az első két hétben napi ellenőrzés |

## 12. Repó és fejlesztési szabályok

- A kód a `szuloi-app/` mappába kerül (ez a dokumentum is itt van). **A repó nyilvános:** valós név, telefonszám, e-mail, kulcs, jelszó, `.env` nem kerülhet bele; a teszt- és demóadat kitalált (a prototípus mintanevei).
- Az éles adatbázis és a titkos kulcsok a szolgáltató felületén vannak, nem a repóban.
- ⚑ Ha a kód a fenntartó tulajdona lesz, a nyilvános repó helyett érdemes privát repót nyitni az app forráskódjának (a nyilvános repó a biztonsági hibák felfedezését is könnyíti a támadónak).
