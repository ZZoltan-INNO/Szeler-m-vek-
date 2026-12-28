# Melges 24 for sale in Europe on Facebook and Instagram (re-check, 2026-12-28)

Method and access rules: anonymous visitor only. No login, no account, no cookie injection, no user-agent spoofing, no CAPTCHA solving. Tools used: the WebSearch tool (about 20 queries in English, Italian, Hungarian, Croatian, German, French, Danish and Swedish), WebFetch, curl, and the pre-installed headless Chromium (Playwright, default settings). "Opened" means I loaded the URL myself. "Snippet" means the data comes only from a search-engine result title or summary. DuckDuckGo's HTML endpoint returned a CAPTCHA ("Select all squares containing a duck"), so I stopped using it. Bing ignored the `site:` operator.

**Bottom line:** Facebook and Instagram add **one new European boat**: a Facebook Marketplace ad for **GBR 822** (2011 Devoti, €45,000, Garda, Veneto). Its details come only from search snippets, because the item page redirects to the Facebook login. The same hull raced the 2026 European Championship in September 2026 under a new Irish team, so it has **probably been sold or chartered**. No other European Melges 24 sale post was found on Facebook or Instagram. The IM24CA "Melges 24 Marketplace" group and most national class pages redirect to the login page.

## KQ1. "Melges 24 Marketplace" group: public or private, readable without login, boats offered in 2026?

### Takeaway
The group cannot be read without logging in. WebFetch and headless Chromium both land on the Facebook login page, and no search engine returned a single indexed group post. One search-tool summary called it a "public group" with 5.9K+ followers, but it gave no source URL. Its privacy status is therefore unverified, and no 2026 boats in the group could be identified.

