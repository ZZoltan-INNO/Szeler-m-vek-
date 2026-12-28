# Melges 24 for sale in Europe outside Italy and Croatia: refresh as of 2026-12-28

Scope: re-check the non-Italian European listings found on 2026-11-21, and look for new Melges 24 listings in the rest of Europe (DACH, Hungary, CEE, France, UK/Ireland, Benelux, Iberia, Nordics, Greece and others). Facebook/Instagram, forums and Italy/Croatia are covered by other researchers.

Method, 2026-12-28:
- Pages were rendered as a normal visitor with headless Chromium (Playwright) or fetched with WebFetch. Where a site blocked access, the data comes from search-engine snippets only.
- Bot protection was not bypassed. A Wayback Machine lookup was refused by the permission system and was not used.
- "OPENED" means the page itself was read today. "SNIPPET" means the data comes only from a search engine summary, which can be stale or can mix up sidebar content from the same page.

**Bottom line:**
- **Only one non-Italian listing is verified active today: GER 263 (1995, Schleswig, €14,000, Scanboat).**
- Every other earlier non-Italian lead is gone, sold, or can't be checked because the site blocks access.
- No new, verifiably active Melges 24 listing was found anywhere in Europe outside Italy and Croatia since 2026-11-21.
- The few "new" finds are either already gone (boat24 697001: HTTP 410; FINN NOR 192: SOLGT; Böotec Chiemsee Devoti 2004: VERKAUFT) or are snippet-only Apollo Duck / iNautia pages of unknown age.
- On the big portals that could be read today (boat24, boot24.ch, Scanboat, Band of Boats, Rightboat), Europe outside Italy shows exactly one Melges 24, GER 263. The only other boat24/boot24.ch listing is the Italian Lago Maggiore boat (751393).

## Key question 1: status today of the non-Italian listings known on 2026-11-21

### Takeaway
- GER 263 (Scanboat) is still live: OPENED, schema.org "InStock", same price and equipment.
- The Pornic/Ossiacher See 1995 boat (€18,900) is gone. Its broker page now returns 404, and Band of Boats shows 0 Melges ads.
- The Guernsey 1997 White Formula is no longer on the selling broker's own stock list.
- The Antrim 2008 boat (Apollo Duck), the La Trinité White Formula (iNautia), the TopBoats Lith/Oss and Alicante boats, and leboncoin Cherbourg are all on sites that block automated access. They remain unverified, and there is no evidence that any of them was updated recently.

### Cited Findings

**Re-verification table (status as of 2026-12-28)**

