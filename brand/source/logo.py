import sys, os
for p in ['/workspace/haxel-brand/src','/workspace/haxel-brand/round2/src','/workspace/haxel-brand/round3/src']: sys.path.insert(0,p)
from geo import *
from brand import axle
from opts import FF, capnorm
from wm2 import setword
BLUE='#2B3BFF'; INK='#0B1030'; MIST='#EDEFFF'; SPARK='#FF6A3D'; DEEP='#1B27C9'; WHITE='#FFFFFF'; BLACK='#000000'
D=840.0; X=140.0          # icon ink diameter and hub-hole diameter (artboard units); X = D/6
_W=None
def word():
    global _W
    if _W is None:
        p=FF['sync']; _W=capnorm(setword('HAXEL',p,track=0),p)   # Syncopate Bold, all caps, tracking 0 (round 3 option 6), outlined; cap 700, baseline 0
    return _W
def icon(small=False): return axle(small=small)   # disc 80..920
def horizontal():
    cap=0.66*D; k=cap/700
    w=xform(word(),skia.Matrix.Concat(skia.Matrix.Translate(920+1.4*196,500+cap/2),skia.Matrix.Scale(k,k)))   # gap 1.4x slot, as in the approved lockup
    return [('icon',icon()),('word',w)]
STACK_CAP=0.30*D; STACK_GAP=1.0*X
def stacked():
    k=STACK_CAP/700; w=word(); l,t,r,b=bounds(w); ww=(r-l)*k
    w=xform(w,skia.Matrix.Concat(skia.Matrix.Translate(500-ww/2,920+STACK_GAP+STACK_CAP),skia.Matrix.Scale(k,k)))
    return [('icon',icon()),('word',w)]
def icononly(small=False): return [('icon',icon(small))]
def wordonly():
    k=(0.66*D)/700   # same scale as in the horizontal lockup, so X is the same unit
    return [('word',xform(word(),skia.Matrix.Scale(k,k)))]
LAYOUTS={'horizontal':horizontal,'stacked':stacked,'icon':icononly,'wordmark':wordonly}
def svg(parts, icol, wcol, bg=None, pad=None, height=None, width=None):
    allp=union(*[p for _,p in parts]); l,t,r,b=bounds(allp)
    if bg:
        pad=2*X if pad is None else pad
    pad=pad or 0
    vb=(l-pad,t-pad,r-l+2*pad,b-t+2*pad)
    if height: hw=f' width="{height*vb[2]/vb[3]:.2f}" height="{height}"'
    elif width: hw=f' width="{width}" height="{width*vb[3]/vb[2]:.2f}"'
    else: hw=''
    bgr=f'<rect x="{vb[0]:.2f}" y="{vb[1]:.2f}" width="{vb[2]:.2f}" height="{vb[3]:.2f}" fill="{bg}"/>' if bg else ''
    body=''.join(f'<path d="{svgd(p)}" fill="{icol if role=="icon" else wcol}"/>' for role,p in parts)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.2f} {vb[1]:.2f} {vb[2]:.2f} {vb[3]:.2f}"{hw}>{bgr}{body}</svg>', vb
