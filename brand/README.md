# Haxel final brand kit (v1.2, 1 Dec 2026)

**Logo:** the Concept A Axle icon with the HAXEL wordmark, set in Syncopate Bold, all caps, tracking 0. This is the round 3 option 6 tuning, outline for outline.

**For the app UI team:** the four lockups to use are at the top of `logo/`:
- `haxel-lockup-horizontal-colour.svg`
- `haxel-lockup-horizontal-white.svg`
- `haxel-lockup-stacked-colour.svg`
- `haxel-lockup-stacked-white.svg`

The earlier custom-wordmark kit is archived next to this folder in `final-brand-kit-custom-wordmark-archive/`.

**Palette (Ultramarine Hub):**

| Name | HEX | Use |
|---|---|---|
| Ultramarine | #2B3BFF | Primary |
| Ink | #0B1030 | Text and dark UI |
| Mist | #EDEFFF | Surfaces |
| Spark | #FF6A3D | Accent. Not in the master logo; the one exception is the rider sub-brand icon |
| Deep | #1B27C9 | Supporting |

All logo letters and shapes are outlined vectors. No fonts are needed to open any logo file.

## Contents
| Folder | What's inside |
|---|---|
| `HAXEL-Brand-Kit-overview.png` | One image of the whole kit |
| `logo/haxel-lockup-*.svg` | Horizontal and stacked lockups in colour and white, ready for the app UI |
| `logo/horizontal`, `logo/stacked`, `logo/icon`, `logo/wordmark` | `svg/` (outlined), `pdf/` (vector) and `png/` (transparent) |
| `logo/icon-small-16-24px` | Small-size icon (wider slots, no hub hole) for 16 to 24 px |
| `app-icons/ios/AppIcon.appiconset` | Every iPhone, iPad and App Store size plus `Contents.json`. Drag it into Xcode's Assets.xcassets. PNGs are opaque (no alpha), as Apple requires. |
| `app-icons/android/res` | Copy into `app/src/main/res`. Contains legacy `ic_launcher` and `ic_launcher_round` in mdpi to xxxhdpi, the adaptive layers (`ic_launcher_foreground`, `ic_launcher_background`, `ic_launcher_monochrome` for Android 13+ themed icons), `mipmap-anydpi-v26/ic_launcher.xml` and `ic_launcher_round.xml`, and `values/ic_launcher_background.xml` (#2B3BFF). `optional-vector-drawables/` has VectorDrawable versions of the layers. `play-store-512.png` is the Play Store listing icon. |
| `app-icons/favicon` | `favicon.ico` (16/32/48; the 16 uses the small icon), `favicon.svg`, 16/32 PNGs, `apple-touch-icon.png` (180), `android-chrome-192x192.png` and `-512x512.png`, `site.webmanifest`, and `head-snippet.html` |
| `brand-guide/` | Brand guide v1.2, `HAXEL-Brand-Guide.pdf` (vector, 2 pages): page 1 brand essentials (`HAXEL-Brand-Guide.png`), page 2 sub-brands (`HAXEL-Brand-Guide-Sub-brands.png`) |
| `sub-brands/` | Approved sub-brand system (Direction A): Haxel Rider, Haxel Rides (fleet), Haxel Vendor and Haxel Admin lockups, full app icon sets, mockups and its own README |
| `mockups/` | Home screen, splash screen and delivery bag |
| `fonts/` | Syncopate (Apache 2.0, logo reference only), Archivo and Unbounded (OFL). All are official Google Fonts files, each with its licence. |
| `licences/` | `NOTICE.txt`, `Syncopate-Apache-2.0-LICENSE.txt` (full text, identical to apache.org), `Archivo-OFL.txt` and `Unbounded-OFL.txt` |

### Colourways (each layout)
| Colourway | What it is |
|---|---|
| `fullcolour` | Ultramarine icon with Ink wordmark, for white or Mist. The wordmark-only full-colour file is Ultramarine. |
| `white-on-blue` | White artwork on an Ultramarine background with 2X clear space built in (the only PNGs with a background) |
| `ink` | Everything in Ink #0B1030 |
| `black` | Mono black |
| `white` | Mono white, transparent, for dark backgrounds and photos |

### PNG sizes
| Layout | @1x, @2x, @3x | Large |
|---|---|---|
| Horizontal | height 40 px | 2400 px wide |
| Stacked | width 160 px | 1600 px wide |
| Icon | 48 px | 1024 px |
| Wordmark | height 24 px | 2400 px wide |
| Small icon | 16, 20 and 24 px | – |

## Key rules (details in the guide)
- **X = the hub-hole diameter**, which is 1/6 of the icon. Keep at least 2X clear around every lockup.
- **Lockup spacing:**
  - Horizontal: the gap is 1.4× the slot width (about 2X). The cap height is 66% of the icon, centred on the hub.
  - Stacked: the gap is X, and the word's cap height is 30% of the icon.
- **Minimum sizes:**

  | Asset | Digital | Print |
  |---|---|---|
  | Icon | 16 px (small icon from 16 to 24 px) | 5 mm |
  | Horizontal lockup | 24 px tall | 30 mm wide |
  | Stacked lockup | 72 px wide | 18 mm wide |
  | Wordmark | 72 px wide | 20 mm wide |

- **Type:**
  - Syncopate Bold is for the logo only, and it's already outlined. Never retype the logo, and don't use Syncopate for UI text.
  - UI and body text: Archivo.
  - Display text and big numbers: Unbounded SemiBold.
  - Both are SIL OFL 1.1 and match the app UI.

## Sub-brands (page 2 of the guide, files in `sub-brands/`)
- Approved: **Haxel Rider** (rider app), **Haxel Rides** (the fleet, on boxes and jackets), **Haxel Vendor** (merchant app), **Haxel Admin** (super-admin web, optional).
- Descriptor in Syncopate Regular, caps, tracking 0: same cap height as HAXEL and 2.5X after it in the horizontal lockup; 45% cap, justified to the HAXEL width and 0.6X below it in the stacked lockup. Same colour as HAXEL.
- Tiles: Rider = Ink tile with Spark Axle; Vendor = Mist tile with Ultramarine Axle; Admin = white tile with Ink Axle.
- Spark exception: only the rider family's icon is Spark; never a full Spark tile.
- Minimums: horizontal descriptor lockup 32 px tall / 8 mm tall; stacked descriptor lockup 140 px / 32 mm wide.

## Colour values
| Colour | HEX | RGB | CMYK (computed) | Pantone (approximate) |
|---|---|---|---|---|
| Ultramarine | #2B3BFF | 43 59 255 | 86 75 0 0 | Blue 072 C or 2736 C |
| Ink | #0B1030 | 11 16 48 | 82 75 60 81 | 2768 C or 5255 C |
| Deep | #1B27C9 | 27 39 201 | 96 88 0 0 | 2736 C |
| Mist | #EDEFFF | 237 239 255 | 5 4 0 0 | 656 C |
| Spark | #FF6A3D | 255 106 61 | 0 76 90 0 | 1645 C |

## Caveats
- **CMYK values are computed**, not measured. They come from sRGB through a generic SWOP profile (Artifex CMYK SWOP, relative colorimetric). Ask the printer for a proof on the actual stock.
- **Pantone matches are approximate.** Each is the nearest of a shortlist, compared by ΔE in Lab using published sRGB approximations of the chips. Ultramarine #2B3BFF is brighter than any coated spot ink (nearest ΔE is about 31), so printed blue will look deeper than on screen. Check against a physical Pantone guide.
- **App icon:** the same tile as the earlier approved concept and the app UI. A white Axle icon is centred on Ultramarine, and the disc is 57% of the tile. Below 30 px the small icon is used.
- **Android adaptive icon:** the disc is 41 dp on the 108 dp canvas, well inside the 66 dp safe zone. Launchers apply their own mask.
- **iOS:** Xcode 14+ can also use the 1024 icon alone. The full legacy set is included anyway.
