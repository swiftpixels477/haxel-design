"""Brand guide v1.2: page 1 = master essentials (unchanged), page 2 = Sub-brands. Re-exports PDF (2 pages) + PNGs."""
import sys; sys.path.insert(0,'/workspace/haxel-brand/subbrands/src'); sys.path.insert(0,'/workspace/haxel-brand/final/src')
from boards import *            # sb geometry, LK, tileA, tile_html, b64png, badge, chip
import guide as G
import re as _re
from guide import h2, dd
CARD=G.CARD
def ann_h():
    """horizontal descriptor lockup with construction marks"""
    p=inline('RIDER'); l,t,r,b=bounds(union(*[q for _,q in p]))
    wl,wt,wr,wb=bounds(p[1][1]); dl,dt,dr,db=bounds(p[2][1])
    m=160; vb=(l-m,t-330,r-l+2*m,b-t+560)
    g=''.join(f'<path d="{svgd(q)}" fill="{ {"icon":SPARK,"word":INK,"desc":INK}[ro]}"/>' for ro,q in p)
    S=f'stroke="{BLUE}" stroke-width="10"'
    # cap lines
    for y in (wt,wb): g+=f'<line x1="{wl-40}" x2="{dr+40}" y1="{y}" y2="{y}" {S} stroke-dasharray="30 22" stroke-opacity=".55"/>'
    # gap 2.5X
    y=wt-120; g+=f'<line x1="{wr}" x2="{dl}" y1="{y}" y2="{y}" {S}/><line x1="{wr}" x2="{wr}" y1="{y-40}" y2="{wt-10}" {S}/><line x1="{dl}" x2="{dl}" y1="{y-40}" y2="{wt-10}" {S}/>'
    g+=f'<text x="{(wr+dl)/2}" y="{y-70}" text-anchor="middle" font-family="ARV" font-weight="700" font-size="200" fill="{BLUE}">2.5X</text>'
    for i in range(3):  # X circles in the gap (2.5 of them)
        cx=wr+X/2+i*X; rr=X/2
        if i<2: g+=f'<circle cx="{cx}" cy="{(wt+wb)/2}" r="{rr}" fill="{BLUE}" fill-opacity=".14" stroke="{BLUE}" stroke-width="6"/>'
        else: g+=f'<path d="M{cx-rr} {(wt+wb)/2} a{rr} {rr} 0 0 1 {rr} {-rr} v{2*rr} a{rr} {rr} 0 0 1 {-rr} {-rr}z" fill="{BLUE}" fill-opacity=".14" stroke="{BLUE}" stroke-width="6"/>'
    g+=f'<text x="{dr+120}" y="{(wt+wb)/2+68}" font-family="ARV" font-weight="700" font-size="190" fill="{BLUE}">cap = HAXEL cap</text>'
    g+=f'<text x="{(dl+dr)/2}" y="{b+330}" text-anchor="middle" font-family="ARV" font-weight="600" font-size="170" fill="{INK}" fill-opacity=".6">Syncopate Regular · caps · tracking 0</text>'
    g+=f'<text x="{(wl+wr)/2}" y="{b+330}" text-anchor="middle" font-family="ARV" font-weight="600" font-size="170" fill="{INK}" fill-opacity=".6">Master lockup, unchanged</text>'
    vb=(l-m,t-420,dr+1900-(l-m),b-t+820)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" width="100%">{g}</svg>'
