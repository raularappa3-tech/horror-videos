import os;os.environ.setdefault('OPENCV_LOG_LEVEL','ERROR')
import sys,json
_s=open('film.py').read();_s=_s.replace('import art\n','');i=_s.index('\nS0={n:a');j=_s.index('def chips(');k=_s.index('FRM,SHEEN')
exec(_s[:i]);exec(_s[j:k])
i=_s.index('def split(im,d):');exec(_s[i:_s.index('# words that flip')])
import wall,random
from wall import card,put,tag,big as bigt
S0={n:a for _,a,b,n in SH};S1={n:b for _,a,b,n in SH};at=lambda n,p:S0[n]+p*(S1[n]-S0[n])
NM=json.load(open('names.json'))
DC=(52,54,60);BL=(20,14,90)
# ---- walls of real comments
CW,CH=352,100;RO=CH+6
def strips(L,hot=()):
    L=[x for x in L];random.Random(3).shuffle(L);L=list(hot)+[x for x in L if x not in hot];o=[]
    for c in range(3):
        q=L[c::3];s=np.zeros((RO*len(q),CW+12,4),np.uint8)
        for j,(a,t) in enumerate(q):k=card(a,t,CW,CH);s[j*RO:(j+1)*RO]=k[:RO]
        o.append(s)
    return o
_w={}
def wallim(key,t,sp,base=(12,9,9)):
    """three columns of cards, always rising"""
    if key not in _w:
        L=NM[key] if key!='A' else NM['S'][:260]+NM['M']+NM['G']+NM['D'];_w[key]=strips(L,[x for x in NM['M'] if x[0] in('ElijahHines-d8c1k','lalithaa9508')] if key=='M' else [x for x in NM['S'] if x[0] in('Ma.jesusaLachica',)] if key=='S' else ())
    rgb=np.zeros((H,W,3),np.float32)+np.float32(base);al=np.zeros((H,W),np.float32)
    for c,s in enumerate(_w[key]):
        v=sp*(1,1.22,1.1)[c]*t;n=s.shape[0];o=int(v+(0,37,71)[c])
        idx=(np.arange(H)+o)%n;L=s[idx];x0=1+c*(CW+8);x1=min(W,x0+L.shape[1]);L=L[:,:x1-x0];a=L[...,3:].astype(np.float32)/255;rgb[:,x0:x1]=rgb[:,x0:x1]*(1-a)+L[...,:3]*a;al[:,x0:x1]=a[...,0]
    return rgb,al
_r={}
def rmask(s,p):
    a,b,v=pair(s,p);o=[]
    for t in(a,b):
        k=(s,t)
        if k not in _r:
            if len(_r)>5:_r.pop(next(iter(_r)))
            _r[k]=cv2.imread(f'g/{s}_{t:.4f}_rm.png',0)
        o.append(_r[k])
    if v<.02 or a==b:m=o[0]
    elif v>.98:m=o[1]
    else:
        f,g=flow(s,a,b);m1=cv2.remap(o[0],GX-v*f[:,:,0],GY-v*f[:,:,1],cv2.INTER_LINEAR);m2=cv2.remap(o[1],GX-(1-v)*g[:,:,0],GY-(1-v)*g[:,:,1],cv2.INTER_LINEAR);m=cv2.addWeighted(m1,1-v,m2,v,0)
    m=cv2.GaussianBlur(m,(0,0),1.3);return np.clip((m.astype(np.float32)/255-.35)/.5,0,1)
def cut(s,p,z=1.,dx=0,dy=0,cx=540,cy=960):
    M=np.float32([[z,0,cx-z*cx+dx],[0,z,cy-z*cy+dy]]);return cv2.warpAffine(frame(s,p),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32),cv2.warpAffine(rmask(s,p),M,(W,H),flags=cv2.INTER_LINEAR)
def over(bg,fg,m,halo=.8):
    sh=cv2.GaussianBlur(cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA),(0,0),15);sh=cv2.resize(sh,(W,H))[...,None];bg=bg*(1-halo*np.clip(sh*1.5,0,1));return bg*(1-m[...,None])+fg*m[...,None]
