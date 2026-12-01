# Haxel: food customer app UI (v2)

In this repository the overview images are in `boards/`, the screen PNGs in `png/`, the Figma SVGs in `svg/`, the offline prototype in `prototype/`, the opening-splash package in `splash/`, and Archivo and Unbounded in `fonts/`. Open `prototype/index.html` in a browser. It loads `screens/{id}.jpg` and `splash-intro.mp4` from inside `prototype/`, so those two stay next to the HTML.

Haxel's customer app for food delivery in Accra, redesigned from v1. There are 46 iPhone frames (390 × 844), in flow order from the launch screen to Help. Every restaurant, person, number and photo is invented. Nothing here is real customer data.

**Brand:** the Concept A Axle icon with HAXEL in Syncopate Bold caps, taken outline for outline from `haxel-brand/deliver/final-brand-kit/logo/` (v1.1, the round 3 option 6 tuning). It replaces the custom wordmark everywhere: screens, splash and boards. Colours are Ultramarine #2B3BFF, Ink #0B1030 and Mist #EDEFFF. Spark #FF6A3D is used only for small live signals. Type is Archivo for the UI and Unbounded for display text and numbers.

## What changed from v1
| Area | v1 | v2 |
|---|---|---|
| Wordmark | Custom Haxel wordmark | Syncopate HAXEL from the final brand kit, everywhere |
| Bottom nav | Flat full-width tab bar | Floating frosted-glass pill (282 × 66) with a sliding Ultramarine blob for the active tab, plus a separate glass cart button with a badge. All tabs sit in the thumb zone |
| Glass | None | Five glass tokens (light, dark, blue, primary, button), used where things float over imagery: Home header and search, address pill, restaurant cover buttons, sticky tabs, item sheet, cart bar, rider card, success ETA card and promo chips |
| Splash | One short logo animation | A static launch screen (00) plus a 3.25 s cinematic Lottie with a 2 s idle loop, ending on 01 (see `splash/`) |
| Background | Plain | Our own set of 16 line-art Ghanaian food doodles as a subtle pattern (MoMo Budget style), at 7.5–8.5% white on blue and 4–6% blue on white, with clear zones around logos and text |
| Onboarding | Food photo inside the logo shape | Three new screens built to retain users: local kitchens (photo plates and a glass kitchen card), Haxel Rides (3D-style rider with a live glass tracking card) and pay & rewards (tilted glass payment cards and a GH₵20 welcome ticket). Each has progress bars, Skip and Continue |
| Sign-in | Email/password, log in and forgot password | Phone only: Welcome → phone (+233) → OTP → name → email (with optional photo and referral code) → location → address → Home. Returning users only verify the OTP. No passwords anywhere |
| Delivery | Generic riders | **Haxel Rides**, Haxel's own fleet: branded jacket and box, scooter ETA badges on every card, “Your Haxel Rider” card with rating, trips, bike and plate, masked chat and call, delivery code, and Haxel Rides delivery-fee lines |
| Payments | MoMo, Telecel, AT, card, wallet, cash | Every main Ghana option, grouped: MTN MoMo, Telecel Cash, AT Money, G-Money, Zeepay, Visa/Mastercard, bank transfer (GhIPSS), GhQR scan to pay, Haxel Wallet and cash on delivery. Plus an add-mobile-money sheet and a MoMo approval screen |
| Home | One screen | The hero of the app: greeting, glass address pill, search with voice and filters, hero promo carousel, doodle category tiles, Order again, Fast near you (Haxel Rides ETAs), deals bento with a live countdown, featured dish spotlight, top-rated kitchens and trending in your area. Shown as 12 (top), 13 (scrolled with the glass sticky header), 12f (full scroll), 26b (live order card) and 12b/12c (loading and offline) |
| Interaction | Static | Pressed states with ripple, selected states, sheets, skeleton loading, toasts with Undo, haptic cues (in the style guide), sticky cart bar, and transitions labelled on the flow map and animated in the prototype |
| Screens | 37 | 46 |

## What's where
| Path | What |
|---|---|
| `boards/00-overview-board.png` | Every screen grouped by flow |
| `boards/00-user-flow-map.png` | Screens connected in flow order, with the transition used on each arrow (push, sheet, fade, tab, swipe, scroll) |
| `boards/00-style-guide.png` | Logo use, colour, type, glass tokens, bottom nav states and blob motion, button/chip/toggle states, haptics, the doodle set and pattern, payment badges, Haxel Rides elements and motion specs |
| `png/` | Every screen at @3x (1170 × 2532), named `{number}-{name}.png`. `12f-home-full-scroll.png` is the full Home page (1170 × 7320) |
| `svg/` | Every screen as an SVG with live, editable text, to drag into Figma |
| `prototype/index.html` | Clickable prototype that works offline. It starts with the launch screen and the real splash animation, then you tap through. Transitions (push, sheet, fade, tab) are animated. The sidebar jumps to any screen, “Show hotspots” or H shows the tap areas, and ← goes back |
| `splash/` | Opening splash: Lottie JSON (verified in lottie-web), MP4 at 60 fps, GIF, key frames, launch-screen assets and its own README with a React Native/Expo snippet |
| `fonts/` | Archivo and Unbounded (OFL) for the SVG text |

