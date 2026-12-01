# iPhone 18 Pro vs iPhone 17 Pro: camera and video comparison

Scope: confirmed post-launch facts (Apple newsroom 9 Sep 2026, Apple spec page, teardown, reviews from Sep to Nov 2026). Pre-launch rumors appear only where they were confirmed or contradicted. Research date: 2026-12-01.

## 1. Main camera: sensor, variable aperture, controls, depth of field and low light

### Takeaway
The only real camera hardware change on the 18 Pro is the main 48MP Fusion camera. It gets a 4-position variable aperture: f/1.48, f/1.8, f/2.8 and f/4.0, from six laser-cut blades driven by a rotor. The 17 Pro has a fixed f/1.78. Apple also claims a "new sensor". The rumored Samsung 3-layer stacked sensor was NOT confirmed: the TechInsights teardown found a Sony IMX905 stacked sensor. A Fstoppers tester thinks the sensor itself is the same as before. Manual aperture, shutter and white-balance controls plus a histogram ("Pro controls") are new in the native Camera app and exclusive to the 18 Pro.

### Cited Findings
**Hardware, official (Apple)**
- 48MP Fusion Main with variable aperture. Apple calls it "the most advanced camera Apple has ever made" and the first aperture control on iPhone. — [Apple Newsroom, 2026-09-09](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Six laser-cut blades, a new rotor mechanism, smooth transitions between apertures. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Spec page: "variable aperture (ƒ/1.48, ƒ/1.8, ƒ/2.8, ƒ/4.0)", 24 mm, second-generation sensor-shift OIS, 24MP and 48MP photos. Sensor size is NOT listed. — [Apple iPhone 18 Pro specs](https://www.apple.com/iphone-18-pro/specs/)
- Apple's roles for the apertures: f/1.48 for low light, f/1.8 for portraits, f/4 for more depth of field (e.g. the back of group photos). Night mode sets the aperture automatically in the dark. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Any of the four apertures can be selected manually in the Camera app. Developers get an API for finer control "across the aperture range" (third-party apps are not limited to the 4 positions). — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- "New sensor" plus a new computational imaging pipeline. The result: better low-light photos and sharper detail in the back of group photos. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Low light "about 50% better" (MacRumors attributes it to the new sensor plus pipeline; I could not verify the exact Apple wording in the newsroom fetch). — [MacRumors 17 Pro vs 18 Pro](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/)
- 17 Pro main camera: fixed f/1.78 (the 18 Pro is the first with an aperture change). — [MacRumors](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/); [MacObserver](https://www.macobserver.com/tips/round-ups/iphone-18-pro-vs-iphone-17-pro-camera/)

**Number of stops (terminology conflict)**
- Apple and MacRumors give "four" aperture settings (4 positions). MacRumors' how-to and the news summary called it a "four-stop range". Physically, f/1.48 to f/4.0 is about 2.9 EV (≈3 stops), so "four-stop" really means 4 selectable positions. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [MacRumors how-to](https://www.macrumors.com/how-to/iphone-18-pro-using-variable-aperture/)
- TechRadar rounds to "f/1.4"; Apple and gori.me give f/1.48. Apple's figure is authoritative. — [TechRadar review](https://www.techradar.com/phones/iphone/iphone-18-pro-and-iphone-18-pro-max-review)

**Sensor: manufacturer and size (conflicting data)**
- TechInsights teardown (18 Pro Max): main camera = **Sony IMX905**, 48MP, stacked BSI CMOS, 1.22 µm pixel, sensor die hybrid-bonded onto the ISP die. The page gives the format as "1/2.8-inch". — [TechInsights](https://techinsights.com/ja/node/61971)
  - NOTE: 48MP × 1.22 µm ≈ 9.8 × 7.3 mm, which matches roughly a 1/1.3"-class format, not 1/2.8". So the "1/2.8-inch" figure is very likely a typo or garble on the page. Do not use it.
- The rumored Samsung (ISOCELL, 3-layer stacked, Austin plant) sensor for the 18 Pro was NOT confirmed by the teardown. It is a contradicted/unconfirmed pre-launch rumor. — [MacRumors rumor 2025-01](https://www.macrumors.com/2025/01/10/iphone-18-samsung-camera-sensor-report/); teardown: [TechInsights](https://techinsights.com/ja/node/61971)
- According to a search summary, the 17 Pro main sensor is a Sony IMX903 (I could not open a primary source, so treat as unverified).
- Fstoppers (Lee Morris): he thinks the main camera uses the same sensor as the 17 Pro and that only the glass and aperture blades changed. This contradicts Apple's "new sensor" claim; the teardown part number (IMX905) differs, which supports Apple. — [Fstoppers](https://fstoppers.com/gear/i-tested-every-aperture-iphone-18-pro-904696)

**Camera app, Pro controls**
- New "Pro controls": manual aperture, shutter speed, white balance, histogram, a customizable Camera app. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- ISO is still not exposed (the phone blends several frames). These controls do not arrive on the 17 Pro via software. Manual exposure in third-party apps bypasses Apple's processing and gives worse results. — [Fstoppers](https://fstoppers.com/gear/i-tested-every-aperture-iphone-18-pro-904696)
- Pro controls are exclusive to the 18 Pro and 18 Pro Max. Manual focus is also new (gori.me found it the biggest surprise). — [MacRumors review roundup](https://www.macrumors.com/review/iphone-18-pro/); [gori.me via search](https://gori.me/?p=170305)
- CNET (Patrick Holland): the aperture and shutter controls sit at the bottom of the camera drawer, awkward to reach one-handed. He wants customizable icon positions and asks why Camera Control can't be assigned these functions. — [MacRumors review roundup](https://www.macrumors.com/review/iphone-18-pro/)
- Other new items: Photographic Styles 3 (texture and grain controls), smart focus tracking, faster Night mode. — [MacRumors](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/); [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Apple Reference Image ("Reference mode"): the main sensor signs every pixel, and Private Cloud Compute develops an unalterable reference image. Opt-in, Fusion Main only. Not available in China at launch; in the EU, capture is not available on the 18 Pro at launch. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [MacRumors](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/)

**Depth of field and sharpness in practice**
- Fstoppers: the full-frame equivalent of the range is about f/5.2–f/14, which is why f/1.48 and f/4 look so similar outdoors. Near his son he saw only a slight background change. The effect shows most at minimum focus distance. — [Fstoppers](https://fstoppers.com/gear/i-tested-every-aperture-iphone-18-pro-904696)
- Fstoppers: center sharpness at f/1.48 is almost identical to the 17 Pro's f/1.78 (the 17 Pro has "a very slight edge"). Corners are softer. f/2.8 is the best aperture. f/4 shows NO visible diffraction and is slightly sharper than f/1.48. — [Fstoppers](https://fstoppers.com/gear/i-tested-every-aperture-iphone-18-pro-904696)
- PetaPixel (Jaron Schneider): sharpness ranking f/2.8 > f/1.8 > f/4 (slightly softened by diffraction) > f/1.48. The center at night is about as sharp as the 17 Pro; the edges degrade quickly wide open. He calls it "very smart" that Apple doesn't lock the wide aperture. Sunstars are a novelty at mid-to-low light. — [MacRumors review roundup, quoting PetaPixel](https://www.macrumors.com/review/iphone-18-pro/); [PetaPixel review](https://petapixel.com/2026/09/16/apple-iphone-18-pro-camera-review-small-changes-big-differences/) (403, I could not read it in full)
  - CONFLICT: diffraction at f/4. PetaPixel says it is slightly visible; Fstoppers says it is not visible.
- ZJ Michaels: f/1.48 gives a slightly blurrier background than the 17 Pro's f/1.78; the bigger benefit is stopping down to f/4. — [ZJ Michaels (search summary)](https://www.zjmichaels.com/smartphone-camera-reviews/iphone-18-pro-variable-aperture)
- DXOMARK: the variable aperture is one of the biggest upgrades. It extends depth of field automatically (in group portraits), but occasionally causes autofocus instability. — [DXOMARK](https://www.dxomark.com/apple-iphone-18-pro-camera-test)
- AppleInsider: an impressive feature, but the hair-thin moving parts look fragile (long-term durability is an open question). — [AppleInsider](https://appleinsider.com/articles/26/09/09/iphone-18-pros-variable-aperture-is-incredible-but-looks-real-fragile)

### Inferences
- The f/1.48 vs f/1.78 difference is about 0.5 EV (≈1.45× more light). On its own that doesn't explain a "50% better low light" claim; the claim likely also counts the new sensor and pipeline.
- Because the sensor is small, the depth-of-field effect of the aperture is modest. Its practical value is (a) more depth of field up close and in group shots, (b) sunstars and controlled long exposures, (c) slightly more light wide open, not a "bokeh revolution".

### Gaps
- Apple does not publish the main sensor's size, and the 18 Pro vs 17 Pro sensor-size comparison could not be confirmed (the TechInsights figure is internally inconsistent).
- I found no primary source for the 17 Pro IMX903 attribution.
- The PetaPixel and Tom's Guide reviews could not be read in full (403 / truncated pages).

## 2. Ultra Wide and Telephoto

### Takeaway
No hardware change. On both models the Ultra Wide is 48MP, 13 mm, f/2.2, 120°; the Telephoto is 48MP tetraprism, 100 mm (4x), f/2.8, with 8x (200 mm) optical-quality crop. The pre-launch rumor of a telephoto upgrade did not appear at launch.

### Cited Findings
- 18 Pro: 48MP Fusion Ultra Wide, 13 mm, f/2.2, 120°; 48MP Fusion Telephoto, 100 mm (4x), f/2.8, 3D sensor-shift OIS; 12MP 8x (200 mm) optical-quality crop; 8x optical-quality zoom in, 2x zoom out, 16x optical-quality range, digital up to 40x. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/)
- 17 Pro: three 48MP Fusion cameras; the tetraprism telephoto sensor is "56 percent larger than the previous generation", 4x (100 mm) and 8x (200 mm). — [Apple Newsroom 2025-09](https://www.apple.com/newsroom/2025/09/apple-unveils-iphone-17-pro-and-iphone-17-pro-max/)
- Reviews: the Ultra Wide, 4x telephoto and front cameras are the same as on the 17 Pro. — [PhoneArena (search summary)](https://www.phonearena.com/reviews/iphone-18-pro-vs-17-pro-differences_id7969); [Consumer Reports (search summary)](https://www.consumerreports.org/electronics-computers/cell-phones/iphone-18-pro-and-pro-max-review-a3877591580/); [HotHardware (search summary)](https://hothardware.com/reviews/apple-iphone-18-pro-max-review-a20-pro-variable-aperture-siri-ai)
- DXOMARK lists the telephoto as "8x optical zoom". This conflicts with Apple's figure (4x optical, 8x "optical-quality" crop); Apple's figure is authoritative. — [DXOMARK](https://www.dxomark.com/apple-iphone-18-pro-camera-test)
- DXOMARK: the long-range telephoto trails Android rivals (Tele 143 vs Oppo Find X9 Ultra 173; Zoom 138 vs Vivo X300 Ultra 161). — [DXOMARK](https://www.dxomark.com/apple-iphone-18-pro-camera-test); [Notebookcheck/whatmobile (search summary)](https://www.whatmobile.com.pk/apple-iphone-18-pro-lands-second-in-dxomark-camera-ranking-huawei-stays-ahead-news-7476)

### Inferences
- Any zoom or ultra-wide improvement can come only from processing (new pipeline, Photographic Styles 3), not optics.

### Gaps
- Apple did not publish the 17 Pro telephoto aperture in the newsroom text I fetched. The 17 Pro ultra wide f/2.2 and tele f/2.8 come from general knowledge, not a source fetched in this session.

## 3. Front camera

### Takeaway
The hardware is unchanged: an 18MP Center Stage square sensor, f/1.9. The 18 Pro brings only software additions (Photographic Styles 3, smart focus tracking, after-capture Cinematic effects, better low-light video, 4K Dolby Vision time-lapse).

### Cited Findings
- 18 Pro: "18MP Center Stage camera", f/1.9. Face ID TrueDepth technology is integrated into the Center Stage front camera. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/)
- 17 Pro: 18MP Center Stage, "the first square front camera sensor on iPhone", ultra-stabilized 4K HDR video. — [Apple Newsroom 2025](https://www.apple.com/newsroom/2025/09/apple-unveils-iphone-17-pro-and-iphone-17-pro-max/)
- New front-camera features on the 18 Pro: Photographic Styles 3, smart focus tracking, Cinematic effects after capture, improved low-light video, time-lapse up to 4K Dolby Vision. — [MacRumors](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/)
- DXOMARK selfie: the 17 Pro scored 154 and ranked first (2025). — [Notebookcheck (search summary)](https://www.notebookcheck.net/iPhone-17-Pro-s-innovative-front-camera-beats-all-competitors-in-DxOMark-review.1142746.0.html)

### Gaps
- I found no DXOMARK selfie score for the 18 Pro.

## 4. Video, audio and Camera Control

### Takeaway
The pro video stack (ProRes RAW, Apple Log 2, ACES, Genlock, 4K120 Dolby Vision, external ProRes recording) was already on the 17 Pro; nothing changed. The 18 Pro's video gains: **Cinematic mode up to 4K60** (was 4K30), Cinematic effects applicable after capture to video up to 60 fps, 4K Dolby Vision time-lapse with stabilization, better low-light video, and a new Audio Mix (music isolation). No 8K. Camera Control hardware and functions are unchanged.

### Cited Findings
- 18 Pro: 4K Dolby Vision at 24/25/30/60/100/120 fps (100/120 only on Fusion Main); Cinematic mode up to 4K Dolby Vision 60 fps; Action mode up to 2.8K 60 fps; slo-mo 1080p 240 fps and 4K 120 fps; ProRes up to 4K120 with external recording; ProRes RAW ("with compatible apps"); Apple Log 2; ACES; Genlock (with third-party hardware and software). — [Apple specs](https://www.apple.com/iphone-18-pro/specs/)
- 8K is not on the spec page (the earlier rumor was not confirmed). — [Apple specs](https://www.apple.com/iphone-18-pro/specs/)
- 17 Pro: already had 4K120 Dolby Vision, ProRes Log, ProRes RAW, Log 2, genlock, and Dual Capture (front and rear at once). — [Apple Newsroom 2025](https://www.apple.com/newsroom/2025/09/apple-unveils-iphone-17-pro-and-iphone-17-pro-max/)
- Cinematic mode: 17 Pro up to 4K30, 18 Pro up to 4K60. Cinematic effects can be applied after capture to video up to 60 fps. — [MacRumors](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/); [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Time-lapse: 4K Dolby Vision HDR, with stabilization (new). — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [MacRumors](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/)
- Audio: four "studio-quality" mics, wind noise reduction, Spatial Audio, audio zoom, Audio Mix. The new Audio Mix algorithms give cleaner voices and can isolate music. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/); [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Camera Control: functions are Exposure, Depth, Zoom, Cameras, Styles, Tone. MacRumors lists no change against the 17 Pro. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/); [MacRumors](https://www.macrumors.com/guide/iphone-17-pro-vs-18-pro/)
- CNET criticism: aperture and shutter can't be assigned to Camera Control. — [MacRumors review roundup](https://www.macrumors.com/review/iphone-18-pro/)
- Gizmodo: no overheating while recording 4K60 in the heat. — [MacRumors review roundup](https://www.macrumors.com/review/iphone-18-pro/)
- Digital Camera World: "still the phone to beat for video", but the best Android rivals lead in stills. — [Digital Camera World](https://www.digitalcameraworld.com/tech/iphones/apple-iphone-18-pro-max-review)

### Inferences
- The new Camera Control options for "Depth" and "Exposure" do not cover aperture directly. Since aperture is set in the drawer, the feature is less "one-button" in practice.

### Gaps
- I found no source on whether the variable aperture can be changed during video recording (aperture ramping, ND effect) or whether ProRes RAW / Log recordings use it.

## 5. Reviewer results: DXOMARK and image-quality verdicts

### Takeaway
DXOMARK: 18 Pro **172** (photo 171, video 176) vs 17 Pro **168** (photo 166). The 18 Pro holds the record video and low-light scores. Its ranking is 2nd according to the September reports and 3rd on the current DXOMARK page (later phones overtook it). Hands-on reviewers agree: the variable aperture is a real but modest improvement. In ordinary light the photos are nearly the same as the 17 Pro's, so most advise 17 Pro owners not to upgrade for the camera.

### Cited Findings
**DXOMARK**
- 18 Pro: overall 172, Photo 171, Video 176. Photo sub-scores: Main 181, Bokeh 175, Ultra-wide 152, Tele 143. Video: Main 189 (best), stabilization, noise and color best of all. — [DXOMARK](https://www.dxomark.com/apple-iphone-18-pro-camera-test)
- Ranking conflict: September 2026 reports put it 2nd behind the Huawei Pura 80 Ultra (175); the DXOMARK page now shows 3rd. — [whatmobile](https://www.whatmobile.com.pk/apple-iphone-18-pro-lands-second-in-dxomark-camera-ranking-huawei-stays-ahead-news-7476); [tech-ish](https://tech-ish.com/2026/09/20/iphone-18-pro-gets-dxomarks-highest-video-score-but-trails-huawei-overall/); [DXOMARK](https://www.dxomark.com/apple-iphone-18-pro-camera-test)
- Low light 150 (the best in the DXOMARK database), Portrait 157, Zoom 138. — [Notebookcheck/whatmobile (search summary)](https://www.notebookcheck.net/iPhone-18-Pro-narrowly-misses-out-on-Dxomark-s-top-spot.1403577.0.html)
- The 18 Pro Max has no separate DXOMARK test; it has the same camera hardware. — [search summary from several sites](https://www.notebookcheck.net/iPhone-18-Pro-misses-out-on-Dxomark-s-top-spot.1403577.0.html)
- Improvements over the 17 Pro (DXOMARK): flare correction and contrast in backlight, skin tones, autofocus, fewer AI artifacts. Worse: slightly higher noise in textured areas. Weaknesses: underexposed faces in backlight, color casts and white-balance instability, frequent flare and aliasing, brightness difference between photo and video preview. — [DXOMARK](https://www.dxomark.com/apple-iphone-18-pro-camera-test)
- 17 Pro: 168 points, 3rd (Sep 2025), photo 166, record video score at the time. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-17-Pro-outpeforms-Vivo-X200-Ultra-in-DxOMark-camera-test.1123187.0.html); [Gizmochina](https://www.gizmochina.com/2025/09/24/iphone-17-pro-edges-vivo-x200-ultra-in-dxomark-rankings/)

**Other tests and verdicts**
- PhoneArena camera score: 18 Pro 158 vs 17 Pro 156. — [PhoneArena review (search summary)](https://www.phonearena.com/reviews/iphone-18-pro-review_id8043)
- Fstoppers: "not meaningfully different"; in ordinary light it "takes essentially the same photograph as last year's". Advice: keep the 17 Pro. — [Fstoppers](https://fstoppers.com/gear/i-tested-every-aperture-iphone-18-pro-904696)
- The Verge (Allison Johnson): "excellent and utterly iterative" (overall verdict). Their video is titled "it's all about the manual controls". — [MacRumors review roundup](https://www.macrumors.com/review/iphone-18-pro/)
- Engadget (Cherlynn Low): "the best camera setup" of all current iPhones; manual photography fans will value the aperture controls. — [MacRumors review roundup](https://www.macrumors.com/review/iphone-18-pro/)
- CNN (Henry T. Casey): the variable aperture is not "an instant game changer"; as a 17 Pro Max owner he is waiting. — [MacRumors review roundup](https://www.macrumors.com/review/iphone-18-pro/)
- PetaPixel: "Small Changes, Big Differences". Main topics: aperture control and sunstars; the author was underwhelmed at the keynote. — [PetaPixel](https://petapixel.com/2026/09/16/apple-iphone-18-pro-camera-review-small-changes-big-differences/)
- Tom's Guide: "variable aperture camera shines/soars". A separate article: "I can (almost) ditch my mirrorless". — [Tom's Guide review](https://www.tomsguide.com/phones/iphones/iphone-18-pro-and-pro-max-review); [Tom's Guide aperture test](https://tomsguide.com/phones/iphones/i-tested-iphone-18-pro-max-variable-aperture-camera-and-i-can-almost-ditch-my-mirrorless)
- BGR: "The Best Camera Smartphone Of 2026". Gizmodo: even better cameras set it apart from Android rivals. — [BGR](https://www.bgr.com/2267077/iphone-18-pro-review/); [Gizmodo](https://gizmodo.com/iphone-18-pro-and-18-pro-max-review-apple-is-just-flexing-now-2000812130)
- 91mobiles: camera 8.6/10; in a 3-way comparison the Galaxy S26 Ultra won overall. — [91mobiles](https://www.91mobiles.com/reviews/iphone-18-pro-max-review/)
- TechRepublic (citing The Verge): the aperture is useful, but the image-quality gain is subtle. — [TechRepublic](https://www.techrepublic.com/article/news-iphone-18-pro-vs-iphone-17-pro/)

### Inferences
- The +4 DXOMARK points (168 → 172) come mainly from the photo side (+5: main, bokeh, backlight) and low light. Video was already the leader on the 17 Pro.
- The main upgrade arguments: shooting control (Pro controls, manual focus, aperture) and low light or group photos. Not a dramatic quality jump for automatic shooters.

### Gaps
- I could not access the full GSMArena, MKBHD, Austin Mann or WSJ reviews, so I have no direct quotes from them (GSMArena redirected to a tollbit page; MKBHD's video is about the chip).
- I found no DXOMARK 18 Pro use-case score directly on DXOMARK's own page (the 150/157/138 figures come from secondary coverage).
