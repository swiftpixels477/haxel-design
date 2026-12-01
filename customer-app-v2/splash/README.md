# Haxel opening splash v2

Two parts that hand over seamlessly:

1. **Static launch screen** (`launch-screen/00-launch-screen.png`): Ultramarine with the white Axle icon centred at 112 pt and a faint doodle pattern that keeps clear of the icon. Build it natively: an iOS LaunchScreen storyboard, or the Android 12+ SplashScreen API (background #2B3BFF, icon `haxel-icon-white.svg`). Android 12+ can't show the pattern; that's fine, because the first Lottie frame is the same icon on the same blue.
2. **Animated opening splash** (Lottie): frame 0 matches the launch screen exactly, then:

| Time (60 fps) | What happens |
|---|---|
| 0.00–0.17 s | The hub winds up (scales to 90%) |
| 0.17–1.40 s | The hub spins two full turns with three motion-trail arcs; 17 food doodles burst out of the hub and orbit it |
| 1.10–2.00 s | The doodles spiral outward and settle into the free slots of the background pattern, fading to its 8.5% opacity |
| 1.40–2.00 s | The icon slides left and shrinks into the lockup position |
| 1.90–2.50 s | HAXEL (Syncopate Bold, from final-brand-kit v1.1) wipes in behind a glowing light bar |
| 2.50–3.15 s | A light shine crosses the letters and a sparkle pops on the L; the tagline “Ghana’s favourite chop, delivered.” rises in |
| 3.25 s | End frame = screen `01-opening-splash-end-frame` |
| 3.25–5.25 s | Idle loop: a glint ring pulses from the hub, the hub breathes, the doodle field drifts and a highlight runs along the loading bar |

## Files
| Path | What |
|---|---|
| `lottie/haxel-splash-v2.json` | Everything: intro (frames 0–195) plus loop (195–315). Markers `intro` and `loop` |
| `lottie/haxel-splash-v2-intro.json` | Intro only (0–195) |
| `lottie/haxel-splash-v2-loop.json` | Loop only (195–315) |
| `lottie/preview.html` | Open it in a browser to see the real Lottie playing (lottie-web 5.13, bundled, works offline). Has a Reduce Motion toggle |
| `mp4/` | 1080 × 2340 at 60 fps: intro 3.25 s, loop 2 s, and intro + 3 loops 9.25 s |
| `gif/haxel-splash-v2-360w.gif` | Intro plus one loop at 30 fps, 360 px wide (for chat and docs) |
| `keyframes/` | 11 key frames and `contact-sheet.png` |
| `launch-screen/` | The static launch screen, the end frame and the icon SVGs |

The Lottie is pure vector shapes. The wordmark, icon, doodles and tagline are all outlines, so no fonts or images are needed. It was checked by rendering every frame in lottie-web (SVG renderer) with no errors, and that render is what the MP4s are.

## React Native / Expo
```tsx
import LottieView from 'lottie-react-native';
import { AccessibilityInfo } from 'react-native';
import * as SplashScreen from 'expo-splash-screen';

SplashScreen.preventAutoHideAsync();           // keep the native launch screen until the Lottie is ready

export function OpeningSplash({ ready, onDone }: { ready: boolean; onDone: () => void }) {
  const ref = React.useRef<LottieView>(null);
  const [reduce, setReduce] = React.useState(false);
  React.useEffect(() => { AccessibilityInfo.isReduceMotionEnabled().then(setReduce); }, []);
  const introDone = React.useRef(false);
  React.useEffect(() => { if (ready && introDone.current) onDone(); }, [ready]);   // data arrived during the idle loop
  return (
    <LottieView
      ref={ref}
      source={require('./haxel-splash-v2.json')}
      style={{ flex: 1, backgroundColor: '#2B3BFF' }}
      resizeMode="cover"
      autoPlay={false}
      loop={false}
      onLayout={() => { SplashScreen.hideAsync(); reduce ? ref.current?.play(194, 195) : ref.current?.play(0, 195); }}
      onAnimationFinish={() => {
        introDone.current = true;
        if (ready) onDone();                    // data is loaded: go straight to Home
        else if (!reduce) ref.current?.play(195, 315);   // otherwise idle-loop until it is
      }}
    />
  );
}
```
- **Reduce Motion:** show frame 194 (the end frame) and skip the loop.
- **Don't hold users:** the loop only runs while data is still loading. If you want to leave even earlier, cut to Home once the wordmark is in (about 2.5 s).
- `resizeMode="cover"` keeps the logo centred on taller and wider phones; the composition is 1080 × 2340 (19.5:9).
