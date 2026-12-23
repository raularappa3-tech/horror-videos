import cv2,numpy as np,subprocess,math,sys,os,cairocffi as cairo
cv2.setNumThreads(2);W,H=1080,1920
def grab(p,t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',p,'-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-vf','scale=1080:1920','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
def lum(i): return cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
def cover(src,out,words,z=1.,cx=.5,cy=.5,ty=.60,tx=.5,acc=(255,205,10),glow=(200,10,8),ga=.55,gain=None,gamma=1.,sat=1.2,rot=0.,top=.62,emb=60,vig=.75,flip=False,erase=()):
    im=src.copy()
    for x0,y0,x1,y1 in erase: # cover burnt-in words with their own surroundings
        m=np.zeros((H,W),np.uint8);m[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]=255;s=cv2.resize(im,(W//4,H//4));ms=cv2.resize(m,(W//4,H//4));s=cv2.inpaint(s,ms,7,cv2.INPAINT_TELEA);s=cv2.GaussianBlur(cv2.resize(s,(W,H)),(0,0),5);mm=cv2.GaussianBlur(m,(0,0),9)[:,:,None]/255.;im=(im*(1-mm)+s*mm).astype(np.uint8)
    if flip: im=im[:,::-1].copy();cx=1-cx
    M=cv2.getRotationMatrix2D((cx*W,cy*H),rot,z);M[0,2]+=tx*W-cx*W;M[1,2]+=ty*H-cy*H
    im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);hole=cv2.warpAffine(np.full((H,W),255,np.uint8),M,(W,H),borderValue=0)
    if z>1.25: im=cv2.bilateralFilter(im,5,14,3)
    # light: lift dark scenes, keep blacks
    l=lum(im);p=np.percentile(l,99.3);g=gain if gain else min(2.6,max(1.0,232/max(p,20)));x=np.arange(256)/255.;c=np.clip(x*g,0,None);c=c/(1+np.maximum(0,c-.75)*.55);c=np.clip(c,0,1)**(1/gamma);c=np.where(c<.5,2*c*c*.5+c*.5,c)
    im=cv2.LUT(im,(c*255).clip(0,255).astype(np.uint8))
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);hsv[:,:,1]=cv2.LUT(hsv[:,:,1],np.clip(np.arange(256)*sat,0,255).astype(np.uint8));im=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    # coloured light in the dark parts, behind the subject
    gx,gy=np.meshgrid(np.linspace(0,1,W//4),np.linspace(0,1,H//4));d=np.sqrt(((gx-tx)/.75)**2+((gy-ty+.06)/.50)**2);G=np.clip(1-d,0,1)**1.4
    dk=1-np.clip(cv2.GaussianBlur(cv2.resize(lum(im),(W//4,H//4)),(0,0),5)/95.,0,1);G=cv2.resize((G*(.12+.88*dk)*ga).astype(np.float32),(W,H))[:,:,None]*np.float32(glow[::-1]);im=np.clip(im+G,0,255).astype(np.uint8)
    b=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA);b=cv2.subtract(b,(140,140,140,0));b=cv2.resize(cv2.GaussianBlur(b,(0,0),6),(W,H));im=cv2.addWeighted(im,1,b,.8,0)
    yy,xx=np.mgrid[0:H//4,0:W//4];rr=((xx/(W/4)-tx)/.62)**2*.55+((yy/(H/4)-ty)/.56)**2*.7;v=np.clip(1.06-vig*rr/(1+.35*rr),.05,1.06);yv=yy/(H/4.);v*=np.clip(1-top*np.clip((.27-yv)/.20,0,1),.0,1);v=cv2.resize(v.astype(np.float32),(W,H));v*=cv2.GaussianBlur(hole,(0,0),28)/255.*.92+.08;im=np.clip(im*v[:,:,None],0,255).astype(np.uint8)
    r=np.random.RandomState(len(out));e=np.zeros((H//2,W//2,3),np.uint8);ec=tuple(int(min(255,x*1.0+70)) for x in glow[::-1])
    for i in range(emb):
        x,y=r.rand(2);s=r.rand();cv2.circle(e,(int(x*W*4),int(y*H*4)),int((.7+1.7*s*s)*8),ec,-1,cv2.LINE_AA,3)
    e=cv2.add(e,cv2.GaussianBlur(e,(0,0),5));im=cv2.add(im,(cv2.resize(e,(W,H))*.75).astype(np.uint8))
    q=cv2.GaussianBlur(im,(0,0),2.2);im=cv2.addWeighted(im,1.3,q,-.3,0)
    # words
    bb=bytearray(W*H*4);S=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,bb,W*4);c=cairo.Context(S);c.select_font_face('Anton');fs=206;c.set_font_size(fs)
    ws=words.split('|');gap=50;ex=[c.text_extents(w) for w in ws];tot=sum(e_[2] for e_ in ex)+gap*(len(ws)-1);k=min(1.18,960/tot);sy=min(1.22*max(k,.92),1.28)
    c.translate(540,408);c.rotate(-.03);c.scale(k,sy);x=-tot/2
    for i,(w,e_) in enumerate(zip(ws,ex)):
        c.move_to(x-e_[0],0);c.text_path(w);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.5);c.set_line_width(44);c.stroke_preserve();c.set_source_rgb(0,0,0);c.set_line_width(26);c.stroke_preserve();col=(1,1,1) if i<len(ws)-1 or len(ws)==1 and False else tuple(v/255 for v in acc);gr=cairo.LinearGradient(0,-fs,0,0);gr.add_color_stop_rgb(0,*col);gr.add_color_stop_rgb(1,*[v*.86 for v in col]);c.set_source(gr);c.fill();x+=e_[2]+gap
    a=np.frombuffer(bb,np.uint8).reshape(H,W,4);A=255-a[:,:,3:].astype(np.uint16);im=((im*A)//255+a[:,:,:3]).clip(0,255).astype(np.uint8)
    cv2.imwrite(out,im,[1,93]);return im
