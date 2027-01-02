# the comment walls: every card is one real viewer's comment.  BGRA
import cv2,numpy as np,math,cairocffi as cairo
def arr(s):s.flush();h,w=s.get_height(),s.get_width();return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,s.get_stride())[:,:w*4].reshape(h,w,4).copy()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
PAL=[(.62,.20,.24),(.16,.36,.62),(.36,.24,.58),(.13,.45,.40),(.62,.38,.12),(.25,.45,.20),(.55,.20,.45),(.30,.34,.42)]
def fit(c,t,mx,fs,lo):
    while fs>lo:
        c.set_font_size(fs)
        if c.text_extents(t)[4]<=mx:return t
        fs-=1
    c.set_font_size(lo)
    while c.text_extents(t)[4]>mx and len(t)>4:t=t[:-2]+'…' if t[-1]!='…' else t[:-3]+'…'
    return t
def card(a,t,w,h,hot=0):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w+12,h+12);c=cairo.Context(s);c.translate(6,4)
    rr(c,0,3,w,h,h*.2);c.set_source_rgba(0,0,0,.45);c.fill();rr(c,0,0,w,h,h*.2);c.set_source_rgba(*((.30,.045,.05) if hot else (.070,.072,.082)),.97);c.fill_preserve();c.set_source_rgba(1,1,1,.55 if hot else .17);c.set_line_width(2);c.stroke()
    r=h*.27;cx=h*.40;c.arc(cx,h/2,r,0,7);c.set_source_rgb(*PAL[sum(map(ord,a))%8]);c.fill();c.select_font_face('Inter Display',0,1);c.set_font_size(r*1.15);L=(a.lstrip('@_.')[:1] or 'A').upper();e=c.text_extents(L);c.set_source_rgb(1,1,1);c.move_to(cx-e[2]/2-e[0],h/2+e[3]/2);c.show_text(L)
    x=h*.78;c.select_font_face('Inter',0,0);c.set_source_rgb(.74,.74,.77);q=fit(c,'@'+a.lstrip('@'),w-x-h*.16,h*.235,h*.165);c.move_to(x,h*.40);c.show_text(q)
    c.select_font_face('Inter Display',0,1);c.set_source_rgb(1,1,1);q=fit(c,t,w-x-h*.16,h*.37,h*.22);c.move_to(x,h*.78);c.show_text(q);return arr(s)
def put(im,a,x,y,al=1.,dim=1.):
    h,w=a.shape[:2];x,y=int(x),int(y);x0,y0=max(0,x),max(0,y);x1,y1=min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    p=a[y0-y:y1-y,x0-x:x1-x].astype(np.float32);k=p[...,3:]/255*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-k)+p[...,:3]*al*dim
def tag(txt,w=560,h=84):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(s);rr(c,2,2,w-4,h-4,h/2-2);c.set_source_rgba(0,0,0,.82);c.fill_preserve();c.set_source_rgba(1,1,1,.55);c.set_line_width(2.5);c.stroke();c.select_font_face('Inter Display',0,1);c.set_font_size(h*.42);e=c.text_extents(txt);c.set_source_rgb(1,1,1);c.move_to(w/2-e[2]/2-e[0],h/2-e[3]/2-e[1]);c.show_text(txt);return arr(s)
def big(lines,fs,cols):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,int(fs*1.06*len(lines)+50));c=cairo.Context(s);c.select_font_face('Montserrat Black',0,0);y=fs
    for t,k in zip(lines,cols):
        c.set_font_size(fs);e=c.text_extents(t);c.move_to(540-e[2]/2-e[0],y);c.text_path(t);c.set_source_rgba(0,0,0,.95);c.set_line_width(fs*.17);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*k);c.fill();y+=fs*1.04
    return arr(s)
