import os, re, io, glob, cairosvg
from PIL import Image, ImageDraw
K='/workspace/haxel-brand/deliver/sub-brands'; errs=[]; th=[]; n={'svg':0,'png':0}
for p in sorted(glob.glob(K+'/**/*',recursive=True)):
    if p.endswith('.svg'):
        im=Image.open(io.BytesIO(cairosvg.svg2png(url=p,output_height=120))).convert('RGBA'); n['svg']+=1
        if im.getextrema()[3][1]==0: errs.append('blank '+p)
        th.append((p,im))
    elif p.endswith('.png'):
        im=Image.open(p); im.load(); n['png']+=1
        m=re.search(r'app-icon-(\d+)\.png$',p)
        if m and im.size!=(int(m[1]),)*2: errs.append(f'size {p} {im.size}')
        if m and im.mode!='RGB': errs.append('alpha '+p)
        m=re.search(r'-h48@2x\.png$',p)
        if m and im.size[1]!=96: errs.append(f'h {p}')
        m=re.search(r'-2400px\.png$',p)
        if m and im.size[0]!=2400: errs.append(f'w {p}')
print(n,'ERRORS:',errs or 'none')
cols=8; cw,ch=220,150; rows=(len(th)+cols-1)//cols; S=Image.new('RGB',(cols*cw,rows*ch),'white'); d=ImageDraw.Draw(S)
for i,(p,im) in enumerate(th):
    bg=Image.new('RGBA',im.size,(120,124,140,255)); im=Image.alpha_composite(bg,im).convert('RGB'); im.thumbnail((cw-14,ch-34))
    x,y=(i%cols)*cw,(i//cols)*ch; S.paste(im,(x+7,y+7)); d.text((x+7,y+ch-22),os.path.basename(p)[-34:],fill='black')
S.save('/workspace/haxel-brand/subbrands/work/sheet.png'); print(S.size)
