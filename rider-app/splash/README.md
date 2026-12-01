# Haxel Rider opening splash

Ink background, Spark motion. Frame 0 matches the static launch screen (official rider icon — Ink tile, Spark Axle — on the Ink radial with the Spark doodle pattern). The Axle then winds up and spins like a wheel, Spark speed trails rip around it, and a route line draws across a stylised Accra map. The map and trails clear as the icon docks into the modest HAXEL RIDER lockup, the fleet tagline fades in, and a progress bar fills. A 2-second idle loop breathes the hub and runs a glint ring.

Timing: 60 fps. Intro 195 frames (3.25 s). Loop 195–315 (2 s). Lottie 5.7.4, verified in lottie-web 5.13 (SVG renderer) with no errors. First frame matches `launch-screen/00-launch-screen.png`.

## How to play it
Keep the native launch screen up until the Lottie is ready, then play the intro once and loop 195–315. Reduce Motion: jump to the end frame (194). The clickable prototype plays `mp4/splash-intro.mp4` over r00, then jumps to r01.

## Files
| Path | What |
|---|---|
| `lottie/haxel-rider-splash.json` | Intro + loop, markers `intro` and `loop` |
| `lottie/haxel-rider-splash-intro.json` / `-loop.json` | Split copies |
| `mp4/splash-intro.mp4` | 3.25 s intro, 60 fps, 1080×2340 |
| `mp4/splash-loop.mp4` | 2 s loop |
| `mp4/splash-intro-plus-loops.mp4` | Intro + three loops |
| `gif/splash.gif` | 360-wide, 30 fps, intro + one loop |
| `keyframes/` | 11 key frames and `contact-sheet.png` |
| `launch-screen/` | Static launch, end frame, official icon |
| `preview.html` | Offline lottie-web preview (bundled `lottie.min.js`) |