## Screens
| # | Screen | Flow | File |
|---|---|---|---|
| 00 | Launch screen | Start | `png/00-launch-screen.png` |
| 01 | Opening splash · end frame | Start | `png/01-opening-splash-end-frame.png` |
| 02 | Onboarding · Local kitchens | Start | `png/02-onboarding-local-kitchens.png` |
| 03 | Onboarding · Haxel Rides | Start | `png/03-onboarding-haxel-rides.png` |
| 04 | Onboarding · Pay & rewards | Start | `png/04-onboarding-pay-and-rewards.png` |
| 05 | Welcome | Sign up & verify | `png/05-welcome.png` |
| 06 | Phone number | Sign up & verify | `png/06-phone-number.png` |
| 07 | Verify code | Sign up & verify | `png/07-verify-code.png` |
| 07b | Verify code · wrong code | States | `png/07b-verify-code-wrong-code.png` |
| 08 | Your name | Sign up & verify | `png/08-your-name.png` |
| 09 | Email & extras | Sign up & verify | `png/09-email-and-extras.png` |
| 10 | Location access | Location | `png/10-location-access.png` |
| 11 | Delivery address | Location | `png/11-delivery-address.png` |
| 12 | Home | Discover | `png/12-home.png` |
| 12b | Home · loading | States | `png/12b-home-loading.png` |
| 12c | Home · offline | States | `png/12c-home-offline.png` |
| 12f | Home · full scroll | Discover | `png/12f-home-full-scroll.png` |
| 13 | Home · scrolled | Discover | `png/13-home-scrolled.png` |
| 14 | Search & results | Discover | `png/14-search-and-results.png` |
| 15 | Filters sheet | Discover | `png/15-filters-sheet.png` |
| 16 | Category · Jollof | Discover | `png/16-category-jollof.png` |
| 17 | Restaurant | Discover | `png/17-restaurant.png` |
| 18 | Restaurant · menu | Discover | `png/18-restaurant-menu.png` |
| 19 | Item options sheet | Order & pay | `png/19-item-options-sheet.png` |
| 20 | Cart | Order & pay | `png/20-cart.png` |
| 20b | Cart · empty | States | `png/20b-cart-empty.png` |
| 21 | Checkout | Order & pay | `png/21-checkout.png` |
| 22 | Payment methods | Order & pay | `png/22-payment-methods.png` |
| 23 | Add mobile money | Order & pay | `png/23-add-mobile-money.png` |
| 24 | MoMo approval | Order & pay | `png/24-momo-approval.png` |
| 25 | Order placed | Order & pay | `png/25-order-placed.png` |
| 26 | Live tracking | Delivery | `png/26-live-tracking.png` |
| 26b | Home · live order | Delivery | `png/26b-home-live-order.png` |
| 27 | Chat with rider | Delivery | `png/27-chat-with-rider.png` |
| 28 | Call your rider | Delivery | `png/28-call-your-rider.png` |
| 29 | Delivered & rate | Delivery | `png/29-delivered-and-rate.png` |
| 30 | Orders | Account | `png/30-orders.png` |
| 31 | Receipt | Account | `png/31-receipt.png` |
| 32 | Favourites | Account | `png/32-favourites.png` |
| 33 | Deals & rewards | Account | `png/33-deals-and-rewards.png` |
| 34 | Haxel Wallet | Account | `png/34-haxel-wallet.png` |
| 35 | Notifications | Account | `png/35-notifications.png` |
| 36 | Account | Account | `png/36-account.png` |
| 37 | Saved addresses | Account | `png/37-saved-addresses.png` |
| 38 | Settings | Account | `png/38-settings.png` |
| 39 | Help & support | Account | `png/39-help-and-support.png` |

Lettered screens are variants of the screen with the same number: 07b wrong code, 12b loading, 12c offline, 12f full Home scroll, 20b empty cart and 26b Home with a live order.

### Main flows (as wired in the prototype)
1. **First run:** 00 launch → splash → 01 → 02–04 onboarding (Skip goes to 05) → 05 Welcome → 06 phone → 07 OTP → 08 name → 09 email and extras → 10 location → 11 address → 12 Home.
2. **Returning user:** 05 → 06 → 07 OTP → Home. That's the whole log-in.
3. **Order:** 12 Home → 14 Search or 16 Category → 17 Restaurant → 18 menu → 19 item sheet → 20 Cart (with upsell) → 21 Checkout (time slot, rider tip, voucher) → 22 Payment → 24 MoMo approval → 25 Order placed.
4. **Delivery:** 25 → 26 Live tracking → 27 chat or 28 call your Haxel Rider → 29 Delivered, rate food and rider, add to the tip. Back on Home, 26b shows the live order card.
5. **Account:** the Account tab (36) → 30 Orders → 31 Receipt, 32 Favourites, 33 Rewards, 34 Haxel Wallet, 35 Notifications, 37 Addresses, 38 Settings, 39 Help.

