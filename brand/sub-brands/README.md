# Haxel sub-brands: final, v1.0 (1 Dec 2026)

**Approved by Michael:** Direction A (descriptor + colour-coded tiles), the Spark exception for the rider icon, and the names **Haxel Rider** (rider app), **Haxel Rides** (the delivery fleet) and **Haxel Vendor** (merchant app). **Haxel Admin** is the optional super-admin web variant.

**Base:** the final master logo (Syncopate Bold HAXEL plus the Axle icon) in Ultramarine Hub, from `final-brand-kit/`. The icon and the wordmark are never changed. The full rules are on page 2 of the brand guide (`brand-guide/HAXEL-Brand-Guide.pdf`, preview `HAXEL-Brand-Guide-Sub-brands.png`).

## The family
| App | Name | App icon tile | Lockup |
|---|---|---|---|
| Customer | **Haxel** | Ultramarine #2B3BFF tile, white Axle | Master lockup (in `final-brand-kit/`) |
| Rider | **Haxel Rider** (app) | Ink #0B1030 tile, Spark #FF6A3D Axle | HAXEL RIDER, icon in Spark |
| Fleet | **Haxel Rides** (boxes, jackets, helmets, vehicles) | n/a | HAXEL RIDES, icon in Spark |
| Vendor | **Haxel Vendor** | Mist #EDEFFF tile, Ultramarine Axle | HAXEL VENDOR |
| Admin (web) | **Haxel Admin** | White tile with a 14% Ink edge, Ink Axle | HAXEL ADMIN |

## Rules
- **Descriptor, horizontal lockup:** Syncopate Regular, all caps, tracking 0, at the HAXEL cap height, 2.5X after HAXEL (X = the hub-hole diameter).
- **Descriptor, stacked lockup:** cap height 45% of the HAXEL cap, tracked to exactly the HAXEL width, 0.6X below it.
- **Colour:** the descriptor is always the same colour as HAXEL (Ink on light, white on dark). One descriptor word, approved names only. Always use the supplied outlined files.
- **Spark exception:** only the rider family (Haxel Rider, Haxel Rides) turns the Axle Spark, as a nod to high-vis rider gear. Only the icon changes; never a full Spark tile or background (it drifts toward Chowdeck's orange and Yango red). Customer, Vendor and Admin never use Spark in the logo.
- **App icons:** the same Axle at the same size as the customer icon (the disc is 57% of the tile). From 29 px down, the small-size Axle is used. Never add words or glyphs to the icon.
- **Naming in text:** title case ("Haxel Rider"). Rider is the app, Rides is the fleet; don't swap them.
- **Minimum sizes:**

  | Asset | Digital | Print |
  |---|---|---|
  | Horizontal descriptor lockup | 32 px tall | 8 mm tall |
  | Stacked descriptor lockup | 140 px wide | 32 mm wide |
  | App icon | 29 px iOS, 48 dp Android | n/a |
  | Favicon (tile) | 16 px | n/a |
  | Fleet gear (HAXEL RIDES) | n/a | box side ≥ 250 mm wide, jacket back ≥ 200 mm wide (stacked) |

- Clear space (2X) and everything else follow the master guide.

## Files
| Path | What's inside |
|---|---|
| `HAXEL-Sub-Brands-overview.png` | The family system: lockups on light and dark, icons, home screens, 16–48 px check, competitor check |
| `brand-guide/` | Updated master guide v1.2: PDF (2 pages), page 1 PNG and the sub-brands page PNG (in the full kit this is `../brand-guide/`) |
| `lockups/<rider, rides, vendor, admin>/` | Horizontal and stacked × `colour`, `on-dark`, `ink`, `white`: outlined `svg/`, vector `pdf/`, and `png/` (2400 px plus a small @2x: h48 or w160). For boxes and jackets use `lockups/rides/` (`on-dark` or `white` on dark gear, `colour` on light gear). |
| `app-icons/rider/`, `app-icons/vendor/` | Same structure and sizes as `final-brand-kit/app-icons/`: `ios/AppIcon.appiconset` (all iPhone/iPad sizes, 1024 marketing icon, `Contents.json`, opaque PNGs), `android/res` (legacy `ic_launcher` + `ic_launcher_round` mdpi–xxxhdpi, adaptive foreground/background/monochrome, `mipmap-anydpi-v26` XML, `values/ic_launcher_background.xml`), `android/optional-vector-drawables/`, `android/play-store-512.png`, and `favicon/` (ico 16/32/48, svg, 16/32 PNG, apple-touch 180, 192/512 PWA, `site.webmanifest`, `head-snippet.html`). Plus the master SVG and a 1024 PNG. |
| `app-icons/admin/` | Web only: `favicon/` with the favicons, PWA icons (192/512, any + maskable), apple-touch icon, manifest and head snippet |
| `mockups/` | Rider app splash, Haxel Rides delivery box, vendor app splash and vendor window sticker |
| `source/` | Generator scripts |
| `exploration/` (not in the final zip) | Direction B icons, Partner and Kitchen lockups, the directions and naming boards |

Android background colours: Rider `#0B1030`, Vendor `#EDEFFF`. Theme colours in the web manifests match the tile colour.
