# iPhone 18 Pro vs iPhone 17 Pro: silicon, performance, thermals and connectivity

Research date: 2026-12-01. iPhone 18 Pro announced 2026-09-09, shipped 2026-09-18. iPhone 17 Pro announced September 2025.
Source-quality note: Apple's newsroom and specs pages were fetched directly. Notebookcheck's full review was fetched and is the richest independent dataset. The Tom's Guide pages and the Ookla original returned no article body or blocked the fetch, so their figures come from search snippets or secondary write-ups (flagged below). Several low-quality SEO and aggregator sites showed up in the results. They are used only where flagged, or not at all.

## 1. A20 Pro vs A19 Pro: process, cores, Neural Engine, Apple's claims, RAM, packaging

### Takeaway
The A20 Pro is Apple's first 2nm iPhone chip. It has a 6-core CPU (2 "super" + 4 efficiency), a 7-core GPU (up from 6) with Neural Accelerators per core, a "Dual 16-core" (32-core) Neural Engine (up from 16), 50% more memory bandwidth and new side-by-side die/memory packaging. Apple claims the GPU is up to 40% faster and sustained performance up to 40% higher. RAM stays at 12GB.

### Cited Findings
**A20 Pro (iPhone 18 Pro / Pro Max), confirmed at launch**
- Apple: "Built using the latest 2-nanometer process technology, A20 Pro sets a new bar for mobile computing." Apple's newsroom says "2-nanometer" and never names "TSMC N2". — [Apple Newsroom, 2026-09-09](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- CPU: "the new 6-core CPU features integrated Neural Accelerators and is faster than the competition." The specs page lists 2 "super" cores and 4 efficiency cores. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [Apple iPhone 18 Pro specs](https://www.apple.com/iphone-18-pro/specs/)
- CPU clocks: 2 Super cores at 4.9 GHz and 4 efficiency cores at 2.6 GHz. Notebookcheck calls it Apple's first 2 nm ARM processor. Apple does not publish clocks. — [Notebookcheck review](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)
- GPU: "the new 7-core GPU design is up to 40 percent faster than A19 Pro". The specs page adds hardware-accelerated ray tracing and Neural Accelerators in the GPU. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [Apple specs](https://www.apple.com/iphone-18-pro/specs/)
- CPU claim of "up to 20% faster than A19 Pro": MacRumors reports it. A search-result summary says the figure comes from Apple's iPhone 18 Pro marketing page, not the press release, and the press release gives no CPU percentage. The specs page fetch showed no performance claims. — [MacRumors iPhone 18 Pro roundup](https://www.macrumors.com/roundup/iphone-18-pro/). **Conflict/uncertainty:** the 20% CPU figure is not in the newsroom text.
- Neural Engine: "A20 Pro also features a new Dual 16-core Neural Engine … includes 32 total cores for double the AI processing power of A19 Pro." — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Memory bandwidth: "50 percent more memory bandwidth than A19 Pro." — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Packaging: Apple says it "places the silicon die side by side with the memory", which takes memory out of the chip's thermal path. Apple calls it custom packaging inspired by M-series silicon, and it lets the chip attach directly to a larger vapor chamber. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)
- RAM: 12GB on the iPhone 18 Pro, unchanged from the 17 Pro. Apple's specs page does not list RAM. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html); [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)

**A19 Pro (iPhone 17 Pro) baseline**
- 6-core CPU ("fastest CPU in any smartphone"), 6-core GPU with "Neural Accelerators built into each GPU core", and a "new 16-core Neural Engine". — [Apple Newsroom, Sept 2025](https://www.apple.com/newsroom/2025/09/apple-unveils-iphone-17-pro-and-iphone-17-pro-max/)
- 12 GB LPDDR5X RAM. — [Wikipedia: iPhone 17 Pro](https://en.wikipedia.org/wiki/IPhone_17_Pro)

**Rumors contradicted or not confirmed by the launch**
- A pre-launch leak of a 48-core Neural Engine was wrong: the shipping part has 32 cores (2×16). — search-result summary of launch coverage, e.g. [MacObserver A20 Pro explainer](https://www.macobserver.com/tips/round-ups/a20-pro-chip-explained-apple-first-2nm-iphone-chip/)
- "WMCM" (wafer-level multi-chip module): Apple never uses the term. MacRumors also does not mention "WMCM". It describes die-beside-memory packaging inspired by M-series chips. — [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)

### Inferences
- Apple's description of a die placed beside the memory (rather than PoP-stacked DRAM) matches the pre-launch WMCM rumor in substance. The exact packaging technology (InFO vs WMCM) is not confirmed.
- "2-nanometer" almost certainly means TSMC N2, given Apple's foundry relationship. Apple itself does not name TSMC or "N2".
- The core-count changes are GPU 6→7 and Neural Engine 16→32. The CPU stays at 2P+4E.

### Gaps
- No Apple source names the A19 Pro's process node (widely reported as TSMC N3P), and none was fetched. Leave it uncited or mark it "reported".
- No die shot or transistor count was found. No TechInsights packaging analysis was retrieved (the AppleInsider teardown page returned 403).
- No Apple TOPS figure for the Neural Engine was found ("double the AI processing power" only).

## 2. Measured benchmarks, sustained performance and thermals

### Takeaway
Independent tests show large single-thread and GPU gains. Notebookcheck measured Geekbench 6 single-core +24% (4733 vs 3803), 3DMark Wild Life Extreme +69% (10,023 vs 5,928) and Steel Nomad Light +60% (4,207 vs 2,630). Measured GPU gains therefore exceed Apple's "up to 40%" claim in some tests. Sustained-performance findings conflict: Apple claims up to 40% better sustained performance from a vapor chamber with 3× the area, but Notebookcheck found slightly *more* throttling and shorter battery life than the 17 Pro, while other outlets report better heat handling.

### Cited Findings
**Notebookcheck, iPhone 18 Pro vs iPhone 17 Pro (same lab)** — [Notebookcheck review](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)

| Test | iPhone 18 Pro | iPhone 17 Pro | Δ |
|---|---|---|---|
| Geekbench 6.7 single / multi | 4733 / 12854 | 3803 / 10097 | +24% / +27% |
| Geekbench 7 single / multi | 4055 / 11622 | 3175 / 9003 | +28% / +29% |
| AnTuTu v11 | 3,529,081 | 2,413,726 | +46% |
| Geekbench AI (half precision, NPU) | 55,067 | 35,890 | +53% |
| AImark | 33,309 | 37,423 | −11% (17 Pro higher) |
| 3DMark Wild Life Extreme Unlimited | 10,023 | 5,928 | +69% |
| 3DMark Solar Bay Extreme | 3,265 | 2,131 | +53% |
| 3DMark Steel Nomad Light Unlimited | 4,207 | 2,630 | +60% |
| Speedometer 3 | 56.5 | 41.7 | +35% |
| Octane V2 | 160,221 | 119,218 | +34% |
| JetStream 2.2 | 423.4 | 469.2 | −10% (17 Pro higher) |
| Kraken 1.1 (ms, lower better) | 215.9 | 270.4 | 20% faster |

(Δ percentages computed from Notebookcheck's figures.)
- Stress-test stability (18 Pro vs 17 Pro): Wild Life 99.9% vs 99.7%; Solar Bay 71.3% vs 76.8%; Solar Bay Extreme 64.8% vs 70.3%; Steel Nomad Light 67.6% vs 65.8%. Notebookcheck says the 18 Pro "throttles a little more on average than its predecessor" and calls the new cooling less efficient than last year's. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)
- Surface temperatures under max load: upper side averages 42.4 °C (max 43 °C), bottom peaks at 42.8 °C, idle about 24.2 °C, at 20.9 °C ambient. Notebookcheck rates these as good. No 17 Pro figures are given in the review. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)
- Power draw: about 1.5 W idle, 9.8 W average load, 17.2 W max. Wi-Fi web-browsing runtime was 19.8 h vs 24.2 h for the 17 Pro, which Notebookcheck calls surprisingly short. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)

**Other outlets (Geekbench / AI / sustained)**
- Tom's Guide (via search snippet; page body not retrievable): Geekbench 6 4,735 single / 12,800 multi; Geekbench 7 4,022 / 11,543; Geekbench AI 69,245 (18 Pro) vs 49,050 (17 Pro); sustained-performance score 62.8% (18 Pro) vs 61.1% (17 Pro). — [Tom's Guide benchmarks](https://www.tomsguide.com/phones/iphones/iphone-18-pro-benchmarks-apple-just-built-the-most-powerful-phones-weve-ever-seen) (also syndicated on [Yahoo Tech](https://tech.yahoo.com/ai/apple-intelligence/articles/iphone-18-pro-benchmarks-apple-043000210.html))
- An unnamed stability test credited to a review roundup reports 79.4% for the 18 Pro Max vs 65.2% for the 17 Pro Max. The test is not named, so treat it as low confidence. — search-result summary of [MacObserver vapor chamber explainer](https://www.macobserver.com/news/iphone-18-pro-vapor-chamber-40-percent-claim-explained/) (page itself returned 403)
- Mashable's CPU figures are lower: 3,959 single / 10,854 multi (Geekbench 7, per search snippet). An early pre-review AppleInsider Geekbench result showed 4719 single-core. — [AppleInsider, 2026-09-10](https://appleinsider.com/articles/26/09/10/youll-feel-the-speed-improvement-in-iphone-18-pro-if-these-benchmarks-are-legit)
- Third-party listing: Geekbench 7 3,987 / 11,212. — [chip-lens A20 Pro](https://chip-lens.com/en/chips/apple-a20-pro/) (aggregator, low confidence)
- MacRumors summarizes independent tests as the 18 Pro being 24–26% faster than the 17 Pro. — [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)
- Notebookcheck: the A20 Pro beats Snapdragon 8 Elite Gen 5 phones in Geekbench, especially single-core, but the Galaxy S26 Ultra leads AnTuTu (3,882,009). Trusted Reviews: in GPU tests the A20 Pro is about 3× Qualcomm's 2026 flagship chip. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html); [Trusted Reviews](https://www.trustedreviews.com/reviews/apple-iphone-18-pro)

**Cooling hardware and claims**
- iPhone 18 Pro: Apple says the larger vapor chamber, combined with the new packaging, "enables up to a 40 percent gain over the previous generation — the highest sustained performance yet." — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- The vapor chamber has 3× the surface area of the 17 Pro's cooling system, reportedly using new materials. — [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)
- Apple has not published the test method or dimensions behind the 3×/40% figures. — search-result summary of [MacObserver](https://www.macobserver.com/news/iphone-18-pro-vapor-chamber-40-percent-claim-explained/)
- iPhone 17 Pro baseline: deionized-water vapor chamber laser-welded into an aluminum unibody (the first aluminum Pro), with "up to 40 percent better sustained performance" than the 16 Pro. — [Apple Newsroom 2025](https://www.apple.com/newsroom/2025/09/apple-unveils-iphone-17-pro-and-iphone-17-pro-max/); [Wikipedia: iPhone 17 Pro](https://en.wikipedia.org/wiki/IPhone_17_Pro)
- **Conflict:** MacRumors says reviewers found the 18 Pro cooler than the 17 Pro, and TechRadar reportedly found it handled heat better during demanding workloads (per MacObserver summary). Notebookcheck found slightly more throttling in 2 of 4 3DMark loops and says the cooling is less efficient. — [MacRumors](https://www.macrumors.com/roundup/iphone-18-pro/) vs [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)

### Inferences
- Measured GPU gains (+53–69% in 3DMark at Notebookcheck) exceed Apple's "up to 40%" GPU claim. The 50% bandwidth increase and the 7th GPU core plausibly explain this.
- Stability *percentages* barely change (or drop), but the 18 Pro's absolute sustained scores remain far above the 17 Pro's because its peak is 50–70% higher. Apple's "40% sustained" claim likely refers to absolute sustained performance, not stability ratio.
- Both generations carry an identical "up to 40% better sustained performance" marketing claim against their own predecessor.
- Geekbench single-core figures cluster tightly between outlets: GB6 about 4,733–4,735 and GB7 about 3,960–4,055. Notebookcheck and Tom's Guide agree within 1%.

### Gaps
- No Geekerwan, GSMArena, or AnandTech-style die and power-efficiency curve data was retrieved. No Metal-specific Geekbench GPU score with exact numbers was found.
- No 3DMark Steel Nomad (non-Light) or Wild Life Extreme 20-loop stress-test numbers from Tom's Guide were retrieved (page body not accessible).
- The 18 Pro Max sustained data rests on an unnamed test.

## 3. Modem, wireless chip and satellite

### Takeaway
The iPhone 18 Pro (6.3") uses Apple's own C2 modem worldwide, and the Pro Max uses C2 everywhere *except the U.S.* The U.S. Pro Max keeps the Qualcomm Snapdragon X80, the same modem as the whole iPhone 17 Pro line, per a TechInsights teardown. Apple says C2 adds U.S. mmWave, meaningfully faster uploads than C1X and 15% less energy. Ookla data shows +12.7% median download, +18.9% upload, about 38–39% better 10th-percentile speeds and about 49% lower upload latency vs the 17 Pro. The wireless chip is unchanged (N1: Wi-Fi 7, BT 6, Thread). There is no 5G NTN or satellite data.

### Cited Findings
- Apple: "iPhone 18 Pro introduces C2, Apple's next-generation cellular modem system … C2 delivers meaningfully faster uploads when compared to C1X while consuming 15 percent less energy … now supports mmWave in the U.S." Apple also says C2 brings "AI-powered improvements to cellular quality and reliability". — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- iPhone 17 Pro: Qualcomm Snapdragon X80. The 17 Pro did not use Apple's C1X (that went in the iPhone Air). — [Wikipedia: iPhone 17 Pro](https://en.wikipedia.org/wiki/IPhone_17_Pro); [9to5Mac](https://9to5mac.com/2025/09/24/why-iphone-17-pro-doesnt-have-apples-new-c1x-modem/)
- U.S. iPhone 18 Pro Max: a TechInsights teardown of model A3473 found a Snapdragon X80 (SDX80M) with Qualcomm's SDR875 transceiver, not C2. The 18 Pro and the iPhone Duo use C2 globally, and non-U.S. Pro Max units use C2. — [AppleInsider teardown, 2026-09-19](https://appleinsider.com/articles/26/09/19/teardown-confirms-us-iphone-18-pro-max-lacks-apples-c2-modem); [iClarified](https://www.iclarified.com/102279/iphone-18-pro-max-teardown-confirms-us-model-uses-qualcomm-x80-instead-of-apple-c2); [Digital Trends](https://www.digitaltrends.com/phones/apples-iphone-18-pro-max-still-cant-quit-qualcomm-in-the-us/); [MacRumors, 2026-09-12](https://www.macrumors.com/2026/09/12/iphone-18-pro-max-us-model-difference/)
- **Conflict:** a search summary says Apple's U.S. spec page leaves the modem entry blank for the Pro Max. A direct fetch of the specs page (summarized by a model) reported "Apple C2" for both models and listed mmWave bands n258/n260/n261 for models A3472 and A3473. Model-number mapping differs: the teardown calls A3473 the U.S. Pro Max. MacRumors' roundup also notes that its own page contradicts itself in places. The teardown is the strongest evidence. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/); [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)
- C2 generation naming varies: some outlets say "second-generation", others "third-generation" (counting C1 and C1X). Apple says "next-generation". — [GCN](https://gcn.com/iphone-18-pro-apple-ships-first/22108/); [SSBCrack](https://news.ssbcrack.com/apple-c2-modem-iphone-18-pro-duo-us-pro-max-qualcomm/)
- **Ookla Speedtest data** (Sept 18 – Nov 15, 2026; 11 markets: AU, CA, FR, DE, IN, IT, JP, SA, TW, UK, US; same-operator, 2 km grid, ≥100 users per device-market), iPhone 18 Pro (C2) vs iPhone 17 Pro (X80): median download +12.7% (17.4% unadjusted), upload +18.9%, 10th-percentile download +38.2% and upload +39.3%. Upload loaded latency fell 42–53.1% across markets, averaging 48.9%; it fell 62.1% below 5 Mbps upload and 25.1% above 50 Mbps. Some 18 Pro medians: India 167.6, Canada 164.3, Japan 158.2 Mbps. Ookla does not attribute the gains solely to the modem. — [TelecomLead summary of Ookla](https://telecomlead.com/smart-phone/apple-iphone-18-pro-delivers-38-faster-5g-downloads-c2-modem-cuts-upload-latency-by-49-ookla-report-128800); original [Ookla article](https://www.ookla.com/articles/apple-c2-modem) (could not be fetched directly)
- Ookla, U.S. only: the Pro Max (X80) had 3.8% higher download than the Pro (C2), and the Pro had 46% lower upload loaded latency. — [TelecomLead/Ookla](https://telecomlead.com/smart-phone/apple-iphone-18-pro-delivers-38-faster-5g-downloads-c2-modem-cuts-upload-latency-by-49-ookla-report-128800)
- Contrary anecdotal test: Chinese creator He Tongxue (reported by ZEERA, a retailer blog) found the 18 Pro slower on strong 5G and slower to reconnect after total signal loss. — [ZEERA Wireless](https://zeerawireless.com/blogs/news/iphone-18-pro-c2-vs-iphone-17-pro-signal-speed-test) (low-to-medium confidence)
- Notebookcheck gives no independent modem measurements. It notes C2 is used in Europe for the first time and describes band coverage as very good. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)
- Specs: 5G sub-6 GHz + mmWave with 4×4 MIMO; Gigabit LTE 4×4 MIMO. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/)
- Wireless chip: "Both models feature N1, an Apple-designed wireless networking chip that enables Wi-Fi 7, Bluetooth 6, and Thread". The specs page adds 2×2 Wi-Fi 7 and second-generation UWB. There is **no N2 chip**, so the pre-launch "N2" rumor is contradicted. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [Apple specs](https://www.apple.com/iphone-18-pro/specs/); rumor example: [PhoneArena](https://www.phonearena.com/news/iphone-18-pro-dynamic-island-a20-pro-n2-c2-variable-aperture_id178248)
- iPhone 17 Pro also used N1 (Wi-Fi 7, Bluetooth 6, Thread). — [Apple Newsroom 2025](https://www.apple.com/newsroom/2025/09/apple-unveils-iphone-17-pro-and-iphone-17-pro-max/)
- Wi-Fi throughput (iperf3, ASUS RT-BE96U): about 1790 Mbit/s TX and 1943 Mbit/s RX. Galaxy S26 Ultra managed 2017/2173. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)
- Satellite: Emergency SOS, Roadside Assistance, Messages and Find My via satellite through Globalstar. The specs page does not mention satellite data or 5G NTN. These are the same feature categories as the 17 Pro. Apple extended free satellite access by one year for earlier iPhones. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/); [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/); [Wikipedia: iPhone 17 Pro](https://en.wikipedia.org/wiki/IPhone_17_Pro)

### Inferences
- In the U.S., modem choice now splits by size: 18 Pro = C2 and 18 Pro Max = X80. U.S. Pro Max buyers get the same modem as the 17 Pro. A Qualcomm supply agreement covering 2024–2026 launches is a plausible but unconfirmed reason. — [AppleInsider](https://appleinsider.com/articles/26/09/19/teardown-confirms-us-iphone-18-pro-max-lacks-apples-c2-modem)
- Ookla's biggest C2 gains are at the weak-signal tail and in upload latency, not peak or median download. This matches Apple's "faster uploads / reliability" framing.
- mmWave on C2 removes a limitation of Apple's earlier in-house modems (C1/C1X had no mmWave).

### Gaps
- No lab power-efficiency measurement of C2 vs X80 was found (Apple's "15% less energy" is vs C1X, not X80).
- Ookla absolute Mbps medians for the 17 Pro were not obtained, and the original Ookla page could not be fetched.
- No Opensignal data was found.
- No source confirms whether the U.S. iPhone 17 Pro mmWave implementation and the 18 Pro C2 mmWave performance were compared.

## 4. Apple Intelligence / on-device AI and iOS 27 features tied to the new hardware

### Takeaway
No Apple Intelligence or iOS 27 feature has been confirmed as exclusive to the iPhone 18 Pro. The hardware story is the 32-core Neural Engine ("double the AI processing power" of A19 Pro) and GPU Neural Accelerators. Siri AI (beta) arrived with iOS 27 on 2026-09-14 for Apple Intelligence-capable devices.

### Cited Findings
- iOS 27 and Apple Intelligence shipped on Monday 2026-09-14. "Siri AI is rolling out with iOS 27 as a beta" in English first, with French, Japanese, Korean, Portuguese and Spanish following in October. Siri AI features include onscreen awareness. Safari gets "Notify Me" page-change monitoring. — [Apple Newsroom](https://www.apple.com/newsroom/2026/09/apple-debuts-iphone-18-pro-and-iphone-18-pro-max/)
- Siri AI is not initially available in the EU on iOS, and not for users under 13. Server-side features (Siri AI, Intelligent Photo Editing Tools, Image Playground, AFM 3 Cloud models in Shortcuts) have daily usage limits, with paid expanded access planned. On-device models use about 7GB. Visual Intelligence works on any Apple Intelligence-enabled iPhone. — [Apple specs](https://www.apple.com/iphone-18-pro/specs/)
- No confirmed exclusive list: Apple has not said which Siri features need the A20 Pro's dual Neural Engine versus older Apple Intelligence chips. — [tech-insider.org](https://tech-insider.org/iphone-18-pro-a20-pro-apple-intelligence-2026/) (secondary); Apple's product page lists the same Apple Intelligence features for both Pro models — [Apple iPhone 18 Pro](https://www.apple.com/iphone-18-pro/)
- Hardware-linked camera features: on-device subject lock and focus tracking. "Apple Reference Image" signs pixel data at capture and uses Private Cloud Compute for verification. Pro Controls and Photographic Styles 3 are also new. — [Apple iPhone 18 Pro](https://www.apple.com/iphone-18-pro/); [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)
- Measured AI throughput: Geekbench AI NPU half-precision 55,067 vs 35,890 (+53%) at Notebookcheck and 69,245 vs 49,050 at Tom's Guide. AImark favors the 17 Pro (33,309 vs 37,423). — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html); [Tom's Guide](https://www.tomsguide.com/phones/iphones/iphone-18-pro-benchmarks-apple-just-built-the-most-powerful-phones-weve-ever-seen)

### Inferences
- Apple Reference Image and the new camera pipeline features (variable-aperture camera features) are the most likely hardware-gated items, but they are camera-system features rather than Apple Intelligence exclusives.
- With the same 12GB RAM, any 18 Pro-only AI capability would have to come from Neural Engine and bandwidth headroom (speed, latency), not model size.

### Gaps
- No official iOS 27 device-compatibility matrix for Siri AI was retrieved, so whether the 17 Pro gets every Siri AI feature is not documented here. It is likely yes, since both are Apple Intelligence devices, but this is unconfirmed.

## 5. Reported issues since launch

### Takeaway
The most serious confirmed issue is AT&T connectivity on the iPhone 18 Pro Max: calls, texts, data and 911 could fail. AT&T urged users to update to iOS 27.0.1, and Apple reportedly said some units need replacement. Other reports include speaker "popping" noises, Face ID-failure reboots (reportedly fixed in iOS 27.0.1), and unconfirmed forum reports of overheating and battery drain after iOS 27. Notebookcheck also flagged slightly worse throttling and low-frequency PWM.

### Cited Findings
- AT&T alert to iPhone 18 Pro Max users: "Some phones may be unable to complete calls/text/data, including to 911. Update to iOS 27.0.1 immediately". Some users said the update did not fix it, and AT&T reportedly swaps phones. — [Tom's Guide problems roundup](https://www.tomsguide.com/phones/iphones/iphone-18-pro-problems-so-far-popping-noises-at-and-t-issues-and-more) (via search snippet)
- AT&T acknowledged problems, Apple said affected users need a device replacement, and neither explained the cause. — [MacRumors roundup](https://www.macrumors.com/roundup/iphone-18-pro/)
- Speaker "popping" noises were reported on iPhone 18 Pro models. — [Tom's Guide](https://www.tomsguide.com/phones/iphones/iphone-18-pro-problems-so-far-popping-noises-at-and-t-issues-and-more) (headline/snippet only; details not retrieved)
- iOS 27.0.1 reportedly fixes unexpected restarts on the 18 Pro and Pro Max when Face ID authentication fails. Other display, camera, battery and connectivity reports persist after 27.0.1. — [The Protec Blog](https://www.theprotec.com/blog/ios-27-0-1-iphone-18-pro-issues-unresolved/) (low-quality secondary source; verify against Apple release notes)
- Overheating: forum reports exist, but Apple has published no iOS 27 thermal guidance. Heat right after an update may come from re-indexing, and Apple documents dimming and paused charging as heat protection. — [MacObserver](https://www.macobserver.com/tips/round-ups/iphone-overheating-after-ios-27-update-what-apple-published/); [MacObserver](https://www.macobserver.com/news/iphone-warm-after-ios-27-update-apple-documented-heat-protections/); [OSXDaily](https://osxdaily.com/2026/09/28/ios-27-running-hot-on-your-iphone-heres-why-how-to-fix-it/)
- Review-identified weaknesses: slightly more throttling than the 17 Pro, a shorter browsing runtime (19.8 h vs 24.2 h), and low-frequency PWM dimming (about 60 Hz at 12% amplitude). — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html)
- Anecdotal C2 weakness on strong-signal 5G speed and on reconnection after signal loss. — [ZEERA](https://zeerawireless.com/blogs/news/iphone-18-pro-c2-vs-iphone-17-pro-signal-speed-test)

### Inferences
- The AT&T problem is reported on the **Pro Max**, which in the U.S. uses the Qualcomm X80, not C2. That suggests it is not a C2 modem flaw, though the cause is undisclosed. Avoid attributing it to C2.

### Gaps
- Tom's Guide problem details (dates, scope) were not retrievable. Apple's iOS 27.0.1 release notes were not fetched directly.
- No Apple statement on iPhone 18 Pro overheating was found, and there is no evidence of a widespread hardware thermal defect.

## Side notes (out of scope, but conflicting figures seen)
- Wired charging: Notebookcheck says up to 40 W with Apple's Dynamic Power Adapter, while MacRumors says 50% in about 15 minutes with a 60W adapter. — [Notebookcheck](https://www.notebookcheck.net/Apple-iPhone-18-Pro-review-Compact-powerhouse-with-an-unresolved-weakness.1420103.0.html); [MacRumors](https://www.macrumors.com/roundup/iphone-18-pro/)
- Battery capacity: 4,288 mAh (18 Pro) vs 4,252 mAh (17 Pro) per MacRumors. Notebookcheck measured 4,056 mAh on the EU model but says system apps show 4,288 mAh. — same sources.