| # | Boat | Year / builder | Ask, VAT | Location | Equipment / condition | Seller type | Date info | Status 2026-12-28 | URL |
|---|---|---|---|---|---|---|---|---|---|
| R1 | GER 263 | 1995 / builder not stated | €14,000; VAT not stated | Schleswig, Germany (German page: "Deutschland") | "condition appropriate to age, good substance". 4 mains, 6 jibs, 6 gennakers (mixed condition); transport cover; sheets, mooring lines, fenders; "extensive accessories"; road-registered trailer with valid TÜV. Text gives 7.32 × 2.50 × 1.52 m; the spec table says 7.82 m | private seller | no posting date shown. JSON-LD has priceValidUntil 2027-01-04, which is 7 days after today and so probably a rolling value, not an expiry | **ACTIVE (OPENED).** The JSON-LD offer has availability "InStock". Scanboat search for "Melges" returns only this boat | [Scanboat EN](https://www.scanboat.com/en/boat-market/boats/sailingboat-melges-24-17544873); [Scanboat DE](https://www.scanboat.com/de/bootsmarkt/boote/segelboot-melges-24-17544873) |
| R2 | sail no. not stated | 2008 / not stated | £25,000; VAT not stated | Antrim, Northern Ireland (one snippet: location only "UK") | SNIPPET: "fully race ready"; new Quantum sail suit; carbon mast repainted 2025; keel dropped, faired and repainted 2025; new standing and running rigging 2025; covers top and bottom; road trailer; "only used 2/3 times in last two years"; "circa £15k" = value of recent work; dry dock "by separate negotiation" | not determinable | no date in snippets | **UNVERIFIED, blocked.** All Apollo Duck domains return "Access Denied" to both Playwright and WebFetch. The page is still indexed under three hostnames | [Apollo Duck 809407](https://www.apolloduck.com/boat.phtml?id=809407); [yachts.apolloduck.com mirror](https://yachts.apolloduck.com/boat.phtml?id=809407); [barges.apolloduck.co.uk mirror](https://barges.apolloduck.co.uk/boat/melges-24-for-sale/809407) |
| R2b | Apollo Duck 660855 (earlier assumed to be the R2 boat) | snippets now say 1994 | snippets say £8,995 | title says Devon | — | — | — | **CONFLICT.** Today's snippets tie 660855 to a 1994, £8,995 "MELGES 24" in Devon, not to the 2008 Antrim boat. Unresolved because the page is blocked | [Apollo Duck 660855](https://www.apolloduck.co.uk/boat/melges-24-for-sale/660855) |
| R3 | sail no. not stated | 1995 / White Formula (built in England) | €7,000 ("low price because urgent sale"); VAT not stated. The Band of Boats copy said €8,000 VAT incl. | La Trinité-sur-Mer, Morbihan, France | SNIPPET: "perfect racing condition", Yamaha outboard; earlier: sails and trailer | private seller | no date | **UNVERIFIED on iNautia** (403 to Playwright and WebFetch); a snippet says iNautia's White Formula page shows 1 listing. **The Band of Boats copy is gone:** the Melges brand page (OPENED) shows "0 ads … No boat matching your search is currently for sale", and the Band of Boats page that once suggested it no longer mentions Melges | [iNautia 9888905](https://www.inautia.com/de/boot/1995-white-formula-melges-24-9888905/); [Band of Boats Melges](https://www.bandofboats.com/en/all-brands/melges) |
| R4 | sail no. not stated | 1995 / not stated | no price | Lith, municipality Oss, Noord-Brabant, NL | SNIPPET: 7.31 m, 1 cabin, 1 × 3 hp Yamaha "Malta" outboard; trade-in ("ruil") accepted per the earlier snippet | not stated | no date | **UNVERIFIED** (TopBoats 403). A snippet says TopBoats' UK Melges 24 model page currently shows no matching listings, which suggests this page is stale | [TopBoats Lith/Oss](https://usa.topboats.com/netherlands/gebruikte-boten-te-koop/melges-24); [TopBoats UK model page](https://www.topboats.com/uk/boats/make-melges/model-24/) |
| R5 | sail no. not stated | 1995 / "Devotti sails" (probably a sail-maker label, not the builder) | no price | Alicante, Spain | — | — | — | **LIKELY STALE.** TopBoats returns 403 and no fresh snippet was found. Cosas de Barcos' Melges 24 page says "no boats matching your search". The related Alicante 1996 Cosas de Barcos ad (€20,000) is marked sold or deactivated | [TopBoats Alicante](https://usa.topboats.com/barcos-ocasion/devotti-sails-melges-24); [Cosas de Barcos Alicante](https://www.cosasdebarcos.com/barco_39977100091453505267485752544570.html) |
| R6 | sail no. not stated | year not stated | €9,000 | Cherbourg-en-Cotentin (50100), France | none in snippets | not stated (leboncoin category) | no date | **UNVERIFIED** (leboncoin 403). Snippets still show a Melges 24 at €9,000 on the Cherbourg nautisme category page, and two €9,000 Cherbourg entries on the "spi" category page 3. No individual ad URL was found. Cherbourg has an active local fleet (YC de Cherbourg "Cherbourg Melges 24 Series") | [leboncoin Cherbourg](https://www.leboncoin.fr/cl/nautisme/cp_cherbourg-en-cotentin_50100); [leboncoin spi p.3](https://leboncoin.fr/ck/nautisme/spi/p-3); [YC Cherbourg](https://yc-cherbourg.com/la-cherbourg-melges-24-series/) |
| R7 | sail no. not stated | 1995 / listed as "British Aerospace MELGES 24" | €18,900 VAT incl. | Pornic (Loire-Atlantique) broker; boat shown at Steindorf am Ossiacher See, AT, on DailyBoats | earlier: racing equipment, road trailer | dealer/broker: Cap à l'Ouest (Pornic), via Boats-Diffusion | — | **GONE.** The Boats-Diffusion detail page returns 404 (OPENED) and Band of Boats shows 0 Melges (OPENED). A snippet says the broker's Boats-Diffusion establishment closed on 31/12/2025 and the company is listed as dormant | [Boats-Diffusion ec45578](https://www.boats-diffusion.com/bateau-occasion/ec45578-british-aerospace-melges-24/) (404); [company register](https://annuaire-entreprises.data.gouv.fr/entreprise/cap-a-l-ouest-445054752) |
| R8 | sail no. not stated | 1997 / White Formula | £19,500 tax not paid ("not VAT-paid"); YachtWorld snippets €19,732 (.de), €19,560 (.nl), £17,000 elsewhere | St Peter Port, Guernsey | SNIPPET: refurbished, road trailer, overall covers, new unused North sails, lightly used | dealer: Sun Yachts Ltd | — | **LIKELY SOLD/REMOVED.** Sun Yachts' own "Boats For Sale" page (OPENED, 28 boats) lists no Melges 24, and the old detail URL is 404 (OPENED). YachtWorld still shows it in snippets but blocks access (403) | [Sun Yachts used boats](https://sunyachts.co.uk/boats/used-boats/); [old Sun Yachts URL](https://www.sunyachts.co.uk/boat/7081670-melges-24) (404); [YachtWorld.de](https://www.yachtworld.de/boote-kaufen/marke-melges/modell-24/) |
| R9 | weak leads kept from the November report | Berlin 2000 €22,500 (boot24.com); best-boats24 "Germany" 2006 €31,000; DailyBoats Basildon 1998 £18,995, Cannes 1998, Meisterschwanden 2000 | — | — | — | — | — | **STILL UNVERIFIABLE.** boot24.com, best-boats24 and DailyBoats all return 403. No fresh snippet confirms any of them | [boot24.com](https://www.boot24.com/boote/zustand-gebraucht/typ-segelboote/marke-melges/); [best-boats24](https://www2.best-boats24.net/de/boote-kaufen/segelboote/melges/); [DailyBoats UK](https://dailyboats.com/uk/boats-for-sale/type-sail/class-sail-boat/make-melges/model-melges-24/) |

Other checks for Key question 1:
- **Apollo Duck 722991 is not a Melges 24.** Its page title is "Sailing Yachts For Sale Quarter Tonner". One snippet gives its hull number as "JRSP-2-87 4215", which points to 1987. The earlier "1987, Co Cork, €12,000 Melges 24" reading was therefore a Quarter Tonner, with the Melges 24 (£25,000) only appearing in the page sidebar. See [Apollo Duck 722991](https://www.apolloduck.com/boat/sailing-yachts-racing-yacht-for-sale/722991) (SNIPPET).
- **The Lago Maggiore boat (751393) is still the only boat24 Melges 24.** It is Italian, so it is listed here only for context:
  - boat24 shows "3 listings" for Melges 24, but two are catalogue entries (2024 and 2025 model years). The real ad is 751393: 1993, €12,500 negotiable, posted 16/11/2026, 197 views in the last 7 days, 34 favourites, private seller ([boat24 model page](https://www.boat24.com/en/sailingboats/melges/melges-24/); [boat24 751393](https://www.boat24.com/en/sailingboats/melges/melges-24/detail/751393/)).
  - boot24.ch shows "1 Inserat" (the same boat, CHF 11,600) ([boot24.ch](https://www.boot24.ch/chde/segelboote/melges/)).
- **boat24 Melges brand search (28 results, both pages OPENED):** no other Melges 24 boat ad, only a Melges 32 (Latvia), Melges 14/15/M15 dinghies (NL, AT) and catalogue entries ([boat24 Melges p.1](https://www.boat24.com/en/sailingboats/melges/); [p.2](https://www.boat24.com/en/sailingboats/melges/?page=2)). The "Melges 24 OD" model page has 0 results ([boat24 Melges 24 OD](https://www.boat24.com/en/sailingboats/melges/melges-24-od/)), and the Devoti brand page lists only an SB20 and an ILCA ([boat24 Devoti](https://www.boat24.com/en/sailingboats/devoti/)).
- **Earlier German/Swiss/Nordic/Hungarian ads re-checked:**
  - Diamond Yachts #581 (Devoti 2004, Laboe): still "SOLD – Boat sold." ([diamond-yachts.de](https://www.diamond-yachts.de/gebrauchtboote/details/gebrauchte-melges-24.html))
  - The Danish Scanboat Melges 24 (Børkop, 1999, 134,000 DKK in a snippet) now returns 404 ([Scanboat 17487184](https://www.scanboat.com/da/baadmarked/baade/sejlbaad-melges-24-17487184)).
  - Hajómánia ads 1800 and 15199 (HUN-369, Balaton) load, but the Melges text is gone, so they are still removed ([Hajómánia 1800](https://hajomania.hu/aprohirdetes/vitorlazas/elado-melges-24-1800); [Hajómánia 15199](https://hajomania.hu/aprohirdetes/vitorlazas/melges-24-ujszeru-allapotban-elado--15199)).

### Inferences
- **R7 and the earlier "Ossiacher See 1995 €18,900" are very likely one boat.** Both are a 1995 boat at €18,900, and a snippet says the Steindorf listing was published by a broker near Nantes, which matches Cap à l'Ouest in Pornic. That listing is now removed ([search context](https://dailyboats.com/us/boats-for-sale/region-europe/country-austria/state-carinthia/city-steindorf-am-ossiacher-see/)).
- **iNautia and TopBoats pages (R3, R4, R5) are probably stale mirrors.** Band of Boats dropped R3, and TopBoats' own model page reportedly shows no matches. Still, R3 can't be ruled out because the iNautia White Formula brand page reportedly still counts one listing.
- **Scanboat's priceValidUntil is a rolling value.** It is 2027-01-04, exactly today + 7 days, so it says nothing about when the GER 263 ad expires.
- **Apollo Duck is the biggest blind spot.** Its snippets mix sidebar ads across pages, so price, year and location there should only be trusted after a manual browser check.

### Gaps
- Live status, posting date and VAT status of the Antrim 2008 boat (Apollo Duck): blocked.
- Whether the La Trinité White Formula is still on iNautia: blocked. The iNautia, TopBoats, YachtWorld and Boats Group sites all return 403.
- Ad URL, date and details of the leboncoin Cherbourg €9,000 boat: leboncoin returns 403. Only category-page snippets exist.
- The builder of GER 263 is not stated in the ad. Asking the seller for the hull number would settle whether it is a Melges USA or a European-built (White Formula) hull.

## Key question 2: new Melges 24 listings in Europe outside Italy and Croatia since 2026-11-21

### Takeaway
- **No new, verifiably active listing was found.**
- Three boats newly surfaced in this round are confirmed gone: boat24 697001 (2005, €26,550, HTTP 410), FINN NOR 192 (1994, Oslo, SOLGT) and Böotec Chiemsee (Devoti 2004, VERKAUFT).
- The rest are snippet-only Apollo Duck / iNautia pages whose age and status can't be checked:
  - UK #353 in Devon
  - UK GBR 435 at £14,000
  - a non-class "modified" 1994 boat at £8,995
  - La Flotte-en-Ré, 1999/2000, €15,000
- Classifieds show only used **sails** (DE, NL, DK).

### Cited Findings

**New candidates found this round (none verified active)**

| # | Boat | Year / builder | Ask, VAT | Location | Equipment / condition | Seller type | Date | Status 2026-12-28 | URL |
|---|---|---|---|---|---|---|---|---|---|
| N1 | sail no. not stated | 2005 / not stated | €26,550 negotiable, trailer included | not determinable (French-language boat24 page) | "good condition", trailer included (SNIPPET) | not determinable | posted 20.02.2026 (SNIPPET) | **GONE: HTTP 410** (WebFetch) | [boat24 697001](https://www.boat24.com/fr/voiliers/melges/melges-24/detail/697001/) |
| N2 | NOR 192 | 1994 | 150,000 NOK | Oslo (Bundefjorden Seilforening), Norway | race ready; keel overhauled 2024, rudder refinished 2025; 2 full sail sets (race and training: main, jib, gennaker each), upgraded 2025; Sailmon Max with wind sensor; new tiller; much new running rigging 2025; lift/trolley with electric winch; road trailer; outboard with bracket; never antifouled; twice sportsboat-class winner of Færderseilasen | private | — | **SOLD: "SOLGT … Varen er solgt eller tatt ut av markedet"** (OPENED). Price reference only | [FINN 460738893](https://www.finn.no/mobility/item/460738893) |
| N3 | sail no. not stated | 2004 / "Devot[i] Melges" | not shown | Chiemsee, Bavaria, DE | "Regattaklar, gepflegter Zustand" (race ready, well kept) | dealer (Böotec Bayern) | — | **SOLD: "VERKAUFT – Diese Yacht hat einen neuen Eigner gefunden"** (OPENED) | [Böotec](https://www.boeotec.de/yachten/melges-24) |
| N4 | hull/sail "#353" | not stated (hull no. suggests about 1996–97, inference) | not in snippet | Devon, UK | not in snippet | not stated | not stated; ID 741602 is below the 809407 of R2, so probably older | **SNIPPET ONLY** (Apollo Duck blocked) | [Apollo Duck 741602](https://www.apolloduck.com/boat/melges-24-for-sale/741602) |
| N5 | GBR 435 (raced as "Wild Thing" at the 2006 Worlds in Hyères and as "Shadowfax" at RNYC in 2015, per snippets) | not stated | £14,000 (SNIPPET; the same page also shows a £35,000 tax-paid figure from another ad) | conflicting: Tyne & Wear vs Bangor, Co. Down | "new rigging", older sails | private (SNIPPET) | not stated | **SNIPPET ONLY, garbled.** The listing seems to sit under ID 750249 or on an "Open 7.50" page sidebar | [Apollo Duck 750249](https://www.apolloduck.co.uk/boat/melges-24-for-sale/750249); [Apollo Duck 742994](https://www.apolloduck.co.uk/boat/sailing-yachts-racing-yacht-for-sale/742994) |
| N6 | "Melges 24 (modified)" | listed as 1994, but the text says built 1996 by a shipwright to a "Stephen Jones design" | £8,995 tax paid | Northumberland (some snippets: Devon / Durham sidebar) | 5 headsails, 2 mains, 2 spinnakers (red spinnaker excluded); trailer to be serviced | not stated | old ID (388377) | **SNIPPET ONLY. Probably not a class-legal Melges 24** (inference from the description) | [Apollo Duck 388377](https://www.apolloduck.co.uk/boat.phtml?id=388377) |
| N7 | sail no. 440 (per snippet) | 1999 per the filter; text says sail no. 440 "from 2000" | €15,000 | Port de La Flotte-en-Ré, Charente-Maritime, France | sail inventory and safety equipment included; boat kept/maintained at a yard; viewable on Île de Ré | not stated | not stated | **SNIPPET ONLY, status unknown** (iNautia 403). It was not in the November notes | [iNautia La Flotte](https://www.inautia.fr/bateau-33981080211953685268676665544570.html) |
| N8 | sail no. not stated | 1996 / "designed and built by Melges" | €20,000 | Netherlands (the broker is Bach Yachting, Medemblik) | 7.92 m length (spec error) | dealer/broker | DailyBoats ID 12752 is very low, so the listing is probably old | **SNIPPET ONLY.** DailyBoats returns 403, and Bach Yachting's home pages (OPENED) show no Melges | [DailyBoats 12752](https://dailyboats.com/boat/12752-buy-melges-24-for-sale); [Bach Yachting](https://www.bachyachting.com/) |
| N9 | sail no. not stated | 2000 | €21,500 with trailer (snippet text is garbled) | Spain | "impeccable", new and used North sails | not stated | another snippet dates a barcosdeocasion Melges 24 ad "2019-12-02", so it is probably old | **SNIPPET ONLY, probably stale** (site unreachable) | [barcosdeocasion 5831](http://www.barcosdeocasion.net/Comprar-Barco/barco_5831.php) |

**Sold or deactivated ads found this round (price references only):**
- inautia.de "Melges 24 in Schleswig-Holstein", 2009, €45,900, Mercury 3 hp: "sold or deactivated" ([inautia.de](https://www.inautia.de/boot-57542042012154851515552569952455.html), SNIPPET).
- inautia.de "Melges 24 in Ticino", 2000, €15,200: sold/deactivated ([inautia.de](https://www.inautia.de/boot-46173040151767547070555549654566.html), SNIPPET).
- inautia.de "Custom Melges-Performance-Sailboats Melges 24 in Marcas", 2000, €25,000, Italy: "no longer available" ([inautia.de](https://www.inautia.de/boot-27256100160553985299579752994556.html), SNIPPET).
- iNautia Benalmádena 1995 €19,900: sold/deactivated ([iNautia](https://www.inautia.com/used-boat-43300090083054526550567069684549.html), SNIPPET).

**Sails only, not boats (OPENED today):**
- Kleinanzeigen.de has 3 results for "melges 24" ([Kleinanzeigen](https://www.kleinanzeigen.de/s-melges-24/k0)):
  - Pleinfeld, 21.10.2026: 2 used Ullman Dacron mains, €179 VB (was €200).
  - Berlin-Westend, 11.10.2026: North Sails laminate main, €215 VB (was €250).
  - The third is a Lutra 25 ad that explicitly says "keine Melges 24".
- Marktplaats has 16 results, of which the only relevant one is a Melges 24 North Sails mylar main at €150, Warmond, 18 Oct 2026 ([Marktplaats](https://www.marktplaats.nl/q/melges+24/)).
- DBA.dk has 4 results, all Melges 24 sails in Aalborg (main 1,900 / 3,000 / 600 DKK, jib 2,400 DKK; dated 30 Aug and 5 Jul) ([DBA](https://www.dba.dk/recommerce/forsale/search?q=melges)).

**Market context (aggregators, mostly US data):**
- Listingsport (OPENED, DE page) says "4 Inserate" (4 listings) for the Melges 24:
  - Two are the same 1997 Portland, Oregon boat (€30,905).
  - One is the Konstanz 2000 boat at €14,785 on boat24 ("4 Monate"). The previous round found boat24 670226 already "no longer available", so this entry is stale.
  - One is a 2007 boat at €45,420 on Apollo Duck, probably the Michigan boat 833986.
  - It also reports a 12-month median ask of €26,567, 9 listings in 12 months, and 3 in the last 90 days ([Listingsport](https://www.listingsport.com/de/sailboats/melges/24/for-sale)).
- The US class "for sale" page lists only one European boat, ITA 693 (Italy; posted 21 Apr 2026). GBR 593 is in Michigan, USA ([usmelges24.com](https://usmelges24.com/for-sale)).
- The IM24CA "Marketplace" links to the Facebook group and to membos.com/melges24. membos returned 502 today ([melges24.com](https://www.melges24.com/); [membos](https://www.membos.com/melges24)).
- Class news: entries opened on 4 Dec 2026 for the 2027 Worlds in Pula. The 2026 European Champion is CRO 867 ([melges24.com](https://www.melges24.com/)).

### Inferences
- The non-Italian public market is essentially empty. GER 263 is the only boat on any readable European portal outside Italy, and every boat that surfaced in 2026 on readable German or Nordic sites (boat24 697001, FINN NOR 192, Böotec, Diamond #581, Konstanz 670226, Meersburg 691776) is gone or sold. This fits the November conclusion that boats change hands quickly and mostly off-portal, via Facebook and the fleets.
- If any UK boat is still for sale, Apollo Duck is the most likely place (N4, N5, R2), but only a manual browser check can confirm it.
- Expected year by hull/sail number, using the November mapping (GER 263 = 1995, #422 = 1998): #353 ≈ 1996–97 and GBR 435 ≈ 1998. This is an inference: GBR sail numbers don't always equal hull numbers.
- N6, the "modified" boat built in 1996 to a Stephen Jones design, should not be treated as a class-legal Melges 24 (inference from its description).

### Gaps
- No access to YachtWorld, TheYachtMarket, Yachtall, Boatshop24, iNautia, TopBoats, Apollo Duck, DailyBoats, boot24.com, best-boats24, Cosas de Barcos, TopBarcos, Youboat or annoncesbateau.com: all returned 403 or a WAF/Cloudflare block. New listings there can't be ruled out.
- Swiss classifieds (ricardo, tutti, anibis): 403 or a Cloudflare challenge. No Swiss Melges 24 was found by search.
- Slovenia (bolha.com) and Croatia (Njuškalo) are behind Radware/ShieldSquare CAPTCHAs, which were not attempted.
- Hungary: hasznaltauto.hu returned a Cloudflare 403 and apro.sailing.hu returned 502/503.
- Spain/Portugal: milanuncios, wallapop and olx.pt were blocked. Greece: car.gr was blocked.
- Posting dates and VAT status are unknown for every snippet-only candidate.

## Key question 3: which sources were checked today and with what result

### Takeaway
- Every source that could be read returned zero non-Italian Melges 24 boats except Scanboat (GER 263).
- About half of the requested portals block automated access, so a manual browser pass is still needed on Apollo Duck, iNautia/TopBoats, YachtWorld, leboncoin, the Swiss portals, hasznaltauto.hu, bolha.com and DailyBoats.

### Cited Findings
**Readable today, no non-Italian Melges 24 boat found (OPENED):**
- [Rightboat Melges 24](https://www.rightboat.com/boats-for-sale/melges/24): "We're currently waiting for new listings in this category."
- [Band of Boats Melges](https://www.bandofboats.com/en/all-brands/melges): "0 ads out of 16383".
- [boat24 Melges 24](https://www.boat24.com/en/sailingboats/melges/melges-24/) and [boot24.ch Melges](https://www.boot24.ch/chde/segelboote/melges/): only the Italian 751393.
- [Scanboat "Melges"](https://www.scanboat.com/en/boat-market/boats?SearchCriteria.BoatModelText=Melges&SearchCriteria.Searched=true): only GER 263. Searching "White Formula" returns no Melges.
- [willhaben.at](https://www.willhaben.at/iad/kaufen-und-verkaufen/marktplatz?keyword=melges): "0 Anzeigen".
- [Jófogás](https://www.jofogas.hu/magyarorszag?q=melges): 36 fuzzy matches (clothing, books and so on), no Melges (WebFetch).
- [Hajómánia, sailboats up to 25 ft](https://hajomania.hu/aprohirdetes/vitorlas-hajo-25-labig) (all pages): no Melges, White Formula or Devoti.
- [bazos.cz](https://www.bazos.cz/search.php?hledat=melges): no results.
- [OLX.pl](https://www.olx.pl/oferty/q-melges/): 71 fuzzy matches (Limoges porcelain), no Melges (WebFetch).
- [2dehands.be](https://www.2dehands.be/q/melges+24/): 0 results.
- [Blocket](https://www.blocket.se/recommerce/forsale/search?q=melges): 5 sail ads, none for a Melges.
- [FINN](https://www.finn.no/mobility/search/boat?q=melges): 1 hit, a 2008 Melges 32 in Lysaker at 450,000 NOK.
- [Tori.fi](https://www.tori.fi/recommerce/forsale/search?q=melges): "Ei hakutuloksia" (no results).
- [Nettivene Melges](https://www.nettivene.com/purjevene/melges): 0.
- [DoneDeal.ie](https://www.donedeal.ie/all?words=melges): 0 (WebFetch).
- [Gumtree UK](https://www.gumtree.com/search?search_category=all&q=melges+24): "0 ads".
- [Boatsign (ex-waa2)](https://boatsign.com/for-sale/melges-24): 20 listings, none in Europe (US/AU only).
- [sailboatlistings.com](https://www.sailboatlistings.com/cgi-bin/saildata/db.cgi?db=default&uid=default&manufacturer=melges&view_records=1&sb=33&so=descend): US only.
- [Y&Y classifieds](https://www.yachtsandyachting.com/community/classifieds/): no Melges 24.
- [boat24 dealer Sailing One Design](https://www.boat24.com/en/dealers/2639/sailing-one-design/): only Melges 14/15/19.
- [xboat.fr](https://www.xboat.fr/2288-MELGES+MELGES+24.html): a spec/price-history page, not a live ad.

**Blocked today, snippets only:** YachtWorld (.com/.de/.it), TheYachtMarket, Yachtall (Cloudflare), Boatshop24, iNautia (all domains), TopBoats, Apollo Duck (.com/.co.uk/.ie/.eu), leboncoin, tutti/anibis/ricardo, hasznaltauto.hu (Cloudflare), bolha.com and njuskalo.hr (CAPTCHA), milanuncios, wallapop, olx.pt, car.gr, Cosas de Barcos, TopBarcos, Youboat, annoncesbateau.com, boot24.com, best-boats24, DailyBoats, keelindex, boatshed, boatsandoutboards, afloat.ie, apro.sailing.hu (502/503), boats.com and boattrader (US).

### Inferences
- If the coordinator needs a hand-check list, the priority order is:
  1. Apollo Duck: R2 Antrim 809407, N4 #353, N5 GBR 435.
  2. iNautia: R3 La Trinité, N7 La Flotte-en-Ré.
  3. leboncoin: R6 Cherbourg €9,000.
  4. YachtWorld: R8 Guernsey, to confirm it is gone.

### Gaps
- No dates could be obtained for any snippet-only listing.
- Seller identity was deliberately not recorded for private sellers. Only seller type is given.
