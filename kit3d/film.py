import os;os.environ.setdefault('OPENCV_LOG_LEVEL','ERROR')
import cv2,numpy as np,ctypes,sys,os,math,random,subprocess
import cairocffi as cairo
from shots import SH,key
cv2.setNumThreads(1)
W,H,w,h=1080,1920,810,1440;AW,AH=540,960
lib=ctypes.CDLL('./libcomp.so');u8p=np.ctypeslib.ndpointer(np.uint8,flags='C');fp=np.ctypeslib.ndpointer(np.float32,flags='C')
lib.comp.argtypes=[u8p]*5+[ctypes.c_int]*2+[fp,fp,ctypes.c_float,fp,ctypes.c_float,u8p]+[ctypes.c_int]*2+[ctypes.c_float]*2+[ctypes.c_int,ctypes.c_float,u8p]+[ctypes.c_int]*2
KD=os.environ.get('KD','k')
def ss(a,b,t): t=min(1,max(0,(t-a)/(b-a)));return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
_c={}
def load(n):
    if n not in _c:
        if len(_c)>5: _c.pop(next(iter(_c)))
        L=[]
        for l in 'krfem':
            i=cv2.imread(f'{KD}/{n}_{l}.png')
            if i is None: i=cv2.imread(f'{KD}/{n}_{l}.ppm')
            if i.shape[1]!=w: i=cv2.resize(i,(w,h),interpolation=cv2.INTER_LINEAR)
            L.append(i[:,:,::-1].copy() if l=='m' else i)
        _c[n]=L
    return _c[n]
