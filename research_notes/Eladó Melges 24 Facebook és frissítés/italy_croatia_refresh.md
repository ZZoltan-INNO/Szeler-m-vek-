# Melges 24 for sale in Italy and Croatia: status refresh, 2026-12-28

Scope and method. On 2026-12-28 I re-checked every Italian and Croatian Melges 24 listing from the 2026-11-21 report and searched for new ones. Tools used: headless Chromium through Playwright (default settings, no user-agent or header changes), WebFetch and web search. I did not try to get past any bot protection. Where a site blocked access I say so and fall back on search snippets.

Status labels:
- **OPENED**: I loaded the page myself on 2026-12-28.
- **SNIPPET**: search-engine text only.
- **BLOCKED**: the site refused access.

Subito ad pages no longer use `__NEXT_DATA__`. They now use the Next.js app-router stream (`self.__next_f.push`). From that embedded data I still read the exact timestamp, `"availability":"https://schema.org/InStock"`, `"type":"In vendita"`, `"company":false` (private seller) and the "Iva esposta" (VAT shown) field.

I recorded no private sellers' names, phone numbers or emails. Several ads display them.

## Q1. Status today of the listings found on 2026-11-21

### Takeaway
Six of the nine listings are confirmed still live and unchanged: all five Subito ads, the boat24 "Windbuster" (the same boat as one of the Subito ads), ITA 693 on usmelges24.com, and ITA 265, which is still published on melges24.it. None shows a price change or a sold mark. The other two could not be re-verified because the sites now block automated visitors: the iNautia Monfalcone 2001 boat and the Apollo Duck ITA 528. The melges24.it page itself is also behind a bot check, so ITA 265 was confirmed only through the site's WordPress API.

### Status table (2026-12-28)

