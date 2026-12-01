import sys, os, re
sys.path.insert(0,'/workspace/haxel-brand/final/src'); sys.path.insert(0,'/workspace/haxel-brand/round2/src')
from logo import *
import scenes
from scenes import phone, statusbar, shot
import build_r2 as R2
K='/workspace/haxel-brand/deliver/final-brand-kit'
ARV='/workspace/haxel-brand/final/fonts/Archivo-wdth-wght.ttf'
UBV='/workspace/haxel-brand/final/fonts/Unbounded-wght.ttf'
scenes.FONTCSS+=f"@font-face{{font-family:ARV;src:url('file://{ARV}');font-weight:100 900;font-stretch:62% 125%}}@font-face{{font-family:UBV;src:url('file://{UBV}');font-weight:200 900}}"
FINAL=dict(key='final-syncopate',fn=word)
R2._cache.clear()
def lk(layout,icol,wcol,height=None,width=None,bg=None,pad=None):
    return svg(LAYOUTS[layout](),icol,wcol,bg=bg,pad=pad,height=height,width=width)[0]
