import cv2,numpy as np
from order import *
im=cv2.resize(cv2.imread('cut/bg1.png'),(1920,1080)).astype(np.float32)
for n in ORDER:
    b=B[n];o=cv2.imread('cut/'+n+'.png',-1)
    if o is None:print('no',n);continue
    w,h=b[2]-b[0],b[3]-b[1];o=o.astype(np.float32);a=o[...,3:]/255;pm=cv2.resize(np.dstack([o[...,:3]*a,a]),(w,h),interpolation=cv2.INTER_AREA);r=im[b[1]:b[3],b[0]:b[2]];r[:]=r*(1-pm[...,3:])+pm[...,:3]
cv2.imwrite('comp.png',im)
print([k for k in B if k not in ORDER])