def ann_s():
    p=stacked_d('RIDER'); l,t,r,b=bounds(union(*[q for _,q in p]))
    wl,wt,wr,wb=bounds(p[1][1]); dl,dt,dr,db=bounds(p[2][1])
    g=''.join(f'<path d="{svgd(q)}" fill="{ {"icon":SPARK,"word":INK,"desc":INK}[ro]}"/>' for ro,q in p)
    S=f'stroke="{BLUE}" stroke-width="7"'
    for x in (wl,wr): g+=f'<line x1="{x}" x2="{x}" y1="{wt-30}" y2="{db+90}" {S} stroke-dasharray="22 16" stroke-opacity=".55"/>'
    y=db+150; g+=f'<line x1="{wl}" x2="{wr}" y1="{y}" y2="{y}" {S}/><text x="{(wl+wr)/2}" y="{y+160}" text-anchor="middle" font-family="ARV" font-weight="700" font-size="120" fill="{BLUE}">width = HAXEL width</text>'
    g+=f'<text x="{wr+60}" y="{(wb+dt)/2+20}" font-family="ARV" font-weight="700" font-size="120" fill="{BLUE}">0.6X</text><line x1="{wr+20}" x2="{wr+50}" y1="{wb}" y2="{wb}" {S}/><line x1="{wr+20}" x2="{wr+50}" y1="{dt}" y2="{dt}" {S}/>'
    g+=f'<text x="{wr+60}" y="{(dt+db)/2+150}" font-family="ARV" font-weight="700" font-size="120" fill="{BLUE}">cap 45%</text>'
    vb=(l-60,t-40,r-l+900,b-t+420)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" width="100%">{g}</svg>'
def tiny(k,s):
    return f'<div style="width:{s}px;height:{s}px;border-radius:{s*.225}px;overflow:hidden;flex:none;{"box-shadow:inset 0 0 0 1px rgba(11,16,48,.12);" if k=="admin" else ""}"><img src="{b64png(tileA(k,small=s<=29),s)}" style="width:{s}px;height:{s}px;display:block"></div>'
FAMG=[('customer','Customer app','Haxel','Master',BLUE,'Order food, send parcels, run errands, book rides.'),
      ('rider','Rider app','Haxel Rider','Approved',SPARK,'For the Haxel Rides fleet. On gear and boxes the fleet name is HAXEL RIDES.'),
      ('vendor','Merchant app','Haxel Vendor','Approved',SPARK,'Restaurants, partner kitchens, shops and pharmacies.'),
      ('admin','Super-admin web','Haxel Admin','Web only',INK,'Internal platform. Favicons and PWA icons only, no store icon.')]
def family():
    out=''
    for k,role,name,st,bc,line in FAMG:
        L=lk('horizontal',BLUE,INK,height=30) if k=='customer' else LK(k,'horizontal','colour',height=24)
        Dk=lk('horizontal',WHITE,WHITE,height=30) if k=='customer' else LK(k,'horizontal','on-dark',height=24)
        out+=f'''<div style="{CARD};padding:20px;display:flex;flex-direction:column;gap:14px;min-width:0">
<div style="display:flex;gap:16px;align-items:center">{tile_html(tileA(k,shape='square'),76)}<div><div style="font:600 10.5px ARV;letter-spacing:.14em;text-transform:uppercase;opacity:.55">{role}</div><div style="font:600 19px UBV;letter-spacing:-.02em;margin:5px 0 7px">{name}</div>{badge(st,bc)}</div></div>
<div style="font:500 12.5px/1.45 ARV;opacity:.72;min-height:36px">{line}</div>
<div style="height:78px;border-radius:12px;box-shadow:inset 0 0 0 1px rgba(11,16,48,.08);display:flex;align-items:center;justify-content:center">{L}</div>
<div style="height:78px;border-radius:12px;background:{INK};display:flex;align-items:center;justify-content:center">{Dk}</div></div>'''
    return out
