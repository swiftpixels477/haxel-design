from common import *
import subprocess
from scenes import HTML
COLS=[('Ultramarine','#2B3BFF','43 · 59 · 255','86 · 75 · 0 · 0','Blue 072 C or 2736 C','Primary. App icon, buttons, key surfaces',WHITE),
      ('Ink','#0B1030','11 · 16 · 48','82 · 75 · 60 · 81','2768 C or 5255 C','Text, wordmark, dark UI',WHITE),
      ('Deep','#1B27C9','27 · 39 · 201','96 · 88 · 0 · 0','2736 C','Pressed states, gradients with Ultramarine',WHITE),
      ('Mist','#EDEFFF','237 · 239 · 255','5 · 4 · 0 · 0','656 C','Backgrounds and cards',INK),
      ('Spark','#FF6A3D','255 · 106 · 61','0 · 76 · 90 · 0','1645 C','Accent only: live and arriving signals. Never in the logo',WHITE),
      ('White','#FFFFFF','255 · 255 · 255','0 · 0 · 0 · 0','n/a','Logo on Ultramarine and Ink',INK)]
def lab(t): return f'<div style="font:600 11px ARV;letter-spacing:.16em;text-transform:uppercase;opacity:.55;margin-bottom:12px">{t}</div>'
def h2(n,t): return f'<div style="display:flex;align-items:baseline;gap:12px;margin-bottom:16px"><span style="font:700 12px ARV;color:{BLUE}">{n:02d}</span><span style="font:600 21px UBV;letter-spacing:-.02em">{t}</span></div>'
CARD='background:#fff;border-radius:18px;box-shadow:inset 0 0 0 1px rgba(11,16,48,.08)'
def clear_space():
    parts=horizontal(); allp=union(*[p for _,p in parts]); l,t,r,b=bounds(allp); P=2*X; m=30
    vb=(l-P-m,t-P-m,r-l+2*P+2*m,b-t+2*P+2*m)
    g=''.join(f'<path d="{svgd(p)}" fill="{BLUE if ro=="icon" else INK}"/>' for ro,p in parts)
    g+=f'<rect x="{l-P}" y="{t-P}" width="{r-l+2*P}" height="{b-t+2*P}" fill="none" stroke="{SPARK}" stroke-width="7" stroke-dasharray="26 18"/>'
    g+=f'<rect x="{l}" y="{t}" width="{r-l}" height="{b-t}" fill="none" stroke="{SPARK}" stroke-opacity=".35" stroke-width="4"/>'
    R=X/2; c=lambda cx,cy:f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{SPARK}" fill-opacity=".18" stroke="{SPARK}" stroke-width="5"/>'
    for cx,cy in [(l-P+R,500),(l-R,500)]: g+=c(cx,cy)
    for cx,cy in [(r+R,500),(r+P-R,500)]: g+=c(cx,cy)
    mx=(l+r)/2
    for cy in [t-P+R,t-R,b+R,b+P-R]: g+=c(mx,cy)
    g+=f'<circle cx="500" cy="500" r="{R+12}" fill="none" stroke="{SPARK}" stroke-width="9"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" width="100%">{g}</svg>'
def mins():
    rows=[('Icon','16 px','5 mm',f'<div style="display:flex;align-items:center;gap:10px">{lk("icon",BLUE,INK,height=16).replace(svgd(icon()),svgd(icon(True)))}</div>','Use the small-size icon at 16 to 24 px'),
          ('Horizontal lockup','24 px tall','30 mm wide',lk('horizontal',BLUE,INK,height=24),''),
          ('Stacked lockup','72 px wide','18 mm wide',lk('stacked',BLUE,INK,width=72),''),
          ('Wordmark','72 px wide','20 mm wide',lk('wordmark',INK,INK,width=72),''),
          ('App icon','29 px (iOS) · 48 dp (Android) · 16 px favicon','n/a',f'<div style="width:29px;height:29px;border-radius:7px;overflow:hidden">{open(K+"/app-icons/ios/tile-1024.svg").read().replace("width=\"1000\" height=\"1000\"","width=\"29\" height=\"29\"")}</div>','')]
    tr=''.join(f'<tr><td style="padding:10px 8px;font-weight:700;white-space:nowrap">{a}</td><td style="padding:10px 8px">{d}</td><td style="padding:10px 8px;white-space:nowrap">{p}</td><td style="padding:10px 8px">{v}</td></tr>' for a,d,p,v,n in rows)
    return f'<table style="width:100%;border-collapse:collapse;font:500 13px/1.35 ARV">' \
           f'<tr style="font:700 10.5px ARV;letter-spacing:.1em;text-transform:uppercase;opacity:.55"><td style="padding:0 8px 6px">Asset</td><td style="padding:0 8px 6px">Digital</td><td style="padding:0 8px 6px">Print</td><td style="padding:0 8px 6px">Shown at minimum</td></tr>{tr}</table>'
