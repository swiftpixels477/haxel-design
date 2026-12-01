import sys; sys.path.insert(0,'/workspace/haxel-brand/subbrands/src')
from build import *
CARD='background:#fff;border-radius:20px;box-shadow:inset 0 0 0 1px rgba(11,16,48,.08)'
def lab(t,o=.55): return f'<div style="font:600 10.5px ARV;letter-spacing:.14em;text-transform:uppercase;opacity:{o};margin-bottom:10px">{t}</div>'
def h(t,s=21): return f'<div style="font:600 {s}px UBV;letter-spacing:-.02em;margin-bottom:14px">{t}</div>'
def chip(c,n): return f'<span style="display:inline-flex;align-items:center;gap:6px;font:600 11.5px ARV;margin-right:10px"><i style="width:14px;height:14px;border-radius:4px;background:{c};box-shadow:inset 0 0 0 1px rgba(11,16,48,.15)"></i>{n}</span>'
def badge(t,c=SPARK): return f'<span style="background:{c};color:#fff;font:700 10px ARV;letter-spacing:.12em;text-transform:uppercase;padding:5px 10px;border-radius:99px;white-space:nowrap">{t}</span>'
def home(wall,dark,w=330,fn=tileA):
    s=52; apps=[('customer','Haxel'),('Camera',None),('Photos',None),('rider','Haxel Rider'),('Maps',None),('vendor','Haxel Vendor'),('Clock',None),('Weather',None),('Notes',None),('Wallet',None),('Messages',None),('Calendar',None)]
    cells=''
    for a,lab_ in apps:
        if lab_: cells+=f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:{s+16}px">{tile_html(fn(a),s)}<span style="font:600 10.5px ARV;color:#fff;white-space:nowrap;text-shadow:0 1px 2px rgba(0,0,0,.35)">{lab_}</span></div>'
        else: cells+=gicon(a,s,'#fff')
    dock=''.join(f'<div style="width:{s}px;height:{s}px;border-radius:{s*.225}px;background:rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center"><svg width="{s*.56}" height="{s*.56}" viewBox="0 0 32 32" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[k]}</svg></div>' for k in ['Phone','Browser','Messages','Music'])
    inner=f'''<div style="position:absolute;inset:0;background:{wall}"></div>{statusbar('#fff',w)}
<div style="position:absolute;top:{w*.2}px;left:{w*.05}px;right:{w*.05}px;display:grid;grid-template-columns:repeat(4,1fr);row-gap:20px;justify-items:center">{cells}</div>
<div style="position:absolute;left:{w*.04}px;right:{w*.04}px;bottom:{w*.05}px;height:{s+22}px;border-radius:{w*.1}px;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:space-around;padding:0 8px">{dock}</div>'''
    return phone(inner,w)
WALL_L='linear-gradient(160deg,#E59A7A 0%,#B98BB8 45%,#7F8FD6 100%)'
WALL_D='radial-gradient(90% 60% at 80% 10%,#2a2f55 0%,transparent 60%),linear-gradient(180deg,#14161f 0%,#07080d 100%)'
def smalls(fn, bg):
    return f'<div style="display:flex;gap:22px;align-items:flex-end;padding:16px 18px;border-radius:14px;background:{bg}">'+''.join(
        '<div style="display:flex;gap:9px;align-items:flex-end">'+''.join(f'<div style="width:{s}px;height:{s}px;border-radius:{s*.225}px;overflow:hidden"><img src="{b64png(fn(k,small=s<=29),s)}" style="width:{s}px;height:{s}px;display:block"></div>' for s in (48,32,24,16))+'</div>' for k in ('customer','rider','vendor','admin'))+'</div>'
def b64png(svg,s):
    d=cairosvg.svg2png(bytestring=svg.encode(),output_width=s*2,output_height=s*2); return 'data:image/png;base64,'+base64.b64encode(d).decode()
FAM=[('customer','Customer','Haxel','App Store: “Haxel”',[(BLUE,'Ultramarine tile'),(WHITE,'White icon')],'Order food, parcels, errands'),
     ('rider','Rider','Haxel Rider','App: “Haxel Rider” · fleet on gear: “Haxel Rides”',[(INK,'Ink tile'),(SPARK,'Spark icon')],'The Haxel Rides fleet app'),
     ('vendor','Vendor','Haxel Vendor','App: “Haxel Vendor”',[(MIST,'Mist tile'),(BLUE,'Ultramarine icon')],'Restaurants, kitchens, shops'),
     ('admin','Admin · optional','Haxel Admin','Web only (favicon, sign-in)',[(WHITE,'White tile'),(INK,'Ink icon')],'Super-admin web platform')]
