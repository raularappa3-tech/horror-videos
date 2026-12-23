# quick graded stills: python3 qk.py out.jpg <second> <second> ...  (small frames in kq/ come from quick.sh)
import os,sys,glob;os.environ['KD']='kq'
import edit,cv2,numpy as np,math
from film import *
def lay(s,ks,t):
    f=sorted(glob.glob(f'kq/{s}_[0-9]*_k.ppm'))
    if not f: raise SystemExit(f'no small frame for {s}: run quick.sh')
    return load(os.path.basename(f[-1])[:-6])
edit.layers=lay
_l=load
def load_any(n): return _l(n) if os.path.exists(f'kq/{n}_k.ppm') else lay(n.split('_')[0],None,0)
edit.load=load_any
o=[]
for a in sys.argv[2:]: o.append(cv2.resize(edit.render(math.ceil(float(a)*30)),(480,854),interpolation=cv2.INTER_AREA))
cv2.imwrite(sys.argv[1],np.hstack(o),[1,90])
