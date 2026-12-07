# Forum insights: iPhone 3D scanning (users and developers), as of December 2026

Scope note for the report writer (read first):

- **Reddit could not be read at all.** reddit.com / old.reddit.com are blocked for both the search tool and the fetch tool in this environment ("domains are not accessible to our user agent"). Nothing below comes from Reddit, and no upvote counts from Reddit are available. The user-sentiment sections are therefore built from Hacker News (HN) comments, Apple Developer Forums, Apple Support Community, SketchUp forum, and review-site snippets. Treat "which app is recommended most" as an HN-weighted picture, not a Reddit one.
- HN items were read through the HN Algolia API. The fetch tool paraphrases long comments, so only text inside quotation marks is verbatim; everything else is a close paraphrase. HN comment scores are not exposed by the API; story points are given where known. Every HN item can be opened at `https://news.ycombinator.com/item?id=<id>`.
- Apple Developer Forums show only month and year for posts. Several threads could be read in full; others returned HTTP 429 and are known only from search-result snippets — these are marked "(snippet only)".
- Unless stated otherwise each item is **one person's report (anecdote)**, not a verified fact.

## 1. Which iPhone scanning apps are recommended most in 2025-2026 threads, and what are the recurring complaints?

### Takeaway
On HN, "Polycam or Scaniverse" is the stock answer from late 2024 through 2026, with Scaniverse favoured for being free and on-device and Polycam seen as the most popular but resented for subscription pricing and an unclear free/paid split. Secondary mentions are 3D Scanner App (offline, LiDAR), Scandy Pro and Heges (TrueDepth for small objects), Canvas (rooms) and KIRI/Luma for photogrammetry and splats. Reddit sentiment could not be checked.

### Cited Findings

