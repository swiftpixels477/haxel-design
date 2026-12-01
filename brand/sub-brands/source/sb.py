import sys, os
sys.path.insert(0,'/workspace/haxel-brand/final/src')
from common import *          # logo geometry (Syncopate HAXEL + Axle), shot, phone, statusbar, R2, lk
from opts import FF, capnorm
from wm2 import setword
SYNC_R='/workspace/haxel-brand/round3/fonts/syncopate/Syncopate-Regular.ttf'
OUTD='/workspace/haxel-brand/deliver/sub-brands'
_d={}
def desc(text):
    if text not in _d: _d[text]=capnorm(setword(text,SYNC_R,track=0),SYNC_R)   # cap 700
    return _d[text]
CAP=0.66*D; GAPW=1.4*196      # icon-to-word gap as in the master lockup
DGAP=2.5*X                    # HAXEL-to-descriptor gap = 2.5 hub holes
def inline(text=None):
    """icon | HAXEL DESCRIPTOR  (descriptor in Syncopate Regular at the same cap height)"""
    parts=horizontal()
    if not text: return parts
    k=CAP/700; wl,wt,wr,wb=bounds(parts[1][1])
    dp=xform(desc(text),skia.Matrix.Concat(skia.Matrix.Translate(wr+DGAP,500+CAP/2),skia.Matrix.Scale(k,k)))
    return parts+[('desc',dp)]
def stacked_d(text=None):
    """icon / HAXEL / DESCRIPTOR justified to the width of HAXEL, cap = 45% of the HAXEL cap"""
    parts=stacked()
    if not text: return parts
    wl,wt,wr,wb=bounds(parts[1][1]); ww=wr-wl
    dc=0.45*STACK_CAP; k=dc/700
    # justify: add tracking so the descriptor spans the HAXEL width
    n=len(text); base=desc(text); bl,bt,br,bb=bounds(base)
    tr=(ww/k-(br-bl))/(n-1) if n>1 else 0
    jd=capnorm(setword(text,SYNC_R,track=tr*(1000/1000)),SYNC_R)   # tracking in 1000-unit font space, then cap-normalised
    # capnorm rescales by 700/capH; correct the tracking so the final width matches exactly
    jl,jt,jr,jb=bounds(jd); s=(ww/k)/(jr-jl)
    jd=xform(jd,skia.Matrix.Scale(s,1)) if abs(s-1)>0.002 else jd
    dp=xform(jd,skia.Matrix.Concat(skia.Matrix.Translate(wl,wb+0.6*X+dc),skia.Matrix.Scale(k,k)))
    return parts+[('desc',dp)]
def svg3(parts, icol, wcol, dcol=None, bg=None, pad=None, height=None, width=None):
    dcol=dcol or wcol
    allp=union(*[p for _,p in parts]); l,t,r,b=bounds(allp)
    pad=(2*X if pad is None else pad) if bg else (pad or 0)
    vb=(l-pad,t-pad,r-l+2*pad,b-t+2*pad)
    hw=f' width="{height*vb[2]/vb[3]:.2f}" height="{height}"' if height else (f' width="{width}" height="{width*vb[3]/vb[2]:.2f}"' if width else '')
    bgr=f'<rect x="{vb[0]:.2f}" y="{vb[1]:.2f}" width="{vb[2]:.2f}" height="{vb[3]:.2f}" fill="{bg}"/>' if bg else ''
    col={'icon':icol,'word':wcol,'desc':dcol}
    body=''.join(f'<path d="{svgd(p)}" fill="{col[ro]}"/>' for ro,p in parts)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.2f} {vb[1]:.2f} {vb[2]:.2f} {vb[3]:.2f}"{hw}>{bgr}{body}</svg>'