TILES=[('customer','Haxel','Ultramarine #2B3BFF','White #FFFFFF'),('rider','Haxel Rider','Ink #0B1030','Spark #FF6A3D'),('vendor','Haxel Vendor','Mist #EDEFFF','Ultramarine #2B3BFF'),('admin','Haxel Admin','White #FFFFFF + Ink 14% edge','Ink #0B1030')]
def tiles():
    tr=''.join(f'<tr style="border-top:1px solid rgba(11,16,48,.08)"><td style="padding:10px 8px"><div style="display:flex;gap:8px;align-items:flex-end">{tiny(k,40)}{tiny(k,24)}{tiny(k,16)}</div></td><td style="padding:10px 8px;font-weight:700;white-space:nowrap">{n}</td><td style="padding:10px 8px">{a}</td><td style="padding:10px 8px">{b}</td></tr>' for k,n,a,b in TILES)
    return f'''<table style="width:100%;border-collapse:collapse;font:500 13px/1.35 ARV"><tr style="font:700 10.5px ARV;letter-spacing:.1em;text-transform:uppercase;opacity:.55"><td style="padding:0 8px 6px">40 · 24 · 16 px</td><td style="padding:0 8px 6px">App</td><td style="padding:0 8px 6px">Tile</td><td style="padding:0 8px 6px">Axle icon</td></tr>{tr}</table>
<div style="font:500 12.5px/1.5 ARV;opacity:.72;margin-top:12px">Same Axle, same size on every tile (the disc is 57% of the tile); from 29 px down use the small Axle. The tiles form a luminance ladder (bright, dark, light) so the apps stay apart side by side, at 16 px and in greyscale. No green, yellow or red anywhere in the family: those belong to Bolt, Glovo, Yango and Chowdeck.</div>'''
def spark():
    jacket=f'<div style="background:{INK};border-radius:12px;height:150px;display:flex;align-items:center;justify-content:center">{LK("rides","stacked","on-dark",width=120)}</div>'
    return f'''<div style="display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:center">
<div style="display:flex;gap:12px;align-items:center">{tile_html(tileA('rider'),96)}<div style="width:170px">{jacket}</div></div>
<div style="font:500 13.5px/1.55 ARV;opacity:.88">The master rule is that <b>Spark is never in the logo</b>. The rider family is the <b>one exception</b>: the Axle turns Spark, like high-vis rider gear, in the Haxel Rider app icon and in the HAXEL RIDER and HAXEL RIDES lockups.<br><br>
<b>Only the icon</b> turns Spark. HAXEL and the descriptor stay Ink or white. Spark sits on Ink, white or Mist, <b>never as a full tile or background</b>, because a full orange tile drifts toward Chowdeck’s orange and Yango red. Customer, Vendor and Admin never use Spark in the logo.</div></div>'''
NAMES=[('Haxel','Customer app','App stores, marketing, everything customer-facing','HAXEL (master)'),
       ('Haxel Rider','Rider app','App stores, rider onboarding, rider ID cards','HAXEL RIDER'),
       ('Haxel Rides','The delivery fleet','Delivery boxes, jackets, helmets, vehicles, customer tracking (“Your Haxel Rides rider”)','HAXEL RIDES'),
       ('Haxel Vendor','Merchant app','App stores, window stickers, tablets, vendor onboarding','HAXEL VENDOR'),
       ('Haxel Admin','Super-admin web','Sign-in page, browser tab, internal docs','HAXEL ADMIN')]
