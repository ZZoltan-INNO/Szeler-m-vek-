# Mélykutatás: ingatlan.com, ingatlanbazar.hu, Jófogás (2026. dec. 7.)

## Hozzáférés és módszer
- Mindhárom portál **letiltja az automatikus lekérést**: az ingatlan.com és a realestatehungary.hu 403-at ad, a Jófogás 429/202-t, az ingatlanbazar listaoldalai 403-at. A headless böngészős megnyitást a munkakörnyezet engedélyezési szabálya „jogosulatlan hozzáférésként” letiltotta, ezért **a védelmet nem kerültük meg**.
- Helyette négy legitim utat használtunk:
  1. **Albifigyelő-lefedettség.** Az Albifigyelő maga gyűjti mindhárom portált. Győr elmúlt ~32 napjának 278 kiadó hirdetéséből **151 ingatlan.com-os, 47 ingatlanbazaros, 13 jófogásos**. A *Kiadó ház* kategóriában a forrás szerinti megoszlás: ingatlan.com 4, otthontérkép 4, ingatlanbazar 3, koltozzbe 2, zenga 1, ingatlantájoló 1. → **Az utolsó 30 nap mindhárom portálon gyakorlatilag teljesen lefedett**, és ott új, a célkörzetbe eső ház nincs a korábbi riporthoz képest.
  2. **Keresőmotor-kivonatok** domainre szűrve (ingatlan.com, ingatlanbazar.hu, jofogas.hu), körzetenként és ingatlantípusonként, összesen ~20 lekérdezéssel. Ezek a 30 napnál régebbi, de még élő hirdetéseket is mutathatják. Dátumuk és azonosítójuk gyakran nincs, a kivonatban az ár és a hirdetés párosítása néha bizonytalan.
  3. **Ingatlanbazar-hirdetések dátumozása.** Az egyedi ingatlanbazar-hirdetésoldalak elérhetők, és URL-jük végén egy UUID v1 azonosító áll, amelyből kiolvasható a feladás időpontja (ellenőrizve: a szitásdombi 160 m²-es ház UUID-je 2026-11-18, ami egyezik az Albifigyelővel).
  4. **Jófogás-azonosítók kora.** A hirdetésszámok növekvők. A 151 256 708-as hirdetés a kivonat szerint 764 napos (≈2024. október), a 159,7–159,9 milliós számok 2026-osak. Így a 145 milliós ménfőcsanaki hirdetés ~2024 elejei vagy régebbi.

## Új vagy pontosított találatok

### ingatlan.com (keresőkivonatokból – mind ellenőrizendő, dátum és azonosító nélkül)
Az ingatlan.com győri kiadóház-listája a kivonatok szerint **20–24 hirdetést** tartalmaz, többnyire 450–800 e Ft között.

