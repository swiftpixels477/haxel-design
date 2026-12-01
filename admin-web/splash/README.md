# Haxel Admin opening splash

Restrained, premium, desktop 1440×900. Frame 0 matches the static launch screen: official admin icon (white tile, Ink Axle) centred on an Ink radial with a faint data grid. Nodes then appear and edges connect into the Axle as the hub. The tile gives way to a modest HAXEL ADMIN lockup (not large) and the line “The operations console.” A thin progress bar and a quiet hub breath sit in the 2-second loop. No huge wordmark, consistent with the redesigned a00 sign-in.

Timing: 60 fps. Intro 195 frames (3.25 s). Loop 195–315 (2 s). Lottie 5.7.4, verified in lottie-web 5.13 (SVG renderer) with no errors. First frame matches `launch-screen/00-launch-screen.png`.

## How to play it
Show the static launch until the Lottie is ready, play the intro once, then loop 195–315. Reduce Motion: jump to the end frame (194). The admin prototype plays `mp4/splash-intro.mp4` on first load and on Restart, then lands on a00. Direct links to a00 skip the splash.

## Files
| Path | What |
|---|---|
| `lottie/haxel-admin-splash.json` | Intro + loop, markers `intro` and `loop` |
| `lottie/haxel-admin-splash-intro.json` / `-loop.json` | Split copies |
| `mp4/splash-intro.mp4` | 3.25 s intro, 60 fps, 1440×900 |
| `mp4/splash-loop.mp4` | 2 s loop |
| `mp4/splash-intro-plus-loops.mp4` | Intro + three loops |
| `gif/splash.gif` | 640-wide, 30 fps, intro + one loop |
| `keyframes/` | 11 key frames and `contact-sheet.png` |
| `launch-screen/` | Static launch, end frame, official icon |
| `preview.html` | Offline lottie-web preview (bundled `lottie.min.js`) |
