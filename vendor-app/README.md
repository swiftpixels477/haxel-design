# Haxel Vendor app UI · v1.0 (1 Dec 2026)

In this repository the overview images are in `boards/`, the screen PNGs in `png/`, the Figma SVGs in `svg/`, the offline prototype in `prototype/`, and the opening-splash package in `splash/`. Open `prototype/index.html` in a browser. It loads `screens/{id}.jpg` and `splash-intro.mp4` from inside `prototype/`.

The merchant app for restaurants and kitchens on **Haxel**. Designed to match the approved customer app v2: Archivo / Unbounded, Ultramarine Hub tokens, glass, the food-doodle pattern, and a floating glass pill nav. The vendor family uses a **Mist** tile and an **Ultramarine** Axle, so this app stays light and blue — close to the customer app, clearly a kitchen tool.

**26 screens**: 25 phone frames at 390 × 844 pt (exported at 3×, 1170 × 2532 px) plus one landscape **tablet** orders board at 1180 × 820 pt (exported at 3×, 3540 × 2460 px). SVG with live text for Figma and a clickable prototype are included.

## Screens
| Flow | IDs | What’s in it |
|---|---|---|
| Start | v00–v02 | Launch (vendor icon on Mist), splash end frame, welcome onboarding |
| Onboarding | v02b–v05 | Phone OTP, business details, location and hours, documents and MoMo payout |
| Home | v06, v22 | Dashboard (sales, open/pause, live counts), paused / not accepting |
| Orders | v07–v11, v23 | Live board, loud new-order alert with prep time, reject reason, order details, ready + assigned Haxel Rider, tablet kanban |
| Menu | v12–v14 | Menu manager with sold-out toggles, add/edit item (photo, GH₵ price, add-ons), promotions |
| Account | v15–v21 | Analytics, payouts and statements, reviews with replies, store settings, staff, notifications, support |

Open `prototype/index.html` in a browser (works offline). The tablet board appears in a landscape frame. `boards/00-overview-board.png` and `boards/00-user-flow-map.png` show every screen and the transitions.

## How to use the files
- **PNG** (`png/`) — 3× stills, named `v00-launch-screen.png` and so on. The tablet file is `v23-tablet-orders-board.png`.
- **SVG** (`svg/`) — live Archivo / Unbounded text for Figma. Glass blur becomes a flat tint in SVG; turn background blur back on in Figma.
- **Prototype** — tap the hotspots. Splash auto-advances from the launch screen. Keys: ← back, H to show hotspots.

## Accent and nav
- Primary actions are Ultramarine (`#2B3BFF`), on Mist (`#EDEFFF`) surfaces — the approved vendor tile colours.
- Bottom nav is the same floating glass pill as the customer app, four tabs and no cart FAB: **Home, Orders, Menu, You**. New orders show a badge on Orders.
- A busy/pause toggle on the dashboard stops new orders without dropping orders already in progress.

## Example data (not real)
- **Kitchen:** Nana Esaba Kitchen — invented for the customer app and web-searched 1 Dec 2026; no matching business found. Address 12 Jungle Avenue, East Legon, GhanaPost `GA-492-1104`.
- **Owner:** Abena Esaba (fictional). Phone `+233 24 000 1182` (000 block). Staff Kofi Adjei and Akua Frimpong are also fictional example accounts.
- **Customer / rider** on tickets match the customer app: Ama Owusu and Haxel Rider Kwabena Asare, Honda ACE 125, plate `M-24-GR 4127`.
- **IDs:** Ghana Card `GHA-000000204-1`, MoMo `024 000 1182` — fictional, marked example on the screens.
- **Sales:** today’s GH₵ 1,840 / 24 orders, and the weekly GH₵ 9,480 chart, are examples for East Legon, not a pricing or commission decision. Promotions are marked as example campaigns.
- **Images** are the same AI-generated food set as the customer app. Real kitchen photos should replace them before launch.
- **Map** is the same stylised Accra vector as the customer app.
- **Status bar and keyboards** are drawn as iOS. The tablet frame is a 1180 × 820 landscape layout for a kitchen pass, not a specific device bezel.


## Opening splash
The animated opening lives in `splash/`. Intro is 3.25 s at 60 fps plus a 2 s idle loop. The prototype plays `splash-intro.mp4` on the launch path, then continues into the first screen.

## Brand
Syncopate Bold HAXEL + the Axle icon, descriptor **VENDOR**. Lockups and the official app icon (Mist tile, Ultramarine Axle) come from `/workspace/haxel-brand/deliver/sub-brands/`. Spark is not used in the vendor logo.

## Source
These files are the exported deliverable. They were generated from the vendor UI project (`src/gen/`: `v_start.py`, `v_ops.py`). Fonts, Lucide icons, doodles and food/art assets are shared with the customer app v2.