def dd(ok, body, cap, bg='#fff'):
    mark=(f'<span style="width:22px;height:22px;border-radius:11px;background:#12A150;display:inline-flex;align-items:center;justify-content:center"><svg width="12" height="12" viewBox="0 0 12 12"><path d="M2 6.5 5 9 10 3" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>' if ok else
          f'<span style="width:22px;height:22px;border-radius:11px;background:#E5484D;display:inline-flex;align-items:center;justify-content:center"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M2 2 8 8M8 2 2 8" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/></svg></span>')
    return f'''<div style="display:flex;flex-direction:column;gap:8px;min-width:0"><div style="height:118px;border-radius:12px;background:{bg};box-shadow:inset 0 0 0 1px rgba(11,16,48,.08);display:flex;align-items:center;justify-content:center;overflow:hidden">{body}</div>
<div style="display:flex;gap:8px;align-items:flex-start;font:600 12.5px/1.35 ARV">{mark}<span style="padding-top:2px">{cap}</span></div></div>'''
def dos():
    H=lambda ic,wc,h=34: lk('horizontal',ic,wc,height=h)
    do=[dd(1,H(BLUE,INK),'Full colour on white or Mist'),dd(1,H(WHITE,WHITE),'White on Ultramarine',BLUE),dd(1,H(WHITE,WHITE),'White on Ink and dark photos',INK)]
    dn=[dd(0,f'<div style="transform:scaleX(1.45)">{H(BLUE,INK,30)}</div>','Don’t stretch or squash'),
        dd(0,H(SPARK,INK),'Don’t recolour. Spark is never in the logo'),
        dd(0,f'<div style="transform:rotate(-12deg)">{H(BLUE,INK,30)}</div>','Don’t rotate or tilt'),
        dd(0,f'<div style="display:flex;align-items:center;gap:12px">{lk("icon",BLUE,INK,height=34)}<span style="font:600 34px UBV;letter-spacing:-.02em;color:{INK}">Haxel</span></div>','Don’t retype the wordmark in a font'),
        dd(0,f'<div style="filter:drop-shadow(4px 6px 3px rgba(0,0,0,.45))">{H(BLUE,INK,32)}</div>','Don’t add shadows, glows or outlines'),
        dd(0,H(BLUE,DEEP),'Don’t use low-contrast colours',INK)]
    return do,dn