def naming():
    tr=''.join(f'<tr style="border-top:1px solid rgba(11,16,48,.08)"><td style="padding:9px 8px;font-weight:700;white-space:nowrap">{a}</td><td style="padding:9px 8px;white-space:nowrap">{b}</td><td style="padding:9px 8px">{c}</td><td style="padding:9px 8px;white-space:nowrap;font:600 11px ARV;letter-spacing:.08em">{d}</td></tr>' for a,b,c,d in NAMES)
    return f'''<table style="width:100%;border-collapse:collapse;font:500 13px/1.35 ARV"><tr style="font:700 10.5px ARV;letter-spacing:.1em;text-transform:uppercase;opacity:.55"><td style="padding:0 8px 6px">Name</td><td style="padding:0 8px 6px">What it is</td><td style="padding:0 8px 6px">Where</td><td style="padding:0 8px 6px">Lockup</td></tr>{tr}</table>
<div style="font:500 12.5px/1.5 ARV;opacity:.72;margin-top:10px">Write names in title case in text (“Haxel Rider”), never “HAXEL Rider” or “Haxel-Rider”. Rider is the app, Rides is the fleet: don’t swap them. Not used: Haxel Partner (riders are partners too) and Haxel Kitchen (excludes non-food vendors).</div>'''
def mins():
    rows=[('Horizontal descriptor lockup','32 px tall','8 mm tall',LK('rider','horizontal','colour',height=32)),
          ('Stacked descriptor lockup','140 px wide','32 mm wide',LK('vendor','stacked','colour',width=140)),
          ('App icon','29 px iOS<br>48 dp Android','n/a',tiny('rider',29)),
          ('Favicon (tile)','16 px','n/a',f'<div style="display:flex;gap:8px">{tiny("rider",16)}{tiny("vendor",16)}{tiny("admin",16)}</div>'),
          ('Fleet gear (HAXEL RIDES)','n/a','Box ≥ 250 mm wide<br>Jacket ≥ 200 mm wide','')]
    tr=''.join(f'<tr style="border-top:1px solid rgba(11,16,48,.08)"><td style="padding:9px 8px;font-weight:700">{a}</td><td style="padding:9px 8px;white-space:nowrap">{d}</td><td style="padding:9px 8px;white-space:nowrap">{p}</td><td style="padding:9px 8px">{v}</td></tr>' for a,d,p,v in rows)
    return f'''<table style="width:100%;border-collapse:collapse;font:500 13px/1.35 ARV"><tr style="font:700 10.5px ARV;letter-spacing:.1em;text-transform:uppercase;opacity:.55"><td style="padding:0 8px 6px">Asset</td><td style="padding:0 8px 6px">Digital</td><td style="padding:0 8px 6px">Print</td><td style="padding:0 8px 6px">Shown at minimum</td></tr>{tr}</table>
<div style="font:500 12.5px/1.5 ARV;opacity:.72;margin-top:10px">Descriptor lockups need more size than the master lockup (24 px) because Syncopate Regular is light. Below these sizes, use the master lockup or the app icon on its own. Clear space is 2X on every side, as for the master.</div>'''
def donts():
    H=lambda k,m='colour',h=14: LK(k,'horizontal',m,height=h)
    from sb import svg3, inline as _in, desc as _d
    import skia as _s
    # descriptor in Bold: swap the descriptor for a Syncopate Bold setting at the same cap height
    pp=inline('RIDER'); wl,wt,wr,wb=bounds(pp[1][1]); k=CAP/700
    bold=xform(capnorm(setword('RIDER',FF['sync'],track=0),FF['sync']),skia.Matrix.Concat(skia.Matrix.Translate(wr+DGAP,500+CAP/2),skia.Matrix.Scale(k,k)))
    bold_svg=svg3(pp[:2]+[('desc',bold)],SPARK,INK,height=14)
    spark_desc=svg3(inline('RIDER'),SPARK,INK,dcol=SPARK,height=14)
    vend_spark=svg3(inline('VENDOR'),SPARK,INK,height=12)
    sp_tile=f'<div style="width:84px;height:84px;border-radius:19px;overflow:hidden">{tileA("rider").replace(INK,SPARK,1).replace(SPARK,WHITE,1) if False else ""}<svg viewBox="0 0 1000 1000" width="84" height="84"><rect width="1000" height="1000" fill="{SPARK}"/>{disc(WHITE)}</svg></div>'
    noGap=svg3([pp[0],pp[1],('desc',xform(pp[2][1],skia.Matrix.Translate(-(DGAP-0.7*X),0)))],SPARK,INK,height=14)
    archivo=f'<div style="display:flex;align-items:center;gap:7px">{lk("horizontal",SPARK,INK,height=14)}<span style="font:700 13px ARV;color:{INK};letter-spacing:.02em">Rider</span></div>'
    do=[dd(1,H('rider'),'HAXEL RIDER: Spark icon, Ink type'),dd(1,H('vendor','on-dark',12),'Vendor on Ink: white icon and type',INK)]
    dn=[dd(0,spark_desc,'Don’t colour the descriptor'),dd(0,bold_svg,'Don’t set the descriptor in Bold'),dd(0,noGap,'Don’t tighten the 2.5X gap'),
        dd(0,vend_spark,'Don’t use Spark outside the rider family'),dd(0,sp_tile,'Don’t use a full Spark tile'),dd(0,archivo,'Don’t retype the descriptor')]
    do2=[dd(1,LK('rides','stacked','on-dark',width=110),'HAXEL RIDES stacked on fleet gear',INK),dd(1,H('vendor',h=12),'Vendor full colour on Mist',MIST),dd(1,H('admin','ink',13),'Admin in Ink on white')]
    txt_tile=f'<div style="width:84px;height:84px;border-radius:19px;overflow:hidden;position:relative"><svg viewBox="0 0 1000 1000" width="84" height="84"><rect width="1000" height="1000" fill="{INK}"/>{disc(SPARK,scale=0.5,cy=420)}</svg><span style="position:absolute;left:0;right:0;bottom:9px;text-align:center;font:700 10px ARV;letter-spacing:.12em;color:#fff">RIDER</span></div>'
    dn2=[dd(0,txt_tile,'Don’t put words in the app icon')]
    return do+dn+do2+dn2