def overview():
    cols=''
    for k,role,name,store,ch,line in FAM:
        vk=k if k!='customer' else 'customer'
        rec=badge('Approved') if k in ('rider','vendor') else (badge('Optional',INK) if k=='admin' else badge('Master',BLUE))
        lockL=LK(vk,'horizontal','colour',height=24); lockD=LK(vk,'horizontal','on-dark',height=24)
        stk=LK(vk,'stacked','colour',width=118)
        cols+=f'''<div style="{CARD};padding:22px;display:flex;flex-direction:column;gap:16px;min-width:0">
<div style="display:flex;gap:16px;align-items:center">{tile_html(tileA(k),84)}<div><div style="font:600 10.5px ARV;letter-spacing:.14em;text-transform:uppercase;opacity:.55">{role}</div><div style="font:600 20px UBV;letter-spacing:-.02em;margin:5px 0 7px">{name}</div>{rec}</div></div>
<div style="font:500 12.5px/1.45 ARV;opacity:.7">{line}<br>{store}</div><div>{''.join(chip(c,n) for c,n in ch)}</div>
<div style="height:100px;border-radius:14px;box-shadow:inset 0 0 0 1px rgba(11,16,48,.08);display:flex;align-items:center;justify-content:center">{lockL}</div>
<div style="height:100px;border-radius:14px;background:{INK};display:flex;align-items:center;justify-content:center">{lockD}</div>
<div style="height:170px;border-radius:14px;background:#F4F5F9;display:flex;align-items:center;justify-content:center">{stk}</div></div>'''
    comp=[('Bolt','#34D186'),('Glovo','#FFC244'),('Glovo','#00A082'),('Yango','#F50101'),('Yango','#FFD184'),('Chowdeck','#0C513F'),('Chowdeck','#FFC501')]
    compchips=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px"><i style="width:38px;height:38px;border-radius:9px;background:{c}"></i><span style="font:600 10.5px ARV;opacity:.7">{n}</span></div>' for n,c in comp)
    ourchips=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px"><i style="width:38px;height:38px;border-radius:9px;background:{c};box-shadow:inset 0 0 0 1px rgba(11,16,48,.15)"></i><span style="font:600 10.5px ARV;opacity:.7">{n}</span></div>' for n,c in [('Ultramarine',BLUE),('Ink',INK),('Mist',MIST),('Spark*',SPARK)])
    H=1590
    html=f'''<div style="width:1600px;height:{H}px;background:#F4F5F9;padding:46px 50px;box-sizing:border-box;color:{INK};display:flex;flex-direction:column;gap:22px">
<div style="display:flex;justify-content:space-between;align-items:flex-end"><div>{lab('Haxel · Sub-brand system v1.0 · Approved: Direction A')}<div style="font:600 40px UBV;letter-spacing:-.02em">One Haxel, three apps</div></div>
<div style="max-width:610px;text-align:right;font:500 14.5px/1.55 ARV;opacity:.78">The Axle icon and the HAXEL wordmark never change. Each app gets a descriptor in Syncopate Regular and its own tile colour. Together they make a luminance ladder (bright blue, dark ink, light mist), so the icons stay apart at 16 px and in greyscale.</div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px">{cols}</div>
<div style="display:grid;grid-template-columns:auto 1fr;gap:18px">
<div style="{CARD};padding:22px 26px">{h('Side by side on a phone')}<div style="display:flex;gap:24px">{home(WALL_L,False,300)}{home(WALL_D,True,300)}</div></div>
<div style="display:flex;flex-direction:column;gap:18px;min-width:0">
<div style="{CARD};padding:22px 26px">{h('Small sizes · 48, 32, 24, 16 px')}{smalls(tileA,'#fff;box-shadow:inset 0 0 0 1px rgba(11,16,48,.08)')}<div style="height:12px"></div>{smalls(tileA,'#101320')}
<div style="font:500 12.5px/1.5 ARV;opacity:.7;margin-top:12px">From 29 px down, the small Axle (wider slots, no hub hole) is used. The colour pairs stay apart even at 16 px.</div></div>
<div style="{CARD};padding:22px 26px">{h('Competitor colour check')}<div style="display:flex;gap:30px;align-items:flex-start"><div><div style="font:600 10.5px ARV;letter-spacing:.12em;text-transform:uppercase;opacity:.5;margin-bottom:10px">Competitors</div><div style="display:flex;gap:12px">{compchips}</div></div><div><div style="font:600 10.5px ARV;letter-spacing:.12em;text-transform:uppercase;opacity:.5;margin-bottom:10px">Haxel family</div><div style="display:flex;gap:12px">{ourchips}</div></div></div>
<div style="font:500 12.5px/1.5 ARV;opacity:.75;margin-top:14px">No green or yellow anywhere, and no full red or orange tile. *Spark is close to Chowdeck’s secondary orange (ΔE ≈ 11) and near Yango red (ΔE ≈ 29), so it appears only as the rider icon on Ink, never as a full tile.</div></div>
<div style="background:{INK};color:#fff;border-radius:20px;padding:22px 26px;flex:1">
<div style="font:600 11px ARV;letter-spacing:.14em;text-transform:uppercase;opacity:.6;margin-bottom:10px">Rules</div>
<ul style="margin:0;padding-left:18px;font:500 13.5px/1.6 ARV">
<li>Descriptor: Syncopate Regular, all caps, tracking 0, at the HAXEL cap height. The gap is 2.5X, where X is the hub-hole diameter. Stacked: the descriptor is 45% of the HAXEL cap, justified to the HAXEL width, 0.6X below it.</li>
<li>The descriptor is always the same colour as HAXEL. Only the rider icon changes colour (Spark), as a nod to high-vis gear.</li>
<li>Tiles: customer is Ultramarine with a white icon, rider is Ink with a Spark icon, vendor is Mist with an Ultramarine icon, and admin (web) is white with an Ink icon.</li>
<li>Clear space, minimum sizes and do’s and don’ts follow the master brand guide.</li></ul></div></div></div></div>'''
    return shot('sb-overview',html,1600,H,P('HAXEL-Sub-Brands-overview.png'))