# ---- he is the fire now
import cairocffi as cairo
def eyelayer(opn,gx,gy,sc,cx,cy,grin,T):
    w2,h2=540,960;s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w2,h2);d=cairo.ImageSurface(cairo.FORMAT_ARGB32,w2,h2);c=cairo.Context(s);k=cairo.Context(d)
    for c_ in(c,k):c_.scale(.5,.5);c_.translate(cx,cy);c_.scale(sc,sc)
    def alm(q,g,o,gr=0):
        q.new_path();q.move_to(g*(66-gr),58+gr*.3);q.curve_to(g*120,-8-70*o-gr,g*214,-62-66*o-gr,g*(300+gr),-84-gr*.4);q.curve_to(g*276,-10+46*o+gr,g*170,66+40*o+gr,g*(66-gr),58+gr*.3);q.close_path()
    for g in(-1,1):
        alm(k,g,max(opn,.0),44);k.set_source_rgba(0,0,0,.90*min(1,opn*3));k.fill()
        k.new_path();k.move_to(g*40,-30);k.curve_to(g*120,-120,g*230,-190,g*360,-196);k.curve_to(g*240,-120,g*130,-70,g*40,-30);k.set_source_rgba(0,0,0,.85*min(1,opn*3));k.fill()
        if opn>.03:
            alm(c,g,opn);c.save();c.clip();ix,iy=g*182+gx*26,-16+gy*20;r=cairo.RadialGradient(ix,iy,6,ix,iy,150);r.add_color_stop_rgba(0,1,.98,.80,1);r.add_color_stop_rgba(.35,1,.80,.25,1);r.add_color_stop_rgba(.72,1,.34,.05,1);r.add_color_stop_rgba(1,.55,.05,.0,1);c.set_source(r);c.paint()
            for i in range(26):an=i*6.283/26+.1*math.sin(i*7);c.move_to(ix+18*math.cos(an),iy+18*math.sin(an));c.line_to(ix+(70+26*math.sin(i*5.1))*math.cos(an),iy+(70+26*math.sin(i*5.1))*math.sin(an));c.set_source_rgba(.55,.10,.0,.35);c.set_line_width(3);c.stroke()
            pw=13+5*math.sin(T*3.1);c.save();c.translate(ix,iy);c.scale(pw,92);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.02,0,0,1);c.fill();c.restore()
    if grin>.02:
        n=11;hw=330;y0=300;f=lambda x:y0-.00085*x*x*.9;gp=18+92*grin;top=[];bot=[]
        for q,c2 in((k,(0,0,0,.93)),(c,None)):
            P1=[(x,f(x)-gp*(1-(x/hw)**2)*.55) for x in np.linspace(-hw,hw,41)];P2=[(x,f(x)+gp*(1-(x/hw)**2)*.75) for x in np.linspace(hw,-hw,41)];q.new_path();q.move_to(*P1[0]);[q.line_to(*v) for v in P1+P2];q.close_path()
            if c2:q.set_source_rgba(*c2);q.fill_preserve();q.set_line_width(34);q.set_line_join(cairo.LINE_JOIN_ROUND);q.stroke()
            else:
                q.save();q.clip();r=cairo.LinearGradient(0,y0-90,0,y0+110);r.add_color_stop_rgba(0,1,.72,.18,1);r.add_color_stop_rgba(.5,1,.42,.06,1);r.add_color_stop_rgba(1,.75,.10,.0,1);q.set_source(r);q.paint();q.set_source_rgba(.03,.0,.0,1)
                for i in range(n+1):
                    x=-hw+2*hw*i/n;wd=hw/n*.92;e=(1-(x/hw)**2);q.move_to(x-wd,f(x)-gp*e*.55-30);q.line_to(x+wd,f(x)-gp*e*.55-30);q.line_to(x+3*math.sin(i*3),f(x)+gp*e*.30);q.close_path();q.fill();x2=x+hw/n;e=(1-(x2/hw)**2);q.move_to(x2-wd,f(x2)+gp*e*.75+30);q.line_to(x2+wd,f(x2)+gp*e*.75+30);q.line_to(x2,f(x2)-gp*e*.12);q.close_path();q.fill()
                q.restore()
    L=arr_(s);Dk=arr_(d);return L,Dk
