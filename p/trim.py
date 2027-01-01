# trim.py: crops cut-out pictures to the figure (for looking at them)
import sys
from PIL import Image
import numpy as np
def trim(im,p=10):
    a=np.asarray(im.convert('RGBA'))[...,3];ys,xs=np.where(a>30);return im.crop((max(0,xs.min()-p),max(0,ys.min()-p),min(im.width,xs.max()+p),min(im.height,ys.max()+p)))
