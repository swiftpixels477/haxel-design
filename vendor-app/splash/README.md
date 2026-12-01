# Haxel Vendor opening splash

Mist background, kitchen and order-ticket motion. Frame 0 matches the static launch screen (official vendor icon — Mist tile, Ultramarine Axle — on the Mist radial with Ultramarine doodles). A ticket pops in beside the icon with a steam wisp, a service bell dings, then the props settle as the colour HAXEL VENDOR lockup and the line “Your kitchen, on Haxel.” resolve. The idle loop breathes the hub, drifts steam past the Axle, and runs a soft glint ring.

Timing: 60 fps. Intro 195 frames (3.25 s). Loop 195–315 (2 s). Lottie 5.7.4, verified in lottie-web 5.13 (SVG renderer) with no errors. First frame matches `launch-screen/00-launch-screen.png`.

## How to play it
Keep the native launch screen up until the Lottie is ready, then play the intro once and loop 195–315. Reduce Motion: jump to the end frame (194). The clickable prototype plays `mp4/splash-intro.mp4` over v00, then jumps to v01.

## Files
| Path | What |
|---|---|
| `lottie/haxel-vendor-splash.json` | Intro + loop, markers `intro` and `loop` |
| `lottie/haxel-vendor-splash-intro.json` / `-loop.json` | Split copies |
| `mp4/splash-intro.mp4` | 3.25 s intro, 60 fps, 1080×2340 |
| `mp4/splash-loop.mp4` | 2 s loop |
| `mp4/splash-intro-plus-loops.mp4` | Intro + three loops |
| `gif/splash.gif` | 360-wide, 30 fps, intro + one loop |
| `keyframes/` | 11 key frames and `contact-sheet.png` |
| `launch-screen/` | Static launch, end frame, official icon |
| `preview.html` | Offline lottie-web preview (bundled `lottie.min.js`) |