def page():
    swatches=''.join(f'''<div style="flex:1;min-width:0;{CARD};overflow:hidden;display:flex;flex-direction:column">
<div style="height:96px;background:{hx};{'box-shadow:inset 0 -1px 0 rgba(11,16,48,.1);' if hx in ('#FFFFFF','#EDEFFF') else ''}padding:12px 14px;color:{fg};font:600 15px UBV;letter-spacing:-.01em">{n}</div>
<div style="padding:12px 14px;font:500 12px/1.6 ARV"><div><b style="display:inline-block;width:62px;opacity:.55;font-weight:600">HEX</b>{hx}</div><div><b style="display:inline-block;width:62px;opacity:.55;font-weight:600">RGB</b>{rgb}</div><div><b style="display:inline-block;width:62px;opacity:.55;font-weight:600">CMYK</b>{cmyk}</div><div><b style="display:inline-block;width:62px;opacity:.55;font-weight:600">Pantone</b>{('≈ '+pms) if pms!='n/a' else pms}</div><div style="margin-top:8px;opacity:.7;line-height:1.4">{use}</div></div></div>''' for n,hx,rgb,cmyk,pms,use,fg in COLS)
    do,dn=dos()
    hero=f'''<div style="display:grid;grid-template-columns:1.35fr 1fr;gap:20px;height:360px">
<div style="{CARD};display:flex;align-items:center;justify-content:center">{lk('horizontal',BLUE,INK,height=118)}</div>
<div style="display:grid;grid-template-rows:1fr 1fr;gap:20px"><div style="background:{BLUE};border-radius:18px;display:flex;align-items:center;justify-content:center;gap:56px">{lk('stacked',WHITE,WHITE,width=150)}{lk('icon',WHITE,WHITE,height=84)}</div>
<div style="background:{INK};border-radius:18px;display:flex;align-items:center;justify-content:center;gap:40px">{lk('wordmark',WHITE,WHITE,height=34)}<div style="width:70px;height:70px;border-radius:16px;overflow:hidden">{open(K+"/app-icons/ios/tile-1024.svg").read().replace('width="1000" height="1000"','width="70" height="70"')}</div></div></div></div>'''
    return f'''<div style="width:1600px;height:2263px;background:#F4F5F9;padding:52px 56px;color:{INK};display:flex;flex-direction:column;gap:26px;box-sizing:border-box">
<div style="display:flex;justify-content:space-between;align-items:flex-end">
<div><div style="font:600 12px ARV;letter-spacing:.16em;text-transform:uppercase;opacity:.55">Swift Node Solutions · Brand guide v1.1 · December 2026</div>
<div style="font:600 42px UBV;letter-spacing:-.02em;margin-top:10px">Haxel brand essentials</div></div>
<div style="max-width:560px;text-align:right;font:500 14.5px/1.55 ARV;opacity:.75">The Axle H is a wheel split into two halves, held together by the axle and turning on the hub. The logo files live in <b>/logo</b>. Always use the supplied artwork. The wordmark is outlined, so never retype it.</div></div>
{hero}
<div style="display:grid;grid-template-columns:1.45fr 1fr;gap:20px">
<div style="{CARD};padding:24px 26px">{h2(1,'Clear space')}
<div style="display:flex;gap:26px;align-items:center"><div style="flex:2.1">{clear_space()}</div>
<div style="flex:1;font:500 13.5px/1.55 ARV;opacity:.85"><b>X = the hub hole</b> (one-sixth of the icon’s diameter).<br><br>Keep at least <b>2X</b> clear on every side of every lockup and of the icon. Nothing else may enter this space, including text, edges and other logos.<br><br>Lockup spacing comes from the icon too: the icon-to-word gap is 1.4× the slot width (about 2X) in the horizontal lockup and X in the stacked one.</div></div></div>
<div style="{CARD};padding:24px 26px">{h2(2,'Minimum sizes')}{mins()}</div></div>
<div style="{CARD};padding:24px 26px">{h2(3,'Colour')}<div style="display:flex;gap:14px">{swatches}</div>
<div style="font:500 12px/1.5 ARV;opacity:.6;margin-top:12px">CMYK values are computed from sRGB with a generic SWOP profile. Pantone matches are the nearest of a shortlist and are approximate, because Ultramarine is brighter than any spot ink. Always approve a printed proof.</div></div>
<div style="display:grid;grid-template-columns:1fr 1.5fr;gap:20px">
<div style="{CARD};padding:24px 26px">{h2(4,'Logo type')}
<div style="height:64px;display:flex;align-items:center">{lk('wordmark',INK,INK,height=34)}</div>
<div style="font:500 13.5px/1.55 ARV;opacity:.85;margin-top:8px"><b>Syncopate Bold</b>, all caps, tracking 0, by Astigmatic (Apache License 2.0). It’s used <b>for the logo only</b> and is already outlined in every logo file. Don’t typeset headlines or UI in Syncopate, and don’t retype the logo.</div></div>
<div style="{CARD};padding:24px 26px">{h2(5,'Brand and UI type')}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">
<div><div style="font:600 32px/1.12 UBV;letter-spacing:-.02em">Your jollof is 6 min away</div><div style="font:600 11px ARV;letter-spacing:.12em;text-transform:uppercase;opacity:.5;margin-top:10px">Display and big numbers · Unbounded SemiBold, −2% tracking</div></div>
<div><div style="font:400 15px/1.5 ARV">Order food, send parcels, run errands and book rides in one app. Prices and ETAs use tabular figures: GH₵ 48.00 · 12:45</div><div style="font:600 11px ARV;letter-spacing:.12em;text-transform:uppercase;opacity:.5;margin-top:10px">UI and body · Archivo Regular, Medium and SemiBold</div></div></div>
<div style="font:500 12.5px/1.5 ARV;opacity:.65;margin-top:14px">Unbounded (NaN) and Archivo (Omnibus-Type) are both under the SIL Open Font License 1.1: free for commercial use, apps and the web, and they match the app UI. Fonts and licences are in <b>/fonts</b> and <b>/licences</b>.</div></div></div>
<div style="{CARD};padding:24px 26px;flex:1">{h2(6,'Do’s and don’ts')}
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px 18px">{''.join(do+dn)}</div></div>
<div style="display:flex;justify-content:space-between;font:500 12px ARV;opacity:.55"><span>Haxel · Concept A (Axle) · Ultramarine Hub</span><span>The logo artwork belongs to Haxel / Swift Node Solutions</span></div></div>'''
def pdf(html,out,w,h):
    f=f'{HTML}/guide-print.html'
    open(f,'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{scenes.FONTCSS} @page{{size:{w}px {h}px;margin:0}} html,body{{margin:0;padding:0}} *{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style></head><body>{html}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--virtual-time-budget=3000',f'--print-to-pdf={out}',f'file://{f}'],capture_output=True,timeout=120)
def run():
    os.makedirs(f'{K}/brand-guide',exist_ok=True); h=page()
    shot('guide',h,1600,2263,f'{K}/brand-guide/HAXEL-Brand-Guide.png')
    pdf(h,f'{K}/brand-guide/HAXEL-Brand-Guide.pdf',1600,2263)
if __name__=='__main__': run(); print('ok')