| Körzet | Ingatlan | Díj (kivonat szerint) | Megjegyzés | Link |
|---|---|---|---|---|
| **Bácsa** | 300 m², 300 m² telek, 6 szoba | **bizonytalan: 280 e / 350 e / 680 e Ft** – a kivonatok ellentmondanak | Ha él, 6 szoba és 300 m² miatt méretben 3–4 egységes lehet, de a 300 m²-es telekben a szabad kert legfeljebb ~150 m² → inkább 3 egység | [Győri kiadó családi házak](https://ingatlan.com/gyor/kiado+haz/csaladi-haz) |
| **Pinnyéd** | 120 m², **1000 m² telek**, 5 szoba (a startlak szerint 130 m², földszint) | 220 e vagy 300 e Ft | Nagy telek, olcsó; ha egyszintes, 2–3 egység | [Győri kiadó családi házak](https://ingatlan.com/gyor/kiado+haz/csaladi-haz), [startlak](https://www.startlak.hu/gyor+kiado+haz-hazresz) |
| **Kisbácsa** | 140 m², 600–700 m² telek, 5 szoba, ikerház (Alpha Home iroda) | 200 e Ft (egy kivonatban 680 e Ft) | Ha él, 2–3 egység, nagy kert | [Alpha Home az ingatlan.com-on](https://alphaingatlan.ingatlan.com/ingatlanaink), [m.ingatlan.com lista](https://m.ingatlan.com/gyor/kiado+haz?mobil=1) |
| Révfalu | 7 ház 180–700 e Ft (Damjanich u. 155 m²/561 m² 500 e; 234 m²/2377 m² és 280 m²/2500 m² ~700 e; 127 m²/400 m²) | ld. riport R2–R4 | változatlan | [Révfalu kiadó házak](https://ingatlan.com/gyor-revfalu/kiado+haz) |
| Ménfőcsanak | 155 m², 10 m² erkély | 400 e Ft | Az erkély miatt lehet lakás; a kivonat szerint a keresésnek megfelelő ingatlanok „elfogytak” → valószínűleg megszűnt | [Ménfőcsanak kiadó](https://ingatlan.com/gyor-menfocsanak/kiado) |
| Ménfőcsanak | Üzlethelyiség 400 m² | 460 e Ft | Nem lakó; kertről nincs adat → ellenőrizendő | [Ménfőcsanak üzlethelyiségek](https://ingatlan.com/gyor-menfocsanak/kiado+uzlethelyiseg) |
| Ménfőcsanak | Telephely 1500 m², 3 iroda, 3500 m² bekerített udvar (#32426503) | 1 800 000 Ft, min. 12 hó | Ipari telephely, bölcsődére nem alkalmas | [ingatlan.com/32426503](https://ingatlan.com/gyor-menfocsanak/kiado+ipari/telephely/32426503) |
| Ménfőcsanak | Hegyalja u. 2., 267 m², 10 szoba, 1000 m² telek, 2025-ös építés (#35249961) | 3 237 570 Ft (9000 EUR) | Cégeknek, vezetőknek szánt; ár miatt kizárva | [ingatlan.com/35249961](https://ingatlan.com/gyor-menfocsanak/kiado+haz/csaladi-haz/35249961) |
| (Győr, nem célkörzet) | Bálint Mihály u., 4 szoba, munkásoknak (#32677200) | 500 e Ft | régi azonosító | [link](https://ingatlan.com/gyor/kiado+haz/csaladi-haz/32677200) |

### Jófogás
| Körzet | Ingatlan | Díj | Kor (azonosító alapján) | Link |
|---|---|---|---|---|
| Ménfőcsanak | 200 m², 4 szobás, kétszintes bútorozott téglaház, külön kert; „cégeknek, akár 14 fő”, 2 hó kaució | 330 000 Ft | #145 192 140 → ~2024 eleje vagy régebbi, valószínűleg lejárt | [link](https://ingatlan.jofogas.hu/gyor_moson_sopron/Kiado_csaladi_haz_Gyor_Menfocsanakon_145192140.htm) |
| Ménfőcsanak | Kétszintes ház alsó szintje, 120 m², bútorozatlan, udvar, terasz, garázs | 350 000 Ft | #151 256 708, 764 napos → 2024. október | [link](https://ingatlan.jofogas.hu/gyor_moson_sopron/Gyori_120_nm_es_haz_kiado_151256708.htm) |
| Ménfőcsanak | „Állatbarát családi ház”, 110 m², 3 szoba | 250 000 Ft | ismeretlen | (csak kivonat) |
| *Nádorváros (nem célkörzet)* | 220 m², kétszintes, 5+ szoba, gázcirkó, üzleti célra is, 30 autós zárt parkoló | 500 000 Ft | #159 263 164 → 2026 | [link](https://ingatlan.jofogas.hu/gyor_moson_sopron/Gyori_220_nm_es_haz_kiado_159263164.htm) |
| *Likócs (nem célkörzet)* | 6 lakóegységes munkásszálló, max. 20 fő, min. 1 év | 760 000 Ft + ÁFA | 2026-11 (otthontérképen is) | ld. referencia |
| Révfalu, Bácsa, Kisbácsa | csak lakások (Révfalu 85 m² 350 e; Bácsa 83 m² 260 e) | – | – | – |

**Megállapítás:** a Jófogáson a célkörzetekben **nincs aktuális, bölcsődére alkalmas kiadó ház**. A ménfőcsanaki 200 m²-es és 120 m²-es ház 2024-es vagy régebbi hirdetés.

### ingatlanbazar.hu (UUID-dátumozással)
| Körzet | Ingatlan | Díj | Feladva | Link |
|---|---|---|---|---|
| Szitásdomb | 160 m² új ikerház (= riport SZ1) | 585 000 Ft | **2026-11-18** | [link](https://www.ingatlanbazar.hu/Szitasdomb-Gyor-ingatlan-kiado-haz-ikerhaz-160-m2-585000-Ft/user-id-330/24316e9b-e35a-11f1-b393-bc2411815210) |
| Szitásdomb | 200 m², 5 szoba, új építésű ikerház | 540 000 Ft | 2021-10-15 → lejárt, referencia | [link](https://www.ingatlanbazar.hu/Szitasdomb-Gyor-ingatlan-kiado-haz-ikerhaz-200-m2-540000-Ft/user-id-330/962617a9-2df7-11ec-9242-005056b3506b) |
| Ménfőcsanak | 121 m² ház (a listaoldal kivonata szerint) | 375 000 Ft | ismeretlen; valószínűleg azonos a riport M1-ével (116 m², 375 e Ft) | [lista](https://www.ingatlanbazar.hu/alberlet-Gyor-Moson-Sopron-megye-Kiado-Haz?property_location=9&property_type=on&property__2=2) |
| *Győrszentiván* | 85 m² családi ház | 330 000 Ft | 2026-11-05 | [link](https://www.ingatlanbazar.hu/Gyorszentivan-Gyor-ingatlan-kiado-haz-csaladi-haz-85-m2-330000-Ft/user-id-425165/f1cda812-d8f8-11f1-b393-bc2411815210) |
| *Gyárváros* | 160 m² irodaház garázzsal | 590 000 Ft | 2025-04-18 → referencia | [link](https://www.ingatlanbazar.hu/Gyarvaros-Gyor-ingatlan-kiado-haz-csaladi-haz-160-m2-590000-Ft/user-id-362355/085e6618-1caa-11f0-b6a6-005056b3506b) |
| *Szabadhegy* | 150 m² ikerház | 460 000 Ft | 2025-03-27 → referencia | [link](https://www.ingatlanbazar.hu/Szabadhegy-Gyor-ingatlan-kiado-haz-ikerhaz-150-m2-460000-Ft/user-id-476592/ecdb01d1-0b39-11f0-b6a6-005056b3506b) |

Révfaluban, Bácsán, Kisbácsán és Pinnyéden az ingatlanbazaron csak eladó házak és kiadó lakások jelentek meg.

## Összegzés
- A három portál mélyebb átnézése **nem hozott új, biztosan aktív jelöltet** a célkörzetekben, de három, kivonat alapján ígéretes, **ellenőrizendő** ingatlan.com-hirdetést igen: Bácsa 300 m²/6 szoba, Pinnyéd 120–130 m²/1000 m² telek, Kisbácsa 140 m²-es ikerház 600–700 m² telken.
- Ezeket és a révfalui nagytelkes házakat (R2, R3) **böngészőben, kézzel** kell megnyitni, mert az árakat és a státuszt csak így lehet megbízhatóan ellenőrizni.
