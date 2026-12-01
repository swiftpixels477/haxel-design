import sys, os, re, io, base64; sys.path.insert(0,'/workspace/haxel-brand/subbrands/src')
from icons_sb import *
import cairosvg
from PIL import Image
from scenes import gicon, GLYPHS, shade
O=OUTD
VARS={ # key: (descriptor, icon colour on light, icon colour on dark, status)
 'customer':(None,BLUE,WHITE,'master'),
 'rider':('RIDER',SPARK,SPARK,'recommended'),
 'rides':('RIDES',SPARK,SPARK,'fleet name (gear)'),
 'vendor':('VENDOR',BLUE,WHITE,'recommended'),
 'partner':('PARTNER',BLUE,WHITE,'alternative'),
 'kitchen':('KITCHEN',BLUE,WHITE,'alternative'),
 'admin':('ADMIN',BLUE,WHITE,'optional'),
}
def P(*a):
    p=os.path.join(O,*a); os.makedirs(os.path.dirname(p),exist_ok=True); return p
def parts(k,form): t=VARS[k][0]; return inline(t) if form=='horizontal' else stacked_d(t)
def LK(k,form,mode,**kw):
    t,il,idk,_=VARS[k]
    c={'colour':(il,INK),'on-dark':(idk,WHITE),'ink':(INK,INK),'white':(WHITE,WHITE)}[mode]
    return svg3(parts(k,form),c[0],c[1],**kw)
def export_lockups():
    for k in VARS:
        if k=='customer': continue
        for form in ('horizontal','stacked'):
            for mode in ('colour','on-dark','ink','white'):
                n=f'haxel-{k}-{form}-{mode}'
                s=LK(k,form,mode,**({'height':160} if form=='horizontal' else {'width':360}))
                open(P('lockups',k,'svg',n+'.svg'),'w').write(s)
                cairosvg.svg2png(bytestring=s.encode(),write_to=P('lockups',k,'png',n+'-2400px.png'),output_width=2400)
                if form=='horizontal': cairosvg.svg2png(bytestring=s.encode(),write_to=P('lockups',k,'png',n+'-h48@2x.png'),output_height=96)
                else: cairosvg.svg2png(bytestring=s.encode(),write_to=P('lockups',k,'png',n+'-w160@2x.png'),output_width=320)
SIZES=[1024,512,180,167,152,120,87,80,76,60,58,48,40,32,29,20,16]
def pngb(svg,px):
    d=cairosvg.svg2png(bytestring=svg.encode(),output_width=px,output_height=px); return Image.open(io.BytesIO(d)).convert('RGB')
def export_icons():
    for k in ('customer','rider','vendor','admin'):
        open(P('app-icons',k,f'haxel-{k}-app-icon.svg'),'w').write(tileA(k))
        for s in SIZES: pngb(tileA(k,small=s<=29),s).save(P('app-icons',k,f'haxel-{k}-app-icon-{s}.png'),optimize=True)
    for k in ('rider','vendor','admin'):
        for s in (1024,48,16): pngb(tileB(k,small=s<=29),s).save(P('exploration','direction-b-icons',f'haxel-{k}-direction-b-{s}.png'))
        open(P('exploration','direction-b-icons',f'haxel-{k}-direction-b.svg'),'w').write(tileB(k))
# ---------- mockups ----------
def tile_html(svg,s,r=.225): return f'<div style="width:{s}px;height:{s}px;border-radius:{s*r}px;overflow:hidden;flex:none;box-shadow:0 8px 20px -6px rgba(0,0,0,.35)">{svg.replace(chr(34)+"1000"+chr(34),chr(34)+str(s)+chr(34),2)}</div>'
def splash(bg,inner_svg,w=400,fg='#fff'):
    inner=f'''<div style="position:absolute;inset:0;background:{bg}"></div>{statusbar(fg,w)}
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding-bottom:{w*.06}px">{inner_svg}</div>
<div style="position:absolute;left:50%;bottom:8px;width:{w*.36}px;margin-left:-{w*.18}px;height:5px;border-radius:3px;background:{fg};opacity:.7"></div>'''
    return phone(inner,w)
