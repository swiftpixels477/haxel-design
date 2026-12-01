import sys, os, json, io; sys.path.insert(0,'/workspace/haxel-brand/final/src')
from logo import *; import cairosvg
from PIL import Image
K='/workspace/haxel-brand/deliver/final-brand-kit/app-icons'
SC=0.68   # symbol scale on the tile (same as the approved concept): disc = 57% of the tile
def out(*a):
    p=os.path.join(K,*a); os.makedirs(os.path.dirname(p),exist_ok=True); return p
def sym_g(small, fg, scale, cx=500, cy=500, art=1000):
    """symbol (1000 artboard) scaled so its 1000 box = scale*art, centred"""
    s=scale*art/1000; off_x=cx-500*s; off_y=cy-500*s
    return f'<g transform="translate({off_x:.3f} {off_y:.3f}) scale({s:.5f})"><path d="{svgd(icon(small))}" fill="{fg}"/></g>'
def tile(small=False, shape='square', bg=BLUE, fg=WHITE, scale=SC):
    if shape=='square': b=f'<rect width="1000" height="1000" fill="{bg}"/>'
    elif shape=='rounded': b=f'<rect x="42" y="42" width="916" height="916" rx="180" fill="{bg}"/>'
    elif shape=='circle': b=f'<circle cx="500" cy="500" r="458" fill="{bg}"/>'
    sc=scale if shape=='square' else scale*0.916
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{b}{sym_g(small,fg,sc)}</svg>'
def png(svgs, px, path, alpha=True):
    data=cairosvg.svg2png(bytestring=svgs.encode(),output_width=px,output_height=px)
    im=Image.open(io.BytesIO(data))
    im=im.convert('RGBA') if alpha else Image.alpha_composite(Image.new('RGBA',im.size,BLUE),im.convert('RGBA')).convert('RGB')
    im.save(path, optimize=True); return path
SMALL_MAX=29   # below this the small-size symbol (wider slots, no hub hole) is used
def ios():
    d='ios/AppIcon.appiconset'; imgs=[]
    spec=[('iphone',20,[2,3]),('iphone',29,[2,3]),('iphone',40,[2,3]),('iphone',60,[2,3]),
          ('ipad',20,[1,2]),('ipad',29,[1,2]),('ipad',40,[1,2]),('ipad',76,[1,2]),('ipad',83.5,[2]),('ios-marketing',1024,[1])]
    done=set()
    for idiom,pt,scales in spec:
        for sc in scales:
            px=round(pt*sc); ptn=('%g'%pt)
            fn=f'AppIcon-{ptn}x{ptn}@{sc}x.png' if idiom!='ios-marketing' else 'AppIcon-1024x1024.png'
            if fn not in done:
                png(tile(small=px<=SMALL_MAX),px,out(d,fn),alpha=False); done.add(fn)
            imgs.append({'filename':fn,'idiom':idiom,'scale':f'{sc}x','size':f'{ptn}x{ptn}'})
    json.dump({'images':imgs,'info':{'author':'xcode','version':1}},open(out(d,'Contents.json'),'w'),indent=2)
    open(out('ios','tile-1024.svg'),'w').write(tile())
DENS={'mdpi':1,'hdpi':1.5,'xhdpi':2,'xxhdpi':3,'xxxhdpi':4}
def fg_svg(fg=WHITE):
    # adaptive layer: 108dp canvas; disc = 57% of the 72dp visible area (41dp), inside the 66dp safe zone
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{sym_g(False,fg,SC*72/108)}</svg>'
def android():
    r='android/res'
    for dn,m in DENS.items():
        png(tile(shape='rounded',small=48*m<=SMALL_MAX),round(48*m),out(r,f'mipmap-{dn}','ic_launcher.png'))
        png(tile(shape='circle',small=48*m<=SMALL_MAX),round(48*m),out(r,f'mipmap-{dn}','ic_launcher_round.png'))
        png(fg_svg(),round(108*m),out(r,f'mipmap-{dn}','ic_launcher_foreground.png'))
        png(fg_svg(),round(108*m),out(r,f'mipmap-{dn}','ic_launcher_monochrome.png'))
        Image.new('RGB',(round(108*m),)*2,BLUE).save(out(r,f'mipmap-{dn}','ic_launcher_background.png'))
    x='''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
    <monochrome android:drawable="@mipmap/ic_launcher_monochrome"/>
</adaptive-icon>
'''
    open(out(r,'mipmap-anydpi-v26','ic_launcher.xml'),'w').write(x)
    open(out(r,'mipmap-anydpi-v26','ic_launcher_round.xml'),'w').write(x)
    open(out(r,'values','ic_launcher_background.xml'),'w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#2B3BFF</color>\n</resources>\n')
    # vector drawable versions of the layers (optional, sharper on any density)
    s=0.68*72/108*108/1000; o=54-500*s
    d=svgd(xform(icon(),skia.Matrix.Concat(skia.Matrix.Translate(o,o),skia.Matrix.Scale(s,s))))
    for nm in ('ic_launcher_foreground','ic_launcher_monochrome'):
        open(out('android','optional-vector-drawables','drawable',nm+'.xml'),'w').write(f'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#FFFFFF" android:pathData="{d}"/>
</vector>
''')
    png(tile(),512,out('android','play-store-512.png'),alpha=False)
    open(out('android','adaptive-foreground.svg'),'w').write(fg_svg())
def favicons():
    f='favicon'
    def sym_only(small,pad=30):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{80-pad} {80-pad} {840+2*pad} {840+2*pad}" width="32" height="32"><path d="{svgd(icon(small))}" fill="{BLUE}"/></svg>'
    open(out(f,'favicon.svg'),'w').write(sym_only(False))
    ims={}
    for px in (16,32,48):
        png(sym_only(px<=16,pad=20),px,out(f,f'favicon-{px}x{px}.png')); ims[px]=Image.open(out(f,f'favicon-{px}x{px}.png'))
    os.remove(out(f,'favicon-48x48.png'))
    ims[48].save(out(f,'favicon.ico'),format='ICO',sizes=[(16,16),(32,32),(48,48)],append_images=[ims[16],ims[32]])
    png(tile(),180,out(f,'apple-touch-icon.png'),alpha=False)
    png(tile(),192,out(f,'android-chrome-192x192.png'),alpha=False)
    png(tile(),512,out(f,'android-chrome-512x512.png'),alpha=False)
    json.dump({'name':'Haxel','short_name':'Haxel','icons':[{'src':'/android-chrome-192x192.png','sizes':'192x192','type':'image/png','purpose':'any maskable'},{'src':'/android-chrome-512x512.png','sizes':'512x512','type':'image/png','purpose':'any maskable'}],'theme_color':'#2B3BFF','background_color':'#2B3BFF','display':'standalone'},open(out(f,'site.webmanifest'),'w'),indent=2)
    open(out(f,'head-snippet.html'),'w').write('''<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#2B3BFF">
''')
if __name__=='__main__': ios(); android(); favicons(); print('ok')