### Cited Findings
- IM24CA's class pages link to the group as the class "Marketplace in Facebook", next to the international page and the national pages, e.g. [melges24.com/italy](https://www.melges24.com/italy), [melges24.com/croatia](https://www.melges24.com/croatia), [melges24.com/hungary](https://www.melges24.com/hungary) (links extracted with curl on 2026-12-28) — [Facebook group](https://www.facebook.com/groups/melges24marketplace)
- **Opened, WebFetch:** the group URL returned the "Log into Facebook" page. It showed no Public/Private label, member count, description or posts — [facebook.com/groups/melges24marketplace](https://www.facebook.com/groups/melges24marketplace)
- **Opened, headless Chromium:** both `/groups/melges24marketplace` and `/groups/melges24marketplace/about` redirected to `facebook.com/login/?next=…` — [group](https://www.facebook.com/groups/melges24marketplace); [about](https://www.facebook.com/groups/melges24marketplace/about)
- **Search:** `site:facebook.com/groups/melges24marketplace` returned only Wikipedia pages, with no group posts indexed — [Facebook group](https://www.facebook.com/groups/melges24marketplace)
- **Snippet only, unverified:** one WebSearch summary said a "public group, 'Melges 24 Marketplace', lists 5.9K+ followers" and quoted a sample post "1994 Melges 24 for sale, excellent club racer". The summary listed no group URL. A 1994 club-racer boat matches the description of the Québec (Canada) Marketplace ad, which is not European — [Québec Marketplace item](https://www.facebook.com/marketplace/item/973567978184929/)
- This conflicts with an earlier note that called the group "a closed group" — [earlier note, italy_class_brokers_fleet.md, citing melges24.com](https://www.melges24.com)

### Inferences
- In practice the group behaves as login-only for anonymous visitors, whatever its nominal privacy setting. Even a "public" Facebook group needs a logged-in session to show its feed.
- If the "1994 … excellent club racer" text is the Québec boat, the snippet is about a North American boat and says nothing about European supply.

### Gaps
- Group privacy setting, member count, and every 2026 post in the group. A manual check by a logged-in human is needed.
- IM24CA's other marketplace (membos.com/melges24) was not re-checked in this round. It belongs to other researchers and returned 502 in November.

## KQ2. National class and fleet pages/groups: do their public 2025–2026 posts mention boats for sale?

### Takeaway
Only two class pages render for an anonymous visitor: the international IM24CA page and CRO Melges24 (Split). Even those show only their single latest post, and neither is a sale post. The Hungarian, Swiss, Danish, UK, Norwegian and Swedish pages and groups redirect to the login page. No public post in any language ("for sale", "vendesi", "eladó", "prodaje se", "zu verkaufen", "à vendre", "til salg", "till salu") advertising a European Melges 24 was found.

### Cited Findings
- **IM24CA page (opened, Chromium, rendered):** "International Melges 24 Class Association", 9,141 followers. The only visible post is a 23 Dec 2026 season's-greetings message ("To Our Melges 24 Family Around the World"), not a sale. Further posts need login ("See more from …") — [facebook.com/World.of.Melges24](https://www.facebook.com/World.of.Melges24/)
- **CRO Melges24 (opened, Chromium, rendered):** "CRO Melges24 | Split", 2,792 followers, "Cro M24 fleet and M24 lovers". The only visible post is a 16 Dec 2026 "December Magic" video about the coming season, not a sale. The rest needs login — [facebook.com/cromelges24](https://www.facebook.com/cromelges24)
- **Hungarian class page:** Chromium redirected to login on both attempts. WebFetch returned only the title "Hungarian Melges 24 Class", with no posts — [facebook.com/hungarymelges24](https://www.facebook.com/hungarymelges24/)
- **Redirected to the login page (opened, Chromium):** Switzerland [facebook.com/melges.24.ch](https://www.facebook.com/melges.24.ch/) (two attempts), Denmark [facebook.com/Melges24DK](https://www.facebook.com/Melges24DK/), UK [facebook.com/melges24uk](https://www.facebook.com/melges24uk/), Norway [facebook.com/melgesnorway](https://www.facebook.com/melgesnorway/), the Swedish group linked by IM24CA [facebook.com/groups/340874875999008](https://www.facebook.com/groups/340874875999008/), and the ITA 636 boat page [facebook.com/Melges24ITA636](https://www.facebook.com/Melges24ITA636/)
- **Where the national links come from (curl on the IM24CA country pages):**
  - Switzerland → melges.24.ch — [melges24.com/switzerland](https://www.melges24.com/switzerland)
  - Denmark → Melges24DK — [melges24.com/denmark](https://www.melges24.com/denmark)
  - Sweden → group 340874875999008 — [melges24.com/sweden](https://www.melges24.com/sweden)
  - UK → melges24uk — [melges24.com/great-britain](https://www.melges24.com/great-britain)
  - Norway → melgesnorway (FB and Instagram) — [melges24.com/norway](https://www.melges24.com/norway)
  - No national Facebook link was found for Austria, Germany, Slovenia, Finland or France — [melges24.com/austria](https://www.melges24.com/austria); [melges24.com/slovenia](https://www.melges24.com/slovenia); [melges24.com/germany](https://www.melges24.com/germany)
- **Italy:** IM24CA's Italy page links Instagram @melges24_italy but no Italian Facebook page — [melges24.com/italy](https://www.melges24.com/italy). The melges24.it homepage contains only generic facebook.com and instagram.com links — [melges24.it](https://melges24.it/). A search for "Classe Italiana Melges 24" / "Melges 24 Italia" on Facebook found no page URL — [Italian class AGM report 2025](https://www.melges24.com/sites/default/files/2025-11/ITA_MELGES%2024%20ITALIAN%20CLASS%20REPORT%20FOR%20AGM%202025.pdf)
- **Hungary:** a search for a "Melges 24 Hungary" / "Magyar Melges 24 Flotta" Facebook group found no such group, only melges24.com and sail-world articles about the Balaton fleet — [melges24.com/hungary](https://melges24.com/hungary)
- **Language searches:** `site:facebook.com "Melges 24"` combined with vendesi, eladó, prodaje/prodajem/"na prodaju", "zu verkaufen"/verkaufe/"à vendre"/"til salg"/"till salu", or "in vendita"/vendo/venduto/sold returned only class pages, unrelated Marketplace items (an apartment in Ittiri, a card in Mediglia, items in Colmar and Metz) or Wikipedia. The one exception is the GBR 822 item (KQ3) — [Hungarian class page result](https://www.facebook.com/hungarymelges24/); [unrelated Ittiri item](https://www.facebook.com/marketplace/item/995042348692720/)

### Inferences
- Rendering is inconsistent across requests: some pages render and others redirect. Even when a page renders, only the newest post is shown, so anonymous access cannot surface older sale posts on class pages.
- The Croatian fleet's public year-end post is about next season, not about boats for sale. This fits the earlier finding that Croatian boats change hands privately ahead of the 2027 Pula Worlds.

### Gaps
- The feeds of all national pages and groups, the Hungarian page above all. They need a manual check by a logged-in human.
- No Italian Facebook class page URL could be confirmed. The class seems to use Instagram (@melges24_italy) and its members-only web marketplace instead.

## KQ3. Indexed Facebook Marketplace item pages for Melges 24 in Europe

### Takeaway
Exactly **one** European Marketplace item is indexed: **"Melges 24 GBR-822 – Sailboats – Garda, Veneto", €45,000**. It is **new**: it is not among the boats in the November 2026 reports. Race results show the hull competing for an Irish team at the September 2026 Europeans, so the boat has **probably changed hands or been chartered**. Treat its status as unclear or probably sold. All other indexed Marketplace Melges 24 items are in North America.

### Cited Findings
- **GBR-822, Garda (Veneto), Italy.** The title appeared in four separate searches. Details below are snippet-only, combined from several WebSearch summaries:
  - Price: €45,000.
  - Builder and year: Devoti Sailing, 2011.
  - Sails: 1 North 3Di mainsail, 2 North 3Di jibs, 2 North spinnakers.
  - Trailer: Balbi.
  - Storage: "stored indoors"; "currently in Lake Garda waiting for the new owner".
  - Condition: "Used – like new".
  - Posted "15 weeks ago" relative to an unknown crawl date.
  - VAT, outboard, seller type and exact post date are not shown. The seller is presumably private, being a Marketplace ad, but this is not confirmed.
  - Source: [facebook.com/marketplace/item/1721629108385447](https://www.facebook.com/marketplace/item/1721629108385447/)
- **Opened, not readable:** WebFetch returned the "Log into Facebook" page with no listing data, and headless Chromium redirected to `facebook.com/login/?next=…/marketplace/item/1721629108385447/`. None of the details above could be verified on the page itself — [Marketplace item](https://www.facebook.com/marketplace/item/1721629108385447/)
- **Hull history.** "Black Seal GBR822", owned by a UK owner and steered by an Italian helm, won the final regatta of the 2021 Melges 24 European Sailing Series in Trieste — [melges24.com news 2021](https://www.melges24.com/news/melges-24-european-sailing-series-2021-melgina-and-white-room-are-champions-series-black-seal)
- **Racing in 2026.** In 2026, GBR 822 raced as "Adrenaline" for a Howth Yacht Club (Ireland) skipper, described as new to the class, and finished 8th at the 2026 Melges 24 European Championship in Tønsberg, Norway, in September 2026. Source: snippets of — [Afloat 72868](https://afloat.ie/sail/sailing-clubs/howth-yacht-club/item/72868-howth-s-darren-wright-eighth-at-melges-24-europeans); [Afloat 72877](https://afloat.ie/sail/sailing-clubs/howth-yacht-club/item/72877-howth-s-adrenaline-seals-eighth-at-melges-24-europeans). Afloat itself returned HTTP 403 to WebFetch.
- **Opened, ESS 2026 ranking PDF (file dated 01.10.2026, 10 events):** "30 GBR 822 ADRENALINE", 1 event, 8th at Tønsberg (42 pts). The boat sailed no other 2026 ESS event, including Riva on Lake Garda — [ESS 2026 ranking](https://www.melges24.com/sites/default/files/2026-10/2026-M24ESS-Ranking_01102026_10events_0.pdf)
- **Comparison with known boats.** The GBR 822 ad's year, builder and price (2011, Devoti, €45,000) are identical to the Subito ad for ITA 821 "Raffica" (Trieste). The hull numbers are consecutive, but they are different boats: different sail number, location and sail description — [Subito 638052101](https://www.subito.it/nautica/melges-24-trieste-638052101.htm)
- **Side finding on ITA 821, from the same ESS PDF (opened):** the boat appears as "AUT 821 RAFFICA", with 3 events: Trieste 11th, Riva 23rd and Pula 10th (ESS event 10). The Trieste and Riva places match the earlier report's ITA 821 results. So the boat raced to the end of the 2026 ESS season, now listed under the AUT nationality code — [ESS 2026 ranking](https://www.melges24.com/sites/default/files/2026-10/2026-M24ESS-Ranking_01102026_10events_0.pdf)
- **Non-European Marketplace items found, excluded:**
  - "Bateau Melges 24", Québec, CA$19,000, 1994, trailer, 3 spinnakers, 2 mains, 2 jibs; snippet only — [item 973567978184929](https://www.facebook.com/marketplace/item/973567978184929/)
  - Two 1994 boats around Boston/Milford, MA ($17,500–19,500) on US Marketplace category pages; snippet only — [Lynn, MA](https://www.facebook.com/marketplace/107453995950866/sailboats/); [West Upton](https://www.facebook.com/marketplace/111663765518708/sailboats/)
- **Marketplace search pages:** a Budapest search URL redirected to login (opened, Chromium) — [facebook.com/marketplace/budapest/search?query=melges 24](https://www.facebook.com/marketplace/budapest/search?query=melges%2024). Searches combining "facebook marketplace Melges 24" with Trieste, Garda, Monfalcone, Split or Balaton returned only the GBR-822 item — [GBR-822 item](https://www.facebook.com/marketplace/item/1721629108385447/)

### Inferences
- **GBR 822's sale status.** The ad was probably posted in 2025 or the first half of 2026. "Waiting for the new owner" fits a winter or off-season ad while the boat was stored indoors at Garda. Its first and only 2026 ESS appearance came in September, with a team new to the class. That makes it **likely that the Garda ad led to a sale (or charter) to the Irish team**. If so, the boat is no longer on the market. This is an inference: no source says "sold" or "venduto".
- **GBR 822 as a price anchor.** Even if sold, the ad is a useful reference: €45,000 for a 2011 Devoti with a full North 3Di race inventory and a Balbi trailer. That matches the €45,000 asked for the 2011 Devoti ITA 821 on Subito.
- **Search coverage.** Search engines index only a tiny fraction of Facebook Marketplace items, and items fall out of the index once removed. One indexed European item therefore says little about how many European Melges 24s are actually on Marketplace.

### Gaps
- The GBR-822 ad's exact post date, whether it is still live, the seller type, VAT, and whether it includes an outboard. All need a logged-in check.
- Whether the Irish team bought or chartered GBR 822. The Afloat articles were not readable (403).
- No other European Marketplace items could be found. Marketplace search by city needs a login.

## KQ4. Public Facebook posts from dealers, brokers, sail lofts or sailors advertising a Melges 24

### Takeaway
None found. Searches combining Melges 24 with Devoti, Dal Ferro, Hein Ruyten or generic sale words returned classified sites and dealer web pages, not Facebook posts.

### Cited Findings
- The search "Melges 24" facebook with Devoti / Dal Ferro / Hein Ruyten and vendita / "for sale" returned:
  - the US class classifieds, with ITA 693 renovated by Dal Ferro at €40,000;
  - Hein Ruyten's web page, which presents the yard as a Melges dealer since 2006;
  - aggregators.
  - No Facebook post appeared — [usmelges24.com/for-sale](https://usmelges24.com/for-sale); [heinruyten.com](https://heinruyten.com/hein-ruyten-one-design/melges/)
- The search "Melges 24" facebook post "for sale" Europe 2025 returned boat24, DailyBoats and usmelges24.com, but no Facebook posts — [boat24 Melges 24](https://www.boat24.com/en/sailingboats/melges/melges-24/)
- The only Facebook video surfaced was a sailing clip ("Melges 24 downwind at 20+ kn") on the Zerogradinord page, not a sale — [Zerogradinord video](https://www.facebook.com/Zerogradinord/videos/melges-24-downind-at-20-kn/2373523582665670/)

### Inferences
- European dealers and lofts do not seem to post Melges 24 boats publicly on Facebook in a way search engines index. Any such posts would be inside groups.

### Gaps
- Facebook pages of individual lofts and yards (Dal Ferro, North Sails Italia, Hein Ruyten, Devoti) were not opened one by one. With most pages redirecting to login, little would be readable anyway.

## KQ5. Public Instagram posts or reels advertising a Melges 24 for sale in Europe

### Takeaway
None found. Instagram is mostly behind a login. One class profile rendered once without posts, and later requests were redirected to the login page, with a URL flag ("is_from_rle") that suggests rate limiting, so I stopped. Searches returned no indexed Instagram sale posts.

### Cited Findings
- **@melges24_italy:** on the first request, the profile header rendered: 956 followers, 190 posts, bio "Classe Italiana Melges 24", and highlights "TRIESTE 2026", "WORLD 2025", "RIVA", "TRIESTE". The post grid did not render ("Show more posts …"), and a second request was redirected to `accounts/login/?…&is_from_rle` — [instagram.com/melges24_italy](https://www.instagram.com/melges24_italy/)
- **@cromelges24 and @worldofmelges24:** both redirected to the Instagram login page (opened, Chromium) — [instagram.com/cromelges24](https://www.instagram.com/cromelges24/); [instagram.com/worldofmelges24](https://www.instagram.com/worldofmelges24/)
- **@hungarian_melges_24_class (HMCA):** rendered, with 18 followers and a single post dated 27 Nov 2018. There are no sale posts — [instagram.com/hungarian_melges_24_class](https://www.instagram.com/hungarian_melges_24_class/)
- **Searches:**
  - `site:instagram.com "Melges 24"` combined with vendesi, "for sale" or "in vendita" returned only an unrelated Italian classifieds account — [instagram.com/il_mercato21](https://www.instagram.com/il_mercato21/)
  - "instagram Melges 24 for sale reel 2026" returned only US classifieds — [usmelges24.com/for-sale](https://usmelges24.com/for-sale)

### Inferences
- Instagram is not a practical channel for finding European Melges 24 sale ads without an account. The class accounts post racing content.

### Gaps
- The post grids and captions of @melges24_italy, @cromelges24 and @melgesnorway were not readable. Hashtags such as #melges24forsale need a login.

## KQ6. Which Facebook and Instagram sources are readable without login (2026-12-28)

### Takeaway
Of the sources tried, only two Facebook pages (IM24CA and CRO Melges24) and two Instagram profile headers (@melges24_italy, @hungarian_melges_24_class) rendered anonymously, and none showed more than the newest post. The Marketplace group, Marketplace items and searches, and the HU/CH/DK/UK/NO/SE class pages need login.

### Cited Findings
| Source | Result (anonymous) | Link |
|---|---|---|
| "Melges 24 Marketplace" group (+ /about) | login redirect (Chromium); login page (WebFetch) | [link](https://www.facebook.com/groups/melges24marketplace) |
| Marketplace item GBR-822 | login redirect; data only from search snippets | [link](https://www.facebook.com/marketplace/item/1721629108385447/) |
| Marketplace search (Budapest) | login redirect | [link](https://www.facebook.com/marketplace/budapest/search?query=melges%2024) |
| IM24CA page | **renders**: header + newest post (23 Dec 2026) | [link](https://www.facebook.com/World.of.Melges24/) |
| CRO Melges24 (Split) | **renders**: header + newest post (16 Dec 2026) | [link](https://www.facebook.com/cromelges24) |
| Hungarian Melges 24 Class | login redirect (2 attempts); WebFetch title only | [link](https://www.facebook.com/hungarymelges24/) |
| Melges 24 Switzerland | login redirect (2 attempts) | [link](https://www.facebook.com/melges.24.ch/) |
| Melges 24 Denmark | login redirect | [link](https://www.facebook.com/Melges24DK/) |
| Melges 24 UK | login redirect | [link](https://www.facebook.com/melges24uk/) |
| Melges Norway | login redirect | [link](https://www.facebook.com/melgesnorway/) |
| Sweden class group | login redirect | [link](https://www.facebook.com/groups/340874875999008/) |
| ITA 636 boat page | login redirect (earlier round: title only) | [link](https://www.facebook.com/Melges24ITA636/) |
| Instagram @melges24_italy | header only once, then login redirect | [link](https://www.instagram.com/melges24_italy/) |
| Instagram @cromelges24, @worldofmelges24 | login redirect | [link](https://www.instagram.com/cromelges24/) |
| Instagram @hungarian_melges_24_class | renders (1 post, 2018) | [link](https://www.instagram.com/hungarian_melges_24_class/) |

### Inferences
- A logged-in human would need about 30 minutes to cover the real gaps: the Marketplace group feed, the GBR-822 item, a Marketplace search for "Melges 24" around Garda, Trieste, Balaton and Split, and the Hungarian and Croatian class pages.

### Gaps
- Nothing behind the login was seen. Supply that exists only in the Facebook group remains invisible to this research.
