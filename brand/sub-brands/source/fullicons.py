"""Full platform icon sets for the sub-brands, same process and sizes as final-brand-kit/app-icons (icons.py)."""
import sys, os, json, io, shutil; sys.path.insert(0,'/workspace/haxel-brand/final/src')
from logo import *; import cairosvg
from PIL import Image
import icons as I        # main-kit generator: sym_g, SC, SMALL_MAX, DENS, ios spec
SB='/workspace/haxel-brand/deliver/sub-brands/app-icons'
VAR={'rider':dict(name='Haxel Rider',bg=INK,fg=SPARK,edge=None),
     'vendor':dict(name='Haxel Vendor',bg=MIST,fg=BLUE,edge=None),
     'admin':dict(name='Haxel Admin',bg=WHITE,fg=INK,edge=INK)}
def tile(v,small=False,shape='square',scale=I.SC):
    bg,fg=VAR[v]['bg'],VAR[v]['fg']
    if shape=='square': b=f'<rect width="1000" height="1000" fill="{bg}"/>'
    elif shape=='rounded': b=f'<rect x="42" y="42" width="916" height="916" rx="180" fill="{bg}"/>'
    elif shape=='circle': b=f'<circle cx="500" cy="500" r="458" fill="{bg}"/>'
    elif shape=='fav': b=f'<rect x="20" y="20" width="960" height="960" rx="200" fill="{bg}"/>'
    e=''
    if VAR[v]['edge'] and shape in ('rounded','fav','circle'):
        e={'rounded':'<rect x="48" y="48" width="904" height="904" rx="174" fill="none" stroke="#0B1030" stroke-opacity=".18" stroke-width="12"/>',
           'fav':'<rect x="34" y="34" width="932" height="932" rx="188" fill="none" stroke="#0B1030" stroke-opacity=".28" stroke-width="28"/>',
           'circle':'<circle cx="500" cy="500" r="452" fill="none" stroke="#0B1030" stroke-opacity=".18" stroke-width="12"/>'}[shape]
    sc=scale if shape=='square' else scale*(0.916 if shape!='fav' else 1)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{b}{e}{I.sym_g(small,fg,sc)}</svg>'
def png(svg,px,path,opaque_bg=None):
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=px,output_height=px))).convert('RGBA')
    if opaque_bg: im=Image.alpha_composite(Image.new('RGBA',im.size,opaque_bg),im).convert('RGB')
    os.makedirs(os.path.dirname(path),exist_ok=True); im.save(path,optimize=True); return path