**The order maths is the same everywhere:** Jollof + grilled chicken GH₵108 (85 + kelewele 18 + shito 5) plus Waakye special GH₵65 = 173.00. JOLLOF20 takes off 21.60, Haxel Rides delivery is 15.00, the service fee 4.50 and the rider tip 5.00, so the **total paid is GH₵175.90**. The cart (20) shows GH₵170.90 as the estimate before you pick a tip.

## Decisions
- **No Google or Apple sign-in.** The brief allowed them only if they still verified the phone. That adds a second path for no real gain, because the phone number is the account and the MoMo identity anyway, so they were dropped. Phone + OTP is the only way in, and there are no passwords.
- **Launch screen vs splash:** 00 is what iOS and Android show natively. The Lottie starts on exactly that frame and ends on 01, so the hand-over is invisible. With Reduce Motion on, the app shows 01 directly.
- **Haxel Rides** is presented as a delivery fleet, never ride-hailing: it appears only on delivery ETAs, the rider, tracking and fees.

## Using the SVGs in Figma
1. Install Archivo and Unbounded from `fonts/` first, or Figma will substitute them (and the ₵ sign may show as C).
2. Drag the `.svg` files onto the canvas. Each becomes a 390 × 844 frame with editable text and grouped shapes. Photos are embedded.

Limits of the export:
- **Glass can't be exported.** SVG has no backdrop blur, so every glass surface becomes a flat semi-transparent fill of the same tint. In Figma, add a Background blur (16–24) to those layers to get the look back. The PNGs and the prototype show the real glass.
- Soft shadows are dropped and most gradients become flat fills.
- Text is placed line by line, so re-flowing a paragraph means widening its text box.
- It's an editable starting point, not a component library.

## Logos, fonts and licences
- **Haxel logo:** Haxel's own artwork from the final brand kit, used unchanged. Syncopate (Apache 2.0) is only the source of the outlined wordmark; no font file is needed.
- **Archivo and Unbounded:** SIL Open Font License 1.1, licences in `fonts/`.
- **Icons:** Lucide (ISC licence). **Food doodles:** drawn for this project.
- **Payment logos:** the MTN MoMo badge, Telecel logo and AT logo are the official files used in v1 (from momo.mtn.com, telecel.com.gh and at.com.gh), only scaled and trimmed. G-Money, Zeepay, Visa/Mastercard, bank transfer and GhQR use neutral text or icon badges because we have no properly sourced files for them. Get each partner's official assets and check their guidelines before release.
- **Lottie player:** lottie-web 5.13.0 (MIT), bundled in `splash/lottie/` for the preview only.

## Content and caveats
- **Restaurants are invented:** Nana Esaba Kitchen, Smoky Pot Jollof Lab, Kpakpo Jollof Box, Tide & Coal Tilapia, Wele & Waakye House, Golden Kele Co., Clayfire Slice, Stacked Akwaaba, Saffron Pass Wraps, Shito Spoon Kenkey, Ruby Sobolo Bar and the new Yaji Corner Grills. Each was web-searched for clashes with real businesses; Yaji Corner Grills was checked on 1 Dec 2026 with no match.
- **Images are generated** for this project: every food photo, the restaurant cover, the 3D-style Haxel Rider on his scooter and the rider portrait. The Axle on the rider's box is a flat brand patch placed over the render. Real menus need each kitchen's own photos, and a real rider photo shoot should replace the render before launch.
- **People are fictional:** Ama Owusu (customer) and Kwabena Asare (rider). The plate M-24-GR 4127, GhanaPost code GA-492-7718, MoMo reference and every +233 number (which use 000 blocks) are made up. “14 Mensah Wood St” is a real East Legon street name used only for realism.
- **The map is stylised:** a custom vector with real Accra road names for orientation only. Use Google Maps or Mapbox with Haxel styling in production.
- **MoMo approval (24)** follows MTN's *170# → My Wallet → My Approvals path. Check the wording for each network with your payment provider.
- **Prices** (GH₵55–120 mains, GH₵15 delivery) are realistic examples for East Legon in late 2026, not a pricing decision. Haxel Points, tiers and vouchers are example mechanics.
- **Status bar and keyboards** are drawn as iOS. Swap in the system bars on Android.
- **Haptics and motion** are specified in the style guide and flow map. The prototype animates transitions but can't vibrate.

## Source
These files are the exported deliverable from the customer-app UI project (`src/gen/`, Python → HTML → headless Chrome; splash from `src/splash2/build.py`).