Recommendations (all single comments):
- "Polycam or Scaniverse" as the default answer for iOS capture — coolspot, 2024-11-07, in "Show HN: SuperSplat" — [HN 42071605](https://news.ycombinator.com/item?id=42071605); same commenter, 2024-11-26, recommends an iPhone Pro with LiDAR plus the free Scaniverse or Polycam — [HN 42248439](https://news.ycombinator.com/item?id=42248439)
- "PolyCam I think is the most popular?" — bhouston, 2024-11-06 — [HN 42063457](https://news.ycombinator.com/item?id=42063457)
- Quick phone apps are Scaniverse, Polycam, Luma 3D; for higher quality use a dedicated camera with RealityCapture or Metashape — tummler, 2025-01-27, in "Ask HN: How to produce a 3D scan of a car from a mobile phone?" (19 points) — [HN 42844165](https://news.ycombinator.com/item?id=42844165)
- Scaniverse on-device splats: makes good splats from about a minute of waving a phone around an object — ChadNauseam, 2025-06-11 — [HN 44250226](https://news.ycombinator.com/item?id=44250226); "best mobile experience" for interacting with Gaussian splats — OrangeMusic, 2025-10-13 — [HN 45570578](https://news.ycombinator.com/item?id=45570578); produces a .ply in a few minutes — bob112, 2024-10-26 — [HN 41952392](https://news.ycombinator.com/item?id=41952392)
- Recent iPhone Pros with LiDAR produce accurate object scans with free apps like Scaniverse — forsalebypwner, 2026-07-27 — [HN 49064685](https://news.ycombinator.com/item?id=49064685)
- "Buy an iPhone, download an app" (Polycam/Scaniverse) to get professional-grade point clouds — tamimio, 2026-08-09 (opinion, overstated relative to accuracy reports below) — [HN 49235622](https://news.ycombinator.com/item?id=49235622)
- 3D Scanner App: good results, mainly for LiDAR devices plus an Apple Silicon Mac, can run fully offline — zevon, 2025-06-04, in "The iPhone 15 Pro's Depth Maps" (358 points) — [HN 44183591](https://news.ycombinator.com/item?id=44183591)
- Heges: LiDAR for large objects, Face ID (TrueDepth) depth for small ones — H3X_K1TT3N, 2025-06-04 — [HN 44183591](https://news.ycombinator.com/item?id=44183591)
- Scandy Pro on iPhone 15 Pro for engines, engine bays, crossmembers: slow, needs patience, often multiple scans merged on a computer — neilhcox, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Polycam falls back to photo mode without LiDAR; Canvas requires LiDAR; Scaniverse works with or without — WalterGR, 2025-06-04 — [HN 44184250](https://news.ycombinator.com/item?id=44184250)
- SketchUp forum (April 2022, older): 3D Scanner App on iPad praised for low/high resolution settings, texture options, simplification, many export formats and floorplan export; Canvas scan-to-CAD service "introduced too many errors" so raw scans were used only as measurement reference — [SketchUp forum](https://forums.sketchup.com/t/iphone-lidar-scanning-app/196087.md)

Complaints:
- Pricing opacity / dark patterns: would pay for Polycam but cannot tell what is free vs paid; "it's clear that they want to employ basic dark patterns and false advertising." — andrewmcwatters, 2025-06-04 — [HN 44186322](https://news.ycombinator.com/item?id=44186322)
- Subscription aversion: asks whether Polycam's subscription is needed for casual scanning; will pay for software but dislikes subscriptions — nocoiner, 2025-11-17 — [HN 45956437](https://news.ycombinator.com/item?id=45956437)
- "Subscribe for one month, then cancel" usage: Polycam was easy but imperfect, could output a mesh or floor plan, and a one-month subscription was enough — nxc18, 2026-07-30 — [HN 49105471](https://news.ycombinator.com/item?id=49105471)
- Export paywall: Trustpilot reviewers say Polycam "almost forces you to subscribe in order to export your data in a usable format", and one reports a plan changed to a tier without the export formats (DXF) they had paid for; an App Store reviewer reports FBX export staying locked despite an active subscription (review-site snippets, not forum threads) — [Trustpilot poly.cam](https://ie.trustpilot.com/review/poly.cam), [Polycam help: free tier](https://learn.poly.cam/product-faqs/faq/can-i-use-polycam-for-free)
- Accuracy: Polycam floor plan "probably close but not exact to the inch"; user re-checked the layout with masking tape — nxc18, 2026-07-30 — [HN 49105496](https://news.ycombinator.com/item?id=49105496)
- Accuracy: iPhone 12 Pro + Scaniverse was not accurate enough outdoors, "a real 3D scanner is needed"; a reply reports very good results on iPhone 16 Pro Max — avgDev and DaiPlusPlus, 2025-01-27 — [HN 42843981](https://news.ycombinator.com/item?id=42843981)
- Data ownership / cloud distrust: reluctant to give data to Scaniverse (Niantic), wants to keep control of own data — jaredkrauss, 2024-10-28 — [HN 41971350](https://news.ycombinator.com/item?id=41971350); concern that Niantic's positioning system is trained on scans from its games and Scaniverse — Relic0935, 2024-11-24 — [HN 42230675](https://news.ycombinator.com/item?id=42230675); belief that Scaniverse is free because scans feed Niantic's data — RobotToaster, 2026-06-11 (speculation) — [HN 48487771](https://news.ycombinator.com/item?id=48487771)
- Export gaps: Scaniverse works on-device but its splat exports lack data that an editor (SuperSplat) needs — misterdata, 2024-11-06 — [HN 42062667](https://news.ycombinator.com/item?id=42062667)
- Whole-house scanning: wants a whole-house scanning app for Blender; Scaniverse merges everything into one mesh — Carrok, 2025-04-03 — [HN 43573718](https://news.ycombinator.com/item?id=43573718)
- Post-processing pain: scanned a large oak tree with an iPhone LiDAR app to plan a treehouse, then found the follow-up modelling in SketchUp frustrating — RationPhantoms, 2025-11-17 — [HN 45956371](https://news.ycombinator.com/item?id=45956371)
- High-poly meshes choke downstream tools: SketchUp handles high-poly scans poorly; lowering detail loses information; Blender used as workaround — bifterx and maxB, April 2022 — [SketchUp forum](https://forums.sketchup.com/t/iphone-lidar-scanning-app/196087.md)
- Freemium tiers in general: capture is free, then photo caps, processing quotas or export restrictions block real work (competitor-authored blog, biased) — [KIRI Engine blog](https://www.kiriengine.app/blog/Best_Free_3D_Scanner_Apps_2026)

What people use scans for (single comments):
- House model exported via Blender to build a Home Assistant dashboard instead of hiring an illustrator — _virtu, 2026-10-08 — [HN 50011600](https://news.ycombinator.com/item?id=50011600)
- Floor plan and furniture layout — nxc18, 2026-07-30 — [HN 49105496](https://news.ycombinator.com/item?id=49105496)
- Reproducing brittle plastic parts of discontinued devices for 3D printing (wanted, not achieved) — _Shorty, Dec 2020 — [Apple Developer Forums 650184](https://developer.apple.com/forums/thread/650184)
- Car parts, engine bays — neilhcox, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Splats for viewing in VR (Quest 3): capture time fine, headset rendering quality limited — PaulHoule, 2025-03-26 — [HN 43478491](https://news.ycombinator.com/item?id=43478491)
- Construction AR overlaying building plans on jobsites — OcuBuildDev, Aug 2026 — [Apple Developer Forums 827240](https://developer.apple.com/forums/thread/827240)
- Architectural survey reference alongside laser measurements — [SketchUp forum](https://forums.sketchup.com/t/iphone-lidar-scanning-app/196087.md)

### Inferences
- The two-name answer (Polycam, Scaniverse) is stable across two years of HN threads; the differentiators people cite are price (free vs subscription) and where processing happens (on-device vs cloud), not scan quality.
- Many casual users have a one-off job (a floor plan, one object). They rent a subscription for a month or avoid the app. A clearly priced one-time unlock addresses exactly this group.
- Complaints cluster around what happens after capture (export formats, mesh too heavy, merged single mesh, modelling in CAD) at least as much as around capture quality.

### Gaps
- No Reddit data (r/3DScanning, r/photogrammetry, r/GaussianSplatting, r/3Dprinting, r/iphone etc.): domain blocked. Upvote-ranked sentiment and thread counts are missing.
- A MacRumors forum post (user saying roughly 90% of LiDAR scanner apps they found were subscription and they skip those) was visible only as a search snippet; the page returned HTTP 403, so author/date are unverified — [MacRumors thread](https://forums.macrumors.com/threads/report-most-subscription-based-apps-do-not-make-money.2421830/page-6)
- No forum data found on Polycam's own forum or app Discords.
- Texture-blur and mesh-hole complaints were not found as explicit forum threads in accessible sources.

## 2. Real limits of iPhone LiDAR vs photogrammetry vs Gaussian splatting; when is a dedicated scanner needed?

### Takeaway
Consistent across Apple staff and practitioners: iPhone LiDAR/ARKit meshing is for furniture-to-room scale, not small parts or fine detail; accuracy reports sit around 1% / centimetre level with drift growing over distance. For small or dimension-critical parts people move to TrueDepth apps, photogrammetry, or a structured-light scanner (Creality Ferret SE, Einstar Vega, CR-Scan Raptor named). Splats look best but are not metrology and degrade away from captured viewpoints.

### Cited Findings
- Apple staff, June 2020: "ARKit in general it is intended for furniture-sized objects like tabletops and chairs, and not intended for narrow objects like table legs, or fine detail on small objects." Moving objects are not supported; advise users not to hold and rotate an object in hand — [Apple Developer Forums 650184](https://developer.apple.com/forums/thread/650184)
- LiDAR raw resolution is far below the delivered depth maps: "LIDAR itself has much much lower resolution that the depth maps shown." — onlygoose, 2025-06-04 — [HN 44183591](https://news.ycombinator.com/item?id=44183591)
- Forum claims (unverified, not Apple specs): depth map is interpolated from a sparse set of laser points (576 points cited) to a 256x192 depth map at 60 Hz — (snippet only) [Apple Developer Forums 653539](https://developer.apple.com/forums/thread/653539), [695771](https://developer.apple.com/forums/thread/695771)
- Developer view: "Lidar is a let down." Low resolution, limited field of view, Pro-only (cuts the addressable user base); TrueDepth got "significantly worse" since iPhone 13 with noisy, bumpy output needing heavy filtering for 3D scanning — pzo, 2025-06-05 — [HN 44183591](https://news.ycombinator.com/item?id=44183591)
- LiDAR confidence differs by device: developers report lower ARConfidenceLevel values on iPhone 15 Pro and M4 iPad Pro, breaking point-cloud capture that filters on high confidence (snippet only) — [Apple Developer Forums 756263](https://developer.apple.com/forums/thread/756263), [786282](https://developer.apple.com/forums/thread/786282)
- Accuracy anecdote: about 1% error "spread throughout the model, not a consistent offset"; a scan scaled to laser measurements was still too inaccurate for architectural work; workable method was to rebuild a simplified model in Blender from laser measurements and bake the scan texture onto it — maxB, 2022-04-19 — [SketchUp forum](https://forums.sketchup.com/t/iphone-lidar-scanning-app/196087.md)
- Vendor claim: Polycam states about ±½ inch on standard interior captures and warns of a wider margin as capture size and complexity grow — [Polycam help](https://learn.poly.cam/hc/en-us/articles/50434745985556-How-Accurate-Are-Polycam-Scans)
- Research (not forum; secondary snippets): 2026 EGU poster on free iPhone LiDAR apps reports RMS errors from 1.34 cm (small heritage objects) to 4.6 cm (building façades), with problems on large architectural elements and reflective materials — [EGU26-2752](https://meetingorganizer.copernicus.org/EGU26/EGU26-2752.html); ISPRS 2024 notes drift is negligible in small spaces but a major accuracy issue in larger ones — [ISPRS 2024](https://isprs-archives.copernicus.org/articles/XLVIII-2-W8-2024/431/2024/isprs-archives-XLVIII-2-W8-2024-431-2024.pdf)
- Vendor table (Matterport, room/building scale, self-interested): smartphone LiDAR ±100–200 mm vs tripod scanners ±1–3 mm — [Matterport](https://matterport.com/blog/lidar-accuracy). This conflicts with the centimetre-level figures above; the difference is scale of scene and vendor framing.
- Small objects: user bought a Creality Ferret SE (about $180 at the time) for small objects, "it's amazing", after using Heges with Face ID depth for small things and LiDAR for large — H3X_K1TT3N, 2025-06-04 — [HN 44183591](https://news.ycombinator.com/item?id=44183591)
- Dedicated scanner advice: Einstar Vega ($1,799) gives better scans than a phone but needs an account, WiFi setup and a companion app; markers needed; overkill "unless making car body parts" — flovec and JofArnold, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Counterpoint: low-to-mid-range dedicated scanners (few thousand dollars) were "too much of a pain" — bangaladore, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Photogrammetry limits: poor fit for single-colour, shiny, low-feature objects such as cars; tip is to add random matte dots and take hundreds of photos in even indirect light — Tzk, 2025-01-28; shiny surfaces scan poorly — joeld42, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Capture tips: shoot outdoors in good light with dense coverage; on iPhone shoot RAW because compression artifacts add noise — ryandamm, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Expect cleanup: "you aren't likely to get a clean 3D model from the get go" — 6SixTy, 2025-01-24 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Splats: Gaussian splats are pseudo-3D and work best from constrained viewpoints — dag11, 2024-12-02 — [HN 42299403](https://news.ycombinator.com/item?id=42299403); NeRF/splats "look great" but are not traditional 3D formats, choice depends on visuals vs metrology — ryandamm, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)
- Splat capture tip: use Scaniverse's bounding box to cull distant points — joshvm, 2026-05-19 — [HN 48200475](https://news.ycombinator.com/item?id=48200475)
- Scaniverse guidance relayed by a competitor blog: keep captures to roughly 1–3 minutes; on-device results "can be less consistent than heavier pipelines" (biased source) — [KIRI Engine blog](https://www.kiriengine.app/blog/Best_Free_3D_Scanner_Apps_2026)

### Inferences
- Practitioners split work by scale: LiDAR for rooms and large objects, TrueDepth or photogrammetry for hand-sized objects, structured light when tolerances matter. An app that states this boundary honestly and routes the user to the right mode addresses a real confusion.
- Scale accuracy is the weak point for print/CAD use. Users already work around it by scaling to a laser-measured reference; an in-app "set reference dimension" step is a low-cost answer.
- The roughly 5 m range figure in the brief was not confirmed in any forum post I could read.

### Gaps
- No accessible first-hand thread comparing Revopoint/Einstar/Creality against iPhone for 3D printing (those live on Reddit).
- No forum-sourced numbers for LiDAR range or point density on iPhone 17 Pro / 18 Pro.

## 3. Developer threads: most-discussed technical problems

### Takeaway
The recurring developer problems are (a) no built-in texturing for ARMeshAnchor meshes, asked again every year since 2020; (b) Object Capture being fragile and device-specific, with `isSupported` not predicting runtime failure; (c) world-tracking drift with no loop-closure or correction API, made worse by an iOS 26.4 regression; (d) frame-retention and thermal behaviour on long sessions; (e) RoomPlan being a closed, indoor-only, one-way pipeline. Apple's forum answers are mostly "file a Feedback".

### Cited Findings

Texturing ARMeshAnchor meshes:
- Apple staff, June 2020: texturing is "(partially) possible. You can project any geometry of an anchor back into the camera image to reason about the texture. However this requires multiple viewpoints and some form of higher-level logic to decide with projection to apply to which part of your geometry." — [Apple Developer Forums 650184](https://developer.apple.com/forums/thread/650184)
- philipturner, Jan 2022: built real-time scene colour reconstruction; "I took care of that problem, although it was extremely difficult to do so." It runs only on LiDAR devices and is not exportable; code at github.com/philipturner/scene-color-reconstruction — [Apple Developer Forums 650184](https://developer.apple.com/forums/thread/650184)
- The same beginner question keeps recurring: can generate OBJ from ARMeshAnchors but not MTL + JPG texture (Feb 2025, still active late 2026) — [774459](https://developer.apple.com/forums/thread/774459), [774467](https://developer.apple.com/forums/thread/774467); earlier versions 2020–2021 — [672822](https://developer.apple.com/forums/thread/672822), [690020](https://developer.apple.com/forums/thread/690020)
- Workaround pattern reported: save RGB frames, `ARFrame.camera.transform`, intrinsics and per-frame scene depth during the scan, keep the final mesh, texture afterwards (snippet only) — [654431](https://developer.apple.com/forums/thread/654431)
- Nov 2025 thread asks for the best approach to high-quality textured room reconstruction that keeps real geometry (not RoomPlan boxes); 1 reply — [806534](https://developer.apple.com/forums/thread/806534)

Memory, frame retention, thermal:
- Apple staff, Nov 2021, on "ARSessionDelegate is retaining X ARFrames": AVFoundation has a fixed pool of CVPixelBuffers; "If that count > 10, we're emitting some warnings. Depending on the device the camera will start dropping frames at 15 to 20 retained frames." Usual cause is a blocked main thread or delegate queue — [695404](https://developer.apple.com/forums/thread/695404)
- Feb 2025 follow-up in the same thread: 11–13 retained frames plus the log line "World tracking performance is being affected by resource constraints [25]" and trouble restarting the session — [695404](https://developer.apple.com/forums/thread/695404)
- RoomPlan shows the same warning (snippet only) — [782990](https://developer.apple.com/forums/thread/782990)
- Frame rate drops as the device heats (snippet only) — [689458](https://developer.apple.com/forums/thread/689458), [696078](https://developer.apple.com/forums/thread/696078)
- RealityKit/ARKit memory not fully released after session cleanup (snippet only) — [787126](https://developer.apple.com/forums/thread/787126)
- Masked reconstruction with `PhotogrammetrySample` input hits EXC_BREAKPOINT at about 4 GB, or hangs; folder mode fails with CoreOC Error 6 (alignment failed); four near-duplicate threads May–Aug 2026 — [Object Capture tag page](https://developer.apple.com/forums/tags/object-capture), [827311](https://developer.apple.com/forums/thread/827311)
- PhotogrammetrySession intermittently crashes after updating iOS 18 to iOS 26; a reply attributes it to memory allocation in VTPixelTransferSession (snippet only; thread returned 429) — [810496](https://developer.apple.com/forums/thread/810496)

Tracking drift and large scans:
- iOS 26.4 regression, LiDAR devices only (iPhone 14 Pro, 16 Pro drift; iPhone 14, 15 stable): a node at world origin drifts as the user walks; not fixed by toggling autofocus, HDR, plane detection, scene reconstruction or world alignment. Thread has 8 boosts, about 4.7k views, 7 participants — YuFeng2026, May 2026 — [827240](https://developer.apple.com/forums/thread/827240)
- Impact on scanner apps: "Many users are reporting this issue in various apps and loss of tracking is causing broken 3D data and scale issues." — Recon-3D, June 2026 — [827240](https://developer.apple.com/forums/thread/827240)
- Apple engineer, June 2026: "this is a known issue and we're not aware of any recommended workaround so far." — [827240](https://developer.apple.com/forums/thread/827240)
- Still reproducible on iOS 26.6 (Aug 2026, FB23200349). Sep 2026: Apple told the reporter via Feedback it believes the issue was fixed in iOS 26.6.1; reporter confirms continuous drift is gone but "we still observe some tracking/alignment inconsistencies during outdoor AR use" (second-hand statement of Apple's position) — HopeSuffers — [827240](https://developer.apple.com/forums/thread/827240)
- Business impact: a construction AR developer says customers are being advised to buy older devices to stay below iOS 26.4; "Bugs are part of business. But choosing not to communicate with customers is a choice." — OcuBuildDev, Aug 2026 — [827240](https://developer.apple.com/forums/thread/827240)
- No public API to disable LiDAR's contribution to visual-inertial odometry (poster's statement, snippet only) — [833040](https://developer.apple.com/forums/thread/833040)
- Large buildings: developer scanning buildings with on-device LiDAR says "One of my biggest issues is drift over time." No answer visible (snippet only) — [831737](https://developer.apple.com/forums/thread/831737)
- For a roughly 3,000 sq ft RoomPlan scan, the forum reply recommends multiple scans over one large one and filing an enhancement request (snippet only) — [840438](https://origin-devforums.apple.com/forums/thread/840438)
- A developer asks whether ARKit exposes a refined historical camera trajectory after world mapping (title only; answer not read) — [842466](https://origin-devforums.apple.com/forums/thread/842466)

RoomPlan limits (Apple engineer, June 2026, marked as answer):
- Export is one-way: "there's no API to load a USDZ back into RoomPlan types"; "identifiers don't persist across sessions and RoomPlan won't align independent scans into a shared frame." — [831648](https://developer.apple.com/forums/thread/831648)
- "RoomPlan is indoor-only"; for outdoor or unstructured scenes use ARKit scene reconstruction (`ARMeshAnchor`) — [831648](https://developer.apple.com/forums/thread/831648)
- Multi-floor through `StructureBuilder` merging `CapturedRoom`s into a `CapturedStructure` with a `story` index; no custom object categories; export options are `parametric`, `mesh`, `model` — [831648](https://developer.apple.com/forums/thread/831648)
- Curved walls come out as straight edge segments; developers asked for a curve type (2022) — [712566](https://developer.apple.com/forums/thread/712566); Polycam's help confirms large-radius curved walls are captured as straight — [Polycam help](https://learn.poly.cam/hc/en-us/articles/30549910889748)
- Reports of degraded RoomPlan performance (jittery, crooked overlay) and of crashes on iOS 27 during live floor-plan updates in rooms with about 20 walls (snippets only) — [809725](https://developer.apple.com/forums/thread/809725), [RoomPlan tag page](https://developer.apple.com/forums/tags/room-plan)

Object Capture requirements and failures:
- Apple DTS engineer, Mar 2025: the "LiDAR capabilities" requirement "refers to both the camera _and_ the SoC (primarily the GPU). So although you don't technically need a LiDAR camera for photogrammetry you _do_ need a powerful GPU and those happen to be in iOS devices that have a LiDAR camera." — [775564](https://developer.apple.com/forums/thread/775564)
- Developer consequence: "we'll be unable to use the Apple API at all because we have users on beefy phones but aren't LIDAR ... and will need to use a third party library." — markd2, Mar 2025 — [775564](https://developer.apple.com/forums/thread/775564)
- Photos saved from a custom AVCaptureSession lack Object Capture's HEIC metadata, giving "Sample 0 missing LiDAR point cloud!" (Dec 2025) — [810457](https://developer.apple.com/forums/thread/810457)
- Polygon count: on an M1 Max with 32 GB a request for 1,000,000 polygons was clamped to 250,000; no answer (May 2025) — [786083](https://developer.apple.com/forums/thread/786083)
- Feature request: separate image sets for geometry and texturing in PhotogrammetrySession; no answer (May 2025) — [786078](https://developer.apple.com/forums/thread/786078)
- macOS 26 beta noted a new low-texture algorithm; poster saw no difference on single-colour surfaces (Jul 2025) — [792337](https://developer.apple.com/forums/thread/792337)
- Area-mode images fail with cv3dapi 4011/4012 (Jul 2025) — [794169](https://developer.apple.com/forums/thread/794169)
- Device-specific failures on iPhone 17 Pro and 18 Pro Max: see section 4.

Indie-developer and business signals:
- "Show HN" posts for scanner apps get almost no attention: Oareo (iPhone LiDAR room scanner), 2026-03-14, 1 point, 0 comments — [HN 47373912](https://news.ycombinator.com/item?id=47373912); AirVis (scan and share 3D objects, built on Apple sample code + Firebase), 2024-11-27, 1 point, 0 comments — [HN 42259574](https://news.ycombinator.com/item?id=42259574); "Show HN: Scaniverse Gaussian Splat of a Sculpture", 2025-03-17, 3 points — [HN 43389932](https://news.ycombinator.com/item?id=43389932)
- A developer building a LiDAR/ARKit capture service with real-time browser streaming (WebRTC, WebGPU) is seeking a business cofounder — Klsimek, 2026-09-14 — [HN 49705120](https://news.ycombinator.com/item?id=49705120)
- Advice to a builder competing with automated tools like poly.cam: find a niche — civilian, 2025-11-10 — [HN 45878263](https://news.ycombinator.com/item?id=45878263)
- Pricing pattern of a 2026 solo-developer splat app (Scantic, Sebastian Beyer): free base app, on-device training in "under a minute", higher-quality export behind €29.99/year (trade press, not a forum) — [CG Channel, Aug 2026](https://www.cgchannel.com/2026/08/scantic-trains-gaussian-splats-entirely-on-your-phone/)
- A developer advertises a point-cloud capture/edit tool with no cloud upload and seeks beta testers on Apple's forum (thread requires login; content not read) — [804883](https://developer.apple.com/forums/thread/804883)

### Inferences
- Architecture lesson repeated across threads: record your own raw data during capture (RGB keyframes, poses, intrinsics, depth, confidence) instead of relying only on ARKit's live mesh, because texturing, re-meshing and any recovery from Object Capture failures all need it.
- Never hold `ARFrame` objects; copy what is needed and release. The 10 / 15–20 retained-frame thresholds are the practical budget for any per-frame processing queue.
- Treat Apple's high-level pipelines (Object Capture, RoomPlan) as optional accelerators with a fallback, not as the app's core: they have failed on the two newest Pro generations, `isSupported` does not predict runtime failure, and fixes take months.
- For large spaces, design for segmented scans plus your own alignment; ARKit provides no loop closure control and Apple's own advice is multiple scans.
- Pin tested iOS versions in release notes and add tracking-quality telemetry; the iOS 26.4 drift bug silently corrupted scale in shipped apps.

### Gaps
- Stack Overflow: no relevant recent threads surfaced through search (only a 2020 question on OBJ export from LiDAR, referenced inside an Apple thread). Not read directly.
- No forum material found on iOS background-processing limits for long reconstructions, on on-device mesh hole filling/decimation, or on GLB export pitfalls.
- No indie post-mortem with revenue numbers for a scanner app was found. No r/iOSProgramming or r/swift data (blocked).
- Unverified lead: one App Store listing seen in search results states that iPhone 17 Pro / 17 Pro Max "currently use cloud processing for scanning and 3D model generation", which would be an indie workaround for the Object Capture failure; the app was not identified in the snippet.

## 4. Reports specific to the newest iPhones (17 Pro, 18 Pro) and iOS 26 / 27

### Takeaway
The clearest signal is negative: Apple's Object Capture stack is reported broken on iPhone 17 Pro/Pro Max under iOS 26.4–26.5, and on iPhone 18 Pro Max under iOS 27.0.1 the framework itself reports the device as unsupported (Sep–Oct 2026, no Apple reply). ARKit LiDAR tracking regressed in iOS 26.4 and was reportedly fixed in 26.6.1. No forum report of a LiDAR hardware improvement on iPhone 18 Pro was found.

### Cited Findings
- iPhone 18 Pro Max, Xcode 27 (27A266a): log "ObjectCaptureSession.isCurrentDeviceSupported: Object Capture is not supported on this device"; filed as FB24864578 — plinth, Sep 2026. Second user confirms on iOS 27.0.1 — antoniocasto94, Oct 2026. No Apple response; 554 views, 1 boost — [Apple Developer Forums 847595](https://developer.apple.com/forums/thread/847595)
- iPhone 17 Pro family (model IDs iPhone18,1 / iPhone18,2) on iOS 26.4.2 and 26.5: live `ObjectCaptureSession` fails with `sensorFailed` (ARError 102, AVFoundation -11819) and an uncatchable abort variant; offline `PhotogrammetrySession` fails with cv3dapi 4004 "No SfM map found". Same code and images work on iPhone 12 Pro. "Both `ObjectCaptureSession.isSupported` and `PhotogrammetrySession.isSupported` return `true` on the 17 Pro, so there's no API signal that the operation will fail". Apple engineer reply: file a Feedback. About 1.5k views — jookovjookdev, June 2026 — [828928](https://developer.apple.com/forums/thread/828928)
- iPhone 17 Pro Max, iOS 26.4.2: ObjectCaptureSession fails with sensorFailed while RoomPlan and Measure still work (FB22720952), May 2026, 0 replies — [827216](https://developer.apple.com/forums/thread/827216)
- End-user mirror of the same problem: an iPhone 17 Pro owner reports object scanning failing in third-party apps (Orbit, KIRI Engine) while room scanning in Measure and Polycam works (snippet only; page redirected on fetch) — [Apple Support Community 256295703](https://discussions.apple.com/thread/256295703)
- iOS 26.4 ARKit drift regression on LiDAR devices; reportedly fixed in iOS 26.6.1 with residual outdoor alignment issues (details in section 3) — [827240](https://developer.apple.com/forums/thread/827240)
- RoomPlan crash reports on iOS 27 during live floor-plan updates (snippet only) — [RoomPlan tag page](https://developer.apple.com/forums/tags/room-plan)
- A developer asked in Sep 2026 for LiDAR documentation (accuracy, resolution, range) and whether the iPhone 18 Pro improved on earlier generations; 0 replies — Holmez — [845686](https://developer.apple.com/forums/thread/845686)
- Earlier-generation precedent: iPhone 15 Pro users reported Polycam/Scaniverse LiDAR problems on iOS 18 while Measure worked (snippet only) — [Apple Support Community 256085766](https://discussions.apple.com/thread/256085766)
- Positive anecdote for a recent device: very good Scaniverse results on iPhone 16 Pro Max — DaiPlusPlus, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)

### Inferences
- For the target device (iPhone 18 Pro): do not assume `ObjectCaptureSession` / `PhotogrammetrySession` work. Check `isSupported` at runtime on the actual phone and iOS build before designing around them. The 18 Pro (non-Max) was not named in the thread, but the 17 Pro and 17 Pro Max failed together, so the same should be tested.
- Naming trap: the model identifier `iPhone18,1` / `iPhone18,2` is the iPhone 17 Pro / Pro Max, not the iPhone 18.
- RoomPlan, Measure and plain ARKit scene reconstruction kept working on the 17 Pro while Object Capture failed, so a custom pipeline on raw ARKit depth is the lower-risk base.

### Gaps
- No user reports found comparing iPhone 18 Pro scan quality with 17 Pro in Polycam or Scaniverse; no confirmation of any LiDAR hardware change on iPhone 18 Pro.
- Unknown whether FB24864578 is fixed in iOS 27.1 or later; unknown whether the 17 Pro Object Capture failure is fixed in iOS 27.
- Reddit r/iphone and r/3DScanning launch-period threads not accessible.

## 5. Hacker News discussions on Polycam, Scaniverse, Luma, phone splatting, Apple SHARP

### Takeaway
HN treats multi-view 3DGS (as used by Polycam, Luma, Postshot, Scaniverse) as the standard for capture and sees Apple's SHARP as a single-image novelty with holes off-axis and a 2.4 GB model. On depth, the key technical point is that iPhone LiDAR is sparse and the depth maps are fused/upsampled, so fine geometry is inferred, not measured.

### Cited Findings
- "Show HN: Apple's SHARP running in the browser via ONNX runtime web", 2026-05-03, 185 points — [HN 47995037](https://news.ycombinator.com/item?id=47995037):
  - Model is about 2.4 GB; needs roughly 3 GB free GPU memory / about 8 GB RAM; crashed tabs and froze machines for several commenters; one reports about 9 seconds runtime. fp16 conversion gave near-identical quality and half the load time (ollin).
  - Moving the camera far from the original view "you'll see lots of holes" (echelon).
  - Single-image input invents content; "One extra photo mostly solves that." (amelius). Author: for multiple photos do not use SHARP; the original 3DGS method remains the go-to and Polycam, Luma and Postshot build on it.
  - Weights are research-only licensed; one commenter dismisses the concern (opinion).
  - iOS lock-screen depth effects are simpler layer-based animations, not SHARP (MattDamonSpace).
- "The iPhone 15 Pro's Depth Maps", 2025-06-04, 358 points — [HN 44183591](https://news.ycombinator.com/item?id=44183591): depth maps are synthesised from sparse LiDAR plus camera/ML; "LIDAR is primarily optimized for fast AF and low-light focusing rather than generating full-res depth maps." (oxym0ron); Reality Composer's LiDAR capture does not fall back to photogrammetry on non-LiDAR devices (andrewmcwatters); one commenter hopes phones will default to Gaussian splatting capture instead of more sensors (praveen9920).
- Scaniverse splats on-device using the phone GPU — sm_park, 2025-02-21 — [HN 43129105](https://news.ycombinator.com/item?id=43129105)
- Scaniverse output underwhelming in Quest 3 WebXR; scanner did not run on a 2019 Galaxy tablet — PaulHoule, 2025-02-27 — [HN 43196813](https://news.ycombinator.com/item?id=43196813)
- Scaniverse's contribution is making room scanning easier, not new technology — nitwit005, 2025-10-08 — [HN 45521697](https://news.ycombinator.com/item?id=45521697)
- Polycam stories themselves draw little HN engagement: "Polycam released web 3D Gaussian Splatting Viewer", 2023-09-29, 19 points — [HN 37710122](https://news.ycombinator.com/item?id=37710122); "Scaniverse Open Sources SPZ Compression for 3DGS", 2024-10-30, 1 point — [HN 41997836](https://news.ycombinator.com/item?id=41997836)
- KIRI Engine used with Blender to render splats from photos — squidsoup, 2026-01-18 — [HN 46672242](https://news.ycombinator.com/item?id=46672242)
- Open-source desktop photogrammetry stack named: COLMAP, OpenMVG/OpenMVS, OpenSfM, MeshLab, Meshroom — AyyEye, 2025-01-27 — [HN 42815995](https://news.ycombinator.com/item?id=42815995)

### Inferences
- A 2.4 GB single-image model with research-only weights is not a practical on-phone core feature for an indie app; multi-view capture with on-device 3DGS training (as Scaniverse and Scantic do) is the proven route.
- Splat interchange is a pain point: exports that drop data other tools need get noticed quickly by technical users. Standard `.ply` plus `.spz` export is the safe choice.

### Gaps
- No substantial HN thread dedicated to Luma, to Apple's spatial scenes feature, or to an indie developer's splat-app build story was found; Algolia queries for those returned no relevant stories.
- HN comment scores are not available through the API.

## 6. Unmet needs a new indie app could address

### Takeaway
The gaps voiced most often in accessible sources are: honest non-subscription pricing, on-device processing with user-owned data, exports that work downstream (open formats, lighter meshes, separate rooms), true scale for CAD/print, and a usable path for small objects. On the developer side there is an open niche for an app that keeps working when Apple's Object Capture does not.

### Cited Findings
- One-time purchase / clear pricing: dislikes subscriptions for casual use — [HN 45956437](https://news.ycombinator.com/item?id=45956437); free vs paid unclear, "dark patterns" — [HN 44186322](https://news.ycombinator.com/item?id=44186322); subscribes for a single month only — [HN 49105471](https://news.ycombinator.com/item?id=49105471); export locked behind subscription — [Trustpilot poly.cam](https://ie.trustpilot.com/review/poly.cam)
- Offline / on-device / privacy: wants to keep control of own data — [HN 41971350](https://news.ycombinator.com/item?id=41971350); values that 3D Scanner App can run fully offline — [HN 44183591](https://news.ycombinator.com/item?id=44183591); worry about scans feeding a vendor's mapping model — [HN 42230675](https://news.ycombinator.com/item?id=42230675)
- Accurate scale and measurement: floor plan "not exact to the inch" — [HN 49105496](https://news.ycombinator.com/item?id=49105496); about 1% distributed error, users scale to laser references and want to send "measured critical dimensions" to override processing — [SketchUp forum](https://forums.sketchup.com/t/iphone-lidar-scanning-app/196087.md); loss of tracking "causing broken 3D data and scale issues" — [Apple Developer Forums 827240](https://developer.apple.com/forums/thread/827240)
- Small-object scanning for printing: wanted to copy small obsolete parts, told ARKit is not intended for it — [650184](https://developer.apple.com/forums/thread/650184); users end up buying a Ferret SE — [HN 44183591](https://news.ycombinator.com/item?id=44183591)
- Downstream-friendly output: meshes too heavy for SketchUp — [SketchUp forum](https://forums.sketchup.com/t/iphone-lidar-scanning-app/196087.md); whole house merged into one mesh, wants Blender-ready structure — [HN 43573718](https://news.ycombinator.com/item?id=43573718); modelling after the scan is the frustrating part — [HN 45956371](https://news.ycombinator.com/item?id=45956371); splat export missing data — [HN 42062667](https://news.ycombinator.com/item?id=42062667)
- Textured mesh from LiDAR (developer demand, unanswered for years): OBJ + MTL + JPG — [774459](https://developer.apple.com/forums/thread/774459); textured real-geometry rooms — [806534](https://developer.apple.com/forums/thread/806534)
- Comparison / change detection against a reference model (USDZ/STEP) and re-loading earlier scans: not provided by any Apple framework — [831648](https://developer.apple.com/forums/thread/831648)
- Large-area scanning with drift control: no built-in solution — [831737](https://developer.apple.com/forums/thread/831737)
- Non-LiDAR device support for photogrammetry: Apple API unavailable, developers need third-party reconstruction — [775564](https://developer.apple.com/forums/thread/775564)
- Finer control over reconstruction (separate geometry and texture image sets, higher polygon limits) — [786078](https://developer.apple.com/forums/thread/786078), [786083](https://developer.apple.com/forums/thread/786083)

### Inferences
- Candidate differentiators, ranked by how often the need appeared: (1) one-time price with all exports included; (2) fully on-device with raw data export (frames, poses, depth); (3) reference-dimension scaling and measurement tools; (4) on-device decimation and per-room/per-object separation for CAD and Blender; (5) a small-object mode using TrueDepth or guided photogrammetry with an own reconstruction path that does not depend on Object Capture.
- "Works on iPhone 17 Pro / 18 Pro when Object Capture does not" is a concrete, current selling point as of late 2026.
- These rankings rest on a small, HN-heavy sample; Reddit could shift the order.

### Gaps
- No quantitative demand data (poll, upvote-ranked feature threads) could be collected.
- Nothing found on demand for on-device mesh cleanup tools specifically, beyond the heavy-mesh complaints.

## 7. Hungarian-language sources (brief check)

### Takeaway
Two Hungarian-language searches (prohardver-oriented and general forum phrasing) returned no Hungarian forum threads on iPhone LiDAR or 3D szkennelés; only English App Store pages and articles came back.

### Cited Findings
- No prohardver.hu, mobilarena.hu or HWSW forum results surfaced; the only Hungarian-store hit was an App Store page for a third-party scanning app, not a discussion — [App Store HU: Carlson Scan3D](https://apps.apple.com/hu/app/carlson-scan3d/id6462191530)

### Inferences
- Hungarian discussion, if it exists, is likely inside long general topics (iPhone model threads, 3D printing threads) that general web search does not index by keyword, or in Facebook groups.

### Gaps
- The forums' own search functions were not used; absence of results here is not proof that no threads exist.