def arr_(s):s.flush();return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(s.get_height(),s.get_width(),4).astype(np.float32)
def beast(im,T,opn,gx=0,gy=0,sc=1.,cx=540,cy=760,grin=0,blur=0,k=1.):
    """eyes (and a grin) that open inside the flames"""
    L,Dk=eyelayer(opn,gx,gy,sc,cx,cy,grin,T);wob=3.2*sc
    yy=np.arange(960,dtype=np.float32);dx=wob*(np.sin(yy/23-T*9)+.6*np.sin(yy/9-T*17));mx=(np.arange(540,dtype=np.float32)[None]+dx[:,None]).astype(np.float32);my=np.repeat(yy[:,None],540,1)
    L=cv2.remap(L,mx,my,cv2.INTER_LINEAR);Dk=cv2.remap(Dk,mx,my,cv2.INTER_LINEAR);Dk=cv2.GaussianBlur(Dk[...,3],(0,0),7+blur)/255.
    if blur:L=cv2.GaussianBlur(L,(0,0),blur)
    gl=cv2.GaussianBlur(L[...,:3],(0,0),16*sc)*1.1;u=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
    d=u(Dk)[...,None]*k;la=u(L[...,3])[...,None]/255*k;im=im*(1-.94*d);return im*(1-la)+u(L[...,:3])*k+u(gl)*k*(.9+.15*math.sin(T*23))
def firebg(T,amt=1.,top=-.55,dark=1.):
    a=fire(T,amt,top).astype(np.float32);b=fire(T*.7+9,amt,top+.35).astype(np.float32);f=cv2.resize(np.clip(a*.85+b*.55,0,255),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255);base=np.float32((8,14,38))*(.5+.5*np.linspace(0,1,H,dtype=np.float32)[:,None,None]);return (base+f)*dark
K['zf1']=([round(i/30,4) for i in range(31)],0)
_pc=[(0,(0,0,6)),(.22,(0,6,70)),(.45,(0,48,205)),(.68,(12,140,255)),(.86,(70,215,255)),(1,(190,250,255))];FP=np.zeros((256,3),np.float32)
for c_ in range(3):FP[:,c_]=np.interp(np.arange(256)/255.,[q[0] for q in _pc],[q[1][c_] for q in _pc])
def fhead(im,T,p,sc=1.,cx=540,cy=900,blur=0,k=1.,fade=1560,dark=.92):
    """682 himself, made of flames"""
    M=np.float32([[sc*.5,0,cx*.5-sc*.5*540],[0,sc*.5,cy*.5-sc*.5*900]]);f=cv2.warpAffine(frame('zf1',p),M,(540,960),flags=cv2.INTER_AREA);m=cv2.warpAffine(rmask('zf1',p),M,(540,960),flags=cv2.INTER_LINEAR)
    yy=np.arange(960,dtype=np.float32)[:,None];xx=np.arange(540,dtype=np.float32)[None];nz=roll(N1,0,300*T,540,960,.55,.33);nz2=roll(N2,-20*T,420*T,540,960,1.1,.6);n_=np.clip((nz*.6+nz2*.4-.5)*2.1+.5,0,1)
    ly=(yy-(cy+(fade-900)*sc)*.5)/(150*sc);a=m*np.clip(.5-ly-(n_-.5)*1.6,0,1)
    F_=f.astype(np.float32);b,g,r=F_[...,0],F_[...,1],F_[...,2];eye=np.clip((g-95)/60,0,1)*np.clip((r-b-85)/60,0,1);g_=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;tg=np.clip((r-g-70)/60,0,1)*(1-eye)
    e1=cv2.GaussianBlur(m,(0,0),5*sc);rim=np.clip(1-np.abs(e1-.5)*2,0,1)*m
    v=np.clip(np.clip(g_*1.55-.06,0,1)**.95*(.42+.95*n_)+.42*rim*(.5+n_)+.35*tg,0,1);c=FP[(v*255).astype(np.uint8)];eye=cv2.dilate(eye.astype(np.float32),np.ones((max(3,int(5*sc)),)*2,np.uint8));ew=cv2.GaussianBlur(eye,(0,0),1.4)[...,None];c=c*(1-ew)+np.float32((215,252,255))*ew
    mx=np.broadcast_to(xx,(960,540)).astype(np.float32)+(2.6*sc*(np.sin(yy/19-T*11)+.6*np.sin(yy/8-T*19))).astype(np.float32);my=np.broadcast_to(yy,(960,540)).astype(np.float32).copy()
    c=cv2.remap(c,mx,my,cv2.INTER_LINEAR);a=cv2.remap(a.astype(np.float32),mx,my,cv2.INTER_LINEAR);gl=cv2.GaussianBlur(cv2.remap(eye.astype(np.float32),mx,my,cv2.INTER_LINEAR),(0,0),11*sc)[...,None]*np.float32((90,205,255))*3.4
    if blur:c=cv2.GaussianBlur(c,(0,0),blur);a=cv2.GaussianBlur(a,(0,0),blur)
    U=lambda q:cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC);hal=U(cv2.GaussianBlur(a,(0,0),26*sc))[...,None];im=im*(1-dark*.72*np.clip(hal*1.3,0,1)*k);A_=np.clip(U(a),0,1)[...,None]*k;return im*(1-A_)+U(c).clip(0,255)*A_+U(gl).clip(0,255)*k
