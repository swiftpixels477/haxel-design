# Haxel Super Admin — web UI

In this repository the overview images are in `boards/`, the screen PNGs in `png/`, the Figma SVGs in `svg/`, the offline prototype in `prototype/`, and the opening-splash package in `splash/`. Open `prototype/index.html` in a browser. It loads `screens/{id}.jpg` and `splash-intro.mp4` from inside `prototype/`.

Desktop operations console for Haxel, designed in the same system as the customer, rider and vendor apps. Frames are **1440 × 900**. One **1024 × 768** tablet check of the overview is included.

**Sub-brand:** white tile, Ink Axle, **HAXEL ADMIN** lockup. The sidebar is Ink; content sits on Mist/white. Primary actions use Ultramarine. Spark is reserved for live status, not the logo.

## What’s in this folder

- `png/` — 3× PNG captures of every screen, named `{id}-{title}.png`
- `svg/` — the same screens as SVG with live text, for Figma
- `prototype/index.html` — clickable prototype (open the file locally; it works offline)
- `boards/00-overview-board.png` — all screens grouped by area
- `boards/00-user-flow-map.png` — screens in flow order, with transitions
- This README

## Screens (17)

| ID | Title | Notes |
| --- | --- | --- |
| a00 | Sign in | Work email and password on an Ink field |
| a01 | Two-factor authentication | 6-digit authenticator code |
| a02 | Overview | Live orders, GMV, riders, vendors, map, alerts |
| a03 | Live orders | Filterable board of the day’s tickets |
| a04 | Order detail | Vendor, customer, rider, route, timeline, intervene |
| a05 | Vendors | KYC approval queue plus the kitchen list |
| a06 | Vendor detail | Business, documents, staff, suspend |
| a07 | Riders | Online list and a live map |
| a08 | Rider detail | KYC, today’s trips, last location |
| a09 | Customers | List plus selected profile, orders and support history |
| a10 | Payments & payouts | MoMo/bank settlements, failed payout, refunds |
| a11 | Promotions & campaigns | Vendor offers, zone campaigns, rider bonus |
| a12 | Zones & delivery fees | Accra zones, base fee and per-km editor |
| a13 | Support tickets | Queue and a thread with internal notes |
| a14 | Reports & analytics | 7-day GMV, peak hours, top kitchens and riders |
| a15 | Settings, roles & audit | Roles, permission matrix, today’s audit log |
| a16 | Overview · tablet 1024 | The dashboard tightened for a 1024 × 768 tablet |

## Using the prototype

Open `prototype/index.html` in a browser. Click the sidebar, rows and buttons to move between screens. **Show hotspots** (or press H) outlines every link. ← goes back.

- Sign-in **Continue** goes to 2FA; **Verify** opens the overview.
- Sidebar items fade between areas. Rows on orders, vendors and riders push into a detail view.
- The last Overview item in the list is the tablet frame.

## Design notes

- Chrome is a 240 px Ink sidebar with the official HAXEL ADMIN (white) lockup, a glass-ish top bar, and compact 36 px actions — not the mobile 54 px pills.
- Tables, filters and KPI cards carry the same type (Archivo + Unbounded), radius and border tokens as the apps.
- The map is the same stylised Accra vector as the other apps, not a real map.
- There is no bottom navigation; this is a desktop console.

## Example data (not real)

- **Admin:** Akosua Adjei, super admin, `akosua.adjei@example.com` — fictional. Other seats (Kojo Ampofo, Efua Sarpong, Yaw Opoku, Nana Yaa Mensah) are also example accounts.
- **Kitchen / vendor:** Nana Esaba Kitchen and the other invented kitchens from the customer app (Wele & Waakye House, Yaji Corner Grills, Ruby Sobolo Bar, Tide & Coal Tilapia, and so on). Those names were web-searched on 1 Dec 2026; no matching business was found. Owner Abena Esaba and staff are fictional.
- **Rider:** Kwabena Asare, Honda ACE 125, plate `M-24-GR 4127`. Ghana Card and licence numbers use `000` blocks and are marked example.
- **Customer:** Ama Owusu, 14 Mensah Wood Street, East Legon. Phone numbers are masked or use `000` blocks.
- **Order:** HX-48213, GH₵ 88, paid with MTN MoMo — the same example ticket as the rider and vendor apps.
- **Figures:** GMV GH₵ 48,260 today, 47 live orders, 64 / 128 riders, 41 / 52 vendors, payouts and refunds, zone fees, and the 7-day chart are examples, not a pricing or commission decision.
- **Zones:** East Legon, Osu, Spintex, Madina, Airport Residential, Labadi, and a paused Tema pilot — real Accra area names with example fees.
- **Images** are the same AI-generated food set as the customer app. The rider portrait is the same art as the rider app.
- **Documents and IDs** on KYC cards are fictional reference numbers, labelled example on the screens.


## Opening splash
The animated opening lives in `splash/`. Intro is 3.25 s at 60 fps plus a 2 s idle loop. The prototype plays `splash-intro.mp4` on the launch path, then continues into the first screen.

## Brand

Syncopate Bold HAXEL + the Axle icon, descriptor **ADMIN**. Lockups and the official app icon (white tile, Ink Axle) come from `/workspace/haxel-brand/deliver/sub-brands/`. Spark is not used in the admin logo.

## Source

These files are the exported deliverable. They were generated from the admin UI project (`src/gen/`: `a_start.py`, `a_ops.py`, `a_fin.py`). Fonts, Lucide icons, doodles and food/art assets are shared with the customer app v2.
