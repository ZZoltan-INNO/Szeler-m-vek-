# Existing iPhone 3D scanning apps: comparison (state as of 7 December 2026)

Method notes for the report writer:
- All App Store data below (ratings, IAP prices, versions) were read from the **US App Store listing on 2026-12-07** unless another date is given. US listings show version dates without a year; where I write "(2026?)" the year is inferred.
- Prices are USD unless stated. EUR/HUF store prices were not checked (only one EUR price was found, Varjo Teleport).
- "UNVERIFIED" marks items that rest on a single aggregator, a vendor's own marketing, or a search-engine summary that I could not open. "BACKGROUND (unsourced)" marks things I believe from prior knowledge but could not confirm in this session; they are listed only under Gaps.
- Several comparison articles could not be opened (WebFetch safety check was rate-limited for scanbrix.com, 3dmag.com, floorlens.app, skyebrowse.com; all3dp.com returned HTTP 403). Their content is known only through search summaries.
- Many 2026 "best app" roundups are published by app vendors themselves (KIRI, Voxelio, FloorLens, Scannr, Alcovia, Polycam, SkyeBrowse, MagiScan, Manifold). Treat their rankings as marketing.

---

## Objective: per-app catalog (developer, modes, processing, exports, price, rating, status)

### Takeaway
The market has consolidated around four general-purpose leaders (Polycam, Scaniverse, KIRI Engine, 3D Scanner App) plus specialised tools (SiteScape/Twindo/magicplan/PIX4Dcatch for AEC, Heges/Scandy for TrueDepth, Record3D/Stray Scanner/RTAB-Map for raw data). 2026 brought large changes: Polycam dropped/re-shaped its tiers (Free / Basic / Business / Enterprise), Scaniverse was relaunched as a cloud platform with the old app kept as free "Scaniverse Classic", Canvas was renamed Twindo, Luma's capture app is in maintenance mode, and 3D Scanner App appears to have changed publisher and added subscriptions.

### Cited Findings

#### Quick comparison table (details and sources in the per-app bullets below)

| App | Developer | Main modes | Processing | Price (date) | US App Store rating (2026-12-07) |
|---|---|---|---|---|---|
| Polycam | Polycam Inc. | LiDAR space, photogrammetry, Gaussian splats, 360, floor plans, AI-generated, drone | LiDAR on-device; photo/splat cloud | Free (glTF only); Basic $150/yr or $30/mo; Business $300/yr sale (ref. $400); Enterprise $1,200/user/yr (pricing page 2026-12-07) | 4.6 (44K) |
| Scaniverse | Niantic Spatial, Inc. | On-device splats + mesh ("Classic"); cloud reconstruct, 360, VPS | On-device (Classic) and cloud credits (new) | Free on-device; paid plans for cloud | 4.8 (12K) |
| KIRI Engine | KIRI Innovation (Hong Kong) | Photo scan, 3DGS, featureless-object (NSR), LiDAR room/scene/object, AR | LiDAR modes on-device; photo/3DGS/NSR cloud | Basic free; Pro $17.99/mo or $79.99/yr | 4.4 (1.3K) |
| 3D Scanner App | Laan Labs historically; listing now shows AI Photo Editor Lab SRL | LiDAR, TrueDepth, RoomPlan, Photo (Object Capture) | On-device | Free + IAP; subscriptions $2.99-4.99/wk, $29.99-69.99/yr now listed | 4.4 (16K) |
| RealityScan Mobile | Epic Games | Guided photogrammetry (AR, Standard, Object) | Cloud | Free | 3.8 (359) |
| Luma 3D Capture | Luma AI, Inc. | NeRF / Gaussian splat scenes, mesh | Cloud (inferred) | Free | 4.5 (1.8K) |
| Abound (ex-Metascan) | Abound Labs Inc. | LiDAR, photo, AI mode | LiDAR on-device; photo cloud | Free + Abound Pro $19.99 / $119.99 | 4.5 (861) |
| SiteScape | FARO Technologies | LiDAR point cloud | On-device; cloud via FARO Sphere XG | Free + Pro $49.99/mo, $499/yr | 4.7 (950) |
| Twindo (ex-Canvas) | Occipital, Inc. | LiDAR scan + paid Scan-to-CAD service | Scan on-device; CAD conversion is a paid service | Free scan; Essentials $29; $0.18/sqft 2D, $0.26/sqft 3D | 4.8 (1.1K) |
| Heges | Marek Simonik | TrueDepth, LiDAR | On-device | One-time $7.99 | 2.8 (309) |
| Record3D | Marek Simonik | RGB-D video (LiDAR / TrueDepth), streaming | On-device | $3.99 basic / $4.99 full / $2.99 streaming+RGBD pack (one-time IAPs) | 4.2 (64) |
| Qlone | EyeCue Vision Technologies | Mat-based AR dome, no-mat photo | Mat on-device; no-mat cloud | Free + IAPs $15.99-59.99 | 3.9 (1.6K) |
| Stray Scanner | Stray Robotics | Raw RGB + depth + IMU logging | On-device | Free, open source | not recorded |
| RTAB-Map | IntRoLab (M. Labbé) | LiDAR SLAM with loop closure | On-device | Free, open source | not recorded |
| Teleport by Varjo | Varjo | Gaussian splat scenes | Cloud | Standard EUR 29.99/mo, 15 scans/mo (undated page) | not recorded |
| PIX4Dcatch | Pix4D | Photogrammetry + LiDAR, RTK | Capture on-device; processing in PIX4Dcloud/desktop | ~$159/mo, $1,590/yr (third-party) | not recorded |
| magicplan | Sensopia | Floor plans (LiDAR/AR), estimates | On-device + cloud | Conflicting (see below) | not recorded |

