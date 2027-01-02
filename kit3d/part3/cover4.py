import cv2,numpy as np
from ctext import cov
W,H=1080,1920;O='/mnt/user-data/outputs/'
wh=(1,1,1);r=(1,.17,.11);yl=(1,.80,.10)
y,x=np.mgrid[0:H,0:W].astype(np.float32)
def mk(k,src,z,cx,cy,ty,lights,rows,name,base=.34,top=430,bot=1480):
    a=cv2.imread(src);M=np.float32([[z,0,W/2-z*cx],[0,z,ty-z*cy]])
    a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if z>1.15 and k!='B':
        g=cv2.GaussianBlur(a,(0,0),2.2);a=a+(a-g)*.55
    m=np.full((H,W),base,np.float32)
    for lx,ly,sx,sy,p in lights:m+=p*np.exp(-(((x-lx)/sx)**2+((y-ly)/sy)**2))
    m=np.clip(m,0,1.22);m*=1-.66*np.clip((top-y)/top,0,1);m*=1-.72*np.clip((y-bot)/(H-bot),0,1)
    o=a*m[...,None];l=o.mean(2,keepdims=True);o=l+(o-l)*1.22;cv2.imwrite(f'tst/c4{k}.png',o.clip(0,255).astype(np.uint8))
    return cov(f'tst/c4{k}.png',O+name,rows)
A=mk('A','g/w1_0.8333.jpg',1.12,560,960,960,[(330,800,440,380,.85),(900,960,260,400,.7)],[([('WHO DIES',wh)],345,206),([('FIRST?',r)],1790,262)],'Cover Option 1 - Who Dies First.jpg')
B=mk('B','g/zp10_0.8696.jpg',1.75,565,760,985,[(560,930,290,560,1.0)],[([('HE TOOK',wh)],330,214),([('HIS FACE',r)],1800,226)],'Cover Option 2 - He Took His Face.jpg',base=.14,top=560)
C=mk('C','g/zp11_0.9000.jpg',1.20,500,320,392,[(640,640,330,330,.9),(390,1420,330,380,.9)],[([('SHY GUY',wh)],318,206),([('IS SCARED',yl)],1810,206)],'Cover Option 3 - Shy Guy Is Scared.jpg',top=330,bot=1600,base=.30)
D=mk('D','g/w2_0.8750.jpg',1.95,545,1010,980,[(540,930,430,620,.95)],[([('WHAT DID',wh)],320,200),([('HE SEE?',r)],1800,244)],'Cover Option 4 - What Did He See.jpg')
T=[]
for n,i in zip('1234',(A,B,C,D)):
    i=cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA);i=cv2.copyMakeBorder(i,70,10,10,10,cv2.BORDER_CONSTANT,value=(20,20,20));cv2.putText(i,'OPTION '+n,(180,48),cv2.FONT_HERSHEY_DUPLEX,1.2,(255,255,255),2,cv2.LINE_AA);T.append(i)
cv2.imwrite(O+'New Cover Options.jpg',np.vstack([np.hstack(T[:2]),np.hstack(T[2:])]),[1,92])
