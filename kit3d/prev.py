import cv2,numpy as np,sys
# prev.py out.jpg name[:key,rim,fill] ...   quick relight of the light layers
LUT=lambda f,col:[np.clip(((np.arange(256)/255.)**2.2*f*c),0,1) for c in col]
def comp(n,kc=(.9,.97,1.0),kf=1.0,rc=(.06,.10,1.0),rf=1.1,fc=(.55,.42,.36),ff=.16,ef=1.6):
    s=0
    for l,c,f in(('k',kc,kf),('r',rc,rf),('f',fc,ff),('e',(1,1,1),ef)):
        i=cv2.imread(f'r/{n}_{l}.ppm').astype(np.float32)/255;s=s+(i**2.2)*np.array(c,np.float32)*f
    s=s*1.5;s=(s*(2.51*s+.03))/(s*(2.43*s+.59)+.14);return (np.clip(s,0,1)**(1/2.2)*255).astype(np.uint8)
if __name__=='__main__':
    im=[comp(n) for n in sys.argv[2:]];h=min(i.shape[0] for i in im);im=[cv2.resize(i,(i.shape[1]*h//i.shape[0],h)) for i in im];cv2.imwrite(sys.argv[1],np.hstack(im),[1,90])