| # | Boat | Year / builder | Asking price, VAT | Location | Seller type | Posted / updated | Status 28 Dec 2026 | Link |
|---|---|---|---|---|---|---|---|---|
| 1 | ITA 821 | 2011 / Devoti Performance (Czech Rep.) | €45,000 (unchanged); no VAT field shown | Trieste (TS) | private (`company:false`); same seller as ITA 636 | 2026-03-04 17:55:44 (unchanged) | **OPENED, live**, InStock, no sold mark | [Subito 638052101](https://www.subito.it/nautica/melges-24-trieste-638052101.htm) |
| 2 | ITA 636 | 2005 / Melges Performance (USA) | €35,000 (unchanged); no VAT field shown | Trieste (TS) | private; same seller | 2026-03-04 17:27:52 (unchanged) | **OPENED, live** | [Subito 638047790](https://www.subito.it/nautica/melges-24-trieste-638047790.htm) |
| 3 | hull no. 764 | 2008 / Devoti | €26,500, "LEGGERMENTE trattabile" (slightly negotiable; unchanged); no VAT field shown | Ancona (AN) | private | 2026-03-26 11:09:10 (unchanged) | **OPENED, live** | [Subito 640926455](https://www.subito.it/nautica/melges-24-barca-regata-ancona-640926455.htm) |
| 4 | no sail number given | not given | €16,500 (unchanged); "Iva esposta: No" | Pescara (PE) | private | 2026-02-28 08:09:15 (unchanged) | **OPENED, live** | [Subito 637450010](https://www.subito.it/nautica/melges-24-pescara-637450010.htm) |
| 5 | "Windbuster", no sail number | 1993 / Melges (US-built hull) | €12,500 (unchanged); "Iva esposta: No" | Laveno-Mombello (VA), Lago Maggiore | private | 2026-05-18 09:51:57 (unchanged) | **OPENED, live** | [Subito 647481609](https://www.subito.it/nautica/melges-24-varese-647481609.htm) |
| 5b | same boat on boat24 (751393) | 1993 / Melges | €12,500, "Negotiable"; no VAT statement | Italy, Lago Maggiore | "private seller from Italy" | posted 16/11/2026 | **OPENED (WebFetch), live**; 197 views in the last 7 days, 34 favourites (19 on 2026-11-21) | [boat24 751393](https://www.boat24.com/en/sailingboats/melges/melges-24/detail/751393/) |
| 6 | ITA 693 | year not stated / Melges Performance Sailboats US | €40,000 + sails on demand (unchanged); no VAT mention | "Italy" (no city) | private (owner) | "Posted: Tuesday, April 21, 2026" | **OPENED, live**; the only European boat on the US class page | [usmelges24.com/for-sale](https://usmelges24.com/for-sale) |
| 7 | ITA 265 | not stated | not stated | Italy (no city) | phone number only, probably private | WP post dated 2026-08-28, never modified | **live per WP API** (`"status":"publish"`); the HTML page was behind a bot-verification interstitial | [melges24.it ad](https://melges24.it/vendesi-ita265-pronta-per-regatare/); [WP API](https://melges24.it/wp-json/wp/v2/posts?per_page=20) |
| 8 | no sail number (possibly ITA 528) | 2001 / not stated | €24,000 (Nov snippet) | Monfalcone (GO) | private (Nov snippet) | unknown | **BLOCKED**: HTTP 403 "Web Application Firewall Block" in Chromium and in WebFetch; status unknown | [iNautia](https://www.inautia.com/used-boat-4634070141855991019755565010145.html) |
| 9 | ITA 528 | not stated | not readable | "Rome" (index title) | unknown | old ID | **BLOCKED**: "Access Denied" in Chromium and WebFetch. The search index still carries the title "Melges 24 for sale Italy … Melges 24 ITA 528", with no details | [Apollo Duck 558715](https://www.apolloduck.eu/boat/melges-24-for-sale/558715) |

### Cited Findings
- **ITA 821:** the ad text is unchanged: "Vendo Melges24 ITA821. Barca prodotta in Repubblica Ceca da Devoti Performance nel 2011". It describes the boat as in excellent condition and fully equipped for circuit racing, with "tutti gli upgrade, accessori, coperture, rimorchio, motore, vele" (all upgrades, accessories, covers, trailer, engine and sails), and viewable in Trieste. Embedded data: price 45000, InStock, `company:false`, date 2026-03-04 17:55:44. The seller profile shows "2 Annunci online" (2 ads online), "7 Affari conclusi" (7 completed deals), rating 4.9 and last login "8 ore fa" (8 hours ago). — [Subito 638052101](https://www.subito.it/nautica/melges-24-trieste-638052101.htm)
- **ITA 636:** "Vendo famoso Melges24 ITA636. Barca prodotta in USA da Melges Performance nel 2005", with "un palmare di vittorie e piazzamenti" (a record of wins and podiums). The equipment wording is the same as ITA 821's. Price 35000, InStock, date 2026-03-04 17:27:52, same seller. — [Subito 638047790](https://www.subito.it/nautica/melges-24-trieste-638047790.htm)
- **Hull 764:** "vendesi barca melges 24 del 2008 costruita da devoti, scafo n. 764, Albero carbonio nero" (black carbon mast). Sold with outboard, road trailer "già revisionato" (already inspected), running rigging optimised for class racing and many spare/training parts; equipment list on request. Text: "prezzo LEGGERMENTE trattabile, no offerte ridicole" (price slightly negotiable, no silly offers). Length field: 7 m. Date 2026-03-26 11:09:10. Seller last login "2 giorni fa" (2 days ago), 1 ad online. — [Subito 640926455](https://www.subito.it/nautica/melges-24-barca-regata-ancona-640926455.htm)
- **Pescara:** road trailer "revisionato e perfettamente marciante" (inspected and roadworthy). Two complete sail sets: a North Sails training set ("serie gialla") and an Olimpic Sails race set "come nuovo" (like new). New shrouds, some new spares and halyards, extra training sails, cradle ("invaso") optional. "Iva esposta: No". Date 2026-02-28 08:09:15. Seller last login "3 ore fa" (3 hours ago). — [Subito 637450010](https://www.subito.it/nautica/melges-24-pescara-637450010.htm)
- **Laveno-Mombello:** "Melges 24 ancora in buone condizioni, scafo americano secondo melges arrivata in italia nel 1993 completa di vele per regata e allenamento" (still in good condition; US hull; the second Melges to arrive in Italy, in 1993; comes with race and training sails). "Iva esposta: No". Date 2026-05-18 09:51:57. The seller account dates from May 2026, has 2 ads online and logged in "12 giorni fa" (12 days ago). — [Subito 647481609](https://www.subito.it/nautica/melges-24-varese-647481609.htm)
- **boat24 751393:** no sold or removed label, "Inquire now" button active. 1993, EUR 12,500 "Negotiable", Italy, Lago Maggiore, "Private seller from Italy", posted 16/11/2026, 197 views in the last 7 days, 34 favourites. The spec block is unchanged: 7.20 × 2.25 m, 800 kg, lifting keel with 500 kg ballast, 10 m carbon mast with lowering system, full-batten main, roller-reefing genoa. These dimensions still conflict with the class figures, as noted in the November report. — [boat24 751393](https://www.boat24.com/en/sailingboats/melges/melges-24/detail/751393/)
- **ITA 693:** "Price: €40.000 Euro + Sails on Demand; Location: Italy". "completely renovated by Dal Ferro in 2020", new Southern Spars mast and carbon rudder (2020), Honda 2.3 (2023), Balbi trailer with box. The sail options list is unchanged: 10 North 3Di sails from 2020–2023 at €1,000–2,800 each. "Posted: Tuesday, April 21, 2026". The class page now carries 13 ads; the other 12 are in the USA, including GBR 593, which is located in Detroit. — [usmelges24.com/for-sale](https://usmelges24.com/for-sale)
- **ITA 265 (WP API):**
  - Post 1612 "Vendesi ita265 pronta per regatare" ("ITA 265 for sale, ready to race") has status publish, date 2026-08-28T17:01:05, modified 2026-08-28T17:01:06. Its content is only a phone number.
  - No newer post in the ads category (category 16) exists. The latest ones are "Tactical available" (a crew-availability notice, 2026-04-22) and three sails/equipment posts from 2026-04-21 ("vendita materiale vario", "Vele usate 865 in vendita", "Vele North usate").
  - The newest post on the whole site is the 2026-11-02 notice of the elective general assembly.
  - The human-facing pages (the ad and /annunci/) returned only "Please wait while your request is being verified..." in Chromium. — [melges24.it WP API](https://melges24.it/wp-json/wp/v2/posts?per_page=20); [melges24.it ad](https://melges24.it/vendesi-ita265-pronta-per-regatare/)
- **iNautia:** HTTP 403 "Web Application Firewall Block" for both the Monfalcone ad and the Italian Melges 24 model page, in Chromium and in WebFetch. — [iNautia ad](https://www.inautia.com/used-boat-4634070141855991019755565010145.html); [iNautia IT Melges 24](https://www.inautia.com/it/barche-in-vendita/marca-melges/modello-24/)
- **Apollo Duck 558715:** "Access Denied: error code …" in Chromium and WebFetch. A search result still lists it as "Melges 24 for sale Italy … Melges 24 ITA 528 – Apollo Duck". — [Apollo Duck 558715](https://www.apolloduck.eu/boat/melges-24-for-sale/558715)

### Inferences
- Nothing changed in five weeks. Not one price moved, and every Subito timestamp is identical to November's. The Subito ads are now 7–10 months old and the US class ad about 8 months old. The ads stay live and the sellers are active (recent logins), which points to slow demand at these prices and room to negotiate. This is an inference, not seller-stated.
- The Trieste seller still shows "2 Annunci online". Both boats are therefore still offered: neither sold in the meantime and neither ad was withdrawn.
- On boat24 the Windbuster's favourites rose from 19 to 34 in five weeks, so interest exists, but there is no sign of a sale.
- The iNautia Monfalcone boat and Apollo Duck ITA 528 should now be treated as "unverifiable". There is no evidence they sold, but none that they are live either. The Monfalcone ITA 528 Subito ad has been gone since November.

### Gaps
- iNautia, Apollo Duck, YachtWorld.it, TopBoats, Boatshop24, Yachtall and DailyBoats returned 403, a Cloudflare challenge or Access Denied on 2026-12-28. Listings there could not be read.
- The melges24.it HTML pages were behind a bot-verification page. ITA 265's live status rests only on the WP API. Its price, year and location remain unknown.
- The members-only marketplace on melges24.it was not accessible.

## Q2. New Italian Melges 24 listings since 2026-11-21

### Takeaway
No new Italian Melges 24 boat ad appeared on Subito, boat24, the US class page or melges24.it after 2026-11-21. The newest Italian Melges 24 boat ad on Subito is still the 2026-05-18 Lago Maggiore one. One additional lead surfaced from search snippets only: a Facebook Marketplace ad for **GBR 822 (2011 Devoti, €45,000, Lake Garda)**. The boat raced in 2026 under a new name with a new Irish/British team, so the ad is probably stale. It is unverified because Facebook requires a login.

### Cited Findings
- Subito searches, opened 2026-12-28:
  - **"melges 24"** in Nautica (boats): 7 results, the same set as in November. They are the 5 Melges 24 ads above plus "Barca a vela ultimate 30 regata/crociera" (€33,000, Sesto Calende) and "Invaso barca vela cabinato este 24 carrello" (a cradle, €600, Dongo). — [Subito "melges 24"](https://www.subito.it/annunci-italia/vendita/nautica/?q=melges+24)
  - **"melges"** in Nautica: 10 results. The extra ones are non-Melges-24 items: "Melges 32 Imbarcazione a vela da regata" (€65,500, Trieste), boat covers (€165, Rome) and "Vele x Star" (Star sails, €500, Milan). — [Subito "melges"](https://www.subito.it/annunci-italia/vendita/nautica/?q=melges)
  - **"melges24"**: 2 results, the two Trieste boats. — [Subito "melges24"](https://www.subito.it/annunci-italia/vendita/nautica/?q=melges24)
  - **"melges"** in all categories: 11 results. The only new Melges-24-related item is an accessory: "Melges 24 Tack Deflector", €24, Angera (VA). — [Subito all categories "melges"](https://www.subito.it/annunci-italia/vendita/usato/?q=melges)
- **boat24:**
  - The Melges 24 model page shows one used boat, 751393, plus two catalog entries (248090, 247043) that are not individual sale listings. — [boat24 Melges 24](https://www.boat24.com/en/sailingboats/melges/melges-24/)
  - The Melges brand page reports 28 listings. The only Melges 24 in Italy is 751393, and there are none in Croatia or Slovenia. 8 of the 28 were not in the fetched content. — [boat24 Melges](https://www.boat24.com/en/sailingboats/melges/)
  - The "Melges 24 OD" model page shows no results. — [boat24 Melges 24 OD](https://www.boat24.com/en/sailingboats/melges/melges-24-od/)
- **Band of Boats:** "0 ads out of 16383 meet your criteria" for Melges. — [Band of Boats](https://www.bandofboats.com/en/all-brands/melges)
- **Listingsport** (Italian page):
  - 4 rows, 3 boats: a 1997 boat in Portland (USA), a 2000 boat in Konstanz (Germany, boat24 670226), and a 2007 boat on Apollo Duck 833986. None is in Italy or Croatia. Stats: 3 published in the last 90 days, 9 in the last 12 months, 12-month median asking price €26,567. — [Listingsport IT](https://www.listingsport.com/it/sailboats/melges/24/for-sale)
  - A search snippet places Apollo Duck 833986 in Charlevoix, MI, USA (hull #702, US$48,500). — [Apollo Duck search result](https://yachts.apolloduck.com/boat.phtml?id=809407) (snippet attribution is mixed; not opened)
- **NEW LEAD, SNIPPET only, Facebook Marketplace "Melges 24 GBR-822 – Sailboats – Garda, Veneto":**
  - Search-engine summaries say: €45,000, built by Devoti Sailing in 2011, "currently in Lake Garda waiting for the new owner", posted about 15 weeks before it was indexed. The index date is unknown.
  - Opening the URL in Chromium and WebFetch redirected to the Facebook login page.
  - Seller type and exact posting date are unknown. — [FB Marketplace item 1721629108385447](https://www.facebook.com/marketplace/item/1721629108385447/)
- **GBR 822 history:**
  - As "Black Seal" it won the final 2021 European Sailing Series (ESS) event in Trieste and placed 2nd at the 2022 ESS event 4 in Riva del Garda, Italy. — [sail-world photo 371859](https://www.sail-world.com/photo/371859); [melges24.com Riva 2022](https://www.melges24.com/2022-melges-24-european-sailing-series-2022-ita-melges-24-tour-riva)
  - In 2026 "GBR 822 – Adrenaline", sailed by a team new to the class (Howth Yacht Club, Ireland), finished 8th at the European Championship in Tønsberg (29 Aug – 4 Sep 2026). — [afloat.ie](https://afloat.ie/sail/sailing-clubs/howth-yacht-club/item/72868-howth-s-darren-wright-eighth-at-melges-24-europeans); [sail-world day 4](https://www.sail-world.com/news/299445/)
  - The November report had already noted, citing melges24.com, that a British crew sailed "Adrenaline" (ex-"Black Seal") for the first time in Croatia in 2026. — [melges24.com](https://www.melges24.com/news/ante-cesic-and-razjaren-crew-defend-melges-24-croatian-title)
- **Web searches:** "Melges 24" vendesi, "vendo Melges 24 barca", "Melges 24 in vendita Italia barca usata 2026" and "Melges 24 for sale Italy Trieste/Garda/Croatia December 2026" surfaced only the known items: the Subito ads, ITA 265, ITA 693, old YachtWorld.it entries in the USA and Guernsey, and the 2016 acquadimare.net ITA 122 ad marked "VENDUTO" (sold). They also surfaced the GBR 822 FB lead. — [Subito](https://www.subito.it/annunci-italia/vendita/nautica/?q=melges+24); [melges24.it](https://melges24.it/vendesi-ita265-pronta-per-regatare/); [YachtWorld.it](https://www.yachtworld.it/barche-in-vendita/marca-melges/modello-24/); [acquadimare.net](https://www.acquadimare.net/tag/melges-24/)
- **Blocked on 2026-12-28:** eBay.it (403), Bakeca (403), YachtWorld.it (403), iNautia IT (403), TopBoats (403), Boatshop24 IT (403), Yachtall (403), DailyBoats (Cloudflare "Performing security verification"), Apollo Duck .eu and .it search pages ("Access Denied"). — [eBay.it](https://www.ebay.it/sch/i.html?_nkw=melges+24); [Bakeca](https://www.bakeca.it/annunci/tutte-le-categorie/?keyword=melges+24); [DailyBoats](https://dailyboats.com/us/boats-for-sale/make-melges/model-melges-24/)

### Inferences
- The GBR 822 FB ad most likely belongs to the sale that took the boat from its previous (Black Seal) owner to the new Irish/British team, which campaigned it in Croatia (spring 2026) and Norway (Aug–Sep 2026). If so, it is stale or sold. The alternative is that the new team relisted it at Garda after the Europeans; this cannot be excluded without seeing the ad's date. Treat it as **uncertain, probably stale**. If live, it would be a direct comparator to ITA 821: same year, same builder, same €45,000 price.
- The Italian market is static at year-end: the same five Subito boats plus ITA 693 and ITA 265. No post-season wave of new ads has appeared yet.

### Gaps
- The GBR 822 ad's posting date, live/sold status, seller type, VAT and equipment are unknown (Facebook login wall). The Facebook/Instagram researcher should check it.
- Listings that exist only on blocked broker sites (iNautia, YachtWorld, TopBoats, Apollo Duck, DailyBoats) could not be enumerated. A new Italian listing there would be missed.

## Q3. Croatia (and Slovenia): any for-sale Melges 24 now?

### Takeaway
No Croatian or Slovenian Melges 24 for-sale listing was found on 2026-12-28. Index Oglasi still returns 0 hits, with a working positive control. Njuškalo, Bolha and Plavi oglasnik all blocked the visit:
- Njuškalo: ShieldSquare/PerfDrive CAPTCHA, as before.
- Bolha: the same CAPTCHA, although it worked in November.
- Plavi oglasnik: Cloudflare block.

The class site cromelges24.hr has posted only 2027 Worlds and calendar news, with no sale notices.

### Cited Findings
- **Njuškalo** search "melges" redirected to validate.perfdrive.com, a page headed "Riješi CAPTCHA-u" (Solve the CAPTCHA) that suggests an "anonymous private/proxy network". Not solved, by policy. — [Njuškalo search](https://www.njuskalo.hr/index.php?ctl=search_ads&keywords=melges)
- **Index Oglasi:**
  - "melges": "0 oglasa – Ovdje nema oglasa!" (0 ads – no ads here). — [Index "melges"](https://www.index.hr/oglasi/pretraga?searchQuery=%257B%2522text%2522%253A%2522melges%2522%252C%2522sortOption%2522%253A7%257D&search_type=ai&search_query=melges)
  - "melges 24": 0 ads. — [Index "melges 24"](https://www.index.hr/oglasi/pretraga?searchQuery=%257B%2522text%2522%253A%2522melges%252024%2522%252C%2522sortOption%2522%253A7%257D&search_type=ai&search_query=melges%2024)
  - Control search "jedrilica" (sailboat): 105 ads, 46 of them under NAUTIKA › Plovila (boats). — [Index "jedrilica"](https://www.index.hr/oglasi/pretraga?searchQuery=%257B%2522text%2522%253A%2522jedrilica%2522%252C%2522sortOption%2522%253A7%257D&search_type=ai&search_query=jedrilica)
- **Plavi oglasnik:** HTTP 403 Cloudflare "Sorry, you have been blocked". — [oglasnik.hr](https://oglasnik.hr/?search=melges)
- **Bolha.com (Slovenia):** both "melges" and the control "jadrnica" redirected to a PerfDrive CAPTCHA ("Ups! Nekaj je šlo narobe", Oops, something went wrong). It worked on 2026-11-21. — [Bolha "melges"](https://www.bolha.com/search/?keywords=melges)
- **cromelges24.hr news** since the November report:
  - **2026-12-09:** registration is open for the 2027 MARINA 21 Melges 24 Worlds at Marina Polesana, Pula, 29 May – 5 June 2027. The Pre-Worlds, which double as the Croatian Championship, are in Pula on 14–16 May 2027; the Opatija ESS event is on 2–4 April 2027; the early-bird entry deadline is 1 March 2027. The post says nothing about boats for sale, charter or ownership changes. — [cromelges24.hr, 9 Dec](https://cromelges24.hr/2026/12/09/marina-21-melges-24-svjetsko-prvenstvo-2027/)
  - **2026-11-10:** the 2027 CRO M24 Cup calendar, five regattas across Biograd, Opatija, Pula and Trogir. — [cromelges24.hr news](https://cromelges24.hr/novosti/)
  - No post offers a boat for sale. — [cromelges24.hr news](https://cromelges24.hr/novosti/)
- **Croatian-language web searches:** "Melges 24" prodaja jedrilica, "Melges 24" na prodaju and njuskalo melges 24 jedrilica prodajem returned no Croatian listing. Results were news (more.hr, nacional.hr, cyr.com.hr), aggregators (Listingsport HR, a global aggregate) and non-European ads (USA, Australia, Norway). — [more.hr](https://more.hr/blog/cro-melges-24-cup-melgesi-su-i-dalje-vrh-jedrenja-u-hrvatskoj/); [Listingsport HR](https://www.listingsport.com/hr/sailboats/melges/24)
- **Background from a search summary (not opened):** a 2023-era more.hr article says two leading Croatian sailors bought a nearly new boat in Germany and sold their previous Melges 24 to a local owner. The boat stayed in Croatia. — [more.hr](https://more.hr/blog/auto-skicahttps-more-hr-wp-admin-post-phppost20272actionedit/)

### Inferences
- Croatian Melges 24s continue to change hands privately within the fleet, not through public classifieds. With the home Worlds in Pula in May–June 2027 and registration now open, owners have every reason to keep their boats until then. A Croatian for-sale wave is more likely after June 2027. This is an inference.
- Bolha.com newly blocking automated visits means Slovenia is now unverified rather than confirmed empty.

### Gaps
- Njuškalo (the largest Croatian classifieds site), Plavi oglasnik and Bolha could not be checked. A human needs to search "melges" in a normal browser: Njuškalo under Nautika › Jedrilice, and Bolha.
- Croatian Facebook groups and the class's Facebook page were not checked; that is another researcher's scope.
- Bazar.hr and club noticeboards (JK Labud, JK Mornar, JK Opatija) were not re-checked in this round.
