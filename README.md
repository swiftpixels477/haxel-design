# HAXEL design

Design assets for **HAXEL**, a Ghanaian food-delivery super-app by Swift Node Solutions. HAXEL runs its own delivery fleet, **Haxel Rides**. The product has a customer app, a rider app, a vendor app, and a super-admin web platform.

Every name, number, price, restaurant, and food or rider image in these files is example data or AI-generated.

## Brand

The master mark is the **Axle** icon plus the **HAXEL** wordmark, set in Syncopate Bold, all caps, and converted to outlines. The Ultramarine Hub palette is:

| Name | Hex | Role |
|---|---|---|
| Ultramarine | `#2B3BFF` | Primary |
| Ink | `#0B1030` | Text and dark UI |
| Mist | `#EDEFFF` | Surfaces |
| Spark | `#FF6A3D` | Accent |

Sub-brands keep that system and change the tile:

- **Haxel Rider** (rider app): Ink tile with the Spark icon
- **Haxel Rides**: the fleet mark, used on boxes and jackets
- **Haxel Vendor** (vendor app): Mist tile
- **Haxel Admin** (super admin): white tile

Logo files, app icons, the brand guide, sub-brand lockups, and font files are in [`brand/`](brand/). The short guide inside the kit is [`brand/README.md`](brand/README.md).

## Folder map

```
brand/                  Brand kit, with its own folders
  logo/ app-icons/ sub-brands/ fonts/ licences/ brand-guide/ mockups/ source/
customer-app-v2/        Customer food app, v2 (46 phone screens)
  boards/               Overview board, user-flow map, style guide
  prototype/            Offline clickable prototype
  svg/                  Screen SVGs with editable text, for Figma
  png/                  Screen PNGs at 3×
  splash/               Opening splash (Lottie, MP4, GIF, key frames)
  fonts/                Archivo and Unbounded, for the SVGs
rider-app/              Rider app (42 phone screens)
  boards/ prototype/ svg/ png/ splash/
vendor-app/             Vendor app (26 screens, including a landscape tablet orders board)
  boards/ prototype/ svg/ png/ splash/
admin-web/              Super-admin web console (17 desktop frames, plus a 1024 tablet check)
  boards/ prototype/ svg/ png/
```

Each product folder also has its own `README.md`.

## Opening a prototype

Each prototype is a single HTML file and works offline. Open it in a browser (double-click the file, or serve that folder locally):

- `customer-app-v2/prototype/index.html` — 46 screens
- `rider-app/prototype/index.html` — 42 screens
- `vendor-app/prototype/index.html` — 26 screens
- `admin-web/prototype/index.html` — 17 screens

The customer, rider, and vendor prototypes start on their launch screen. The opening splash plays from `splash-intro.mp4` in that `prototype/` folder, then the flow continues through `prototype/screens/{id}.jpg`. The admin prototype opens straight on sign-in (`a00`) and has no splash. The sidebar jumps to any screen. **Show hotspots** (or H) shows the tap areas. The back button (or ←) goes back.

The sibling `png/` folders hold the full-resolution screens. The customer, rider, and vendor apps also have a `splash/` package (Lottie, GIF, and frames) for implementation. The offline Lottie previews are:

- `customer-app-v2/splash/lottie/preview.html`
- `rider-app/splash/preview.html`
- `vendor-app/splash/preview.html`

## Font licences

Font files ship with their licences. The copies to read are in [`brand/licences/`](brand/licences/):

- **Syncopate** (the wordmark’s source face; the logo files are already outlined): Apache License 2.0, `brand/licences/Syncopate-Apache-2.0-LICENSE.txt`
- **Archivo** (UI text): SIL Open Font License 1.1, `brand/licences/Archivo-OFL.txt`
- **Unbounded** (display text and numbers): SIL Open Font License 1.1, `brand/licences/Unbounded-OFL.txt`

`brand/licences/NOTICE.txt` records the scope of those font licences. The Axle icon, the outlined HAXEL wordmark, the lockups, and the app icons are Haxel / Swift Node Solutions artwork. Syncopate is the logo face only; UI text uses Archivo and Unbounded. The wordmark stays the outlined artwork from the kit.