#### Polycam
- Pricing page read 2026-12-07: Free $0; Basic $150/yr (billed yearly) or $30/mo; Business $300/yr per user during a "Winter Sale" (reference price $400/yr); Enterprise $1,200/yr per user, 3-user minimum. 7-day trials on annual Basic/Business — [Polycam pricing](https://poly.cam/pricing)
- Free tier (2026-12-07): 3 AI captures, 10 photogrammetry captures, 150 images per capture, 3-minute videos, glTF export only, public link sharing, watermarked video/embeds. Space (LiDAR) mode and 360 mode are available on free — [Polycam pricing](https://poly.cam/pricing)
- Paid export formats per pricing page: .obj, .fbx, .dae, .usdz, .stl, .ply, .las, .pts, .xyz, .dxf, plus .pdf/.png/.svg/.csv blueprints; Business adds geo-referenced LAS; image caps 300 (Basic) / 2,000 (Business) per capture. The page is internally inconsistent about whether point-cloud exports start at Basic or Business — [Polycam pricing](https://poly.cam/pricing)
- US App Store 2026-12-07: 4.6 from 44K ratings; version 7.0.11; requires iOS 18.0+; visionOS supported; IAP list still shows Polycam Pro Yearly $199.99, Pro Monthly $26.99, Basic Yearly $149.99, Basic $29.99, Business Yearly $549.99; listing mentions .esx export and floor plans for AutoCAD/SketchUp/Revit, drone capture, and "3D scanner ... that works without LiDAR" — [App Store: Polycam](https://apps.apple.com/us/app/polycam-3d-scanner-lidar-360/id1532482376)
- A competitor's review states that Polycam discontinued its Pro plan in 2026 and that plans are Free / Basic ($30/mo) / Business ($400/yr) / Enterprise, "verified July 2026" — [SkyeBrowse Polycam review](https://www.skyebrowse.com/news/posts/polycam-review.md) (competitor source; consistent with the pricing page above)
- Platform: iOS, Android, web (Space/LiDAR mode iOS only) — [KIRI blog, 15 Jun 2026](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026)
- Raw data export exists via Developer Mode (see the raw-data question below) — [Polycam help: raw data](https://learn.poly.cam/hc/en-us/articles/38276871185044-How-to-Extract-Raw-Data-and-What-Is-Included)

#### Scaniverse (Niantic Spatial)
- US App Store 2026-12-07: developer Niantic Spatial, Inc.; 4.8 from 12K ratings; free; version 5.2.10; requires iOS 16.6+ and A12 Bionic or later (no LiDAR required); exports SPZ, PLY, GLB, FBX, plus USDZ for cloud-generated assets; "Paid plans unlock more processing, bigger teams, 360° camera scans, and enterprise support" — [App Store: Scaniverse](https://apps.apple.com/us/app/scaniverse-3d-scanner/id1541433223)
- April 2026: Niantic Spatial relaunched Scaniverse as a web + mobile platform (with VPS 2.0 and NSDK 4.0); cloud reconstruction of larger areas from phone and 360-camera footage is credit-based — [Auganix](https://www.auganix.org/?p=18261); [Radiance Fields](https://radiancefields.com/niantic-releases-major-scaniverse-update); [Niantic Spatial blog](https://nianticspatial.com/blog/scaniverse)
- The original app continues as "Scaniverse Classic" with free on-device processing; the new Scaniverse needs a separate account — [Radiance Fields: Scaniverse platform page](https://radiancefields.com/platforms/scaniverse)
- Gaussian splatting was added to Scaniverse in March 2024 — [Radiance Fields: Scaniverse platform page](https://radiancefields.com/platforms/scaniverse)
- SPZ splat format is open source (MIT). SPZ 4 (announced 5 May 2026) encodes 3-5x faster, loads 2x faster, removes the 10-million-point limit — [Radiance Fields: SPZ v4.0](https://radiancefields.com/niantic-spatial-releases-spz-v4.0); [scaniverse.com/spz](https://scaniverse.com/spz)
- July 2026: USDZ export (splat + aligned mesh) for NVIDIA Isaac Sim from 360 captures — [Niantic Spatial blog: USDZ](https://nianticspatial.com/blog/usdz-scaniverse)
- Platform: iOS and Android — [KIRI blog, 15 Jun 2026](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026)

#### KIRI Engine
- Pricing: Basic free (unlimited scans and exports, no watermark); Pro $17.99/month or $79.99/year with 7-day trial on yearly — [KIRI pricing](https://www.kiriengine.app/pricing); [KIRI Basic vs Pro](https://www.kiriengine.app/blog/kiri-engine-basic-vs-pro)
- Basic caps Photo Scan at 150 photos; Pro raises to 500 (Photo Scan) and 300 (3DGS / Featureless Object Scan); Pro-only: 3DGS, Featureless Object Scan, PBR, quad mesh, auto-rig — [KIRI Basic vs Pro](https://www.kiriengine.app/blog/kiri-engine-basic-vs-pro)
- US App Store 2026-12-07: 4.4 from 1.3K ratings; version 4.4.1 (27 Nov, 2026?); developer KIRI Innovation (Hongkong) Limited; export OBJ, STL, FBX, GLTF, GLB, USDZ, PLY, XYZ; 3DGS limit raised to 500 photos or 5 min video; runs on iOS 15+, Apple-silicon Mac, visionOS — [App Store: KIRI Engine](https://apps.apple.com/us/app/kiri-engine-3d-scanner-lidar/id1577127142)
- LiDAR Room Scan, Scene Scan and Object Capture run on-device and are free with OBJ/USDZ export; "AI-Enhanced LiDAR" is Pro and cloud — [KIRI blog, 15 Jun 2026](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026) (vendor's own description)
- KIRI Engine 4.3 (Oct 2026) merged Featureless Object Scan into the 3DGS workflow and sped up splat training; 4.4 (Nov 2026) accepts 360 footage for splats — [Radiance Fields: KIRI 4.3](https://radiancefields.com/kiri-engine-4-3-speeds-up-gaussian-splat-training); [CG Channel: KIRI 4.4](https://www.cgchannel.com/2026/11/turn-your-360-footage-into-gaussian-splats-with-kiri-engine-4-4/)
- KIRI 4.0 (Sep 2025) "drops mobile scan limits" — [Digital Production](https://digitalproduction.com/2025/09/13/faster-wider-cleaner-kiri-engine-4-0-drops-mobile-scan-limits/)
- Pay-per-use API: 1 credit = $1, minimum recharge 500 credits, one credit per scan — [KIRI API](https://www.kiriengine.app/api)
- Platform: iOS, Android, web (no Android LiDAR) — [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026)

#### 3D Scanner App (Laan Labs; publisher change suspected)
- US App Store 2026-12-07: listed developer "AI Photo Editor Lab SRL"; 4.4 from 16K ratings; version 2.6 (19 Oct, 2026?); free with IAP; subscriptions listed at $2.99 and $4.99 weekly and $29.99 and $69.99 yearly — [App Store: 3d Scanner App](https://apps.apple.com/us/app/3d-scanner-app/id1419913995)
- Similarweb (Feb 2026) and AppFollow (last update 2 Jun 2026) also show publisher AI Photo Editor Lab SRL, while some regional App Store pages still credit Laan Labs; no press release or statement about a sale was found — [Similarweb listing](https://www.similarweb.com/it/app/apple/1419913995); [AppFollow listing](https://apps.appfollow.io/ios/3d-scanner-apptm/1419913995?country=fr)
- Modes: LiDAR (rooms, outdoors), TrueDepth (small objects), RoomPlan (floor plans), Photo mode built on Apple's Object Capture API — [App Store: 3d Scanner App](https://apps.apple.com/us/app/3d-scanner-app/id1419913995)
- Exports: USDZ, OBJ, GLTF, GLB, DAE, STL; point clouds PTS, PCD, PLY, XYZ, LAS; DXF floor plans; KMZ. E57 is not listed — [App Store: 3d Scanner App](https://apps.apple.com/us/app/3d-scanner-app/id1419913995)
- Originally released in 2020 by Laan Labs as a free LiDAR scanner — [Digital Production, Oct 2020](https://digitalproduction.com/2020/10/07/3d-scanner-app-laan-lab/)
- iOS / iPadOS / macOS 14 only (no Android) — [App Store: 3d Scanner App](https://apps.apple.com/us/app/3d-scanner-app/id1419913995)

#### RealityScan Mobile (Epic Games / Capturing Reality)
- US App Store 2026-12-07: "RealityScan Mobile", seller Epic Games International; free; 3.8 from 359 ratings; version 1.9 (26 Aug, 2026?) reordered capture modes to AR, Standard, Object, added overheating warning; Object mode defaults to watertight meshes; requires iOS 16+; visionOS listed — [App Store: RealityScan Mobile](https://apps.apple.com/us/app/realityscan-mobile/id1584832280)
- Photogrammetry only; photos are uploaded and processed in the cloud; no LiDAR or splat mode is mentioned in the listing — [App Store: RealityScan Mobile](https://apps.apple.com/us/app/realityscan-mobile/id1584832280); [Sketchfab blog](https://sketchfab.com/blogs/community/realityscan-adds-sketchfab-integration)
- Export: Sketchfab upload, FBX, download of 3D files to device (no full format list on the listing) — [App Store: RealityScan Mobile](https://apps.apple.com/us/app/realityscan-mobile/id1584832280)
- Release notes are published at Epic's developer docs — [Epic docs: RealityScan Mobile](https://dev.epicgames.com/documentation/realityscan-mobile/realityscan-1-5-version?lang=en-US)

#### Luma 3D Capture (Luma AI)
- US App Store 2026-12-07: free; 4.5 from 1.8K ratings; version 1.3.14 dated 14 Jan (2026); the release note says Genie was sunset on 1 January 2026 and users can still export content; exports NeRF/Gaussian splats for Unreal/Unity, mesh assets, USDZ, HD video — [App Store: Luma 3D Capture](https://apps.apple.com/us/app/luma-3d-capture/id1615849914)
- Luma shut down its separate Flythroughs app on 1 January 2026 — [Radiance Fields](https://radiancefields.com/luma-ai-to-sunset-flythroughs-on-january-1-2026)
- A 2026 guide describes the capture app as free, still exporting splat PLY (zip), "no longer being developed", with Luma's business now the Ray video models; the Android app is no longer on Google Play — [The Post Flow](https://thepostflow.com/post-production/visual-effects-vfx/luma-ai-gaussian-splatting/) (editorial judgment, not a Luma statement)

#### Abound (formerly Metascan) — Abound Labs
- US App Store 2026-12-07 (same App Store ID as the old Metascan): "Abound - 3D Scanner"; 4.5 from 861 ratings; version 4.0.0 (31 Aug, 2026?); free with Abound Pro IAPs at $19.99 and $119.99 (presumably monthly/yearly); LiDAR scans processed on-device "with no Internet required"; photo scans on servers; AI mode (model from photo or text); exports USDZ, OBJ, GLTF, FBX, STL and point clouds LAZ, PLY, XYZ; iOS 17+, Apple-silicon Mac, visionOS; no splat mode mentioned — [App Store: Abound](https://apps.apple.com/us/app/metascan-3d-scanner/id1472387724)
- A user review dated 25 June reports photo scans stuck in the cloud queue for 18+ hours — [App Store: Abound](https://apps.apple.com/us/app/metascan-3d-scanner/id1472387724)
- Name collision: a different "MetaScan: 3D Scanner & Avatar" (KeyInventions LLC) exists with Pro $9.99/mo, $99.99/yr, Studio $29.99/mo, free tier of 5 scans + 1 HD reconstruction per month — [App Store: MetaScan (KeyInventions)](https://apps.apple.com/us/app/metascan-3d-scanner-avatar/id6785730058); [metascanpro.com pricing](https://www.metascanpro.com/pricing)

#### SiteScape (FARO)
- FARO acquired SiteScape (closed 1 Dec 2022; $1.9M cash net of cash acquired per FARO's filing) — [GeoWeek News](https://www.geoweeknews.com/news/faro-announces-acquisition-of-sitescape); [MarketScreener](https://www.marketscreener.com/quote/stock/FARO-TECHNOLOGIES-9247/news/FARO-Technologies-Inc-acquired-SiteScape-for-1-9-million-42464239/)
- US App Store 2026-12-07: developer FARO Technologies Inc.; 4.7 from 950 ratings; version 1.8.4 (11 Aug, 2026?); SiteScape Pro $49.99 (monthly) and $499.00 yearly; claims "accurate to the inch"; E57 export; Pro enables building-scale capture up to 5,000 sq ft (500 m2); SiteScape.ai cloud retired, cloud features moved to FARO Sphere XG — [App Store: SiteScape](https://apps.apple.com/us/app/sitescape-lidar-3d-scanner/id1524700432)
- In an independent test SiteScape had the highest point density and lowest global standard deviation of four apps but needs multiple partial scans to limit drift — [Askar & Sternberg 2023, Geomatics](https://www.mdpi.com/2673-7418/3/4/30)

#### Twindo (formerly Canvas, Occipital)
- US App Store 2026-12-07: "Twindo: LiDAR Scan to CAD/BIM", Occipital, Inc.; 4.8 from 1.1K ratings; version 4.21 (23 Nov, 2026?); renamed from Canvas in version 4.2 (17 Feb, 2026?); IAP Essentials $29.00; 2D drawings from $0.18/sqft, 3D models and measurement reports from $0.26/sqft; iOS 18+; LiDAR required to scan — [App Store: Twindo](https://apps.apple.com/us/app/twindo-formerly-canvas/id1169235377)
- Vendor FAQ gives Essentials-member rates from $0.14/sqft (2D, $10 minimum) and $0.22/sqft (3D, $20 minimum); scan files export free — [Canvas/Twindo FAQ](https://support.canvas.io/article/615-how-does-scan-to-cad-pricing-work) (conflicts with the App Store figures; probably tier-dependent)

#### Heges
- US App Store 2026-12-07: developer Marek Simonik; 2.8 from 309 ratings; one-time IAP $7.99; version 1.8.5 (20 Sep, 2026?) adds "support for the iPhone 18 lineup"; TrueDepth mode claims "up to 2 millimeters accuracy" with a 0.5 mm precision setting; the listing itself says LiDAR is about an order of magnitude less accurate and unsuitable for small detailed objects; exports PLY, OBJ, USDZ (colour), STL, GLB (no colour); no data collected — [App Store: Heges](https://apps.apple.com/us/app/heges-3d-scanner/id1382310112)

#### Record3D
- US App Store 2026-12-07: developer Marek Simonik; 4.2 from 64 ratings; 3 free recordings, then Basic $3.99, Full $4.99, "Wi-Fi Streaming & RGBD Videos" pack $2.99; version 1.11 (21 Aug, 2026?); records with LiDAR or TrueDepth; exports FBX, glTF/GLB, PLY sequence, OBJ, Alembic, EXR depth + JPG sequence, spatial video, .r3d; per-frame LiDAR pose and intrinsics in streams/metadata; USB streaming via open-source C++/Python library; LiDAR confidence maps over USB — [App Store: Record3D](https://apps.apple.com/us/app/record3d-3d-videos/id1477716895)

#### Stray Scanner and RTAB-Map (open source)
- Stray Scanner: free, open source, records colour, depth and IMU datasets for export to desktop; requires LiDAR device — [App Store: Stray Scanner](https://apps.apple.com/us/app/stray-scanner/id1557051662); [GitHub: strayrobots/scanner](https://github.com/strayrobots/scanner)
- RTAB-Map iOS: free, open source graph-based SLAM; records raw ARKit data up to 60 Hz; exports PLY, LAS, OBJ and its own database format; 3D reconstruction requires LiDAR — [App Store: RTAB-Map](https://apps.apple.com/us/app/-/id1564774365)

#### Qlone
- US App Store 2026-12-07: EyeCue Vision Technologies; 3.9 from 1.6K ratings; version 6.6.1 (5 Aug, 2026?); mat scans processed on-device in real time; no-mat AR/photo scans processed on Qlone Cloud; exports OBJ, STL, FBX, USDZ, GLB, PLY, X3D; IAPs: Premium Features $15.99 / $39.99 / $59.99, Unlimited Exports $19.99, Unlimited Premium $23.99, 100 cloud credits $49.99; "LiDAR not required" — [App Store: Qlone](https://apps.apple.com/us/app/qlone-3d-scanner/id1229460906)

#### Scandy Pro
- A clinical study on iPhone 14 Pro measured mean surface distance vs. a stationary gold-standard system: EM3D 1.46 mm, ScandyPro 1.61 mm, Polycam 1.66 mm (face scanning) — [Comparative accuracy study, PMC11594577](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11594577/)
- Aggregator listings give Scandy Pro pricing as $1.99/week up to $49.99/year for unlimited exports (UNVERIFIED, undated; another listing says "$99/month") — [3DSourced roundup (2024)](https://www.3dsourced.com/3d-software/best-3d-scanner-apps-ios-android/); [Slashdot listing](https://slashdot.org/software/3d-scanning/iphone/)

#### Trnio
- A 2024 roundup still listed Trnio at $4.99, iOS only; 2026 aggregator pages (SourceForge, Slashdot) still carry a Trnio entry — [3DSourced roundup (2024)](https://www.3dsourced.com/3d-software/best-3d-scanner-apps-ios-android/); [SourceForge: Trnio alternatives](https://sourceforge.net/software/product/Trnio/alternatives). No current App Store listing or shutdown notice was found in two targeted searches (see Gaps).

#### Varjo Teleport
- Gaussian-splat capture service; cloud processing; launched 2024 at $30/month; Teleport 2.0 accepts input from any camera incl. drones and DSLRs — [UploadVR launch](https://www.uploadvr.com/varjo-teleport-launch/); [UploadVR Teleport 2.0](https://www.uploadvr.com/varjo-teleport-2-0-best-in-class/)
- Pricing page (undated, read via search): Standard EUR 29.99 billed monthly, iPhone scanning, up to 15 scans per month; enterprise by configuration — [Varjo Teleport pricing](https://get.teleport.varjo.com/pricing)
- The iOS app uses AI/splatting rather than LiDAR — [Digital Camera World](https://digitalcameraworld.com/news/could-ai-spell-an-early-death-for-vr-cameras-new-iphone-app-tries-to-do-just-that)

#### PIX4Dcatch
- Third-party 2026 price summaries: PIX4Dcatch $159/month, $1,590/year, $3,990 for three years; supports RTK; a free "Discovery" licence exists; processing needs PIX4Dcloud/PIX4Dmatic licence — [DroneTrader: Pix4D in 2026](https://blog.dronetrader.com/pix4d/); [DroneBundle](https://dronebundle.com/blog/pix4d-pricing)
- In a 2026 ISPRS test PIX4Dcatch showed strong within-surface distance accuracy but reduced consistency across surfaces — [Abdelghany et al., ISPRS Archives 2026](https://isprs-archives.copernicus.org/articles/XLIX-M-1-2026/1/2026/)

#### Matterport (iPhone capture)
- Matterport Capture works with any LiDAR iPhone (Pro models 2020+) at no hardware cost; third-party figures put subscriptions at $0-$309/month plus per-space add-ons (as of 2026-03-01) and the Pro3 camera at about $5,995 — [Fervor Studio review](https://fervorstudio.ca/news/matterport-review-pricing-alternatives/); [Bright-Shot cost breakdown](https://bright-shot.com/blog/matterport-cost-pricing/) (third-party estimates; no official price list found)

#### Dot3D (DotProduct)
- DotProduct markets Dot3D for iPhone 18 Pro / Pro Max LiDAR as producing "verifiable, scale-accurate 3D point clouds" for surveying, BIM and forensics; no price or numeric accuracy on the page (an "Accuracy Studies" page is linked but was not read) — [Dot3D blog, 9 Sep 2026](https://www.dot3d.app/blog/does-the-iphone-18-pro-have-a-lidar-camera) (vendor marketing)

#### magicplan and floor-plan apps
- magicplan pricing is reported inconsistently in 2026: Sketch $12.99/mo or $129.99/yr in one review; per-project pricing ($25-$40 per project, free Starter with two projects) in another; "from $250/month for 10 projects" in a third — [ContractorToolStack](https://contractortoolstack.com/software/magicplan/); [CheckThat.ai](https://checkthat.ai/brands/magicplan/pricing); [Capterra](https://www.capterra.com/p/210335/magicplan/)
- A competitor claims magicplan without LiDAR is accurate to about ±5-15 cm per wall and that with LiDAR manual corner placement is still part of the workflow — [Alcovia comparison](https://www.alcovia.ai/blog/magicplan-vs-polycam-vs-alcovia) (competitor source)
- magicplan is positioned for job-site reports, estimates and ESX (Xactimate) export rather than general 3D capture — [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026); [ContractorToolStack](https://contractortoolstack.com/software/magicplan/)
- Other 2026 floor-plan entrants seen in results (not evaluated): FloorLens, Alcovia, RoomTour, Metaroom (AMRAX), Manifold, Scannr, CamToPlan — [FloorLens blog](https://floorlens.app/blog/best-iphone-3d-room-scanning-apps.html); [AMRAX blog](https://amrax.ai/blog/magicplan-alternative/); [Manifold blog](https://www.scanmanifold.com/blog-posts/best-lidar-app-2026-manifold-for-contractors); [Scannr blog](https://getscannr.com/blog/best-lidar-apps-for-iphone)

#### New entrants 2025-2026
- Scantic (Aug 2026, developer Sebastian Beyer): trains 3D Gaussian splats entirely on the phone from ordinary camera footage; free base app with a paid higher-quality export mode; iOS 17+, A12 or later — [CG Channel](https://www.cgchannel.com/2026/08/scantic-trains-gaussian-splats-entirely-on-your-phone/); [Digital Production, 20 Aug 2026](https://digitalproduction.com/2026/08/20/gaussian-splats-on-the-iphone/)
- Gaussian SplatKing: free iOS capture app for splat datasets with simultaneous 0.5x and 1x lens capture and "pipeline-agnostic export" — [Radiance Fields: SplatKing](https://radiancefields.com/splatking)
- Voxelio: small Gaussian-splat scenes on-device plus LiDAR meshes, point clouds, rooms and objects; iOS 18+ — [Voxelio](https://www.voxelio.app/)
- Modelar: free LiDAR app that now appears in academic tests; judged "a practicable low-cost option for expeditious centimeter-level 3D modeling" — [EGU26 abstract](https://meetingorganizer.copernicus.org/EGU26/EGU26-2752.html)
- UC3D: University of Calgary research prototype that beat four commercial apps (positional RMSE 49.8 mm) — [ISPRS Archives 2026](https://isprs-archives.copernicus.org/articles/XLIX-M-1-2026/1/2026/)

### Inferences
- The App Store IAP list for Polycam still contains "Pro" products ($199.99/yr, $26.99/mo) although the pricing page no longer offers Pro; IAP lists retain legacy products, so the pricing page (Basic $150/yr, Business $300-400/yr) should be treated as the current offer and Pro as grandfathered.
- The 3D Scanner App publisher change plus weekly subscriptions suggests the previously "fully free" app has been transferred to a monetisation-oriented publisher. For a developer this weakens it as a free reference tool and is a signal that the "free, local, no-account LiDAR scanner" niche is being vacated.
- Heges and Record3D share one developer and are the cheapest one-time-purchase tools; Heges explicitly updated for the iPhone 18 lineup.
- Abound is the continuation of Metascan (same App Store ID) and no longer emphasises splats; its on-device LiDAR path remains offline-capable.

### Gaps
- Trnio status: not confirmed. BACKGROUND (unsourced): I recall Trnio/Trnio Plus being discontinued around 2023; two searches found neither a live listing nor a shutdown notice.
- Scandy Pro: App Store listing could not be opened (guessed URL returned 404); rating, current price and status are UNVERIFIED.
- Recon-3D (forensic app): no information found in this session. BACKGROUND (unsourced): it is a paid forensic LiDAR app with published validation studies; not verified.
- Dot3D pricing, export formats and accuracy studies were not retrieved.
- Apple-Object-Capture-based third-party apps (PhotoCatch, Apple's sample apps, Reality Composer capture): not researched in this session beyond the fact that 3D Scanner App's Photo mode uses the Object Capture API.
- MOLDIV-like face scanners and Bellus3D-type apps: not researched; only the clinical face-scan study (EM3D, Polycam, ScandyPro) was found.
- RoomScan Pro: only passing mentions; no price or accuracy data.
- RealityScan Mobile Android availability and full export-format list in 2026: not confirmed.
- Matterport corporate changes (BACKGROUND, unsourced: acquired by CoStar) were not verified.
- Stray Scanner, RTAB-Map, Varjo Teleport, PIX4Dcatch, magicplan, Matterport App Store ratings not recorded.
- EUR/HUF App Store prices not checked.

---

## Q1. Which 3-5 apps are consistently rated best per use case (2025-2026 reviews)?

### Takeaway
There is no single best app; reviewers sort by job. Recurring picks: small objects — KIRI Engine and RealityScan Mobile (photogrammetry), Heges/3D Scanner App TrueDepth; rooms — Polycam, 3D Scanner App, Scaniverse, magicplan/Twindo for plans; large/outdoor — Scaniverse (new cloud), Polycam, SiteScape, PIX4Dcatch with RTK; splats — Scaniverse, KIRI Engine, Polycam, (Luma legacy), Varjo Teleport, Scantic; measurement/CAD — SiteScape, Twindo, Polycam Business, PIX4Dcatch, Dot3D.

### Cited Findings
- Consensus of 2026 roundups: the right pick depends on whether you want meshes, floor plans or point clouds — [3D Mag roundup](https://www.3dmag.com/3d-scanners/best-3d-scanning-apps/); [Voxelio comparison](https://www.voxelio.app/blog/best-iphone-3d-scanner-app); [FloorLens](https://floorlens.app/blog/best-iphone-3d-room-scanning-apps.html) (via search summary)
- Scaniverse ranked first on an app-directory page, citing 4.8 stars from ~12K ratings (Nov 2026) — [AppsHunter](https://appshunter.io/ios/topics/3d-scanner-app)
- Small textured objects / 3D printing: RealityScan Mobile or KIRI Engine suggested; expect mesh clean-up before printing — [3D Mag roundup](https://www.3dmag.com/3d-scanners/best-3d-scanning-apps/) (via search summary)
- Rooms/spaces on LiDAR iPhones: Polycam or 3D Scanner App; magicplan for job-site reports and estimates — [Voxelio comparison](https://www.voxelio.app/blog/best-iphone-3d-scanner-app); [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026)
- AEC point clouds: SiteScape repeatedly named — [ScanBrix "Scan-to-CAD ready" list](https://www.scanbrix.com/blog/best-iphone-lidar-scanner-apps-2026); [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026)
- Splats: Niantic's own guide and independent trackers list Scaniverse, Polycam, KIRI Engine and Luma as the phone splat options — [Scaniverse: which app to choose](https://scaniverse.com/news/creating-splats-which-app-to-choose); [Radiance Fields: KIRI platform page](https://radiancefields.com/platforms/kiri-engine)
- Independent accuracy winners vary by study: Polycam best all-round at room scale (2023); SiteScape densest; Scaniverse best on a small architectural mock-up (10.36% vs 42.58% error for Polycam) — [Askar & Sternberg 2023](https://www.mdpi.com/2673-7418/3/4/30); [ScienceDirect mock-up study](https://www.sciencedirect.com/science/article/pii/S1877050925026742)
- Museum artefacts with iPhone 16 Pro Max: Polycam best on vault and façade objects; Scaniverse best on column, fountain, violin; Scaniverse LiDAR models were incomplete — [MDPI Applied Sciences 2026](https://www.mdpi.com/2076-3417/16/4/2100)

### Inferences
- Suggested "try these" shortlist for an iPhone 18 Pro owner (my synthesis of the above):
  1. Small objects: KIRI Engine (free photo scan; Pro for featureless objects), RealityScan Mobile (free, guided), Heges (TrueDepth, $7.99), 3D Scanner App (TrueDepth + Object Capture photo mode), Polycam photo mode.
  2. Rooms/interiors: Polycam (Space mode), Scaniverse Classic, 3D Scanner App (LiDAR + RoomPlan), Abound (offline LiDAR), magicplan or Twindo when the deliverable is a plan.
  3. Large outdoor scenes: Scaniverse (cloud reconstruct, multi-device, 360), Polycam (photo/drone), SiteScape (multiple partial scans), PIX4Dcatch + RTK, RTAB-Map (loop closure).
  4. Gaussian splats: Scaniverse (free, on-device, SPZ/PLY), KIRI Engine Pro (3DGS + splat-to-mesh), Polycam, Varjo Teleport (cloud, VR quality), Scantic (on-device training), Luma (legacy).
  5. Measurement/CAD/3D printing: SiteScape (E57), Twindo (paid CAD service), Polycam Business (DXF, geo-LAS), PIX4Dcatch/Dot3D for survey-style work; for printing small parts an external structured-light scanner is the realistic benchmark.
- Because the room-scale academic winner (Polycam) and the small-object winner (Scaniverse) differ across studies and app versions, "best" is version- and scene-dependent; a new app can win on a specific job rather than overall.

### Gaps
- All3DP, Tom's Guide, PetaPixel and YouTube-reviewer summaries from 2025-2026 could not be opened (All3DP returned 403); rankings above rely on search summaries of vendor-heavy roundups.
- No independent 2026 head-to-head of splat quality across apps was found.

---

## Q2. What accuracy can iPhone LiDAR apps actually achieve (independent studies)?

### Takeaway
Independent studies support roughly ±1 cm on well-behaved objects larger than about 10 cm and small rooms, degrading to 5-20 cm at building scale and ±10 cm or worse on 100 m scenes, with drift and app software (not the sensor) as the main limiters. TrueDepth face scans reach about 1.5 mm; dedicated structured-light scanners are 3-10 times better than LiDAR.

### Cited Findings
- Luetzenburg et al. 2021 (Scientific Reports, iPhone 12 Pro): small objects with side length > 10 cm at absolute accuracy ±1 cm; a 130 x 15 x 10 m coastal cliff at ±10 cm; LiDAR does not reach SfM-MVS standards but represents environments realistically above a 10 cm threshold — [Nature Scientific Reports](https://www.nature.com/articles/s41598-021-01763-9)
- Askar & Sternberg 2023 (Geomatics, iPhone 13 Pro, reference Z+F Imager 5016 TLS): global M3C2 std / share of points within 5 cm — 3D Scanner App 9 cm / 69%, Polycam 7 cm / 77%, SiteScape 6 cm / 83%, Scaniverse 8 cm / 70%; local distance RMSE — 3D Scanner App 17 cm, Polycam 11 cm, SiteScape 14 cm, Scaniverse 56 cm; no app met USIBD LOA of 5 cm at 95%; authors expect 10-20 cm achievable accuracy and blame software and SLAM drift at loop closures — [MDPI Geomatics 3(4):30](https://www.mdpi.com/2673-7418/3/4/30)
- Abdelghany, Lichti, Dawson, Jabari 2026 (ISPRS Archives, reference Trimble X9 with 253 coded targets; outdoor GeoSLAM ZEB Horizon): tested Polycam, PIX4Dcatch, KIRI Engine, Modelar and the research prototype UC3D; UC3D had the lowest positional RMSE, 49.8 mm; commercial apps showed more geometric distortion between surfaces; conclusion: centimetre-level accuracy is possible but differs significantly between apps due to reconstruction and sensor-fusion strategy — [ISPRS Archives XLIX-M-1-2026](https://isprs-archives.copernicus.org/articles/XLIX-M-1-2026/1/2026/)
- 1:300 architectural mock-up: Polycam Pro average error 42.58%, Scaniverse 10.36%; gap attributed to software algorithms — [ScienceDirect, Procedia Computer Science](https://www.sciencedirect.com/science/article/pii/S1877050925026742)
- Polycam on a LiDAR iPad in field research: within 2.5 cm in well-lit areas — [ResearchGate: Testing the Accuracy of Polycam](https://www.researchgate.net/publication/389600919_Testing_the_Accuracy_of_PolycamR_3D_Scanning_Software_on_LiDAR_and_Optical_Photogrammetry_Devices_in_Field_Research)
- Building façade conservation: iPhone LiDAR RMSE 4.89 mm vs TLS 3.44 mm — [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-031-48715-6_31)
- Forested streambeds (iPhone 14 Pro, 2025): vertical RMSE 0.16 m with reference points every 20 m — [Sensors 25(19):6141 / PMC12526706](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12526706/)
- Face scanning (iPhone 14 Pro, TrueDepth-class apps) vs stationary photogrammetry: mean surface distance EM3D 1.46 mm, ScandyPro 1.61 mm, Polycam 1.66 mm — [PMC11594577](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11594577/)
- 2026 free-app studies: "iPhone LiDAR can achieve centimeter-level accuracy in small indoor environments"; Modelar, 3D Scanner and SiteScape were evaluated with CloudCompare M3C2 — [Springer J. Geovis. Spat. Anal. 2026](https://link.springer.com/article/10.1007/s41651-026-00288-x); [EGU26-2752](https://meetingorganizer.copernicus.org/EGU26/EGU26-2752.html)
- Vendor's own admission: Heges states LiDAR is roughly an order of magnitude less accurate than TrueDepth and unsuitable for small detailed objects; TrueDepth "up to 2 mm" — [App Store: Heges](https://apps.apple.com/us/app/heges-3d-scanner/id1382310112)

#### External hardware as benchmark
- A services company's own 2026 bench test at 2 m: iPhone 16 Pro LiDAR about 18,000 points/m2, 2.8 mm median deviation, 8.6 mm at the 95th percentile; a Revopoint handheld about 92,000 points/m2, 0.9 mm median, 2.7 mm p95; a SHINING 3D handheld about 126,000 points/m2, 0.6 mm median, 1.9 mm p95 — [Sidekick Interactive, 20 Oct 2026](https://www.sidekickinteractive.com/3d-scanning/why-iphone-3d-scanning-precision-has-regressed/) (methodology not disclosed; promotional blog; UNVERIFIED)
- Structure Sensor 3 (Occipital/Structure): vendor positions it at about 1 mm clinical accuracy; All3DP reports 0.5 mm; Revopoint MetroX is marketed at 0.02 mm — [Structure blog: which scanner](https://structure.io/blog/which-3d-scanner-is-right-for-you/); [Structure: TrueDepth vs LiDAR vs SS3](https://structure.io/blog/which-scanner-is-best-truedepth-vs-lidar-vs-structure-sensor-3-/); [All3DP best 3D scanners 2026](https://all3dp.com/1/best-3d-scanner-diy-handheld-app-software/)
- No peer-reviewed head-to-head between iPhone LiDAR and current consumer structured-light scanners (EinScan, Revopoint, Matter and Form) was found by a 2026 review; vendor figures use different test conditions — [Trinix Ways](https://trinixways.com/blog/iphone-lidar-vs-3d-scanners)
- A handheld-scanner test site publishes result tables for Revopoint/Creality/Einstar-class devices — [ScannerFacts](https://scannerfacts.com/tests/handheld/) (not opened)

### Inferences
- A defensible summary for the report: object scale (10 cm-1 m) about ±1 cm with LiDAR, about 1-2 mm with TrueDepth or good photogrammetry; single room about 1-5 cm; multi-room/building 5-20 cm due to drift; long outdoor traverses 10 cm or worse without control points. The "1-2% error" rule of thumb is consistent with these but I found no study that states it in exactly that form.
- The ISPRS 2026 result (a university prototype beating Polycam, KIRI, PIX4Dcatch and Modelar on positional RMSE) is direct evidence that better reconstruction/sensor-fusion software on the same hardware yields measurably better accuracy — i.e. there is technical headroom for a new app.
- The Askar & Sternberg Scaniverse result (56 cm RMSE) refers to Scaniverse 2.0.3 in 2023 and should not be read as the current app's performance.

### Gaps
- Full numeric results of the Springer 2026 "free iPhone LiDAR applications" paper were behind a login redirect; only the abstract-level conclusion is cited.
- No accuracy study using iPhone 17 Pro or 18 Pro was found.
- The Sidekick Interactive article also quotes an "iPhone LiDAR accuracy range 2.5%-230.8%", which is unexplained and implausible; not used.
- Recon-3D / forensic validation papers and Dot3D accuracy studies were not retrieved.
- The search for the Vogt et al. and Teppati Losè et al. papers named in the brief returned nothing; not cited.

---

## Q3. What do paid tiers cost in 2026, which apps are fully free, which work on-device/offline?

### Takeaway
Fully free and useful: Scaniverse Classic (on-device, unlimited), RealityScan Mobile (cloud), Luma 3D Capture (cloud, unmaintained), Stray Scanner and RTAB-Map (open source), KIRI Basic (free with photo limits, LiDAR modes free). Cheap one-time: Heges $7.99, Record3D about $4-8. Subscriptions range from about $80/yr (KIRI Pro) through $150-400/yr (Polycam) to $499/yr (SiteScape Pro) and about $1,590/yr (PIX4Dcatch).

### Cited Findings
- Price table (dates as stated in the catalog section):
  - Polycam: Free; Basic $150/yr or $30/mo; Business $300/yr (sale) / $400/yr; Enterprise $1,200/user/yr — [Polycam pricing, 2026-12-07](https://poly.cam/pricing)
  - Scaniverse: free on-device capture and export; cloud reconstruction credit-based / paid plans — [App Store: Scaniverse](https://apps.apple.com/us/app/scaniverse-3d-scanner/id1541433223); [Radiance Fields](https://radiancefields.com/niantic-releases-major-scaniverse-update)
  - KIRI Engine: Basic free; Pro $17.99/mo or $79.99/yr; Black Friday half-price ran 27 Nov-4 Dec 2026 — [KIRI pricing](https://www.kiriengine.app/pricing)
  - 3D Scanner App: free + subscriptions $2.99-4.99/week, $29.99-69.99/year — [App Store, 2026-12-07](https://apps.apple.com/us/app/3d-scanner-app/id1419913995)
  - RealityScan Mobile: free — [App Store](https://apps.apple.com/us/app/realityscan-mobile/id1584832280)
  - Luma 3D Capture: free — [App Store](https://apps.apple.com/us/app/luma-3d-capture/id1615849914)
  - Abound: free + Pro $19.99 / $119.99 — [App Store](https://apps.apple.com/us/app/metascan-3d-scanner/id1472387724)
  - SiteScape: free + Pro $49.99/mo, $499/yr — [App Store](https://apps.apple.com/us/app/sitescape-lidar-3d-scanner/id1524700432)
  - Twindo: scanning free; Essentials $29; CAD from $0.18/sqft (2D), $0.26/sqft (3D) — [App Store](https://apps.apple.com/us/app/twindo-formerly-canvas/id1169235377)
  - Heges: $7.99 one-time — [App Store](https://apps.apple.com/us/app/heges-3d-scanner/id1382310112)
  - Record3D: $3.99 / $4.99 / +$2.99 one-time — [App Store](https://apps.apple.com/us/app/record3d-3d-videos/id1477716895)
  - Qlone: IAPs $15.99-$59.99; 100 cloud credits $49.99 — [App Store](https://apps.apple.com/us/app/qlone-3d-scanner/id1229460906)
  - Varjo Teleport: EUR 29.99/mo Standard, 15 scans/mo — [Varjo pricing](https://get.teleport.varjo.com/pricing)
  - PIX4Dcatch: about $159/mo or $1,590/yr — [DroneTrader](https://blog.dronetrader.com/pix4d/)
  - Stray Scanner, RTAB-Map: free, open source — [GitHub: strayrobots/scanner](https://github.com/strayrobots/scanner); [App Store: RTAB-Map](https://apps.apple.com/us/app/-/id1564774365)
- On-device / offline-capable processing: Scaniverse Classic (on-device splats and meshes) — [Radiance Fields platform page](https://radiancefields.com/platforms/scaniverse); Abound LiDAR ("no Internet required") — [App Store: Abound](https://apps.apple.com/us/app/metascan-3d-scanner/id1472387724); KIRI LiDAR Room/Scene/Object modes — [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026); 3D Scanner App local LiDAR — [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026); Qlone mat mode — [App Store: Qlone](https://apps.apple.com/us/app/qlone-3d-scanner/id1229460906); Scantic on-device splat training — [CG Channel](https://www.cgchannel.com/2026/08/scantic-trains-gaussian-splats-entirely-on-your-phone/); Voxelio on-device small splats — [Voxelio](https://www.voxelio.app/); Polycam LiDAR capture runs locally on device — [All3DP app roundup](https://all3dp.com/2/best-3d-scanner-app-iphone-android-photogrammetry/) (via search summary)
- Cloud-dependent: KIRI Photo Scan / 3DGS / AI-enhanced LiDAR — [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026); RealityScan Mobile — [Sketchfab blog](https://sketchfab.com/blogs/community/realityscan-adds-sketchfab-integration); Varjo Teleport — [Road to VR](https://roadtovr.com/varjo-teleport-3d-model-scanning-app-release/); Qlone no-mat modes — [App Store: Qlone](https://apps.apple.com/us/app/qlone-3d-scanner/id1229460906); Abound photo mode — [App Store: Abound](https://apps.apple.com/us/app/metascan-3d-scanner/id1472387724); new Scaniverse cloud reconstruct — [App Store: Scaniverse](https://apps.apple.com/us/app/scaniverse-3d-scanner/id1541433223)

### Inferences
- Only Scaniverse Classic combines: free, unlimited, on-device, no LiDAR requirement, mesh + splat export. It is the baseline any new free app is measured against.
- Polycam's free tier (glTF only, 10 photo captures) is effectively a demo; real use starts at $150/yr.
- Heges and Record3D show a one-time-purchase model still exists but is rare; most apps moved to subscriptions.

### Gaps
- Whether Polycam photogrammetry/splat processing is entirely cloud in 2026 was not explicitly confirmed (pricing page implies server limits per capture).
- Niantic Spatial's cloud credit prices were not retrieved.
- HUF/EUR pricing not checked.

---

## Q4. Which apps export raw data (images + poses + depth) useful to a developer?

### Takeaway
Polycam (Developer Mode raw export), Record3D, Stray Scanner and RTAB-Map are the confirmed raw-data sources; Polycam's export includes keyframe images, camera poses, depth and confidence maps and converts to nerfstudio / Instant-NGP via Polyform.

### Cited Findings
- Polycam: raw export requires an iOS LiDAR device and a capture made in LiDAR or ROOM mode after enabling Developer Mode (Settings > General); not retroactive; images only accessible on the original capture device — [Polycam help: Developer Mode](https://learn.poly.cam/hc/en-us/articles/34295907278996); [Polycam help: raw data](https://learn.poly.cam/hc/en-us/articles/38276871185044-How-to-Extract-Raw-Data-and-What-Is-Included)
- Polycam raw zip contents: raw.glb, thumbnail.jpg, polycam.mp4, mesh_info.json, keyframes/ with images, cameras, depth and confidence maps — [Intel SceneScape docs](https://docs.openedgeplatform.intel.com/2026.2/scenescape/how-to-guides/calibrate-cameras/autocalibrate-cameras-using-visual-features.html)
- Polyform converts Polycam raw data into nerfstudio and Instant-NGP formats — [Radiance Fields: Polyform](https://radiancefields.com/polycam-nerf-converter-polyform)
- Polycam can convert a LiDAR capture into a photogrammetry or splat capture — [Polycam help](https://learn.poly.cam/hc/en-us/articles/38332173879700-How-to-Convert-a-LiDAR-Capture-into-a-Photogrammetry-or-Splat-Capture)
- Record3D: per-frame LiDAR pose and camera intrinsics in streams/metadata; EXR depth + JPG sequences; RGBD mp4 (paid pack); USB streaming with open-source C++/Python library; LiDAR confidence maps over USB — [App Store: Record3D](https://apps.apple.com/us/app/record3d-3d-videos/id1477716895)
- Stray Scanner: colour, depth and IMU datasets; open source — [App Store: Stray Scanner](https://apps.apple.com/us/app/stray-scanner/id1557051662); [GitHub](https://github.com/strayrobots/scanner)
- RTAB-Map iOS: records raw ARKit data up to 60 Hz into its database format (re-processable on desktop), exports PLY/LAS/OBJ — [App Store: RTAB-Map](https://apps.apple.com/us/app/-/id1564774365)
- Gaussian SplatKing: capture-only app with pipeline-agnostic dataset export and dual-lens capture — [Radiance Fields: SplatKing](https://radiancefields.com/splatking)
- 3D Scanner App: raw point clouds (PTS, PCD, PLY, XYZ, LAS) confirmed; an "All Data" export was not found in the listing or search — [App Store: 3d Scanner App](https://apps.apple.com/us/app/3d-scanner-app/id1419913995)

### Inferences
- For building and benchmarking an own pipeline on an iPhone 18 Pro: Stray Scanner (free RGB-D + IMU), Record3D (cheap, poses + intrinsics + streaming), Polycam Developer Mode (keyframes + poses + depth + confidence, readily fed to nerfstudio), RTAB-Map (open SLAM database with loop closures) cover the need.

### Gaps
- 3D Scanner App "All Data" export (BACKGROUND, unsourced: the Laan Labs version offered an "All Data" share option with frames, poses and depth) could not be confirmed, and may have changed under the new publisher.
- Whether Polycam raw export is available on the free tier in 2026 is not stated on the pricing page.
- Whether Stray Scanner exports camera poses (odometry) in its current version was not confirmed from the listing.

---

## Q5. Commonly cited weaknesses of current apps — where is room for a new app?

### Takeaway
The recurring complaints are subscription cost and paywalled exports, cloud dependence and queues, drift at building scale, noisy flat surfaces and soft edges from LiDAR, poor small-object resolution, reflective/featureless surfaces, and apps being abandoned or re-monetised. Independent tests show software, not the sensor, is the bottleneck.

### Cited Findings
- Subscription fatigue: App Store reviewers complain that basic Polycam features (e.g. labelling rooms) sit behind a subscription of up to $400/year, and of charges after trials — [App Store reviews: Polycam](https://apps.apple.com/us/app/polycam-3d-scanner-lidar-360/id1532482376?see-all=reviews&platform=ipad); [AppSupports negative-review digest](https://appsupports.co/1532482376/polycam-lidar-3d-scanner/negative-reviews) (aggregator, low quality)
- Paywalled export: Polycam free exports glTF only; OBJ/FBX/STL/PLY/LAS need a paid plan — [Polycam pricing](https://poly.cam/pricing)
- Cloud dependence/queues: Abound user reports photo scans queued 18+ hours; RealityScan needs upload and has a "No Connection" screen; KIRI AI refinement needs Internet and Pro — [App Store: Abound](https://apps.apple.com/us/app/metascan-3d-scanner/id1472387724); [App Store: RealityScan Mobile](https://apps.apple.com/us/app/realityscan-mobile/id1584832280); [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026)
- Drift: accumulated SLAM drift caused split/uneven surfaces and higher deviations at loop closures; SiteScape needs multiple partial scans for larger areas; none of four apps met 5 cm LOA — [Askar & Sternberg 2023](https://www.mdpi.com/2673-7418/3/4/30)
- LiDAR output quality: flat surfaces look noisy, structural edges and wall boundaries soften, low-texture painted walls give uneven geometry — [KIRI blog](https://www.kiriengine.app/blog/best-lidar-3d-scanner-apps-iphone-2026) (vendor claim used to sell AI-enhanced LiDAR)
- Small objects: LiDAR unsuitable for small detailed objects (Heges' own statement); Polycam "struggles with small objects", geometry over-smoothed, resource-heavy on older devices — [App Store: Heges](https://apps.apple.com/us/app/heges-3d-scanner/id1382310112); [Raitly Polycam review](https://raitly.com/tool/polycam) (aggregator)
- Reflective/transparent/featureless surfaces are hard enough that KIRI sells a dedicated Pro mode (Featureless Object Scan / NSR) for them — [KIRI Basic vs Pro](https://www.kiriengine.app/blog/kiri-engine-basic-vs-pro)
- Incompleteness: Scaniverse LiDAR models of museum artefacts were incomplete (iPhone 16 Pro Max) — [MDPI Applied Sciences 2026](https://www.mdpi.com/2076-3417/16/4/2100)
- Stability/editing: a review notes Scaniverse mesh generation sometimes crashes after updates and editing tools are limited — [3DMakerpro blog](https://store.3dmakerpro.com/blogs/3d-scanner/top-3d-scanning-apps-for-android-and-iphone-in-2026) (hardware vendor blog)
- Export lock-in: RealityScan users complained that models could only go to Sketchfab; developer pointed to FBX export from Sketchfab as workaround (older review) — [App Store: RealityScan (regional listing)](https://apps.apple.com/it/app/realityscan/id1584832280?l=en)
- Product instability: Luma capture app unmaintained and Flythroughs shut down; SiteScape cloud retired into FARO Sphere XG; Canvas renamed Twindo; Scaniverse split into Classic and a cloud platform requiring a separate account; 3D Scanner App publisher changed — [Radiance Fields: Luma](https://radiancefields.com/luma-ai-to-sunset-flythroughs-on-january-1-2026); [App Store: SiteScape](https://apps.apple.com/us/app/sitescape-lidar-3d-scanner/id1524700432); [App Store: Twindo](https://apps.apple.com/us/app/twindo-formerly-canvas/id1169235377); [Radiance Fields: Scaniverse](https://radiancefields.com/platforms/scaniverse); [Similarweb](https://www.similarweb.com/it/app/apple/1419913995)
- Software is the limiter: authors of both the 2023 Geomatics and 2026 ISPRS studies attribute differences between apps to reconstruction and sensor-fusion strategy on identical hardware — [Askar & Sternberg 2023](https://www.mdpi.com/2673-7418/3/4/30); [ISPRS Archives 2026](https://isprs-archives.copernicus.org/articles/XLIX-M-1-2026/1/2026/)
- Range: iPhone LiDAR is described as weak beyond about 4 m and at close range — [Sidekick Interactive](https://www.sidekickinteractive.com/3d-scanning/why-iphone-3d-scanning-precision-has-regressed/) (promotional, UNVERIFIED)
- Phone scans cannot replace a professional scanner for reverse engineering, CAD or precise 3D printing — [3DeVOK](https://www.3devok.com/news/handheld-3d-scanners-vs-smartphones) (scanner vendor)

### Inferences
- Openings for a new app, in descending order of evidence:
  1. Accuracy-first reconstruction with explicit drift control (loop closure, control points/markers, scale bars) and an on-screen accuracy/coverage estimate — UC3D shows that a better pipeline gives measurable gains.
  2. Fully on-device, offline, no-account processing with unrestricted standard exports (OBJ/GLB/USDZ/STL/PLY/E57) at a one-time price — the niche being vacated as 3D Scanner App adds subscriptions and Scaniverse shifts to cloud/enterprise.
  3. Hybrid LiDAR + photogrammetry/splat fusion for small objects and sharp edges (LiDAR alone is too coarse; TrueDepth is front-facing only).
  4. Print/CAD-ready output: watertight, hole-filled, true-scale meshes with verified dimensions (reviews say clean-up is always needed before printing).
  5. Transparent raw-data export (frames, poses, depth, confidence) as a first-class feature; currently hidden behind a developer toggle (Polycam) or niche tools.
- Longevity/trust is itself a differentiator given the 2025-2026 churn.

### Gaps
- No Reddit or forum threads could be retrieved; user-complaint evidence is from App Store reviews and aggregators only.
- No quantified comparison of hole-filling or texture quality between apps was found.
- Reflective/transparent-surface failure rates are not quantified in any source found.

---

## Q6. Apps specifically taking advantage of the newest iPhone Pro hardware (17 Pro / 18 Pro)?

### Takeaway
No source documents a LiDAR hardware improvement in iPhone 17 Pro or 18 Pro, and no app markets an 18-Pro-exclusive scanning feature; the only concrete items are compatibility updates (Heges 1.8.5 "support for the iPhone 18 lineup") and vendor marketing (Dot3D). Gains on new phones come from compute (on-device splat training) and cameras rather than the depth sensor.

### Cited Findings
- iPhone 18 Pro and 18 Pro Max have the built-in LiDAR scanner; the article does not state any change versus the previous generation — [Dot3D blog, 9 Sep 2026](https://www.dot3d.app/blog/does-the-iphone-18-pro-have-a-lidar-camera); [DotProduct knowledge base](https://dotproduct.zohodesk.com/portal/en/kb/articles/does-the-iphone-18-pro-have-a-lidar-camera)
- A device guide lists LiDAR on Pro models from iPhone 12 Pro through 18 Pro — [GetKamera guide](https://getkamera.com/guides/which-iphones-have-lidar/)
- Heges 1.8.5 (20 Sep, 2026?) added support for the iPhone 18 lineup — [App Store: Heges](https://apps.apple.com/us/app/heges-3d-scanner/id1382310112)
- Pre-launch rumours (under-display LiDAR, 60 fps depth stream, larger camera bump improving depth beyond 3 m) were leak-based and unconfirmed — [TechDecodedly](https://techdecodedly.com/startups/iphone-18-pro-leak/) (rumour site; not to be relied on)
- Newest independent tests still use older phones: iPhone 16 Pro Max (museum artefacts 2026) and iPhone 16 Pro (Sidekick bench) — [MDPI Applied Sciences 2026](https://www.mdpi.com/2076-3417/16/4/2100); [Sidekick Interactive](https://www.sidekickinteractive.com/3d-scanning/why-iphone-3d-scanning-precision-has-regressed/)
- Apps moving compute on-device: Scantic trains splats entirely on the phone (A12+); Scaniverse Classic on-device splats; Voxelio small splats on-device (iOS 18+) — [CG Channel](https://www.cgchannel.com/2026/08/scantic-trains-gaussian-splats-entirely-on-your-phone/); [Radiance Fields](https://radiancefields.com/platforms/scaniverse); [Voxelio](https://www.voxelio.app/)
- Polycam now requires iOS 18+, Twindo iOS 18+, Voxelio iOS 18+ (dropping older devices) — [App Store: Polycam](https://apps.apple.com/us/app/polycam-3d-scanner-lidar-360/id1532482376); [App Store: Twindo](https://apps.apple.com/us/app/twindo-formerly-canvas/id1169235377)
- 3D Scanner App 2.3.1 added Liquid Glass (iOS 26 design) support — [App Store: 3d Scanner App](https://apps.apple.com/us/app/3d-scanner-app/id1419913995)
- An unverified blog claims iOS 17.4+ LiDAR firmware optimisations improved depth consistency by 22% in its own repeat tests — [LayerCraftLog](https://layercraftlog.com/3d-modeling/can-you-3d-scan-with-an-iphone-or-ipad-using-lidar) (no methodology; UNVERIFIED)

### Inferences
- Since the depth sensor appears unchanged in resolution/range, an app can differentiate on an 18 Pro mainly via (a) faster on-device optimisation (splat training, dense MVS) on the newer SoC/RAM, (b) higher-resolution camera frames fused with LiDAR depth, and (c) multi-lens capture (as SplatKing does with 0.5x + 1x).
- "Optimised for iPhone 18 Pro" is currently an unclaimed marketing position.

### Gaps
- Apple's official iPhone 17 Pro / 18 Pro sensor specifications were not checked (out of scope: Apple hardware/API details are covered by other researchers). One search summary stated "the 17 lineup has none [LiDAR]", which is ambiguous (probably refers to non-Pro models) and was not verified.
- No review was found that compares scan quality of iPhone 18 Pro against 15/16/17 Pro in any app.
- No statement from Polycam, Scaniverse or KIRI about 17 Pro/18 Pro-specific features was found.
