from film import *
FPS=30
COOL=(1.05,.98,.90);  # colours are BGR
def base(): return dict(k=(1.02,.98,.92),ki=1.05,r=(.10,.05,1.),ri=1.05,f=(.60,.50,.44),fi=.30,e=(1,1,1),ei=1.9,fog=.010,fc=(.030,.022,.018),ex=1.45,sat=1.05,vig=.75,zoom=1.0,cx=.5,cy=.5,sh=0.,rot=0.,bloom=.35)
def zoomto(p,z,cx=.5,cy=.5): p['zoom']*=z;p['cx']=cx;p['cy']=cy
eyeM={}
def anch(s,t,w):
    f=f'{KD}/{key(s,t,w)}_a.txt'
    return [tuple(map(float,l.split())) for l in open(f)]
def render(fi):
    T=fi/FPS
    for i,(a,b,s,ks) in enumerate(SH):
        if a<=T<b or i==len(SH)-1: break
    t=T-a;d=b-a;p=base();add=np.zeros((AH,AW,3),np.uint8);post=[];q=t/d
    La=None
    if s=='s1':
        p['fi']=.42;p['ri']=1.3;p['sh']=.006*ss(.5,1.1,t)*(1-ss(1.6,2.6,t));p['ki']=lerp(.35,1.12,ss(0,.55,t));p['ei']=2.4;zoomto(p,1+.05*ss(1.1,3.3,t),.45,.42);dust(add,T,60,46)
        if t>1.05 and t<1.5: p['zoom']*=1+.03*(1-ss(1.05,1.5,t))
        add=cv2.add(add,smoke(T,26*ss(.5,1.2,t),(1,.9,.85)))
    elif s=='s2':
        p['ei']=3.4*ss(1.05,1.35,t)*(0 if 1.95<t<2.02 else 1);p['ri']=.55*ss(1.0,1.8,t);p['ki']=1.25*(1 if t>.12 else .2+.8*(fi%2));zoomto(p,1.22+.14*q,.5,.56)
        cone(add,.5,-.05,.05,.30,.70,34);dust(add,T,80,60)
    elif s=='s3' and a<10:
        p['ki']=1.15;p['fi']=.55;p['ri']=.7;zoomto(p,1.02+.05*q,.52,.38);p['fog']=.02
    elif s=='s4':
        p['sh']=.010*ss(.25,.6,t)*(1-ss(1.6,2.3,t));p['ri']=1.3;zoomto(p,1.02+.06*q,.5,.40)
        fl=1 if any(abs(t-x)<.034 for x in(.9,1.0,1.13,1.3,1.42,1.6,1.75,1.86)) else 0;p['ki']=1.05+.9*fl;dust(add,T,60,40)
        H=hits(.8,2.0,16,(.35,.30,.85,.62),5);sparks(add,t,H);tracers(add,t,H,(-.05,.95))
    elif s=='s5':
        k=ss(0,.18,t);p['k']=(.35,.70,1.25);p['ki']=.7+.7*k+.35*k*flk(T);p['ri']=.6;add=fire(T,1.0*k,.16,.4);p['sh']=.004;zoomto(p,1.03+.03*q,.5,.42)
    elif s=='s5b':
        k=1-ss(.35,1.0,t);La=None;p['k']=tuple(lerp(x,y,1-k) for x,y in zip((.35,.70,1.25),(1.02,.98,.92)));p['ki']=.95+.4*k*flk(T);p['ei']=(1.6+.6*math.sin(T*9))*(1-.55*ss(.8,1.44,t));zoomto(p,1.06+.04*q,.5,.42)
        add=cv2.add(fire(T,k,.16,.4),smoke(T,70*ss(.4,.9,t),(.9,.95,1.)));u=ss(0,.45,t)
        La=load(key('s5b',0,1)) if u>=1 else [cv2.addWeighted(x,1-u,y,u,0) for x,y in zip(load(key('s5',0,1)),load(key('s5b',0,1)))]
        embers(add,T,40)
    elif s=='s6':
        H=hits(.02,1.25,22,(.22,.28,.95,.62),9);sparks(add,t,H);tracers(add,t,H,(-.05,1.0));fl=min([abs(t-h[0]) for h in H])<.03;p['ki']=.95+.7*fl;p['sh']=.007*(1-ss(1.2,1.5,t));p['ri']=1.4;zoomto(p,1.02+.07*q,.55,.42)
    elif s=='s7':
        p['sh']=.009*(1-ss(.6,1.1,t))+.004*ss(.9,1.2,t)*(1-ss(1.6,2.,t));p['ri']=1.5;p['ki']=1.15;p['ei']=2.6;zoomto(p,1.02+.10*q,.5,.36);dust(add,T,90,55);add=cv2.add(add,smoke(T,40*(1-ss(.5,1.9,t)),(1,1,1)))
    elif s=='s3':
        p['ki']=1.0;p['fi']=.6;p['ri']=.6;zoomto(p,1.30+.10*q,.36,.42);p['fog']=.02;post.append(lambda im:paper(im,t))
    elif s=='s9':
        p['ki']=1.3;p['ri']=.2;p['fi']=.2;zoomto(p,1.03+.09*q,.5,.5);cone(add,.5,-.05,.05,.30,.68,34);dust(add,T,80,60)
    elif s=='s10':
        p['ri']=.25;p['ki']=.66;p['fi']=.55;p['k']=(.94,.98,1.04);zoomto(p,1.02+.06*q,.5,.42);bl=[.50,1.45];La=load(key('s10',0,0));p['zoom']*=1+.03*q
        dust(add,T,40,34)
    elif s=='s11':
        c=ss(1.40,1.60,t);p['e']=(1.,1.,1.);p['ei']=1.5;p['ri']=lerp(1.25,.5,c);p['r']=tuple(lerp(x,y,c) for x,y in zip((1.,.92,.80),(.10,.05,1.)));p['ki']=lerp(.55,.95,c);p['fi']=lerp(.7,.18,c);zoomto(p,1.02+.03*q+.05*(1-ss(1.60,1.85,t))*(t>1.6),.5,.45);p['sh']=.022*(1-ss(1.60,2.05,t))*(t>1.58)
        dust(add,T,60,46)
        if t>1.6: add=cv2.add(add,puff(t-1.6,.5,.60))
    elif s=='s12':
        p['ri']=1.35;p['ei']=2.6;p['ki']=1.0;zoomto(p,1.02+.05*q,.5,.40);dust(add,T,50,40);p['sh']=.003
    elif s=='s13':
        La=mouth(t);p['ei']=2.6;p['ri']=1.35;zoomto(p,1.12+.10*q,.60,.42);p['sh']=.009*ss(1.40,1.46,t)*(1-ss(2.3,2.6,t));p['ki']=1.0
        add=cv2.add(add,smoke(T,22*ss(1.4,1.6,t),(1,.95,.9)))
    elif s=='s14':
        p['ri']=1.5;p['ei']=2.5;p['ki']=1.12;zoomto(p,1.02+.08*q,.4,.36);p['sh']=.005*(1-ss(.7,1.0,t))
    elif s=='s15':
        p['ri']=.9;p['ei']=2.0;p['ki']=.92;zoomto(p,1.10+.05*q,.5,.5);post.append(lambda im:subscribe(im,t))
    elif s=='s16':
        La=mid('s16',(0,0),(0,1),.5+.5*math.sin(t*2*math.pi*3.1-1.2));p['ri']=.55;p['ei']=1.8;p['ki']=1.05;p['fi']=.45;zoomto(p,1.42+.06*q,.5,.60)
    elif s=='s17':
        p['ri']=.8;p['ki']=1.05;p['fi']=.45;zoomto(p,1.03+.16*ss(.1,1.2,t),.62,.52)
    elif s=='s18':
        p['ei']=2.5;p['ri']=1.0*(1-.5*q);zoomto(p,1.05+.06*q,.5,.42)
    elif s=='s19':
        p['ri']=.8;p['ei']=2.2;p['ki']=1.15;zoomto(p,1.20+.14*q,.74,.56);dust(add,T,70,55);cone(add,.5,-.05,.06,.42,.72,20)
    elif s=='s20':
        p['ri']=.8;p['ki']=1.1;zoomto(p,1.02+.05*q,.5,.42);p['sh']=.004*(1-ss(.9,1.3,t));post.append(lambda im:plates(im,t,p));add=cv2.add(add,smoke(T,46*ss(.3,1.,t),(.9,.95,1.)))
    elif s=='s21':
        p['ri']=.40;p['ki']=1.1;zoomto(p,1.02+.06*q,.45,.42)
    elif s=='s22':
        p['ri']=lerp(.7,.25,q);p['k']=(.92,.97,1.05);p['ki']=1.0;zoomto(p,1.07+.05*q,.55,.42);dust(add,T,60,50)
    elif s=='s23' and a<44:
        p['ri']=.25;p['r']=(.8,.7,.6);p['k']=(.86,.95,1.10);p['ki']=1.1;p['fi']=.45;zoomto(p,1.10+.05*q,.5,.42);dust(add,T,70,60);cone(add,.5,-.05,.08,.42,.75,22)
    elif s=='s3c':
        r=.5+.5*math.sin(T*5.5);p['ki']=1.0;p['fi']=.55;p['ri']=.9+.5*r;zoomto(p,1.02+.12*q,.40,.42);p['fog']=.02
    elif s=='s23':
        r=.5+.5*math.sin(T*8);p['ri']=.35+.9*ss(1.35,1.5,t)*(.5+.5*r);p['k']=(.90,.96,1.06);p['ki']=1.0;p['fi']=.40;zoomto(p,1.15+.10*q,.5,.40);lasers23(add,T,t)
    elif s=='s26':
        r=.5+.5*math.sin(T*8);p['ri']=1.4;p['ki']=.95;p['fi']=.4;zoomto(p,1.02+.10*q,.40,.42);p['r']=(.12,.08,1.);A=anch('s26',0,0)[3:-4]
        for i,(x,y,z) in enumerate(A):
            on=ss(.02+.04*(i%10),.10+.04*(i%10),t)
            if z<.2 or on<=0: continue
            x,y=proj(p,x,y);L=line_l(add,(x,y),(x+1.4,y-.02+.012*math.sin(T*2+i)),on)
    elif s=='s27':
        H=hits(.10,2.35,52,(.16,.30,.90,.62),21);sparks(add,t,H,.34,14,.6);tracers(add,t,H,None);fl=min([abs(t-h[0]) for h in H])<.024;p['ki']=.85+.75*fl;p['sh']=.009;p['ri']=.6+.7*fl;zoomto(p,1.02+.06*q,.5,.45);add=cv2.add(add,smoke(T,40*ss(.5,1.5,t),(.9,.95,1.)))
    elif s=='s28':
        H=hits(.0,1.9,40,(.16,.25,.98,.37),33);sparks(add,t,H,.34,12,.5,(90,170,255));fl=min([abs(t-h[0]) for h in H])<.024;p['r']=(.25,.55,1.);p['ri']=.35+.9*fl;p['k']=(.74,.92,1.12);p['ki']=.95;p['fi']=.40;p['sh']=.003;zoomto(p,1.06+.10*q,.54,.56);dust(add,T,50,50)
    elif s=='s29':
        La=mid('s29',(0,0),(0,1),.5+.5*math.sin(t*2*math.pi*2.3));p['r']=(.25,.35,1.);p['ri']=.6;p['k']=(1.0,.97,.95);p['ki']=.95;p['fi']=.40;zoomto(p,1.03+.10*q,.46,.50);post.append(lambda im:tears(im,t,p))
    elif s=='s30':
        k=ss(.7,1.9,t);p['ei']=1.8+3.2*k;p['e']=(lerp(1,.30,k),lerp(1,.42,k),lerp(1,1.35,k));p['ri']=.4+1.3*k;p['ki']=1.0-.5*k;zoomto(p,1.03+.16*q,.52,.44);p['sh']=.006*k*(1-ss(2.2,2.7,t));p['r']=(.10,.05,1.)
    elif s=='s31':
        p['ei']=4.5;p['e']=(.3,.42,1.35);p['ri']=2.0;p['ki']=.70+.2*flk(T,9,5);p['sh']=.013*(1-ss(.8,1.5,t));zoomto(p,1.02+.12*q,.48,.36);dust(add,T,90,55);add=cv2.add(add,smoke(T,34,(.4,.4,1.)));p['bloom']=.6
    elif s=='s32':
        A=anch('s32',0,0)[3:8];on=[t<.42+.16*k for k in (2,0,4,1,3)];fl=0
        if t<1.05:
            r=np.random.RandomState(fi//2)
            for i,(x,y,z) in enumerate(A):
                if on[i] and r.rand()<.5 and -.1<x<1.1:
                    X,Y=proj(p,x,y);spot(add,X,Y,.20,(150,215,255),1.2);fl+=1
        dk=1-ss(.95,1.10,t);p['ki']=(.40+.35*min(fl,2))*dk*(1 if t<.8 or fi%3 else .25);p['ri']=1.5*dk+.0;p['fi']=.25*dk;p['ei']=5.0;p['e']=(.3,.42,1.35);p['sh']=.009*(t<1.0);p['bloom']=.7;zoomto(p,1.02+.06*q+ .30*ss(1.05,1.60,t),.50,.36)
        if t>1.585: p.update(ki=0,ri=0,fi=0,ei=0)
        elif t>1.50: p.update(ki=1.4,ri=2.6,fi=.5);p['zoom']*=1.45
    elif s=='s33':
        p['r']=(.9,.7,.45);p['ri']=.30;p['k']=(.92,.95,1.02);p['ki']=.62;p['fi']=.30;zoomto(p,1.05+.08*q,.54,.52);dust(add,T,60,50);p['ki']*=ss(0,.35,t)
    elif s=='s34':
        st=[.62,1.32,1.90];z=1.;sh=0
        for x in st: z*=1+.20*ss(x,x+.10,t);sh+=.02*(1-ss(x,x+.35,t))*(t>x)
        La=mid('s34',(0,0),(0,1),ss(.5,1.6,t));p['e']=(.3,.42,1.35);p['ei']=3.+1.2*sum(t>x for x in st);p['ri']=1.2+.35*sum(t>x for x in st);p['ki']=.95-.13*sum(t>x for x in st);p['zoom']*=z;p['cx'],p['cy']=.5,.42;p['sh']=sh;dust(add,T,80,50);p['bloom']=.55
    elif s=='wall' and a<69:
        p['ri']=.5+.25*math.sin(T*4);p['ki']=.75*(1 if not(.30<t<.36 or .42<t<.46) else .2);p['fi']=.35;zoomto(p,1.03+.13*q,.5,.44);post.append(lambda im:sign(im,t,p))
    elif s=='wall':
        p['ri']=.0;p['ki']=.16;p['fi']=.22;zoomto(p,1.02+.05*q,.5,.44);clockglow(add,p);post.append(lambda im:clock(im,t,p))
    elif s=='s36':
        k=ss(.55,.95,t);p['ki']=.20*(1-.6*k);p['fi']=.16;p['ri']=.35+.9*k;p['ei']=5.5*ss(.45,.8,t);p['e']=(.3,.45,1.35);p['bloom']=.7;zoomto(p,1.05+.55*ss(.60,1.45,t),.22,.32)
        if t>1.50: p.update(ki=0,ri=0,fi=0,ei=0)
    if La is None: La=layers(s,ks,t)
    if s=='s10':
        for x in bl:
            u=min(1,1.7*(1-abs(t-x)/.10))
            if u>0: La=[cv2.addWeighted(m1,1-u,m2,u,0) for m1,m2 in zip(La,load(key('s10',2,0)))]
    im=grade(La,p,add,fi)
    for f in post: im=f(im) if f is not None else im
    return im
def mat(p,fi):
    z=p['zoom']*w/ (w) ;r=np.random.RandomState(fi//1);sh=p['sh'];T=fi/30
    ox=sh*math.sin(T*61)*1.0+sh*.6*math.sin(T*97+1);oy=sh*math.sin(T*73+2)+sh*.6*math.sin(T*113);ox+=.0016*math.sin(T*1.7);oy+=.0014*math.sin(T*2.1+1)
    cx,cy=p['cx'],p['cy'];s=1/z;th=.0025*math.sin(T*1.3)+sh*.35*math.sin(T*53);c,n=math.cos(th)*s,math.sin(th)*s;k=w/W
    zz=max(1.012,1.);c/=zz;n/=zz
    return c*k,-n*k,n*k,c*k,(cx+ox)*w-(c*cx*W-n*cy*H)*k,(cy+oy)*h-(n*cx*W+c*cy*H)*k
def proj(p,x,y): # picture position -> screen position
    s=1.012*p['zoom'];return p['cx']+(x-p['cx'])*s,p['cy']+(y-p['cy'])*s
def grade(L,p,add,fi):
    a,b,c,d,e,f=mat(p,fi);M=np.float32([a,b,e,c,d,f]);col=np.float32([x*p['ki'] for x in p['k']]+[x*p['ri'] for x in p['r']]+[x*p['fi'] for x in p['f']]+[x*p['ei'] for x in p['e']])
    out=np.empty((H,W,3),np.uint8);lib.comp(L[0],L[1],L[2],L[3],L[4],w,h,M,col,p['fog'],np.float32(p['fc']),p['ex'],np.ascontiguousarray(add),AW,AH,p['sat'],p['vig'],fi,13.,out,W,H)
    q=cv2.resize(out,(W//8,H//8),interpolation=cv2.INTER_AREA);q=cv2.subtract(q,(150,150,150,0));q=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),3),.9,cv2.GaussianBlur(q,(0,0),11),.9,0);q=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR);return cv2.addWeighted(out,1,q,p['bloom']*2.2,0)
def cone(im,x,y,r0,r1,y1,b):
    q=np.zeros((AH//4,AW//4,3),np.uint8);w4,h4=AW//4,AH//4;cv2.fillPoly(q,[np.int32([[ (x-r0)*w4,y*h4],[(x+r0)*w4,y*h4],[(x+r1)*w4,y1*h4],[(x-r1)*w4,y1*h4]])],(b,b*.97,b*.9));gr=np.linspace(1,.35,h4)[:,None,None];q=(q*gr).astype(np.uint8);q=cv2.GaussianBlur(q,(0,0),6);cv2.add(im,cv2.resize(q,(AW,AH),interpolation=cv2.INTER_LINEAR),im)
def tracers(im,t,H,src):
    for i,(t0,x,y,_) in enumerate(H):
        a=t-(t0-.05)
        if 0<=a<.075:
            r=np.random.RandomState(i);s=src if src else (r.uniform(.0,1.),1.05);u=a/.055;p=lambda v:(lerp(s[0],x,v),lerp(s[1],y,v));line(im,p(max(0,min(1,u-.45))),p(min(1,u)),(120,220,255),3)
def embers(im,T,n):
    r=np.random.RandomState(6)
    for i in range(n):
        x,y,s,f=r.rand(4);Y=(y-T*(.10+.2*f))%1;X=(x+.03*math.sin(T*3+i))%1;cv2.circle(im,(int(X*AW),int(Y*AH)),1+int(s*1.6),(40,130,255),-1,cv2.LINE_AA)
def puff(t,x,y):
    ww,hh=135,240;a=max(0,1-t/.95)**1.5*150;n=roll(N1,30*t,0,ww,hh,2.2,2.);gx,gy=np.meshgrid(np.linspace(0,1,ww),np.linspace(0,1,hh));R=.10+.55*ss(0,.8,t);d=np.clip(1-np.sqrt(((gx-x)/R)**2+((gy-y)/(R*.24))**2),0,1);v=np.clip(d*n*2.2,0,1)*a;return (cv2.resize(v.astype(np.float32),(AW,AH),interpolation=cv2.INTER_CUBIC)[:,:,None]*np.float32((1,.96,.9))).clip(0,255).astype(np.uint8)
def line_l(im,a,b,on,j=0):
    line(im,a,b,tuple(int(c*on) for c in(20,10,90)),4);line(im,a,b,tuple(int(c*on) for c in(90,80,255)),1);spot(im,a[0],a[1],.03,(30,20,255),on)
D23=[(.55,.36),(.46,.33),(.60,.41),(.40,.40),(.68,.46),(.32,.47),(.62,.34),(.52,.30),(.72,.52),(.27,.53),(.50,.545),(.37,.36),(.64,.56),(.34,.58)]
def lasers23(im,T,t):
    for i,(x,y) in enumerate(D23):
        t0=(.05+.10*i) if i<6 else .85+.055*(i-6);on=ss(t0,t0+.06,t)
        if on<=0:continue
        x+=.006*math.sin(T*3+i*2);y+=.004*math.sin(T*4+i);r=np.random.RandomState(i);s=(r.uniform(-.3,1.3),1.05);line(im,s,(x,y),tuple(int(c*on) for c in(10,6,74)),2);spot(im,x,y,.030,(40,30,255),on*1.2);spot(im,x,y,.011,(200,190,255),on*1.3)
def mouth(t): # jaw follows the two beats of the word
    j=0
    for a0,a1,m in((1.42,1.74,.75),(1.86,2.20,1.0),(2.20,2.46,.45)):
        if a0<=t<a1: j=max(j,m*math.sin(math.pi*(t-a0)/(a1-a0))**.8)
    j=max(j,.06+.05*math.sin(t*2));k=[0,.33,.66,1]
    for a,b in zip(k,k[1:]):
        if a<=j<=b: return mid('s13',(a,0),(b,0),(j-a)/(b-a))
    return load(key('s13',1,0))
_pl={}
def plates(im,t,p):
    if 'a' not in _pl:
        L=load(key('s20',0,0));P=dict(p);P['sh']=0;P['zoom']=1.04;src=grade(L,P,np.zeros((AH,AW,3),np.uint8),0);m=cv2.resize(L[4][:,:,1],(W,H));lum=cv2.GaussianBlur(src,(0,0),14).max(2);m[lum>105]=0;_pl['a']=Plates(src,m,40,3,(34,92),(.10,.20,.98,.66))
    _pl['a'].draw(im,t,.18,1.05);return im
def tears(im,t,p):
    b,c=cai();A=anch('s29',0,0)[-4:];ex=[(A[0][0],A[0][1],A[2][0],A[2][1]),(A[1][0],A[1][1],A[3][0],A[3][1])]
    for i,(x,y,x2,y2) in enumerate(ex):
        for k in range(2):
            u=(t*.95+k*.5+i*.23)%1;X,Y=proj(p,lerp(x,x2,u),lerp(y,y2,u));X*=W;Y*=H;r=7+3*u;c.save();c.translate(X,Y);c.scale(1,1.45);g=cairo.RadialGradient(-2,-2,1,0,0,r);g.add_color_stop_rgba(0,1,1,1,.95);g.add_color_stop_rgba(.6,.75,.86,.95,.65);g.add_color_stop_rgba(1,.6,.75,.9,.15);c.set_source(g);c.arc(0,0,r,0,6.3);c.fill();c.restore()
        X,Y=proj(p,x,y);X2,Y2=proj(p,x2,y2);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_width(7);c.set_source_rgba(.85,.93,1,.30);c.move_to(X*W,Y*H);c.line_to(X2*W,Y2*H);c.stroke()
    over(im,b);return im
TE=[(.41,.46,.40,.50),(.55,.45,.57,.49)]
def paper(im,t):
    k=ss(.05,.32,t);b,c=cai();c.translate(690,lerp(2300,1010,k));c.rotate(.045);c.set_source_rgba(0,0,0,.45);c.rectangle(-268,-318,560,690);c.fill();g=cairo.LinearGradient(-280,-330,280,360);g.add_color_stop_rgb(0,.90,.88,.80);g.add_color_stop_rgb(1,.70,.67,.58);c.set_source(g);c.rectangle(-280,-330,560,690);c.fill();F='Special Elite';D=(.10,.09,.08)
    txt(c,'SCP FOUNDATION',0,-270,34,D,F);c.set_line_width(3);c.set_source_rgb(*D);c.move_to(-240,-245);c.line_to(240,-245);c.stroke()
    txt(c,'TEST PROPOSAL',0,-185,46,D,F);txt(c,'SUBJECT: SCP-682',0,-105,36,D,F);txt(c,'WEAPONS USED:',0,-20,36,D,F)
    if t>.75: txt(c,'NONE',0,85,96,(.62,.05,.05),F)
    if t>1.25:
        c.save();c.translate(20,240);c.rotate(-.14);s=1+.6*(1-ss(1.25,1.36,t));c.scale(s,s);c.set_line_width(8);c.set_source_rgba(.70,.05,.05,.92);c.rectangle(-205,-62,410,112);c.stroke();txt(c,'APPROVED',0,22,66,(.70,.05,.05),F);c.restore()
    over(im,b);return im
def subscribe(im,t):
    b,c=cai();k=ss(.05,.22,t);s=.6+.4*k+.06*math.sin(min(1,k)*3.14);pr=1-.07*math.exp(-((t-.95)/.07)**2);c.translate(540,430);c.scale(s*pr,s*pr);on=t>.98
    c.set_source_rgba(0,0,0,.5*k);rrc(c,-330,-78,672,172,86);c.fill();c.set_source_rgba(*((.30,.30,.32) if on else (.86,.05,.05)),k);rrc(c,-336,-90,672,172,86);c.fill();c.push_group();txt(c,'SUBSCRIBED' if on else 'SUBSCRIBE',0,22,84,(1,1,1));c.pop_group_to_source();c.paint_with_alpha(k)
    # pointer
    u=ss(.35,.85,t);x,y=lerp(420,215,u),lerp(330,40,u);c.set_source_rgba(1,1,1,ss(.3,.45,t));c.move_to(x,y);[c.line_to(x+a,y+d) for a,d in((0,92),(22,72),(38,108),(56,100),(40,66),(68,64))];c.close_path();c.fill_preserve();c.set_source_rgba(0,0,0,ss(.3,.45,t));c.set_line_width(5);c.stroke();over(im,b);return im
def rrc(c,x,y,ww,hh,r): c.new_path();c.arc(x+ww-r,y+r,r,-1.5708,0);c.arc(x+ww-r,y+hh-r,r,0,1.5708);c.arc(x+r,y+hh-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path()
_sg={}
def sign(im,t,p):
    if 's' not in _sg:
        SW,SH_=820,900;b=bytearray(SW*SH_*4);S=cairo.ImageSurface(cairo.FORMAT_ARGB32,SW,SH_,b,SW*4);c=cairo.Context(S);g=cairo.LinearGradient(0,0,SW,SH_);g.add_color_stop_rgb(0,.86,.84,.78);g.add_color_stop_rgb(.5,.72,.70,.64);g.add_color_stop_rgb(1,.50,.48,.43);rrc(c,6,6,SW-12,SH_-12,26);c.set_source(g);c.fill();rrc(c,24,24,SW-48,SH_-48,16);c.set_line_width(9);c.set_source_rgb(.55,.04,.04);c.stroke();c.set_source_rgb(.60,.04,.04);c.rectangle(28,28,SW-56,150);c.fill();txt(c,'CELL 682  -  RULE 1',SW/2,124,62,(.95,.93,.88));txt(c,'NEVER',SW/2,360,168,(.08,.07,.07));txt(c,'MAKE THE',SW/2,520,128,(.08,.07,.07));txt(c,'BABY CRY',SW/2,722,142,(.62,.04,.04));txt(c,'SITE COMMAND',SW/2,835,42,(.25,.23,.21))
        for x,y in((52,205),(SW-52,205),(52,SH_-52),(SW-52,SH_-52)): c.arc(x,y,13,0,6.3);c.set_source_rgb(.35,.34,.32);c.fill();c.arc(x-3,y-3,6,0,6.3);c.set_source_rgb(.8,.8,.76);c.fill()
        a=np.frombuffer(b,np.uint8).reshape(SH_,SW,4).copy();n=cv2.resize(fbmt(512,12),(SW,SH_),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(roll(N2,0,0,512,512,2.5,.9),(SW,SH_));wear=np.clip((n-.50)*7,0,1)[:,:,None];a[:,:,:3]=np.clip(a[:,:,:3]*(.72+.45*n2[:,:,None])*(1-.62*wear)+np.float32((22,40,72))*wear*.8*(a[:,:,3:]>0),0,255)
        r=np.random.RandomState(5)
        for i in range(34):
            x,y=r.randint(0,SW),r.randint(0,SH_);l=r.uniform(20,130);q=r.uniform(-.6,.6);cv2.line(a[:,:,:3].copy() if 0 else a,(x,y),(int(x+l*math.cos(q)),int(y+l*math.sin(q))),(60,66,70,255) if a[y,x,3] else (0,0,0,0),1,cv2.LINE_AA)
        al=np.zeros((SH_,SW),np.uint8);cv2.rectangle(al,(12,12),(SW-12,SH_-12),255,-1);a[:,:,3]=np.minimum(np.frombuffer(b,np.uint8).reshape(SH_,SW,4)[:,:,3],255);_sg['s']=a
        # four claw marks
        _sg['c']=[((560+i*62,250+18*i),(420+i*66,640+14*i)) for i in range(4)]
    a=_sg['s'];z=1.012*p['zoom'];X,Y=proj(p,.5,.40);sc=z*1.0;lt=(.72+.10*math.sin(T_(t)*4))*(1 if not(.30<t<.36 or .42<t<.46) else .3)
    M=np.float32([[sc,-.012,X*W-sc*a.shape[1]/2],[.012,sc,Y*H-sc*a.shape[0]/2]]);sh=cv2.warpAffine(a[:,:,3],M+np.float32([[0,0,16],[0,0,22]]),(W,H));sh=cv2.resize(cv2.GaussianBlur(cv2.resize(sh,(W//4,H//4)),(0,0),5),(W,H));im=(im*(1-.65*sh[:,:,None]/255.)).astype(np.uint8)
    q=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR);al=q[:,:,3:]/255.;gy=np.linspace(1.12,.78,H)[:,None,None];return (im*(1-al)+q[:,:,:3]*al*lt*gy).clip(0,255).astype(np.uint8)
def T_(t): return t
def clockglow(im,p): X,Y=proj(p,.5,.38);spot(im,X,Y,.75,(20,14,150),.55)
def clock(im,t,p):
    b,c=cai();X,Y=proj(p,.5,.38);c.translate(X*W,Y*H);z=p['zoom'];c.scale(z,z);c.set_source_rgba(0,0,0,.6);rrc(c,-348,-160,720,350,30);c.fill();g=cairo.LinearGradient(0,-170,0,170);g.add_color_stop_rgb(0,.11,.11,.12);g.add_color_stop_rgb(1,.035,.035,.04);c.set_source(g);rrc(c,-360,-170,720,340,30);c.fill();c.set_source_rgb(.03,.004,.004);rrc(c,-325,-135,650,270,14);c.fill()
    seg(c,'3:00' if t>.30 else '2:59');over(im,b);return im
SG={'0':'abcdef','2':'abdeg','3':'abcdg','5':'acdfg','9':'abcdfg'}
def seg(c,s):
    x=-265
    for ch in s:
        if ch==':':
            for y in(-42,42): c.set_source_rgb(1,.12,.08);c.rectangle(x-2,y-13,26,26);c.fill()
            x+=66;continue
        P={'a':(0,-100,120,-100),'b':(120,-100,120,0),'c':(120,0,120,100),'d':(0,100,120,100),'e':(0,0,0,100),'f':(0,-100,0,0),'g':(0,0,120,0)}
        for k,(x0,y0,x1,y1) in P.items():
            on=k in SG[ch];c.set_source_rgb(*((1,.13,.08) if on else (.09,.012,.010)));c.set_line_width(25);c.set_line_cap(cairo.LINE_CAP_BUTT);dx=(x1>x0)*15;dy=(y1>y0)*15;c.move_to(x+x0+dx,y0+dy);c.line_to(x+x1-dx,y1-dy);c.stroke()
        x+=180
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        o=[]
        for a in sys.argv[3:]:
            im=render(int(round(float(a)*FPS)));im=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);cv2.putText(im,a,(8,24),0,.7,(0,255,255),2);o.append(im)
        n=7;o+= [np.zeros_like(o[0])]*((-len(o))%n);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,88])
    elif sys.argv[1]=='still':
        for a in sys.argv[2:]: cv2.imwrite(f'st_{a}.jpg',render(int(round(float(a)*FPS))),[1,93])
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE)
        for f in range(a,b): P.stdin.write(render(f).tobytes())
        P.stdin.close();P.wait()
