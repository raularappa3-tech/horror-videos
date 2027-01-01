# a finished still: grade, embers, glow
import sys,cv2,numpy as np,pv,gd
sh,b,o,n=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]);im=gd.grade(sh,b).astype(np.float32);h,w=im.shape[:2];q=np.random.default_rng(n);e=np.zeros_like(im)
for _ in range(150):
    x,y=q.random()*w,q.random()*h;z=q.random();r=(.5+2.6*z**4)*w/1080;a=q.uniform(-1.9,-1.2);L=r*q.uniform(1,5);c=np.array((.10,.42,1.))*q.uniform(.35,1.3);cv2.line(e,(int(x*8),int(y*8)),(int((x+np.cos(a)*L)*8),int((y+np.sin(a)*L)*8)),tuple(float(v) for v in c),max(1,int(r*1.5)),cv2.LINE_AA,3)
e=e+cv2.GaussianBlur(e,(0,0),w/1080*7)*2.2;im=1-(1-im)*(1-np.clip(e,0,1));g=cv2.GaussianBlur(np.clip(im-.62,0,1),(0,0),w*.045);im=im+g*np.array((.35,.62,.85))*.55
im+=q.normal(0,.012,(h,w,1));cv2.imwrite(o,(np.clip(im,0,1)*255).astype(np.uint8),[1,94])