def directions():
    def col(name,fn,verdict,pros,cons,rec):
        icons=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{tile_html(fn(k),96)}<span style="font:600 11.5px ARV;opacity:.7">{n}</span></div>' for k,n in [('customer','Customer'),('rider','Rider'),('vendor','Vendor'),('admin','Admin')])
        return f'''<div style="{CARD};padding:26px;display:flex;flex-direction:column;gap:18px;{'box-shadow:inset 0 0 0 2px '+SPARK if rec else ''}">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="font:600 24px UBV;letter-spacing:-.02em">{name}</div>{badge('Recommended') if rec else badge('Explored',INK)}</div>
<div style="font:500 13.5px/1.5 ARV;opacity:.75">{verdict}</div>
<div style="display:flex;justify-content:space-between">{icons}</div>
{smalls(fn,'#fff;box-shadow:inset 0 0 0 1px rgba(11,16,48,.08)')}{smalls(fn,'#101320')}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;font:500 13px/1.5 ARV">
<div><div style="font:700 12px ARV;color:#12A150;margin-bottom:6px">STRENGTHS</div><ul style="margin:0;padding-left:16px">{''.join(f'<li>{x}</li>' for x in pros)}</ul></div>
<div><div style="font:700 12px ARV;color:#E5484D;margin-bottom:6px">WATCH-OUTS</div><ul style="margin:0;padding-left:16px">{''.join(f'<li>{x}</li>' for x in cons)}</ul></div></div></div>'''
    A=col('A · Descriptor + colour-coded tiles',tileA,'The master Axle icon is untouched. Each app is named by a descriptor in the lockup and identified by its tile colour.',
          ['The icon stays one asset, so it’s instantly Haxel','Clear at 16 px: the luminance ladder works even in greyscale','Scales to Admin or any future app with one more colour','No full orange tile, so no clash with Yango or Chowdeck'],
          ['The Ink rider tile is quiet on dark wallpapers (the Spark icon carries it)','The Mist vendor tile is soft on very light wallpapers'],True)
    B=col('B · Icon modifiers + colour swaps',tileB,'The Axle gets a small cue: a speed trail for Rider, a shop awning for Vendor and dashboard corners for Admin, plus bolder tile colours.',
          ['Very literal: rider, shop and admin read at large sizes','The orange rider tile is the loudest icon on the screen'],
          ['The cues turn to noise at 16 to 24 px, and the disc shrinks','Three versions of the icon dilute the master mark','A full Spark tile sits close to Yango red and Chowdeck orange','Every new app needs a new glyph'],False)
    H=900
    html=f'''<div style="width:1600px;height:{H}px;background:#F4F5F9;padding:46px 50px;box-sizing:border-box;color:{INK};display:flex;flex-direction:column;gap:22px">
<div>{lab('Haxel · Sub-brand system · Two directions')}<div style="font:600 40px UBV;letter-spacing:-.02em">A keeps the icon whole. B bends it.</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{A}{B}</div>
<div style="background:{INK};color:#fff;border-radius:20px;padding:20px 26px;font:500 15px/1.55 ARV"><b>Recommendation: Direction A.</b> It protects the one asset that has to build recognition, the Axle icon, and it still separates the three apps clearly side by side and at 16 px. If the rider icon needs to shout more in the store, B’s speed trail could appear later as an in-app illustration, but not in the icon.</div></div>'''
    return shot('sb-directions',html,1600,H,P('HAXEL-Sub-Brands-directions.png'))
