import film;film.w,film.h=1080,1920
import edit,cv2,numpy as np,cairocffi as cairo
from film import *
edit.w,edit.h=1080,1920
L=[cv2.imread(f'cv_{l}.ppm') for l in 'krfem'];L[4]=L[4][:,:,::-1].copy();rb=cv2.imread('cvb_r.ppm')
g=L[4][:,:,1];soft_=lambda m,s=1.2:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[:,:,None]
bg=soft_((g<90));mon=soft_(g>235,.8);bb=soft_((g>180)&(g<220))
L[0]=(L[0]*(1-.60*bg)*(1+.10*mon)*(1-.17*bb)).clip(0,255).astype(np.uint8);L[2]=(L[2]*(1-.5*bg)).astype(np.uint8)
L[1]=cv2.add(L[1],(rb*(1-.55*bg)).astype(np.uint8));L=[np.ascontiguousarray(x) for x in L]
DY=205
p=edit.base();p.update(k=(1.0,.98,.96),ki=1.08,ri=1.55,r=(.04,.03,1.),fi=.45,ei=3.2,e=(.55,.72,1.2),ex=1.5,vig=.62,sat=1.22,zoom=1.0,cx=.5,cy=.5,bloom=.55,fog=.0)
im=edit.grade(L,p,np.zeros((AH,AW,3),np.uint8),3)
sh=lambda a,b=cv2.BORDER_REPLICATE:cv2.warpAffine(a,np.float32([[1,0,0],[0,1,DY]]),(W,H),borderMode=b)
im=sh(im);mask=sh((mon[:,:,0]*255).astype(np.uint8) if mon.ndim==3 else mon,cv2.BORDER_CONSTANT).astype(np.float32)/255;fgm=sh((np.clip(soft_(g>95,.8)[:,:,0],0,1)*255).astype(np.uint8),cv2.BORDER_CONSTANT).astype(np.float32)/255
# red glow and smoke behind the monster
gl=np.zeros((AH,AW,3),np.uint8);spot(gl,.52,.33,.95,(8,4,150),1.0);spot(gl,.62,.30,.50,(14,12,190),.8);gl=cv2.add(gl,smoke(2.1,80,(.12,.10,1.)));gl=cv2.resize(gl,(W,H),interpolation=cv2.INTER_LINEAR)
im=np.clip(im+gl*(1-fgm[:,:,None])*(.62*np.clip(1.25-np.linspace(0,1,H)[:,None,None]*1.25,.12,1))+gl*fgm[:,:,None]*.03,0,255).astype(np.uint8)
tp=np.clip((np.arange(H)[:,None,None]-20)/420,0,1)**.8;im=(cv2.GaussianBlur(im,(0,0),9)*(1-np.clip((np.arange(H)[:,None,None]-90)/80,0,1))+im*np.clip((np.arange(H)[:,None,None]-90)/80,0,1));im=(im*(.35+.65*tp)).astype(np.uint8)
clean=im.copy()
# text sits behind the horns
b,c=cai()
def t(s,x,y,size,col,rot=0,sx=1.):
    c.save();c.translate(x,y);c.rotate(rot);c.select_font_face('Anton',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL);c.set_font_size(size);c.scale(sx,1);e=c.text_extents(s);c.move_to(-e[2]/2-e[0],0);c.text_path(s);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.5);c.set_line_width(44);c.stroke_preserve();c.set_source_rgb(0,0,0);c.set_line_width(26);c.stroke_preserve();gr=cairo.LinearGradient(0,-size,0,0);gr.add_color_stop_rgb(0,*col);gr.add_color_stop_rgb(1,*[v*.86 for v in col]);c.set_source(gr);c.fill();c.restore()
t('SHE LAUGHED',540,310,246,(1,1,1),-.03,1.0) if 0 else None
import sys
c.select_font_face('Anton');
c.save();c.translate(540,408);c.rotate(-.03);c.scale(1,1.22);c.select_font_face('Anton');c.set_font_size(206);w1=c.text_extents('SHE');w2=c.text_extents('LAUGHED');gp=52;tot=w1[2]+gp+w2[2];x1=-tot/2;t('SHE',x1+w1[2]/2,0,206,(1,1,1));t('LAUGHED',x1+w1[2]+gp+w2[2]/2,0,206,(1,.80,.04));c.restore()
over(im,b)
M=(mask*np.clip((np.arange(H)[:,None]-40)/60,0,1))[:,:,None];im=(im*(1-M)+clean*M).astype(np.uint8)
# drool between the jaws, embers, breath
b,c=cai();A=[(607,690,470,1240,26),(640,660,520,1130,16),(560,740,452,1300,14)]
for (x0,y0,x1,y1,wd) in []: pass
over(im,b)
r=np.random.RandomState(8);em=np.zeros((AH,AW,3),np.uint8)
for i in range(70):
    x,y=r.rand(2);s=r.rand();cv2.circle(em,(int(x*AW*8),int(y*AH*8)),int((.7+1.8*s*s)*8),(20,90+int(60*s),255),-1,cv2.LINE_AA,3)
em=cv2.add(em,blurq(em,2.2));im=cv2.add(im,(cv2.resize(em,(W,H))*.8).astype(np.uint8))
v=cv2.GaussianBlur(im,(0,0),2.2);im=cv2.addWeighted(im,1.22,v,-.22,0)
cv2.imwrite(sys.argv[1],im,[1,94])
