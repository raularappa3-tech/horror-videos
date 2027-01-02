import cv2,numpy as np
W,H=1080,1920
a=cv2.imread('g/w1_0.8333.jpg') if __import__('os').path.exists('g/w1_0.8333.jpg') else cv2.imread('g/w1_1.0000.jpg')
M=np.float32([[1.06,0,-64],[0,1.06,-70]]);a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
y,x=np.mgrid[0:H,0:W].astype(np.float32)
k=np.exp(-(((x-.86*W)/(.24*W))**2+((y-.50*H)/(.20*H))**2));h=np.exp(-(((x-.28*W)/(.42*W))**2+((y-.42*H)/(.19*H))**2))
m=np.clip(.36+.80*h+.58*k,0,1.16);m*=1-.62*np.clip((470-y)/470,0,1);m*=1-.66*np.clip((y-1440)/360,0,1)
o=a*m[...,None];l=o.mean(2,keepdims=True);o=l+(o-l)*1.18;cv2.imwrite('tst/cv0.png',o.clip(0,255).astype(np.uint8))
from ctext import cov
w_=(1,1,1);r=(1,.17,.11);yl=(1,.80,.10)
o=cov('tst/cv0.png','/mnt/user-data/outputs/Cover - 1700 Chose Him.jpg',[([('1,700',r),('OF YOU',w_)],330,190),([('CHOSE',w_),('HIM',yl)],1790,206)])
cv2.imwrite('tst/cv.jpg',cv2.resize(o,(540,960),interpolation=cv2.INTER_AREA))
