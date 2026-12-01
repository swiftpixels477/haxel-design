# Haxel Rider app UI · v1.0 (1 Dec 2026)

In this repository the overview images are in `boards/`, the screen PNGs in `png/`, the Figma SVGs in `svg/`, the offline prototype in `prototype/`, and the opening-splash package in `splash/`. Open `prototype/index.html` in a browser. It loads `screens/{id}.jpg` and `splash-intro.mp4` from inside `prototype/`.

The rider app for **Haxel Rides**, Haxel’s own delivery fleet in Ghana. Designed to match the approved customer app v2: Archivo / Unbounded, Ultramarine Hub tokens, glass, the food-doodle pattern, and a floating glass pill nav. The rider family uses an **Ink** tile and a **Spark** Axle, so this app is Ink-forward, with Spark reserved for going online, incoming requests, accept/cash-out actions and live pulses — never a full Spark background.

**42 screens**, 390 × 844 pt (exported at 3×, 1170 × 2532 px), plus SVG with live text for Figma and a clickable prototype.

## Screens
| Flow | IDs | What’s in it |
|---|---|---|
| Start | r00–r03 | Launch (rider icon on Ink), splash end frame, two onboarding pages |
| Sign in & KYC | r04–r09 | Phone OTP, Ghana Card, licence and vehicle, MoMo payout, documents under review |
| Home | r10, r11, r28 | Online hero (live earnings, pulse, go-offline, streak, quest ring, mini heat map, batch teaser), offline, empty morning |
| Trip | r12–r20 | Incoming single request with a 15s countdown, pickup nav, arriving, order verification, drop-off, masked chat and call, delivery code, proof of delivery |
| Batch | r29–r31 | Incoming batched request (2 orders, combined pay and route), optimised multi-stop map, stop list with pickup/drop sequence |
| Map | r32, r33 | Full-screen heat map of busy/surge zones on the stylised Accra map, zone detail sheet and “Head to zone” |
| Incentives | r34, r35 | Sunday quest, streaks, peak-hour bonuses, weekly zone leaderboard with Gold/Silver/Bronze tiers (example data) |
| Vehicle | r36–r38 | Bike health (service, oil, tyres), fuel log versus earnings, service reminders and a labelled invented partner-garage placeholder |
| Training | r39–r41 | Training hub with lesson progress and a certificate badge, rain-riding safety tip, and a five-question safety quiz (designed, not a live test) |
| Account | r21–r27 | Earnings and chart, cash out to MoMo, trip history, ratings, notifications, profile hub (documents, vehicle, incentives, training, payouts), support & SOS |

Open `prototype/index.html` in a browser (works offline). `boards/00-overview-board.png` and `boards/00-user-flow-map.png` show every screen and the transitions.

## How to use the files
- **PNG** (`png/`) — 3× iOS-sized stills, named `r00-launch-screen.png` and so on.
- **SVG** (`svg/`) — live Archivo / Unbounded text for Figma. Glass blur becomes a flat tint in SVG; turn background blur back on in Figma.
- **Prototype** — tap the hotspots. Splash auto-advances from the launch screen. Keys: ← back, H to show hotspots.

## Accent and nav
- Primary chrome is Ink (`#0B1030`). Spark (`#FF6A3D`) is the rider accent: the online toggle, accept and cash-out buttons, live dots, and the incoming-request countdown.
- Ultramarine stays in the family for masked-call / chat actions and Haxel-brand moments, so the three apps still read as one product.
- Bottom nav is the same floating glass pill as the customer app, four tabs and no cart FAB: **Home, Earnings, Map, You**. Training and Vehicle live under You (and incentives too). Trip history is reached from Home and Earnings. SOS is a header button on live trips and Home. 
## Example data (not real)
- **Rider:** Kwabena Asare (already the example Haxel Rider in the customer app). Phone `+233 20 000 4419` (000 block), Honda ACE 125, plate `M-24-GR 4127`, rating 4.9, 1,240 trips.
- **Customer:** Ama Owusu, 14 Mensah Wood Street, East Legon, GhanaPost `GA-492-7718`.
- **Kitchen:** Nana Esaba Kitchen — invented for the customer app and web-searched 1 Dec 2026; no matching business found.
- **IDs:** Ghana Card `GHA-000000128-4`, licence `DL-000-2024-128`, MoMo `024 000 4419` — all fictional, marked example on the screens.
- **Order:** `HX-48213`, delivery code `4821`, fare GH₵ 14 + GH₵ 5 tip. Today’s earnings GH₵ 186.50 / 7 trips are an example for East Legon, not a pricing decision.
- **Map** is the same stylised Accra vector as the customer app (road names for orientation only).
- **Images:** the rider portrait and 3D scooter render are AI-generated assets from the customer app. Food photos are the same generated set. Real rider photography should replace the render before launch.
- **SOS** is a designed control, not a live emergency service. The screen points to Police 191 and Ambulance 193.
- **Status bar and keyboards** are drawn as iOS.

## Opening splash
The animated opening lives in `splash/`. Frame 0 matches the launch screen: Ink radial, Spark doodle pattern, official rider icon. The Axle then spins like a wheel with Spark speed trails while a route draws across a stylised map, and the HAXEL RIDER lockup resolves with the fleet tagline. Intro is 3.25 s at 60 fps, then a 2 s idle loop. The prototype plays `splash-intro.mp4` over r00, then jumps to r01.

## Brand
Syncopate Bold HAXEL + the Axle icon, descriptor **RIDER**. Lockups and the official app icon (Ink tile, Spark Axle) come from `/workspace/haxel-brand/deliver/sub-brands/`. Spark is a logo exception for the rider family only; it is not used as a full-screen fill.

## Source
These files are the exported deliverable. They were generated from the rider UI project (`src/gen/`: `r_start.py`, `r_trip.py`, `r_acct.py`, `r_more.py`). Fonts, Lucide icons, doodles and food/art assets are shared with the customer app v2.