_f={}
GX,GY=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def flow(a,b):
    k=(a,b)
    if k not in _f:
        if len(_f)>2:_f.pop(next(iter(_f)))
        g=[]
        for n in (a,b):
            L=load(n);s=cv2.addWeighted(cv2.addWeighted(L[0],1,L[1],.35,0),1,L[2],.8,0);s=cv2.addWeighted(s,1,L[3],.5,0);g.append(cv2.resize(cv2.cvtColor(s,cv2.COLOR_BGR2GRAY),(w//2,h//2),interpolation=cv2.INTER_AREA))
        d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setUseSpatialPropagation(True)
        o=[]
        for x,y in((0,1),(1,0)):
            v=d.calc(g[x],g[y],None);v=cv2.GaussianBlur(v,(0,0),1.6);o.append(cv2.resize(v,(w,h),interpolation=cv2.INTER_LINEAR)*2)
        _f[k]=o
    return _f[k]
def layers(s,keys,t):
    if t<=keys[0][0] or len(keys)==1: return load(key(s,*keys[0][1:]))
    if t>=keys[-1][0]: return load(key(s,*keys[-1][1:]))
    for a,b in zip(keys,keys[1:]):
        if a[0]<=t<=b[0]: break
    return mid(s,a[1:],b[1:],(t-a[0])/(b[0]-a[0]))
def mid(s,a,b,u):
    A,B=key(s,*a),key(s,*b)
    if u<.02 or A==B: return load(A)
    if u>.98: return load(B)
    f,g=flow(A,B);LA,LB=load(A),load(B)
    ax,ay=GX-u*f[:,:,0],GY-u*f[:,:,1];bx,by=GX-(1-u)*g[:,:,0],GY-(1-u)*g[:,:,1]
    m1,m1b=cv2.convertMaps(ax,ay,cv2.CV_16SC2);m2,m2b=cv2.convertMaps(bx,by,cv2.CV_16SC2)
    return [cv2.addWeighted(cv2.remap(p,m1,m1b,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),1-u,cv2.remap(q,m2,m2b,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),u,0) for p,q in zip(LA,LB)]
# ---------- reusable light effects, all on a half size additive layer
rng=np.random.RandomState(4)
def fbmt(n,seed): # seamless cloud noise
    r=np.random.RandomState(seed);f=np.fft.fftfreq(n)*n;fx,fy=np.meshgrid(f,f);k=np.sqrt(fx*fx+fy*fy);k[0,0]=1e9;A=np.where(k<2,0,k**-1.75);o=np.fft.ifft2(A*np.exp(2j*np.pi*r.rand(n,n))).real;o=(o-o.mean())/o.std();return np.clip(.5+.17*o,0,1).astype(np.float32)
N1,N2=fbmt(512,3),fbmt(512,8)
def roll(n,dx,dy,ww,hh,sx=1.,sy=1.):
    M=np.float32([[sx,0,dx%512],[0,sy,dy%512]]);return cv2.warpAffine(n,M,(ww,hh),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP)
FL=np.zeros((256,3),np.uint8)
for i in range(256):
    x=i/255.;FL[i]=(150*max(0,min(1,(x-.66)*2.4)),190*max(0,min(1,(x-.20)*1.25))**1.2,235*max(0,min(1,x*1.7))**1.3)
def fire(T,amt,top=.30,dirx=0):
    ww,hh=270,480;yy=np.linspace(0,1,hh,dtype=np.float32)[:,None];wx=roll(N2,60*T,260*T,ww,hh,1.2,1.2)-.5
    a=roll(N1,40*T*dirx,430*T,ww,hh,2.6,1.05);b=roll(N2,-30*T+90,680*T,ww,hh,4.2,1.7)
    g=np.clip((yy-top)/(1-top)*1.15,0,1)**.8
    v=np.clip((a*.62+b*.38+wx*.22-.66+.40*g)*3.1,0,1)*np.clip(g*2.4,0,1);v=cv2.GaussianBlur(v,(0,0),1.0)*amt*.86
    return cv2.resize(FL[(v*255).astype(np.uint8)],(AW,AH),interpolation=cv2.INTER_CUBIC)
def smoke(T,a,col):
    ww,hh=135,240;n=roll(N1,20*T,60*T,ww,hh,1.6,1.2)*roll(N2,-15*T,90*T,ww,hh,1.3,1.);v=np.clip((n-.16)*3.2,0,1)*a;return (cv2.resize(v,(AW,AH),interpolation=cv2.INTER_CUBIC)[:,:,None]*np.float32(col)).clip(0,255).astype(np.uint8)
def dust(im,T,n=70,b=60,seed=1):
    r=np.random.RandomState(seed);P=r.rand(n,5)
    for x,y,s,p,q in P:
        X=((x+.02*math.sin(T*.6+p*9)+T*.006)%1)*AW;Y=((y-T*(.006+.014*q))%1)*AH;R=.8+2.2*s*s;c=b*(.3+.7*s)*(.6+.4*math.sin(T*2+p*20));cv2.circle(im,(int(X*8),int(Y*8)),int(R*8),(c,c*.95,c*.85),-1,cv2.LINE_AA,3)
def line(im,a,b,col,wd,): cv2.line(im,(int(a[0]*AW*16),int(a[1]*AH*16)),(int(b[0]*AW*16),int(b[1]*AH*16)),col,wd,cv2.LINE_AA,4)
def blurq(im,s): q=cv2.resize(im,(AW//4,AH//4),interpolation=cv2.INTER_AREA);q=cv2.GaussianBlur(q,(0,0),s);return cv2.resize(q,(AW,AH),interpolation=cv2.INTER_LINEAR)
def spot(im,x,y,r,col,a=1.):
    X,Y,Rr=int(x*AW),int(y*AH),int(r*AW)
    if Rr<2:return
    x0,x1,y0,y1=max(0,X-Rr),min(AW,X+Rr),max(0,Y-Rr),min(AH,Y+Rr)
    if x0>=x1 or y0>=y1:return
    gx,gy=np.meshgrid(np.arange(x0,x1)-X,np.arange(y0,y1)-Y);d=np.clip(1-np.sqrt(gx*gx+gy*gy)/Rr,0,1)**2.2*a
    im[y0:y1,x0:x1]=np.clip(im[y0:y1,x0:x1]+d[:,:,None]*np.float32(col),0,255).astype(np.uint8)
def sparks(im,T,hits,life=.38,n=16,sp=.55,col=(110,200,255)):
    for i,(t0,x,y,dx) in enumerate(hits):
        a=T-t0
        if a<0 or a>life:continue
        r=np.random.RandomState(100+i)
        if a<.07: spot(im,x,y,.13*(1-a/.07)+.04,(200,235,255),1.1)
        for k in range(n):
            an=r.rand()*6.28;v=sp*(.25+r.rand());vx=math.cos(an)*v+dx*.35;vy=math.sin(an)*v*.55-.18;g=1.1
            p=lambda q:(x+vx*q,y+(vy*q+.5*g*q*q)*.56);q=1-a/life;line(im,p(a),p(max(0,a-.035)),tuple(c*q for c in col),1+(k%4==0))
def hits(t0,t1,n,box,seed,dx=0):
    r=np.random.RandomState(seed);return [(t0+(t1-t0)*(i+r.rand()*.7)/n,box[0]+(box[2]-box[0])*r.rand(),box[1]+(box[3]-box[1])*r.rand(),dx) for i in range(n)]
def flk(T,k=11,f=17): return .5+.5*math.sin(T*f*6.28+math.sin(T*k)*3)*math.sin(T*7.3*6.28)
# falling plates cut out of the monster itself
class Plates:
    def __init__(s,src,mask,n,seed,rs=(26,70),box=(0,0,1,1)):
        r=np.random.RandomState(seed);s.p=[];ys,xs=np.where(mask>200);ok=(xs>box[0]*W)&(xs<box[2]*W)&(ys>box[1]*H)&(ys<box[3]*H);ys,xs=ys[ok],xs[ok]
        for i in range(n):
            j=r.randint(len(xs));x,y,R=int(xs[j]),int(ys[j]),int(r.uniform(*rs));k=r.randint(5,8);a=np.sort(r.rand(k)*6.28);pts=np.stack([R+np.cos(a)*R*r.uniform(.6,1,k),R+np.sin(a)*R*r.uniform(.6,1,k)],1)
            al=np.zeros((2*R,2*R),np.uint8);cv2.fillPoly(al,[np.int32(pts*16)],255,cv2.LINE_AA,4);x0,y0=x-R,y-R;pt=np.zeros((2*R,2*R,3),np.uint8);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+2*R),min(H,y0+2*R);pt[Y0-y0:Y1-y0,X0-x0:X1-x0]=src[Y0:Y1,X0:X1]
            ed=np.zeros_like(pt);cv2.polylines(ed,[np.int32(pts*16)],True,(150,165,175),3,cv2.LINE_AA,4);pt=cv2.addWeighted(pt,1.05,ed,.22,0)
            s.p.append((x,y,R,pt,al,r.rand(),r.uniform(-1,1),r.uniform(-7,7),r.uniform(.8,1.25)))
    def draw(s,im,t,t0,t1):
        for x,y,R,pt,al,d,vx,vr,sc in s.p:
            a=t-(t0+(t1-t0)*d)
            if a<0:continue
            px=x+vx*170*a;py=y-60*a+1500*a*a;
            if py>H+120:continue
            ca=math.cos(vr*a);sq=max(.25,abs(math.cos(vr*.7*a)));M=cv2.getRotationMatrix2D((R,R),math.degrees(vr*a*.6),sc);M[1,:]*=1;M[:,2]+=0
            p=cv2.warpAffine(pt,M,(2*R,2*R));q=cv2.warpAffine(al,M,(2*R,2*R));hh=max(4,int(2*R*sq));p=cv2.resize(p,(2*R,hh));q=cv2.resize(q,(2*R,hh))
            x0,y0=int(px-R),int(py-hh/2);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+2*R),min(H,y0+hh)
            if X0>=X1 or Y0>=Y1:continue
            u=q[Y0-y0:Y1-y0,X0-x0:X1-x0,None].astype(np.uint16);v=p[Y0-y0:Y1-y0,X0-x0:X1-x0].astype(np.uint16);d2=im[Y0:Y1,X0:X1].astype(np.uint16);im[Y0:Y1,X0:X1]=((d2*(255-u)+v*(80+int(175*abs(ca)))//255*u)//255).astype(np.uint8)
def cai():
    b=bytearray(W*H*4);s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,b,W*4);return b,cairo.Context(s)
def over(im,b,a=1.):
    q=np.frombuffer(b,np.uint8).reshape(H,W,4);al=q[:,:,3];ys=np.where(al.any(1))[0]
    if len(ys)==0:return
    y0,y1=ys[0],ys[-1]+1;A=(255-(al[y0:y1].astype(np.uint16)*a)).astype(np.uint16)[:,:,None];im[y0:y1]=np.clip((im[y0:y1]*A)//255+(q[y0:y1,:,:3]*a).astype(np.uint16),0,255).astype(np.uint8)
def txt(c,s,x,y,size,col,font='Poppins',weight=cairo.FONT_WEIGHT_BOLD,out=0,oc=(0,0,0)):
    c.select_font_face(font,cairo.FONT_SLANT_NORMAL,weight);c.set_font_size(size);e=c.text_extents(s);c.move_to(x-e[2]/2-e[0],y);c.text_path(s)
    if out:c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_width(out);c.set_source_rgba(*oc,1);c.stroke_preserve()
    c.set_source_rgba(*col,1);c.fill()