def naming():
    rows=[('Rider app','rider','HAXEL RIDER','Recommended · app',SPARK,'Names the person and the tool, like Uber Driver, Bolt Driver or Glovo Couriers. It’s clear in the Play Store and on rider IDs.'),
          ('Rider fleet','rides','HAXEL RIDES','Fleet name · on gear',INK,'Good as the public name of the fleet on boxes and jackets. Watch-out: the customer app has a “Rides” service tab, so if Haxel offers passenger rides, customers could confuse the fleet with ride-hailing.'),
          ('Vendor app','vendor','HAXEL VENDOR','Recommended',SPARK,'The word Ghanaian merchants already use. It covers restaurants, kitchens, shops and pharmacies across the super-app.'),
          ('Vendor alt.','partner','HAXEL PARTNER','Alternative',INK,'Friendly and common (Glovo Partners), but riders are partners too, so it’s ambiguous inside Haxel.'),
          ('Vendor alt.','kitchen','HAXEL KITCHEN','Alternative',INK,'Warm and food-specific, but it excludes the grocery, parcel and errand vendors of a super-app.'),
          ('Admin (web)','admin','HAXEL ADMIN','Optional',INK,'Internal only. It uses the same descriptor rule and a white or Ink favicon.')]
    tr=''.join(f'''<div style="display:grid;grid-template-columns:220px 520px 1fr;gap:24px;align-items:center;padding:12px 0;border-bottom:1px solid rgba(11,16,48,.08)">
<div><div style="font:700 13px ARV">{r}</div><div style="margin-top:8px">{badge(v,c)}</div></div>
<div style="height:64px;display:flex;align-items:center">{LK(k,'horizontal','colour',height=36)}</div>
<div style="font:500 13.5px/1.5 ARV;opacity:.8">{why}</div></div>''' for r,k,n,v,c,why in rows)
    H=840
    html=f'''<div style="width:1600px;height:{H}px;background:#F4F5F9;padding:46px 50px;box-sizing:border-box;color:{INK};display:flex;flex-direction:column;gap:20px">
<div>{lab('Haxel · Sub-brand system · Naming')}<div style="font:600 40px UBV;letter-spacing:-.02em">What each app is called</div></div>
<div style="{CARD};padding:8px 28px">{tr}</div>
<div style="background:{INK};color:#fff;border-radius:20px;padding:20px 26px;font:500 15px/1.55 ARV"><b>Suggested:</b> <b>Haxel Rider</b> for the rider app, with <b>Haxel Rides</b> kept as the fleet name on boxes and jackets, and <b>Haxel Vendor</b> for the merchant app. Lockups for every alternative are in /lockups.</div></div>'''
    return shot('sb-naming',html,1600,H,P('HAXEL-Sub-Brands-naming.png'))
if __name__=='__main__':
    a=sys.argv[1:] or ['overview','directions','naming']
    for f in a: globals()[f]()
    print('ok')
