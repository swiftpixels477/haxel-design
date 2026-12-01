from common import *
import base64
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
VAR=[('Full colour',BLUE,INK,'#fff'),('White on blue',WHITE,WHITE,BLUE),('Ink',INK,INK,'#fff'),('Black',BLACK,BLACK,'#fff'),('White',WHITE,WHITE,INK)]
def run():
    LAYS=[('horizontal',dict(height=34)),('stacked',dict(width=74)),('icon',dict(height=46)),('wordmark',dict(height=26))]
    grid='<div></div>'+''.join(f'<div style="font:600 10.5px ARV;letter-spacing:.12em;text-transform:uppercase;opacity:.5">{v[0]}</div>' for v in VAR)
    for lay,kw in LAYS:
        grid+=f'<div style="font:600 13px ARV;align-self:center;text-transform:capitalize">{lay}</div>'
        for n,ic,wc,bg in VAR:
            if lay=='wordmark' and n=='Full colour': wc=BLUE
            grid+=f'<div style="height:96px;border-radius:12px;background:{bg};box-shadow:inset 0 0 0 1px rgba(11,16,48,.08);display:flex;align-items:center;justify-content:center">{lk(lay,ic,wc,**kw)}</div>'
    I=K+'/app-icons'
    ios=b64(f'{I}/ios/AppIcon.appiconset/AppIcon-1024x1024.png')
    fg=b64(f'{I}/android/res/mipmap-xxxhdpi/ic_launcher_foreground.png'); mono=b64(f'{I}/android/res/mipmap-xxxhdpi/ic_launcher_monochrome.png')
    icons=f'''<div style="display:flex;align-items:flex-end;gap:26px;flex-wrap:wrap">
<div style="text-align:center"><img src="{ios}" style="width:120px;height:120px;border-radius:27px;display:block"><div class="c">iOS 1024</div></div>
<div style="text-align:center"><div style="width:120px;height:120px;border-radius:60px;background:{BLUE} url({fg}) center/180px;"></div><div class="c">Android adaptive · circle</div></div>
<div style="text-align:center"><div style="width:120px;height:120px;border-radius:30px;background:{BLUE} url({fg}) center/180px;"></div><div class="c">Android adaptive · squircle</div></div>
<div style="text-align:center"><div style="width:120px;height:120px;border-radius:60px;background:#DDE3F5 url({mono}) center/180px;filter:none"><div style="width:120px;height:120px;border-radius:60px;background:#2B3A67;-webkit-mask:url({mono}) center/180px no-repeat;mask:url({mono}) center/180px no-repeat"></div></div><div class="c">Themed (monochrome)</div></div>
<div style="text-align:center"><div style="display:flex;gap:12px;align-items:flex-end;height:120px">{''.join(f'<img src="{b64(I+f"/favicon/favicon-{s}x{s}.png")}" style="width:{s}px;height:{s}px;image-rendering:pixelated">' for s in (16,32))}<img src="{b64(I+'/favicon/apple-touch-icon.png')}" style="width:60px;height:60px;border-radius:13px"></div><div class="c">Favicons 16 · 32 · 180</div></div></div>'''
    M=K+'/mockups'
    mocks=''.join(f'<img src="{b64(M+"/haxel-mockup-"+n+".png")}" style="width:100%;border-radius:14px;display:block">' for n in ['home-screen','splash-screen','delivery-bag'])
    guide=b64(K+'/brand-guide/HAXEL-Brand-Guide.png')
    tree='''final-brand-kit/
├─ logo/  haxel-lockup-{horizontal,stacked}-{colour,white}.svg  ← for app UI\n│   horizontal · stacked · icon · wordmark · icon-small-16-24px
│   └─ svg/ · pdf/ · png/  (5 colourways each)
├─ app-icons/
│   ├─ ios/AppIcon.appiconset  (15 PNGs + Contents.json)
│   ├─ android/res  (mipmaps, adaptive XML, monochrome)
│   │   └─ play-store-512.png
│   └─ favicon/  (ico, svg, 16/32/180/192/512, manifest)
├─ brand-guide/  HAXEL-Brand-Guide.pdf · .png
├─ mockups/  home screen · splash · delivery bag
├─ fonts/  Syncopate (Apache 2.0) · Archivo · Unbounded (OFL)
├─ licences/  NOTICE · Apache 2.0 · OFL texts
└─ README.md'''
    H=1600
    html=f'''<style>.c{{font:600 10.5px ARV;letter-spacing:.06em;opacity:.55;margin-top:8px;max-width:130px}} .h{{font:600 20px UBV;letter-spacing:-.02em;margin-bottom:16px}}</style>
<div style="width:1600px;height:{H}px;background:#F4F5F9;padding:48px 52px;color:{INK};box-sizing:border-box;display:flex;flex-direction:column;gap:22px">
<div style="display:flex;justify-content:space-between;align-items:flex-end"><div><div style="font:600 12px ARV;letter-spacing:.16em;text-transform:uppercase;opacity:.55">Swift Node Solutions · Final brand kit · v1.1 · December 2026</div>
<div style="font:600 42px UBV;letter-spacing:-.02em;margin-top:10px">Haxel brand kit</div></div>{lk('horizontal',BLUE,INK,height=56)}</div>
<div style="background:#fff;border-radius:20px;padding:24px 26px"><div class="h">Master logos · SVG, PDF and PNG</div>
<div style="display:grid;grid-template-columns:110px repeat(5,1fr);gap:12px">{grid}</div></div>
<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:22px">
<div style="background:#fff;border-radius:20px;padding:24px 26px"><div class="h">App icons and favicons</div>{icons}</div>
<div style="background:{INK};color:#fff;border-radius:20px;padding:24px 26px"><div class="h">What’s inside</div><pre style="margin:0;font:500 12.5px/1.6 ui-monospace,monospace;white-space:pre;opacity:.9">{tree}</pre></div></div>
<div style="display:grid;grid-template-columns:420px 1fr;gap:22px;flex:1;min-height:0">
<div style="background:#fff;border-radius:20px;padding:24px 26px;display:flex;flex-direction:column"><div class="h">One-page brand guide</div><div style="flex:1;min-height:0;display:flex;justify-content:center;align-items:center"><img src="{guide}" style="height:400px;border-radius:8px;box-shadow:0 10px 30px -10px rgba(11,16,48,.35)"></div></div>
<div style="background:#fff;border-radius:20px;padding:24px 26px;display:flex;flex-direction:column"><div class="h">Mockups</div><div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:14px;align-items:center">{mocks}</div></div></div></div>'''
    shot('f-overview',html,1600,H,f'{K}/HAXEL-Brand-Kit-overview.png')
if __name__=='__main__': run(); print('ok')