def page2():
    return f'''<div style="width:1600px;height:2263px;background:#F4F5F9;padding:52px 56px;color:{INK};display:flex;flex-direction:column;gap:24px;box-sizing:border-box">
<div style="display:flex;justify-content:space-between;align-items:flex-end">
<div><div style="font:600 12px ARV;letter-spacing:.16em;text-transform:uppercase;opacity:.55">Swift Node Solutions · Brand guide v1.2 · December 2026 · Page 2</div>
<div style="font:600 42px UBV;letter-spacing:-.02em;margin-top:10px">Sub-brands</div></div>
<div style="max-width:620px;text-align:right;font:500 14.5px/1.55 ARV;opacity:.75">One Haxel, several apps. The Axle icon and the HAXEL wordmark never change. Each app adds a descriptor in Syncopate Regular and gets its own tile colour. Files are in <b>/sub-brands</b>.</div></div>
<div style="{CARD};padding:24px 26px">{h2(7,'The family')}<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px">{family()}</div></div>
<div style="display:grid;grid-template-columns:1.5fr 1fr;gap:20px">
<div style="{CARD};padding:24px 26px">{h2(8,'Descriptor rules')}
<div>{ann_h()}</div>
<div style="display:grid;grid-template-columns:270px 1fr;gap:28px;align-items:center;margin-top:10px"><div>{ann_s()}</div>
<ul style="margin:0;padding-left:18px;font:500 13.5px/1.6 ARV;opacity:.88">
<li><b>Horizontal:</b> descriptor in Syncopate Regular, all caps, tracking 0, at the HAXEL cap height, <b>2.5X</b> after HAXEL (X = hub hole).</li>
<li><b>Stacked:</b> descriptor cap is <b>45%</b> of the HAXEL cap, tracked to exactly the HAXEL width, <b>0.6X</b> below it.</li>
<li><b>Colour:</b> the descriptor is always the same colour as HAXEL.</li>
<li>One descriptor word only, from the approved names. Always use the supplied outlined files.</li></ul></div></div>
<div style="{CARD};padding:24px 26px">{h2(9,'Tile colours')}{tiles()}</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">
<div style="{CARD};padding:24px 26px">{h2(10,'The Spark exception')}{spark()}</div>
<div style="{CARD};padding:24px 26px">{h2(11,'Naming')}{naming()}</div></div>
<div style="display:grid;grid-template-columns:1.15fr 1.3fr;gap:20px;flex:1">
<div style="{CARD};padding:24px 26px">{h2(12,'Minimum sizes')}{mins()}</div>
<div style="{CARD};padding:24px 26px">{h2(13,'Do’s and don’ts')}<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px 16px">{''.join(donts()).replace('height:118px','height:146px')}</div></div></div>
<div style="display:flex;justify-content:space-between;font:500 12px ARV;opacity:.55"><span>Haxel · Sub-brands · Direction A (descriptor + colour-coded tiles)</span><span>The logo artwork belongs to Haxel / Swift Node Solutions</span></div></div>'''
def run():
    out=f'{G.K}/brand-guide'
    p1=G.page().replace('Brand guide v1.1 · December 2026','Brand guide v1.2 · December 2026 · Page 1').replace('Accent only: live and arriving signals. Never in the logo','Accent: live and arriving signals. Not in the master logo; rider icon only (page 2)').replace('Don’t recolour. Spark is never in the logo','Don’t recolour. Spark is for the rider icon only (page 2)')
    p2=page2()
    shot('guide-p1',p1,1600,2263,f'{out}/HAXEL-Brand-Guide.png')
    shot('guide-p2',p2,1600,2263,f'{out}/HAXEL-Brand-Guide-Sub-brands.png')
    G.pdf(p1+'<div style="break-before:page"></div>'+p2,f'{out}/HAXEL-Brand-Guide.pdf',1600,2263)
if __name__=='__main__': run(); print('ok')
