import cv2,numpy as np
from ctext import cov
W,H=1080,1920;O='/mnt/user-data/outputs/';wh=(1,1,1);r=(1,.17,.11);yl=(1,.80,.10)
y,x=np.mgrid[0:H,0:W].astype(np.float32)
def put(p,z,cx,cy,tx,ty,flag=cv2.INTER_LANCZOS4,bm=cv2.BORDER_REPLICATE,bv=0):
    a=cv2.imread(p) if isinstance(p,str) else p
    return cv2.warpAffine(a,np.float32([[z,0,tx-z*cx],[0,z,ty-z*cy]]),(W,H),flags=flag,borderMode=bm,borderValue=bv).astype(np.float32)
# split line: from left y=1010 to right y=830
L=985-(x/W)*170
# guardian
g=put('g/zg5_0.2222.jpg',1.16,520,880,540,455)
m=.42+.85*np.exp(-(((x-540)/430)**2+((y-440)/420)**2));g=g*np.clip(m,0,1.2)[...,None]
lg=g.mean(2,keepdims=True);g=lg+(g-lg)*1.25
# 682 cut out
f=cv2.imread('kd/zfa.png');bg=f[40:60,20:60].reshape(-1,3).mean(0)
al=cv2.imread('kd/zfa_rm.png',0);al=cv2.GaussianBlur(al,(0,0),1.0)
z=1.0;K=(z,540,960,540,1035)
F=put(f,*K);A=np.clip((put(al,*K,flag=cv2.INTER_CUBIC,bm=cv2.BORDER_CONSTANT)-60)/150,0,1)
blr=cv2.GaussianBlur(F,(0,0),2);F=F+(F-blr)*.25
# warm rim from above + red from below
gy=np.clip(1-(y-860)/420,0,1)[...,None]
ed=np.clip(A-cv2.GaussianBlur(A,(0,0),16),0,1)[...,None]
F=F*(1.08+.20*gy);F=F+ed*gy*np.float32([60,170,255])*1.3
F=F*np.clip(1.05*np.exp(-(((x-560)/560)**2+((y-1260)/480)**2))+.20,0,1.25)[...,None]
# bottom panel
b=np.zeros((H,W,3),np.float32)+np.float32([10,8,26]);b+=np.exp(-(((x-520)/620)**2+((y-1230)/420)**2))[...,None]*np.float32([18,18,150])
rng=np.random.default_rng(4);ns=sum(cv2.resize(rng.random((H//q,W//q)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for q,w in((240,.5),(90,.3),(36,.2)));b*=(.45+1.0*ns)[...,None]
bot=(y>L)[...,None].astype(np.float32);bot=cv2.GaussianBlur(bot[...,0],(0,0),1)[...,None]
o=g*(1-bot)+b*bot
d=np.abs(y-L)
o+=np.exp(-d/9)[...,None]*np.float32([190,235,255])*1.1+np.exp(-d/60)[...,None]*np.float32([20,110,230])*.7
# shadow under cutout then 682
sh=cv2.GaussianBlur(A,(0,0),26)[...,None];o*=1-.55*sh;o=o*(1-A[...,None])+F*A[...,None]
o*=(1-.60*np.clip((230-y)/230,0,1))[...,None];o*=(1-.80*np.clip((y-1560)/300,0,1))[...,None]
cv2.imwrite('tst/c5.png',o.clip(0,255).astype(np.uint8))

from ctext import cov
out=cov('tst/c5.png','tst/c5a.png',[([('VS',r)],893,232)],rot=-.06)
out=cov('tst/c5a.png',O+'Cover Option 5 - Gate Guardian VS 682.jpg',[([('WHO',wh),('DIES?',yl)],1825,206)])