TY=tag('from YouTube');TI=tag('from Instagram')
WHO=[bigt(["WHO'S NEXT?"],132,[(.20,.24,1.)][::1])]
WHO=[bigt(["WHO'S"],190,[(1,1,1)]),bigt(["NEXT?"],230,[(1,.16,.12)])]
IGH=card('dream_20250308','Send scp 001',760,196,1);IGH2=card('lofi_ivy007','Gate Guardian',560,150,0)
def pop(im,a,x,y,t,al=1.):
    if t<0:return
    u=min(1,t/.16);s=1+.45*(1-u)**2+.05*math.exp(-t/.10)*math.sin(t*34)*(u>=1);h,w_=a.shape[:2];q=cv2.resize(a,(max(2,int(w_*s)),max(2,int(h*s))),interpolation=cv2.INTER_LINEAR);put(im,q,x-q.shape[1]//2,y-q.shape[0]//2,min(1,u*1.6)*al)
SCR=Wt('A','shy')-.05
RIP=at('zp5',.33);RIP2=at('zp7',.33);FACE=at('zp10',.24);ST=[at('zp15',x) for x in(.28,.58,.90)];HIT=at('zg6',.80);EYE=Wt('P','opens')-.06;TELL=Wt('U','tell')-.05
Z={'zp1':((1.0,.5,.45),(1.06,.5,.42)),'w2':((1.02,.5,.46),(1.12,.5,.44)),'w4':((1.0,.5,.5),(1.04,.5,.48)),'w1':((1.0,.5,.5),(1.08,.5,.42)),'zp4':((1.0,.5,.5),(1.06,.5,.45)),'zg1':((1.0,.5,.5),(1.10,.5,.46)),'zg8':((1.0,.5,.5),(1.16,.5,.46)),'zp20':((1.0,.5,.5),(1.08,.5,.48))}
def draw(T,n):
    for q in SH:
        if q[1]<=T<q[2]:break
    else:q=SH[-1]
    _,a,b,s=q;p=(T-a)/(b-a);e=T-a;ov=np.zeros((AH,AW,3),np.uint8);dx,dy=hand(T,1.8);rot=0;g=1.;pz=0
    z=[lerp(x,y,p) for x,y in zip(*Z.get(s,((1.0,.5,.5),(1.05,.5,.48))))]
    def sh_(t0,am,d):
        nonlocal dx,dy
        x,y=shake(T,t0,am,d);dx+=x;dy+=y
    def punch(t0,am,d=.12):
        nonlocal pz
        if T>=t0:pz+=am*math.exp(-(T-t0)/d)
    l=lvl(T)
    if s in('zp1',):sh_(0,26,.20);punch(0,.10,.14);sh_(SCR,40,.25);punch(SCR,.12,.16)
    if s=='w4':
        for k in range(7):sh_(a+.02+.21*k,12+4*k,.08)
    if s=='zp4':dx+=32*l*math.sin(T*67);dy+=32*l*math.sin(T*79)
    if s=='zp5':sh_(RIP,70,.2);punch(RIP,.14,.15)
    if s=='zp7':sh_(RIP2,80,.2);punch(RIP2,.16,.15)
    if s in('zp6','zp8'):k=1-p;dx+=7*k*math.sin(T*53);dy+=7*k*math.sin(T*67)
    if s=='zp9':dx+=7*math.sin(T*47);dy+=7*math.sin(T*59)
    if s=='zp10':k=ss(.05,.2,p)*(1-ss(.7,.8,p));dx+=7*k*math.sin(T*61);dy+=7*k*math.sin(T*73);sh_(at('zp10',.74),40,.25);punch(at('zp10',.74),.09,.2)
    if s=='zp11':dx+=3*math.sin(T*51);dy+=3*math.sin(T*63)
    if s=='zp14':dx+=3*math.sin(T*61)*ss(.5,1,p);dy+=3*math.sin(T*73)*ss(.5,1,p)
    if s=='zp15':
        for k,t0 in enumerate(ST):sh_(t0,(26,44,80)[k],.16);punch(t0,(.02,.04,.09)[k],.14)
    if s=='zp16':dx+=14*l*math.sin(T*57);dy+=14*l*math.sin(T*69)
    if s=='zg6':k=ss(.2,.8,p);dx+=14*k*math.sin(T*71);dy+=14*k*math.sin(T*83)
    if s=='zg7':sh_(a,70,.3)
    if s=='zg8':k=1-ss(0,.5,p);dx+=3*math.sin(T*41);sh_(EYE,30,.25);punch(EYE,.06,.25)
    M=camM(z[0]*(1+pz),z[1],z[2],dx,dy,rot);WP=lambda i:cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    top=None
    if s=='zp1':
        bg,_a_=wallim('S',T,430);fg,m=cut(s,p,z[0]*(1+pz)*1.02,dx,dy+70);im=over(bg,fg,m,.78);put(im,TY,260,196)
    elif s=='zp12':
        bg,_a_=wallim('M',e,330);fg,m=cut(s,p,1.18,dx*2,dy*2+30);im=over(bg,fg,m,.80);put(im,TY,260,196)
    elif s=='zp18':
        bg,_a_=wallim('D',e,300);gl=np.exp(-(((_gx-540)/330)**2+((_gy-760)/420)**2))[...,None];bg=bg*(1-.72*gl)+gl*np.float32((150,205,235))*(.62+.05*math.sin(T*3));fg,m=cut(s,p,1.0+.05*p,dx,dy+40);im=over(bg,fg,m,.10);put(im,TY,260,196)
    elif s=='zp21':
        im=firebg(T,1.,-.45,.80);im=fhead(im,T,.36+.24*p,1.28,540,640);fg,m=cut(s,p,1.55,0,560);im=over(im,fg*.9,m,.25)
    elif s=='zp22':
        im=firebg(T,1.,-.35,.62);im=fhead(im,T,.40+.20*p,1.22,540,520,2);fg,m=cut(s,p,1.35+.45*p,0,330+150*p);im=over(im,fg,m,.35)
    elif s=='zp23':
        im=firebg(T,1.,-.30,.42);im=cv2.GaussianBlur(im,(0,0),9);im=fhead(im,T,.36+.22*p,1.75,540,560,5,.9);fg,m=cut(s,p,1.0+.05*p,dx*.6,dy*.6+70);im=over(im,fg,m,.45)
    elif s=='end':
        k=ss(0,.12,e);gr=ss(.10,.45,e);im=firebg(T,1.,-.55,.86);im=fhead(im,T,lerp(.44,1.,ss(.10,.62,e)*.72+.28*p),1.22+.22*p,540,860)
        if T>=TELL:
            u=min(1,(T-TELL)/.22);wl,al=wallim('A',T-TELL,1180);al=al[...,None]*.66*u;f=np.exp(-(((_gx-540)/470)**2+((_gy-760)/430)**2))[...,None];al=al*(1-.62*f);im=im*(1-al)+wl*al;pop(im,WHO[0],540,1270,T-Wt('U','who',1)+.02);pop(im,WHO[1],540,1470,T-Wt('U','next')+.20)
        im*=1-.18*(1-k)
    else:
        im=WP(frame(s,p)).astype(np.float32)
    f_=im
    # additive half size effects
    if s in('w2','w1','zp4','zp6','zp8','zp9','zp10','zp11','zp13','zp14','zp16','zp17','zp19','zp20'):motes(ov,T,40,50)
    if s in('zg5','zg1','zg6','zg7','zg8','zp21','zp22','zp23','end'):embers(ov,T,90 if s!='end' else 60)
    if s in('zp5','zp7'):
        t0=RIP if s=='zp5' else RIP2;x1=T-t0;A=.5*AW,.52*AH
        if x1>=0:
            for k in range(7):puff(ov,A[0]+(k-3)*22,A[1]+10*(k%3),(x1-.01*k)/.8,46,(18,12,80),k+3,9)
            chips(im,A[0]*2,A[1]*2,x1,26,5,980,(14,10,96),9);g+=.45*max(0,1-x1/.10)
    if s=='zp10':
        for k in range(3):x1=(e*3+k*.33)%1;puff(ov,AW*(.44+.06*k),AH*.44,x1,20,(14,10,70),k+int(e*3+k*.33)*5)
    if s=='zp15':
        for k,t0 in enumerate(ST):
            for i in range(8):puff(ov,AW*((.56,.42,.72)[k]+(i-3.5)*(.02,.04,.09)[k]),AH*(.60,.66,.80)[k],(T-t0-.01*i)/.8,(14,28,70)[k],(52,54,60),i+9*k,9)
    if s=='zg6':
        k=ss(.55,.97,p);im=im+k*k*np.float32((170,225,255))*(.25+.75*np.exp(-((_gx-560)/(60+900*k))**2))[...,None]
    if s=='zg7':
        k=math.exp(-e/.16);im=im*(1-k)+np.float32((235,250,255))*k
        for i in range(8):x1=(e*.30+i*.125)%1;puff(ov,AW*(.50+.05*((i*.381)%1-.5)),AH*.60-x1*90,x1,44,(40,44,52),i+int(e*.3+i*.125)*7,7)
        ov=cv2.add(ov,smoke(T,.16,(60,80,110)))
    if s=='zg8':
        fr=ss(.0,.35,p);im=im+cv2.resize(fire(T,.95*fr,.05,0),(W,H)).astype(np.float32)*.55;o=ss(0,.34,T-EYE);fk=ss(-.55,.10,T-EYE);im=fhead(im,T,lerp(.02,.50,ss(-.10,1.05,T-EYE)),1.15+.30*ss(-.4,.9,T-EYE),540,900,0,fk) if fk>0 else im
    if s=='zp20':
        o=ss(.30,.60,p)
        if o>0:
            A=anch(s,p);x,y=F(M,A[0]);x,y=x*2+6,y*2+150;R_=70*o*(1+.05*math.sin(T*9));d2=((_gx-x)**2+(_gy-y)**2);im=im+np.exp(-d2/(2*(R_*3.2)**2))[...,None]*np.float32((210,160,90))*.55*o;gd_=np.clip(1-np.sqrt(d2)/R_,0,1);pl=(gd_>0);n_=_noi((_gx-x)/R_,(_gy-y)/R_,T);lit=np.clip(.35+.9*((_gx-x)*-.55+(_gy-y)*-.6)/R_+.5,0.05,1.3);col=np.where(n_[...,None]>.52,np.float32((70,120,60)),np.float32((190,110,30)));col=np.where(n_[...,None]>.66,np.float32((230,235,235)),col)*lit[...,None];edge=np.clip(gd_*R_/2.,0,1)[...,None];im=im*(1-edge)+col*edge
            for i in range(26):
                an=T*(1.2+.5*(i%3))+i*2.4;r=R_*(1.5+.9*((i*.618)%1));X,Y=x+math.cos(an)*r,y+math.sin(an)*r*.42;spot(ov,X/2,Y/2,5+3*(i%3),(255,225,170),.9*o*(.6+.4*math.sin(T*7+i)))
    if s=='w1' :pass
    if s=='zp13':g=lerp(.75,1,ss(0,.15,p))
    if s=='zp16':g=lerp(.3,1.55,ss(.0,.10,p))
    if s=='zp18':g=1
    if s in('zp1',) and T<.10:g+=.5*(1-T/.10)
    if s=='zp1' and 0<=T-SCR<.10:g+=.4*(1-(T-SCR)/.10)
    im=np.clip(im*g,0,255).astype(np.uint8);im=cv2.add(im,cv2.resize(ov,(W,H),interpolation=cv2.INTER_LINEAR))
    if s=='zp10' and T>=at('zp10',.74):im=split(im,int(12*math.exp(-(T-at('zp10',.74))/.10)))
    if s=='zp1' and T<.5:im=split(im,int(9*math.exp(-T/.05)))
    im=cv2.LUT((im*VG).astype(np.uint8),CUR) if s not in('zp1','zp12','zp18','end') else cv2.LUT(im,CUR)
    if s=='zg5':
        im=im.astype(np.float32)
        cards=IGC
        for j,a_ in enumerate(cards):
            x=(24,568)[j%2];y=(j*236-360*e)%(236*len(cards))-150;f=float(np.clip((y+60)/160,0,1)*np.clip((1180-y)/200,0,1))*(1-.85*float(np.clip((230-abs(y-880))/120,0,1)));put(im,a_,x,y,.95*f)
        put(im,TI,260,196);pop(im,IGH,540,1235,e-.10);im=np.clip(im,0,255).astype(np.uint8)
    return grain(im,n)
_gx,_gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def _noi(u,v,T):
    a=cv2.remap(N1,((u*60+T*40)%512).astype(np.float32),((v*60+200)%512).astype(np.float32),cv2.INTER_LINEAR);return a
IGC=[card(a,t,488,136) for a,t in(('matluba.jaborova','Scp 096'),('varsharani4137','SCP 096'),('r1se.al0n3','Scp 3812'),('any.one_166','Send krampus'),('jagraj_gill_5911','scp000'),('epic_player1453_alt1','Sent mahoraga'),('pwsketchart','Comic Doomsday'),('_unkown_7880','Another monsster strongr than rhis'))]
if __name__=='__main__':
    if sys.argv[1]=='still':
        o=[cv2.resize(draw(float(t),int(float(t)*30)),(324,576),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]];n=6
        while len(o)%n:o.append(o[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,90]);sys.exit()
    only=sys.argv[3].split(',') if len(sys.argv)>3 else None
    for i,(k,a,b,s) in enumerate(SH):
        o=f'seg/{k}.mp4'
        if (only and s not in only) or os.path.exists(o):continue
        if s!='end' and any(not os.path.exists(f'g/{s}_{t:.4f}.jpg') for t in K[s][0]):continue
        try:os.close(os.open(o+'.lk',os.O_CREAT|os.O_EXCL))
        except FileExistsError:continue
        f0,f1=round(a*30),round(b*30);P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-video_track_timescale','15360',f'seg/{k}_t.mp4'],stdin=subprocess.PIPE)
        for n in range(f0,f1):P.stdin.write(cv2.cvtColor(draw((n+.5)/30,n),cv2.COLOR_BGR2RGB).tobytes())
        P.stdin.close();P.wait();os.rename(f'seg/{k}_t.mp4',o);os.remove(o+'.lk');print(k,s,f1-f0,flush=True)
