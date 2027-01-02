# grade every finished key frame; keep the room mask for the shots that need it
import json,os,cv2,numpy as np,sys,time,gd,pv,pal
cv2.setNumThreads(1);K=json.load(open('K.json'));nm=lambda s,t:f'{s}_{t:.4f}'
while 1:
    left=0
    for s,(ts,_) in K.items():
        for t in ts:
            n=nm(s,t);o=f'g/{n}.jpg'
            if os.path.exists(o):continue
            if not os.path.exists(f'k/{n}_a.txt'):left=1;continue
            try:os.close(os.open(o+'.lk',os.O_CREAT|os.O_EXCL))
            except FileExistsError:continue
            time.sleep(.2);im=gd.grade(s,'k/'+n)
            if s in pal.CUTS:m=cv2.imread(f'k/{n}_m.ppm')[:,:,0];cv2.imwrite(f'g/{n}_rm.png',np.where(gd.load('k/'+n)['hit']>0,255,0).astype(np.uint8))
            cv2.imwrite(o[:-4]+'_t.jpg',(im*255+.5).astype(np.uint8),[1,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]);os.rename(o[:-4]+'_t.jpg',o);[os.remove(f'k/{n}_{c}.ppm') for c in 'krfem']
    if not left or len(sys.argv)>1:break
    time.sleep(3)