def fg_svg(fg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{I.sym_g(False,fg,I.SC*72/108)}</svg>'
def ios(v,K):
    d=f'{K}/ios/AppIcon.appiconset'; imgs=[]; done=set(); bg=VAR[v]['bg']
    spec=[('iphone',20,[2,3]),('iphone',29,[2,3]),('iphone',40,[2,3]),('iphone',60,[2,3]),('ipad',20,[1,2]),('ipad',29,[1,2]),('ipad',40,[1,2]),('ipad',76,[1,2]),('ipad',83.5,[2]),('ios-marketing',1024,[1])]
    for idiom,pt,scales in spec:
        for sc in scales:
            px=round(pt*sc); ptn='%g'%pt
            fn=f'AppIcon-{ptn}x{ptn}@{sc}x.png' if idiom!='ios-marketing' else 'AppIcon-1024x1024.png'
            if fn not in done: png(tile(v,small=px<=I.SMALL_MAX),px,f'{d}/{fn}',opaque_bg=bg); done.add(fn)
            imgs.append({'filename':fn,'idiom':idiom,'scale':f'{sc}x','size':f'{ptn}x{ptn}'})
    json.dump({'images':imgs,'info':{'author':'xcode','version':1}},open(f'{d}/Contents.json','w'),indent=2)
    open(f'{K}/ios/tile-1024.svg','w').write(tile(v))
def android(v,K):
    r=f'{K}/android/res'; bg,fg=VAR[v]['bg'],VAR[v]['fg']
    for dn,m in I.DENS.items():
        png(tile(v,shape='rounded',small=48*m<=I.SMALL_MAX),round(48*m),f'{r}/mipmap-{dn}/ic_launcher.png')
        png(tile(v,shape='circle',small=48*m<=I.SMALL_MAX),round(48*m),f'{r}/mipmap-{dn}/ic_launcher_round.png')
        png(fg_svg(fg),round(108*m),f'{r}/mipmap-{dn}/ic_launcher_foreground.png')
        png(fg_svg(WHITE),round(108*m),f'{r}/mipmap-{dn}/ic_launcher_monochrome.png')   # themed icons: alpha mask, tinted by the system
        Image.new('RGB',(round(108*m),)*2,bg).save(f'{r}/mipmap-{dn}/ic_launcher_background.png')
    x='''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
    <monochrome android:drawable="@mipmap/ic_launcher_monochrome"/>
</adaptive-icon>
'''
    for n in ('ic_launcher','ic_launcher_round'):
        os.makedirs(f'{r}/mipmap-anydpi-v26',exist_ok=True); open(f'{r}/mipmap-anydpi-v26/{n}.xml','w').write(x)
    os.makedirs(f'{r}/values',exist_ok=True)
    open(f'{r}/values/ic_launcher_background.xml','w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">{bg}</color>\n</resources>\n')
    s=I.SC*72/108*108/1000; o=54-500*s
    d=svgd(xform(icon(),skia.Matrix.Concat(skia.Matrix.Translate(o,o),skia.Matrix.Scale(s,s))))
    for nm,col in (('ic_launcher_foreground',fg),('ic_launcher_monochrome',WHITE)):
        p=f'{K}/android/optional-vector-drawables/drawable/{nm}.xml'; os.makedirs(os.path.dirname(p),exist_ok=True)
        open(p,'w').write(f'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="{col}" android:pathData="{d}"/>
</vector>
''')
    png(tile(v),512,f'{K}/android/play-store-512.png',opaque_bg=bg)
    open(f'{K}/android/adaptive-foreground.svg','w').write(fg_svg(fg))
def favicons(v,K,pwa_only=False):
    f=f'{K}/favicon'; os.makedirs(f,exist_ok=True); bg=VAR[v]['bg']
    # sub-brand favicons use the rounded tile (the colour pair is the identity), symbol enlarged for tab sizes
    fav=lambda small: tile(v,small=small,shape='fav',scale=0.8)
    open(f'{f}/favicon.svg','w').write(fav(False).replace('width="1000" height="1000"','width="32" height="32"'))
    ims={}
    for px in (16,32,48):
        png(fav(px<=16),px,f'{f}/favicon-{px}x{px}.png'); ims[px]=Image.open(f'{f}/favicon-{px}x{px}.png')
    os.remove(f'{f}/favicon-48x48.png')
    ims[48].save(f'{f}/favicon.ico',format='ICO',sizes=[(16,16),(32,32),(48,48)],append_images=[ims[16],ims[32]])
    png(tile(v),180,f'{f}/apple-touch-icon.png',opaque_bg=bg)
    png(tile(v),192,f'{f}/android-chrome-192x192.png',opaque_bg=bg)
    png(tile(v),512,f'{f}/android-chrome-512x512.png',opaque_bg=bg)
    icons=[{'src':'/android-chrome-192x192.png','sizes':'192x192','type':'image/png','purpose':'any maskable'},{'src':'/android-chrome-512x512.png','sizes':'512x512','type':'image/png','purpose':'any maskable'}]
    json.dump({'name':VAR[v]['name'],'short_name':VAR[v]['name'].replace('Haxel ',''),'icons':icons,'theme_color':bg,'background_color':bg,'display':'standalone'},open(f'{f}/site.webmanifest','w'),indent=2)
    open(f'{f}/head-snippet.html','w').write(f'''<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="{bg}">
''')
def run():
    for v in VAR:
        K=f'{SB}/{v}'
        old=[p for p in os.listdir(K)] if os.path.isdir(K) else []
        for p in old:   # replace the review-round flat files with the full structured set
            q=os.path.join(K,p); shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
        os.makedirs(K,exist_ok=True)
        open(f'{K}/haxel-{v}-app-icon.svg','w').write(tile(v))
        png(tile(v),1024,f'{K}/haxel-{v}-app-icon-1024.png',opaque_bg=VAR[v]['bg'])
        if v=='admin': favicons(v,K)
        else: ios(v,K); android(v,K); favicons(v,K)
if __name__=='__main__': run(); print('ok')
