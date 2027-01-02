import cv2,numpy as np,gd,pv,pal,sys
d=sys.argv[1];T=[]
for k in sys.argv[2:]:
    for a in (gd.P,gd.DOF):
        if 'zf1' in a:a[k]=a['zf1']
    gd.P[k]=dict(pal.CUT,k=gd.C(1.35,1.02,.62),r=gd.C(2.6,.34,.12),f=gd.C(.30,.14,.14),ex=1.25)
    im=gd.grade(k,f'{d}/{k}');m=np.where(gd.load(f'{d}/{k}')['hit']>0,255,0).astype(np.uint8)
    cv2.imwrite(f'{d}/{k}.png',(im*255+.5).clip(0,255).astype(np.uint8));cv2.imwrite(f'{d}/{k}_rm.png',m);T.append(cv2.imread(f'{d}/{k}.png'))
cv2.imwrite(f'{d}/sheet.png',np.hstack(T))
