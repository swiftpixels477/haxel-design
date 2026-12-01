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
brand/                  Brand kit, including sub-brands, with its own folders
customer-app-v2/        Customer food app, v2
  boards/               Overview board, user-flow map, style guide
  prototype/            Offline clickable prototype (screens and splash video)
  svg/                  Screen SVGs with editable text, for Figma
  png/                  Screen PNGs
  splash/               Opening splash package
  fonts/                Archivo and Unbounded, for the SVGs
rider-app/              Rider app (same boards / prototype / svg / png / splash layout)
vendor-app/             Vendor app
admin-web/              Super-admin web platform
```

Each product folder may also include its own `README.md` and a `fonts/` folder when the export shipped typefaces with the SVGs.

## Opening a prototype

Each prototype is a single HTML file and works offline.

1. Open `customer-app-v2/prototype/index.html` in a browser (double-click the file, or serve the folder locally).
2. It starts on the launch screen. The opening splash plays from `prototype/splash-intro.mp4`, then the flow continues through `prototype/screens/{id}.jpg`.
3. Use the sidebar to jump to a screen. **Show hotspots** (or H) shows the tap areas. The back button (or ←) goes back.

The same steps apply to:

- `rider-app/prototype/index.html`
- `vendor-app/prototype/index.html`
- `admin-web/prototype/index.html`

Each `index.html` resolves `screens/` and `splash-intro.mp4` relative to the `prototype/` folder. The sibling `png/` and `splash/` folders hold the full-resolution screens and the splash package (Lottie, GIF, and frames) for implementation.

## Font licences

Font files ship with their licences. The copies to read are in [`brand/licences/`](brand/licences/):

- **Syncopate** (the wordmark’s source face; the logo files are already outlined): Apache License 2.0, `brand/licences/Syncopate-Apache-2.0-LICENSE.txt`
- **Archivo** (UI text): SIL Open Font License 1.1, `brand/licences/Archivo-OFL.txt`
- **Unbounded** (display text and numbers): SIL Open Font License 1.1, `brand/licences/Unbounded-OFL.txt`

`brand/licences/NOTICE.txt` records the scope of those font licences. The Axle icon, the outlined HAXEL wordmark, the lockups, and the app icons are Haxel / Swift Node Solutions artwork. Syncopate is the logo face only; UI text uses Archivo and Unbounded. The wordmark stays the outlined artwork from the kit.
