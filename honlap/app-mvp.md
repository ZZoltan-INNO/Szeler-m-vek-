# Szülői app – MVP-vázlat

*Munkaanyag, 2026-12-15. Döntés: a Babszem saját fejlesztésű szülői appot használ a napi visszajelzéshez. A honlap ezt már ígéri, ezért az appnak a nyitásra (2027 tavasza) működnie kell.*

## Javaslat röviden

**Az első verzió legyen telepíthető webapp (PWA), ne natív iOS/Android app.** Egy kódbázis, nincs App Store- vagy Google Play-jóváhagyás, a szülő a böngészőből egy kattintással a kezdőképernyőre teheti, és push-értesítést is kaphat (iOS 16.4 óta a kezdőképernyőre tett webapp is). Natív app akkor jöhet, ha az első félév után kiderül, hogy valóban kell.

## Mit tudjon a nyitásra (MVP)

| Kinek | Funkció |
|---|---|
| **Nevelő** (tablet vagy munkahelyi telefon) | Érkezés és távozás rögzítése; evés (0–4 skála), alvás kezdete és vége, pelenkázás, hangulat; rövid szöveges bejegyzés; mindez 2–3 koppintással, a csoport 8 gyerekére egy képernyőről |
| **Szülő** | A saját gyereke mai idővonala és összesítője (a honlapon látható minta szerint); korábbi napok; üzenet a nevelőnek; hiányzás bejelentése |
| **Vezető / fenntartó** | Gyerekek, szülők, nevelők felvétele és törlése; hozzáférések kezelése; napi jelenléti összesítő (ez a jelenléti nyilvántartáshoz is jól jöhet) |

**Az MVP-be nem kerül:** fotó- és videómegosztás, fizetés, étlap, naptár, csoportos üzenőfal. A fotó a legkockázatosabb adat (gyerek képmása, más gyerekek a háttérben), ezt csak a második körben, külön hozzájárulással és arcellenőrzési szabállyal érdemes bevezetni.

## Adatvédelem és biztonság (a saját fejlesztés miatt mind a fenntartóé)

- **Adatkezelő a fenntartó**, a tárhely- és szerverszolgáltató adatfeldolgozó: adatfeldolgozói szerződés, EU-s adatközpont.
- **Adatvédelmi hatásvizsgálat (DPIA)** javasolt: gyermekek adatai, rendszeres megfigyelés jellegű napi rögzítés. Ezt jogász vagy GDPR-tanácsadó nézze át az indulás előtt.
- **Adattakarékosság:** egészségügyi adat (pl. allergia, gyógyszer) ne az appban legyen, vagy csak külön, szigorúbban védett mezőben.
- **Hozzáférés:** szerepkör szerinti jogosultság (szülő csak a saját gyerekét látja), erős bejelentkezés (e-mailes belépési link vagy jelszó + kétlépcsős azonosítás a személyzetnek), titkosított kapcsolat és tárolás, naplózás.
- **Megőrzés:** a napi bejegyzések törlése a gyerek távozása után meghatározott időn belül (pl. 6 hónap), a szülő kérésére export.
- **Munkahelyi eszköz:** a nevelők ne saját telefonnal rögzítsenek; bölcsődei tablet, képernyőzárral.

## Ütemezés a nyitáshoz (T) képest

| Mikor | Lépés |
|---|---|
| T−14 hét | Fejlesztő kiválasztása; a funkciólista véglegesítése; DPIA indítása |
| T−12 – T−6 hét | Fejlesztés (MVP: kb. 4–6 hét egy tapasztalt fejlesztőnek) |
| T−6 – T−3 hét | Tesztelés a nevelőkkel kitalált adatokkal; adatkezelési tájékoztató véglegesítése |
| T−2 hét | Szülői hozzáférések kiosztása a szerződéskötéskor, rövid bemutató a nyílt napon |
| T | Élesítés |

**B-terv:** ha az app T−3 hétre nem stabil, az első hetekben a napi összefoglaló e-mailben megy ki. Ezt a honlapon nem kell külön jelezni, de a szülőknek a szerződéskor el kell mondani.

## Nyitott kérdések

1. Ki fejleszti (saját ismerős, ügynökség, szabadúszó)? Kié lesz a forráskód?
2. Elég-e a PWA, vagy mindenképp kell App Store / Google Play megjelenés?
3. Lesz-e fotómegosztás, és ha igen, mikortól?
4. Hány nevelői eszköz kell (csoportonként egy tablet)?
