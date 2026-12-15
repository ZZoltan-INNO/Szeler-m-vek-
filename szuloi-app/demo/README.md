# Babszem szülői app – tesztváltozat (demó)

Kipróbálható app **kitalált adatokkal**, szerver nélkül. Ugyanaz a kód fut Android-appként és böngészőben (iPhone-on is).

- **Mit tud:** kezdőképernyőn szerepválasztás (szülő, nevelő, vezető). A nevelő rögzít (érkezés, evés, alvás, pelenka, hangulat, megjegyzés, távozás; több gyerekre egyszerre), a szülő látja a gyereke napját, üzenhet és hiányzást jelenthet, a nevelő válaszol, a vezető látja a jelenlétet. Szülői nézetbe váltáskor egy szimulált értesítés jelzi az új bejegyzéseket.
- **Adatok:** csak az adott telefon böngészőtárában (localStorage), sehova nem kerülnek el. Minden név kitalált. A kezdőképernyőn a „Demó visszaállítása” gomb visszaállítja a kezdő állapotot.
- **Mit nem tud még:** bejelentkezés, valódi szerver, két telefon közötti szinkron, valódi push-értesítés. Ezek az MVP részei (lásd `../TERV.md`).

## Felépítés

| Mappa / fájl | Mi ez |
|---|---|
| `www/index.html` | az app (HTML + CSS + JS egy fájlban), a prototípus (`honlap/app.html`) telefonra szabott változata |
| `www/manifest.webmanifest`, `www/sw.js`, `www/icons/` | telepíthető webapp (PWA): ikon, offline gyorsítótár |
| `scripts/copy-fonts.mjs` | a Fraunces és Figtree betűket (OFL licenc) a `www/fonts/` mappába másolja, hogy helyben legyenek kiszolgálva, ne a Google Fonts-ról |
| `scripts/build-web.mjs` | a claude.ai-n közzétehető webes változat (`dist-web/`) |
| `android/` | Capacitor által generált Android-projekt |
| `assets/` | az ikon és az indítóképernyő forrásképei |

## Android-tesztapp (APK) építése

Kell: Node.js 24+, JDK 21, Android SDK (platform 37, build-tools 37).

```bash
npm install
npm run apk          # = betűk másolása + cap sync android + gradlew assembleDebug
# eredmény: android/app/build/outputs/apk/debug/app-debug.apk
```

A debug APK nem áruházi kiadás: közvetlenül telepíthető, a telefon „ismeretlen forrásból” figyelmeztetést ad.

## iPhone

Natív iPhone-buildhez Mac (Xcode) és Apple-fejlesztői fiók kell (`npx cap add ios`). Addig a webes változat Safariban kipróbálható.

## Honlapként (bárki megnyithatja, telepítés nélkül)

A `www/` mappa önmagában egy statikus weboldal, bármely tárhelyre feltölthető. Cloudflare Pages-en:
- **Feltöltéssel:** Workers & Pages → Create → Pages → Upload assets → a `www` mappa tartalma (vagy zip-je).
- **A repóból, automatikus frissítéssel:** Workers & Pages → Create → Pages → Connect to Git → ez a repó; production branch `szuloi-app`, build command üres, build output directory `szuloi-app/demo/www`.

Az oldal `noindex`, így a keresők nem veszik fel. Minden adat kitalált.
