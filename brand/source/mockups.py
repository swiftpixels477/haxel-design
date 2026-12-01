from common import *
from scenes import shade
def splash(w=400):
    # matches the app UI splash (/workspace/haxel-app-ui/deliver/png/00-splash.png): white horizontal lockup, centred on Ultramarine
    inner=f'''<div style="position:absolute;inset:0;background:{BLUE}"></div>{statusbar('#fff',w)}
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{lk('horizontal',WHITE,WHITE,width=int(w*.6))}</div>
<div style="position:absolute;left:50%;bottom:8px;width:{w*.36}px;margin-left:-{w*.18}px;height:5px;border-radius:3px;background:rgba(255,255,255,.75)"></div>'''
    return phone(inner,w)
def bag():
    b=scenes.bag('axle')
    b=re.sub(r'<svg x=.*?</svg>','',b,flags=re.S)
    x0,y0,fw=195,300,360
    s=lk('stacked',WHITE,WHITE,width=210)
    m=re.search(r'height="([\d.]+)"',s); h=float(m.group(1))
    s=s.replace('<svg ',f'<svg x="{x0+fw/2-105}" y="{y0+70}" ',1)
    return b.replace('<path d="M{0} {1} L{0} {2}"'.format(x0+fw,y0,y0+420), s+'<path d="M{0} {1} L{0} {2}"'.format(x0+fw,y0,y0+420))
def scene(title, body, bg=MIST):
    return f'''<div style="width:1200px;height:1200px;background:{bg};display:flex;align-items:center;justify-content:center;position:relative">
<div style="position:absolute;left:64px;top:56px;font:600 13px AR;letter-spacing:.14em;text-transform:uppercase;color:{INK};opacity:.6">Haxel · {title}</div>{body}</div>'''
def run():
    os.makedirs(f'{K}/mockups',exist_ok=True)
    shot('f-home',scene('Home screen',R2.home2(FINAL,400)),1200,1200,f'{K}/mockups/haxel-mockup-home-screen.png')
    shot('f-splash',scene('Splash screen',splash(400)),1200,1200,f'{K}/mockups/haxel-mockup-splash-screen.png')
    bgb=f'linear-gradient(180deg,{MIST} 0%,{MIST} 66%,{shade(MIST,-.06)} 66%,{shade(MIST,-.03)} 100%)'
    shot('f-bag',f'''<div style="width:1200px;height:1200px;background:{bgb};display:flex;align-items:center;justify-content:center;position:relative">
<div style="position:absolute;left:64px;top:56px;font:600 13px AR;letter-spacing:.14em;text-transform:uppercase;color:{INK};opacity:.6">Haxel · Rider delivery bag</div><div style="margin-top:40px">{bag()}</div></div>''',1200,1200,f'{K}/mockups/haxel-mockup-delivery-bag.png')
if __name__=='__main__': run(); print('ok')
