import sys,cv2,numpy as np,gd
gd.P.setdefault('zt',gd.FURY)
import re
for k in ['zc','z17e']+[f'z{i}' for i in range(1,60)]:gd.P.setdefault(k,gd.FURY)
R_=dict(k=gd.C(1.20,.20,.15),r=gd.C(2.3,.42,.12),f=gd.C(.20,.085,.17),ex=1.18,fog=gd.C(.050,.006,.010),fd=.55,fl=.45)
DK=dict(gd.FURY,ex=.85,r=gd.C(.9,.14,.10),k=gd.C(.55,.72,.95))
NT=dict(gd.FURY,ex=1.2,k=gd.C(.66,.76,.95),r=gd.C(1.9,.55,.20),fog=gd.C(.030,.030,.050),fd=.5,fl=.30)
MN=dict(gd.CALM,ex=1.25,r=gd.C(1.1,.85,.9))
for k in 'z24 z25 z26 z27 z28 z29'.split():gd.P[k]=R_
for k in 'z14 z15'.split():gd.P[k]=MN
for k in 'z20 z21'.split():gd.P[k]=DK
for k in 'z30 z31 z32'.split():gd.P[k]=NT
GT=dict(k=gd.C(1.30,.94,.62),r=gd.C(.95,.98,1.10),f=gd.C(.17,.20,.32),ex=1.25,fog=gd.C(.060,.040,.026),fd=.30)
for k in ('zg1','zg2','zg3','zg4'):gd.P[k]=GT;gd.DOF[k]=0
gd.P['z13']=gd.END;gd.P['z1']=dict(gd.FURY,k=gd.C(1.35,.80,.45),r=gd.C(1.9,.5,.12))
if __name__=='__main__':
    o=[]
    for a in sys.argv[2:]:
        s,b=a.split(':');im=(gd.grade(s,b)*255).astype(np.uint8);h=640;o.append(cv2.resize(im,(int(im.shape[1]*h/im.shape[0]),h),interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack((o[i:i+8]+[np.zeros_like(o[0])]*8)[:8]) if len(o)>8 else np.hstack(o[i:i+8]) for i in range(0,len(o),8)]),[1,92])