def scene(title,body,bg=MIST,dark=False):
    return f'''<div style="width:1200px;height:1200px;background:{bg};display:flex;align-items:center;justify-content:center;position:relative">
<div style="position:absolute;left:64px;top:56px;font:600 13px ARV;letter-spacing:.14em;text-transform:uppercase;color:{WHITE if dark else INK};opacity:.6">{title}</div>{body}</div>'''
def rider_box():
    pal=scenes.PAL['ultramarine']; old=pal['primary']; pal['primary']=INK
    try: b=scenes.bag('axle')
    finally: pal['primary']=old
    b=re.sub(r'<svg x=.*?</svg>','',b,flags=re.S)
    b=b.replace('fill="#D9DCE6"',f'fill="{SPARK}"').replace('fill="#AEB3C2"',f'fill="{shade(SPARK,-.3)}"')
    x0,y0,fw=195,300,360
    s=svg3(stacked_d('RIDES'),SPARK,WHITE,width=220).replace('<svg ',f'<svg x="{x0+fw/2-110}" y="{y0+70}" ',1)
    tag=f'<text x="{x0+fw/2}" y="{y0+322}" text-anchor="middle" font-family="ARV" font-weight="600" font-size="15" letter-spacing="2.4" fill="#fff" fill-opacity=".8">OUR OWN RIDERS · ACCRA</text>'
    return b.replace(f'<path d="M{x0+fw} {y0} L{x0+fw} {y0+420}"', s+tag+f'<path d="M{x0+fw} {y0} L{x0+fw} {y0+420}"')
def window_sticker():
    W,H=900,900
    st=svg3(stacked_d('VENDOR'),WHITE,WHITE,width=190)
    m=re.search(r'height="([\d.]+)"',st); sh=float(m.group(1))
    cx,cy,R=450,420,175
    st=st.replace('<svg ',f'<svg x="{cx-95}" y="{cy-sh/2-6}" ',1)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a3350"/><stop offset=".55" stop-color="#1a2038"/><stop offset="1" stop-color="#262c46"/></linearGradient>
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".10"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="warm" cx=".3" cy=".75" r=".6"><stop offset="0" stop-color="#FFB37A" stop-opacity=".22"/><stop offset="1" stop-color="#FFB37A" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="#E9E2D6"/>
<rect x="110" y="70" width="680" height="790" rx="10" fill="#3B3A3F"/>
<rect x="132" y="92" width="636" height="768" rx="4" fill="url(#gl)"/>
<rect x="132" y="92" width="636" height="768" rx="4" fill="url(#warm)"/>
<polygon points="300,92 420,92 230,860 110,860" fill="url(#sh)" opacity=".9"/>
<polygon points="520,92 560,92 370,860 330,860" fill="url(#sh)" opacity=".6"/>
<rect x="700" y="420" width="16" height="150" rx="8" fill="#B9B7BD"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="{BLUE}"/>
<circle cx="{cx}" cy="{cy}" r="{R-14}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2" stroke-dasharray="4 7"/>
<text x="{cx}" y="{cy-124}" text-anchor="middle" font-family="ARV" font-weight="700" font-size="15" letter-spacing="3" fill="#fff">OFFICIAL</text>
{st}
<text x="{cx}" y="{cy+118}" text-anchor="middle" font-family="ARV" font-weight="600" font-size="15" letter-spacing="1" fill="#fff" fill-opacity=".9">Order us on the Haxel app</text>
<rect x="330" y="690" width="240" height="52" rx="10" fill="#fff" fill-opacity=".92"/>
<text x="450" y="722" text-anchor="middle" font-family="ARV" font-weight="700" font-size="17" fill="{INK}" letter-spacing="1.5">OPEN · 8AM – 10PM</text>
<rect x="0" y="860" width="{W}" height="40" fill="#CFC6B8"/>
</svg>'''
def mockups():
    shot('sb-rider-splash',scene('Haxel Rider · app splash',splash(INK,svg3(stacked_d('RIDER'),SPARK,WHITE,width=170))),1200,1200,P('mockups','haxel-rider-app-splash.png'))
    shot('sb-vendor-splash',scene('Haxel Vendor · app splash',splash(MIST,svg3(stacked_d('VENDOR'),BLUE,INK,width=170),fg=INK),bg='#DCE0F5'),1200,1200,P('mockups','haxel-vendor-app-splash.png'))
    bgb=f'linear-gradient(180deg,#E6E8F1 0%,#E6E8F1 66%,#D6D9E4 66%,#DEE1EA 100%)'
    shot('sb-box',f'''<div style="width:1200px;height:1200px;background:{bgb};display:flex;align-items:center;justify-content:center;position:relative">
<div style="position:absolute;left:64px;top:56px;font:600 13px ARV;letter-spacing:.14em;text-transform:uppercase;color:{INK};opacity:.6">Haxel Rides · fleet delivery box</div><div style="margin-top:40px">{rider_box()}</div></div>''',1200,1200,P('mockups','haxel-rides-delivery-box.png'))
    shot('sb-window',scene('Haxel Vendor · window sticker',window_sticker(),bg='#E9E2D6'),1200,1200,P('mockups','haxel-vendor-window-sticker.png'))
if __name__=='__main__':
    a=sys.argv[1:] or ['lockups','icons','mockups']
    if 'lockups' in a: export_lockups()
    if 'icons' in a: export_icons()
    if 'mockups' in a: mockups()
    print('ok')
