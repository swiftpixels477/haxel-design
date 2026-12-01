import os, re, json, glob, io, subprocess, xml.etree.ElementTree as ET
import cairosvg
from PIL import Image
K='/workspace/haxel-brand/deliver/final-brand-kit'; W='/workspace/haxel-brand/final/work/verify'; os.makedirs(W,exist_ok=True)
errs=[]; n={'svg':0,'pdf':0,'png':0,'xml':0,'json':0}
def checker(im):
    bg=Image.new('RGBA',im.size,(200,200,200,255)); s=12
    for y in range(0,im.size[1],s):
        for x in range(0,im.size[0],s):
            if (x//s+y//s)%2: bg.paste((150,150,150,255),(x,y,x+s,y+s))
    return Image.alpha_composite(bg,im.convert('RGBA'))
thumbs={'svg':[],'pdf':[]}
for p in sorted(glob.glob(K+'/**/*',recursive=True)):
    if os.path.isdir(p): continue
    ext=p.rsplit('.',1)[-1].lower()
    try:
        if ext=='svg':
            d=cairosvg.svg2png(url=p,output_height=140); im=Image.open(io.BytesIO(d)); n['svg']+=1
            a=im.convert('RGBA').getextrema()[3]
            if a[1]==0: errs.append('blank svg '+p)
            thumbs['svg'].append((p,checker(im)))
        elif ext=='pdf':
            out=W+'/pdf_'+str(n['pdf'])
            subprocess.run(['pdftoppm','-png','-r','40','-singlefile',p,out],check=True); im=Image.open(out+'.png'); n['pdf']+=1
            if im.convert('L').getextrema()==(255,255) and 'white' not in p: errs.append('blank pdf '+p)
            thumbs['pdf'].append((p,im))
        elif ext=='png':
            im=Image.open(p); im.load(); n['png']+=1
            m=re.search(r'-h(\d+)@(\d)x\.png$',p)
            if m and im.size[1]!=int(m[1])*int(m[2]): errs.append(f'bad h {p} {im.size}')
            m=re.search(r'-w(\d+)@(\d)x\.png$',p)
            if m and im.size[0]!=int(m[1])*int(m[2]): errs.append(f'bad w {p} {im.size}')
            m=re.search(r'-(\d+)px\.png$',p)
            if m and int(m[1]) not in im.size: errs.append(f'bad px {p} {im.size}')
            m=re.search(r'(\d+)x(\d+)\.png$',p)
            if m and 'AppIcon' not in p and im.size!=(int(m[1]),int(m[2])): errs.append(f'bad {p} {im.size}')
        elif ext=='xml': ET.parse(p); n['xml']+=1
        elif ext in ('json','webmanifest'): json.load(open(p)); n['json']+=1
    except Exception as e: errs.append(f'{p}: {e}')
# iOS
d=K+'/app-icons/ios/AppIcon.appiconset'; c=json.load(open(d+'/Contents.json'))
for e in c['images']:
    pt=float(e['size'].split('x')[0]); sc=int(e['scale'][0]); im=Image.open(d+'/'+e['filename'])
    if im.size!=(round(pt*sc),)*2: errs.append('ios size '+e['filename'])
    if im.mode!='RGB': errs.append('ios alpha '+e['filename'])
ios_files=set(os.listdir(d))-{'Contents.json'}; ref={e['filename'] for e in c['images']}
if ios_files!=ref: errs.append(f'ios mismatch {ios_files^ref}')
# Android
D={'mdpi':1,'hdpi':1.5,'xhdpi':2,'xxhdpi':3,'xxxhdpi':4}
for dn,m in D.items():
    for f,base in [('ic_launcher',48),('ic_launcher_round',48),('ic_launcher_foreground',108),('ic_launcher_monochrome',108),('ic_launcher_background',108)]:
        im=Image.open(f'{K}/app-icons/android/res/mipmap-{dn}/{f}.png')
        if im.size!=(round(base*m),)*2: errs.append(f'android {dn} {f} {im.size}')
im=Image.open(K+'/app-icons/android/play-store-512.png'); assert im.size==(512,512), im.size
ico=Image.open(K+'/app-icons/favicon/favicon.ico'); print('ico sizes',sorted(ico.info['sizes']))
for s in (16,32,48):
    ico.size=(s,s); ico.copy().convert('RGBA').save(f'{W}/ico{s}.png')
print(n); print('ERRORS:',errs or 'none')
# contact sheets
for kind,items in thumbs.items():
    cols=6; cw,ch=300,190; rows=(len(items)+cols-1)//cols
    sheet=Image.new('RGB',(cols*cw,rows*ch),'white')
    from PIL import ImageDraw; dr=ImageDraw.Draw(sheet)
    for i,(p,im) in enumerate(items):
        im=im.convert('RGB'); im.thumbnail((cw-20,ch-40)); x,y=(i%cols)*cw,(i//cols)*ch
        sheet.paste(im,(x+10,y+10)); dr.text((x+10,y+ch-24),os.path.relpath(p,K)[-48:],fill='black')
    sheet.save(f'{W}/sheet_{kind}.png'); print(kind,len(items),sheet.size)
