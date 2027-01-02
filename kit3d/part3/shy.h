// SCP-096 (hum=0) and people turning into him (hum>0). local axes: x forward, y up, z side. head about 1 unit
enum{M_SHY=31,M_SEYE=19};
typedef struct{int on;v3 p;m3 F;float s,jaw,hum;int hair;float gz,gy,lift;int bon;v3 bc;m3 bF;}Shy;static Shy SY[4];static int nSY=0;static __thread int curS=0;
static float shJ(const Shy*S){return -.98f-1.30f*S->jaw;}
static v3 shP(const Shy*S,v3 q){return add(S->p,toW(S->F,mul(q,S->s)));}
static void shyOne(const Shy*S,v3 p,hit*h){v3 q=mul(toL(S->F,sub(p,S->p)),1/S->s);float J=S->jaw,jy=shJ(S);float bd=len(sub(q,V(-.1f,-1.0f,0)))-3.0f;if(bd>.4f){uniB(h,bd*S->s,M_SHY);return;}
 hit g={1e9f,0};v3 a=V(q.x,q.y,fabsf(q.z));float hu=S->hum;
 float d=elli(q,V(-.14f,.46f,0),V(.93f,.88f,.68f));d=smin(d,elli(q,V(.04f,.80f,0),V(.70f,.56f,.58f)),.25f);d=smin(d,elli(q,V(.30f,-.14f,0),V(.52f,.76f,.45f)),.22f);
 // sad brow: inner ends high
 d=smin(d,cone2(a,V(.80f,.42f,.07f),V(.62f,.24f,.47f),.055f,.060f),.10f);
 // deep sockets, lids
 d=smax(d,-elli(a,V(.92f,.070f,.275f),V(.46f,.215f,.205f)),.085f);d=smin(d,elli(a,V(.71f,.225f,.29f),V(.10f,.055f,.20f)),.06f);
 d=smin(d,elli(a,V(.50f,-.20f,.385f),V(.27f,.085f,.115f)),.16f);d=smax(d,-elli(a,V(.62f,-.46f,.50f),V(.26f,.17f,.12f)),.10f);
 d=smax(d,-elli(a,V(.30f,.24f,.78f),V(.40f,.36f,.17f)),.14f);
 // nose
 float nl=.05f*hu;d=smin(d,cone2(q,V(.80f,.16f,0),V(.90f+nl,-.21f,0),.050f,.058f),.08f);d=smin(d,elli(a,V(.86f+nl,-.255f,.066f),V(.075f,.050f,.045f)),.04f);d=smax(d,-elli(a,V(.93f+nl,-.31f,.050f),V(.055f,.040f,.024f)),.018f);
 // upper jaw
 d=smin(d,elli(q,V(.44f,-.50f,0),V(.45f,.20f,.36f)),.10f);
 // cheek skin pulled down to the jaw
 v3 k0=V(.12f,-.45f,.41f),k1=V(.24f,jy+.18f,.335f);float ck=cone2(V(q.x*.62f+.05f,a.y,a.z),V(k0.x*.62f+.05f,k0.y,k0.z),V(k1.x*.62f+.05f,k1.y,k1.z),.105f,.105f);d=smin(d,ck,.10f);
 // lower jaw
 float j2=cone2(a,V(-.10f,-.46f,.43f),V(.04f,jy+.34f,.39f),.115f,.105f);j2=smin(j2,cone2(a,V(.04f,jy+.34f,.39f),V(.54f,jy-.01f,.170f),.095f,.080f),.10f);j2=smin(j2,cone2(a,V(.54f,jy-.01f,.170f),V(.66f,jy-.03f,0),.080f,.098f),.08f);j2=smin(j2,elli(q,V(.30f,jy-.04f,0),V(.38f,.08f,.23f)),.10f);d=smin(d,j2,.09f);
 // the mouth: a long hole
 float yt=-.60f,yb=jy+.13f,yc=(yt+yb)*.5f,hh=(yt-yb)*.5f;float wz=.300f-.02f*J;v3 mq=V(q.x-.80f,q.y-yc,q.z);float mw=wz*(1-.34f*sst(hh*.6f,-hh,mq.y))*(1+.06f*sinf(q.y*17.f+2.f*sinf(q.y*7.f)));float mo=elli(V(mq.x,mq.y,mq.z),V(0,0,0),V(.86f,fmaxf(hh,.02f),mw));d=smax(d,-mo,.045f);
 // pulled skin folds
 if(d<.2f){float st=sst(-.45f,-.75f,q.y)*sst(jy-.05f,jy+.25f,q.y)*(1-.6f*hu);float an=atan2f(a.z,q.x+.25f);d-=.013f*st*sinf(an*38.f+1.8f*sinf(q.y*3.f))+.008f*st*sinf(an*17.f+q.y*2.f);float wr=sst(.30f,.50f,q.y)*sst(1.05f,.7f,q.y)*sst(.2f,.6f,q.x);d-=.010f*wr*sinf((q.y-.12f*fabsf(q.z))*46.f);
  float ub=sqrtf(powf(a.y+.155f+.22f*(a.z-.27f)*(a.z-.27f)*0,2)+powf(a.z-.27f,2)*.12f);d+=.014f*expf(-ub*ub*900.f)*(q.x>.5f);}
 // neck, collar bones, shoulders
 if(S->bon){d=smin(d,cone2(q,V(-.34f,-.28f,0),V(-.42f,-.95f,0),.36f,.33f),.14f);}else{float nk=cone2(q,V(-.36f,-.30f,0),V(-.62f,-2.6f,0),.37f,.37f);for(int i=0;i<2;i++)nk=smin(nk,cone2(a,V(-.12f-.2f*i,-.55f,.30f),V(-.30f-.2f*i,-2.55f,.12f+.24f*i),.075f,.07f),.07f);d=smin(d,nk,.14f);
 float sh=cone2(a,V(-.66f,-2.72f,.30f),V(-.72f,-2.98f,1.42f),.34f,.30f);sh=smin(sh,cone2(q,V(-.70f,-3.0f,0),V(-.70f,-5.0f,0),.90f,.95f),.30f);sh=smin(sh,cone2(a,V(-.05f,-2.68f,.12f),V(-.42f,-2.66f,1.25f),.075f,.075f),.09f);d=smin(d,sh,.16f);}
 d=smin(d,elli(a,V(-.12f,-.04f,.66f),V(.12f,.19f,.05f)),.05f);
 uni(&g,d*.88f,M_SHY);
 uni(&g,sph(a,V(.560f,.072f,.272f),.104f),M_SEYE);
 // throat, tongue
 uni(&g,smax(elli(q,V(.02f,yc,0),V(.46f,hh*1.02f+.05f,.34f)),-elli(mq,V(-.12f,0,0),V(.66f,hh*.97f,mw*.96f)),.04f),M_FLESH);
 {float tg=cone2(V(q.x,q.y,q.z*.70f),V(-.05f,yb+.26f,0),V(.36f,yb+.12f,.01f),.085f,.075f);tg=smin(tg,cone2(V(q.x,q.y,q.z*.70f),V(.36f,yb+.12f,.01f),V(.60f,yb+.03f,.02f),.075f,.045f),.05f);uni(&g,tg,M_BMOUTH);}
 // blunt human teeth
 if(hh>.12f)for(int s=0;s<2;s++){v3 o=s?V(.35f,yb-.010f,0):V(.40f,yt+.035f,0);float rx=s?.285f:.345f,rz=s?.150f:.245f;if(fabsf(q.y-o.y)>.45f)continue;float an=atan2f(q.z/rz,(q.x-o.x)/rx);float st=s?.235f:.185f;int i0=(int)floorf(an/st);for(int i=i0-1;i<=i0+2;i++){if(i<(s?-6:-8)||i>(s?5:7))continue;float t=(i+.5f)*st;float h=h1(i,s,3);if(h>.93f)continue;float L=(.070f+.085f*h1(i,s,5)*h1(i,s,9))*(1.f-.15f*fabsf(t)/1.6f)*(s?.9f:1.15f);v3 c=add(o,V(rx*cosf(t),s?L*.70f:-L*.70f,rz*sinf(t)));v3 e=sub(q,c);float ct=cosf(t),si=sinf(t);float r1=e.x*ct+e.z*si,r2=-e.x*si+e.z*ct;float ty=(s?1:-1)*e.y/L;r2+=.030f*(h1(i,s,7)-.5f)*ty;r1-=.022f*ty*(h1(i,s,4)-.3f);float tw=(s?.026f:.029f)*(1-.28f*sst(0,1,ty));uni(&g,box(V(r1,e.y,r2),V(0,0,0),V(.022f,L,tw),.017f)*.8f,M_TOOTH);}}
 // people: hair, hat, scarf, shirt
 if(S->hair){int t=S->hair;float lf=S->lift;int bk=lf>0;
  if(t<3){float hr=t==1?elli(q,V(-.14f,.55f,0),V(1.015f,.935f,.780f)):elli(q,V(-.15f,.57f,0),V(1.03f,.95f,.80f));float fc=elli(q,V(1.10f,-.26f,0),V(.80f,1.16f,.70f))+.09f*sinf(q.z*23.f+2.f*sinf(q.z*9.f))*sst(.35f,.8f,q.y)+.05f*sinf(q.z*51.f)*sst(.35f,.8f,q.y);hr=smax(hr,-fc,.05f);hr=smax(hr,-(q.y+(t==2?2.3f:bk?.60f:.12f)),.08f);if(t==2){hr=smin(hr,cone2(a,V(-.05f,.45f,.70f),V(.05f,-1.75f,.74f),.20f,.13f),.12f);hr=smin(hr,cone2(a,V(-.45f,.3f,.40f),V(-.60f,-1.95f,.62f),.42f,.26f),.12f);}
   float an=atan2f(q.z,q.y-.1f);if(bk){float ab=atan2f(q.z,q.x+.2f);float lk=fbm(V(ab*2.4f,q.y*.9f,3));hr+=(t==1?.0f:.02f)-.03f+.050f*(lk-.45f)*2.f+.010f*sinf(ab*52.f+9.f*lk+q.y*2.f)+.014f*sinf(ab*17.f+5.f*lk);if(t==1)hr=smax(hr,-(q.y+.42f),.10f);}else if(t==1){float lk=fbm(V(q.x*3.2f+q.z*1.3f,an*2.6f,q.y*1.2f));hr+=-.045f+.036f*(lk-.45f)*2.f+.013f*sinf((q.x*.9f+q.y*.5f)*8.f+an*34.f+7.f*lk);}else hr+=.016f*sinf(an*46.f+4.f*sinf(q.x*5.f+q.y*3.f))+.022f*sinf(an*15.f+q.x*4.f+q.y*2.f);uni(&g,hr*.75f,M_HAIR);}
  else{float hr=elli(q,V(-.12f,.66f,0),V(1.00f,.86f,.80f));hr=smax(hr,-(q.y-.44f-.10f*q.x*0),.05f);float tb=sqrtf(powf(sqrtf(powf((q.x+.10f)/.98f,2)+powf(q.z/.79f,2))-1.f,2)*.6f+powf((q.y-.50f)*.62f,2))-.075f;hr=smin(hr,tb,.03f);hr=smin(hr,sph(q,V(-.15f,1.62f,0),.21f),.05f);float an=atan2f(q.z,q.x+.1f);hr+=.010f*sinf(an*40.f);uni(&g,hr*.8f,M_BED);}
  v3 q0=q;q.y-=lf;a.y-=lf;if(bk)uni(&g,cone2(q0,V(-.30f,-.35f,0),V(-.52f,-2.2f,0),.47f,.50f),M_SHY);
  float bo=cone2(a,V(-.66f,-2.66f,.30f),V(-.72f,-2.96f,1.46f),.52f,.48f);bo=smin(bo,cone2(q,V(-.70f,-3.0f,0),V(-.70f,-5.f,0),1.08f,1.12f),.30f);uni(&g,bo,M_BLACK);
  // scarf in team colours
  float r=sqrtf(powf(q.x+.50f,2)+powf(q.z*.94f,2));float yy=q.y+2.24f-.16f*(q.x+.5f)*0+.10f*sinf(atan2f(q.z,q.x+.5f)*3.f)*.4f;float sc=sqrtf(powf(r-.60f,2)+powf(yy*.62f,2))-.20f;sc=smin(sc,cone2(V(q.x*1.35f,q.y,q.z),V(.24f,-2.4f,.34f),V(.42f,-4.4f,.52f),.21f,.23f),.10f);sc+=.012f*sinf(yy*28.f);uni(&g,sc*.8f,M_COAT);}
 uni(h,g.d*S->s,g.m);}
#include "rot.h"
static v3 bP(const Shy*S,v3 q){return add(S->bc,toW(S->bF,mul(q,S->s)));}
// starved torso: x forward, y up, z side, middle of the rib cage at 0
static void torsoD(const Shy*S,v3 p,hit*h){v3 q=mul(toL(S->bF,sub(p,S->bc)),1/S->s);float bd=len(sub(q,V(-.1f,-1.0f,0)))-3.75f;if(bd>.4f){uniB(h,bd*S->s,M_SHY);return;}v3 a=V(q.x,q.y,fabsf(q.z));
 float d=elli(q,V(-.06f,.0f,0),V(.80f,1.78f,1.14f));
 {float p1=(q.y+.42f*q.x+.05f*a.z)/.365f;float c=.5f+.5f*cosf(6.2832f*p1);c=c*c*(3-2*c);float m=sst(-1.75f,-1.30f,q.y)*sst(1.45f,1.0f,q.y)*(1-.75f*expf(-powf(q.z/.17f,2))*(q.x>0))*(1-.8f*expf(-powf(q.z/.24f,2))*(q.x<0));d+=m*(.012f-.050f*c);}
 d=smin(d,cone2(q,V(.60f,1.30f,0),V(.76f,-.25f,0),.10f,.085f),.09f);
 d=smax(d,-elli(q,V(1.02f,-1.75f,0),V(.78f,1.10f,.66f)),.14f);
 float ab=cone2(V(q.x*1.30f,q.y,q.z),V(-.20f,-.9f,0),V(-.16f,-3.3f,0),.60f,.47f);d=smin(d,ab,.22f);
 d=smax(d,-elli(q,V(.72f,-2.35f,0),V(.42f,.95f,.42f)),.22f);
 float pl=elli(q,V(-.12f,-3.72f,0),V(.46f,.60f,.80f));pl=smin(pl,cone2(a,V(-.14f,-3.30f,.76f),V(.26f,-3.50f,.66f),.115f,.105f),.20f);pl=smin(pl,cone2(a,V(.26f,-3.50f,.66f),V(.30f,-4.15f,.22f),.105f,.09f),.16f);d=smin(d,pl,.20f);
 // collar bones with the hollows above them, muscles to the neck
 d=smin(d,cone2(a,V(-.26f,2.45f,.20f),V(-.20f,1.72f,1.35f),.17f,.19f),.22f);
 d=smax(d,-elli(a,V(.22f,1.98f,.60f),V(.26f,.17f,.36f)),.10f);
 float cl=fminf(cone2(a,V(.44f,1.58f,.12f),V(.30f,1.76f,.80f),.092f,.070f),cone2(a,V(.30f,1.76f,.80f),V(-.06f,1.70f,1.52f),.070f,.095f));d=smin(d,cl,.06f);
 d=smin(d,sph(a,V(-.10f,1.42f,1.58f),.315f),.18f);
 // shoulder blades, back muscles, spine
 float sc=elli(a,V(-.72f,.72f,.74f),V(.17f,.80f,.40f));sc=smin(sc,cone2(a,V(-.82f,1.25f,.36f),V(-.50f,1.55f,1.40f),.075f,.09f),.08f);d=smin(d,sc,.10f);d=smin(d,cone2(a,V(-.40f,1.0f,1.18f),V(-.42f,-1.2f,.62f),.24f,.14f),.20f);
 if(q.x<0){float xs=-.80f+.30f*sst(-.6f,-2.2f,q.y)-.06f*sst(-2.6f,-3.4f,q.y)+.25f*sst(1.2f,2.4f,q.y);d=smax(d,-elli(V(q.x-xs+.02f,q.y*.12f,q.z),V(0,0,0),V(.07f,1.f,.20f)),.10f);float yb=q.y-clampf(roundf(q.y/.37f),-9,4)*.37f;d=smin(d,elli(V(q.x-xs,yb,q.z),V(0,0,0),V(.095f,.130f,.080f)),.085f);}
 // neck
 {v3 n0=shP(S,V(-.38f,-.75f,0)),n1=bP(S,V(-.20f,1.95f,0));v3 l0=mul(toL(S->bF,sub(n0,S->bc)),1/S->s),l1=mul(toL(S->bF,sub(n1,S->bc)),1/S->s);float nk=cone2(q,l0,l1,.33f,.35f);for(int i=-1;i<=1;i+=2){v3 t0=mul(toL(S->bF,sub(shP(S,V(-.10f,-.55f,.36f*i)),S->bc)),1/S->s);nk=smin(nk,cone2(q,t0,V(.42f,1.62f,.13f*i),.075f,.065f),.05f);}nk=smin(nk,cone2(q,mix3(l0,l1,.45f),mix3(l0,l1,.62f),.36f,.35f),.06f);d=smin(d,nk,.13f);}
 uni(h,d*.80f*S->s,M_SHY);}
static void shyAll(v3 p,hit*h){for(int i=0;i<nSY;i++){if(SY[i].on==2)continue;if(rot)omOne(&SY[i],p,h);else shyOne(&SY[i],p,h);if(SY[i].bon==1)torsoD(&SY[i],p,h);}}
static int shyNear(v3 p){float b=1e9f;int r=-1;for(int i=0;i<nSY;i++){float l=len(sub(p,shP(&SY[i],V(0,-.9f,0))))/SY[i].s;if(l<b){b=l;r=i;}}curS=r;return b<5.f||(r>=0&&SY[r].bon);}
static v3 shyL(v3 p){Shy*S=&SY[curS];if(S->bon){v3 k=mul(toL(S->F,sub(p,S->p)),1/S->s);if(k.y<-1.05f&&k.y<shJ(S)-.12f||len(k)>(rot?1.72f:2.9f))return add(mul(toL(S->bF,sub(p,S->bc)),1/S->s),V(0,24,0));}return mul(toL(S->F,sub(p,S->p)),1/S->s);}
static Shy*shyAdd(v3 p,v3 f,v3 u,float s,float jaw,float hum,int hair){Shy*S=&SY[nSY++];S->on=1;S->p=p;S->F=frameFU(f,u);S->s=s;S->jaw=jaw;S->hum=hum;S->hair=hair;return S;}
// a hand pressed on the side of the face: g=+1/-1
static void faceHand(const Shy*S,float g,float r,float dy){
#define Lp(X,Y,Z) shP(S,V(X,(Y)+dy,(Z)*g))
 r*=S->s;v3 w=Lp(.10f,-1.72f,1.02f),pc=Lp(.34f,-1.02f,.78f);
 grp0();cap(Lp(-.55f,-4.9f,2.10f),Lp(-.02f,-2.5f,1.20f),r*2.3f,r*1.5f,M_SHY,r);cap(Lp(-.02f,-2.5f,1.20f),w,r*1.5f,r*1.45f,M_SHY,r);grp1();
 grp0();cap(w,pc,r*1.6f,r*2.2f,M_SHY,r);cap(w,Lp(.12f,-.92f,.96f),r*1.5f,r*1.7f,M_SHY,r);cap(pc,Lp(.10f,-.86f,1.0f),r*1.7f,r*1.5f,M_SHY,r);grp1();
 grp0();finger(Lp(.42f,-.88f,.66f),Lp(.60f,-.34f,.66f),Lp(.74f,.10f,.60f),Lp(.76f,.42f,.50f),r*.62f,M_SHY,r*1.1f);grp1();
 grp0();finger(Lp(.32f,-.80f,.80f),Lp(.46f,-.10f,.80f),Lp(.54f,.44f,.72f),Lp(.55f,.84f,.55f),r*.64f,M_SHY,r*1.1f);grp1();
 grp0();finger(Lp(.18f,-.78f,.92f),Lp(.22f,-.02f,.90f),Lp(.26f,.54f,.82f),Lp(.26f,.96f,.62f),r*.62f,M_SHY,r*1.1f);grp1();
 grp0();finger(Lp(.02f,-.84f,1.0f),Lp(-.04f,-.20f,.98f),Lp(-.04f,.26f,.90f),Lp(-.04f,.62f,.76f),r*.56f,M_SHY,r*1.0f);grp1();
 grp0();finger(Lp(.36f,-1.22f,.74f),Lp(.58f,-1.10f,.58f),Lp(.70f,-.90f,.50f),Lp(.74f,-.72f,.44f),r*.66f,M_SHY,r*1.0f);grp1();
#undef Lp
}

static v3 ik(v3 a,v3 b,float l1,float l2,v3 pole){v3 d=sub(b,a);float L=len(d);v3 u=mul(d,1/L);L=fminf(L,(l1+l2)*.995f);float x=(l1*l1-l2*l2+L*L)/(2*L),h=sqrtf(fmaxf(0,l1*l1-x*x));v3 n=nrm(sub(pole,mul(u,dot(pole,u))));return add(a,add(mul(u,x),mul(n,h)));}
static float SBk=1;static void armB(v3 sh,v3 el,v3 wr,float s,v3 bk){v3 d=nrm(sub(wr,el)),n=mul(nrm(cross(d,add(bk,V(.01f,.02f,.03f)))),.075f*s);grp0();cap(sh,el,.235f*s*SBk,.150f*s*SBk,M_SHY,.10f*s);cap(mix3(sh,el,.22f),mix3(sh,el,.55f),.262f*s*SBk,.205f*s*SBk,M_SHY,.12f*s);cap(el,el,.198f*s*SBk,.198f*s*SBk,M_SHY,.07f*s);cap(add(el,mul(bk,.10f*s)),add(el,mul(bk,.13f*s)),.135f*s*SBk,.12f*s*SBk,M_SHY,.06f*s);cap(add(el,n),add(wr,mul(n,.85f)),.135f*s*SBk,.082f*s*SBk,M_SHY,.05f*s);cap(sub(el,n),sub(wr,mul(n,.85f)),.128f*s*SBk,.078f*s*SBk,M_SHY,.05f*s);cap(mix3(el,wr,.08f),mix3(el,wr,.40f),.195f*s*SBk,.135f*s*SBk,M_SHY,.10f*s);cap(sub(wr,mul(n,.8f)),add(wr,mul(n,.8f)),.108f*s*SBk,.108f*s*SBk,M_SHY,.05f*s);grp1();}
static void legB(v3 hp,v3 kn,v3 an,v3 fw,float s){v3 up=V(0,1,0);v3 sd=nrm(cross(fw,up));grp0();cap(hp,kn,.36f*s*SBk,.205f*s*SBk,M_SHY,.14f*s);cap(add(mix3(hp,kn,.12f),mul(fw,.06f*s)),add(mix3(hp,kn,.52f),mul(fw,.07f*s)),.39f*s*SBk,.285f*s*SBk,M_SHY,.14f*s);cap(add(kn,mul(fw,.07f*s)),add(kn,mul(fw,.10f*s)),.232f*s*SBk,.215f*s*SBk,M_SHY,.08f*s);cap(add(kn,mul(sd,.10f*s)),sub(kn,mul(sd,.10f*s)),.205f*s*SBk,.205f*s*SBk,M_SHY,.08f*s);cap(add(kn,mul(fw,.04f*s)),an,.170f*s*SBk,.105f*s*SBk,M_SHY,.08f*s);cap(sub(mix3(kn,an,.10f),mul(fw,.08f*s)),sub(mix3(kn,an,.42f),mul(fw,.06f*s)),.205f*s*SBk,.140f*s*SBk,M_SHY,.10f*s);cap(sub(an,mul(sd,.07f*s)),add(an,mul(sd,.07f*s)),.125f*s*SBk,.125f*s*SBk,M_SHY,.05f*s);
 v3 he=add(an,add(mul(fw,-.24f*s),mul(up,-.24f*s))),ba=add(an,add(mul(fw,.86f*s),mul(up,-.30f*s)));cap(he,an,.135f*s*SBk,.12f*s*SBk,M_SHY,.08f*s);cap(he,ba,.12f*s*SBk,.10f*s*SBk,M_SHY,.08f*s);cap(an,ba,.115f*s*SBk,.12f*s*SBk,M_SHY,.08f*s);for(int i=0;i<4;i++){v3 b=add(ba,mul(sd,(i-1.5f)*.115f*s));cap(b,add(b,add(mul(fw,(.36f-.05f*i)*s),mul(up,-.05f*s))),.066f*s*SBk,.052f*s*SBk,M_SHY,.03f*s);}grp1();}
static void bod(Shy*S,v3 c,v3 f,v3 u){S->bon=1;S->bc=c;S->bF=frameFU(f,u);}
static void bodH(Shy*S,v3 f,v3 u){m3 F=frameFU(f,u);bod(S,add(shP(S,V(-.40f,-1.55f,0)),toW(F,mul(V(.22f,-2.05f,0),S->s))),f,u);}
static v3 bSh(const Shy*S,float g){return bP(S,V(-.10f,1.40f,1.60f*g));}
static float AL1=3.7f,AL2=3.9f;
static v3 armTo(const Shy*S,float g,v3 wr,v3 pole){v3 a=bSh(S,g);float s=S->s;v3 el=ik(a,wr,AL1*s,AL2*s,pole);v3 bk=nrm(sub(el,mix3(a,wr,.5f)));armB(a,el,wr,s,bk);return el;}
static void legTo(const Shy*S,float g,v3 an,v3 pole,v3 fw){v3 a=bP(S,V(-.10f,-3.92f,.46f*g));float s=S->s;v3 kn=ik(a,an,4.7f*s,4.8f*s,pole);legB(a,kn,an,nrm(fw),s);}
// long bony hand: bones in the palm instead of a block
static float hSg=1;static void bonyHand(v3 w,v3 fw,v3 up,float r,const float*cu,float sprd,float th,int mat,float claw){fw=nrm(fw);v3 sd=nrm(cross(fw,up));up=cross(sd,fw);sd=mul(sd,hSg);v3 pc=add(w,mul(fw,r*5.6f));v3 B[4];for(int f=0;f<4;f++){float o=f-1.5f;B[f]=add(add(pc,mul(fw,r*(1.3f-.45f*fabsf(o-.3f)))),mul(sd,-o*r*1.75f));}
 grp0();cap(w,w,r*1.35f,r*1.35f,mat,r*.9f);for(int f=0;f<4;f++)cap(add(w,mul(sd,-(f-1.5f)*r*.75f)),B[f],r*.92f,r*.90f,mat,r*1.0f);cap(add(w,mul(fw,r*1.5f)),add(pc,mul(fw,-r*1.5f)),r*1.15f,r*1.15f,mat,r*1.4f);grp1();
 for(int f=0;f<4;f++){float o=f-1.5f;v3 b=B[f];v3 d=nrm(add(fw,mul(sd,-o*sprd)));float L=(f==0?5.7f:f==1?6.5f:f==2?6.1f:4.8f)*r;float a=cu[f]*.8f,a2=a+cu[f]*1.1f,a3=a2+cu[f]*.8f;v3 k=add(b,mul(add(mul(d,cosf(a)),mul(up,-sinf(a))),L)),m=add(k,mul(add(mul(d,cosf(a2)),mul(up,-sinf(a2))),L*.72f)),t=add(m,mul(add(mul(d,cosf(a3)),mul(up,-sinf(a3))),L*.58f));grp0();finger(b,k,m,t,r*(f==3?.74f:.84f),mat,claw);grp1();}
 {v3 b=add(add(w,mul(fw,r*1.8f)),mul(sd,r*1.7f));v3 d=nrm(add(add(mul(fw,.75f),mul(sd,.85f*(1-th))),mul(up,-.45f*th-.15f)));v3 k=add(b,mul(d,r*3.9f)),m=add(k,mul(nrm(add(d,add(mul(fw,.35f),mul(sd,-.6f*th)))),r*3.3f)),t=add(m,mul(nrm(add(d,add(mul(fw,.6f),mul(sd,-1.2f*th)))),r*2.6f));grp0();cap(w,b,r*1.0f,r*1.1f,mat,r*.8f);finger(b,k,m,t,r*.95f,mat,claw*.8f);grp1();}}
static void hpt(const v3*A,const v3*B,float c,int n,v3*o){for(int i=0;i<n;i++)o[i]=mix3(A[i],B[i],c);}
// c=0 hands over the face, c=1 hands on the sides; up=1 in place, 0 hanging below
static void coverHand(const Shy*SB,v3 P0,m3 F,float s,float g,float r,float c,float up,float dx,int mat,int slv,float claw){
 static const v3 A[22]={{.10f,-5.4f,2.3f},{.60f,-3.1f,1.25f},{.92f,-1.80f,.62f},{1.00f,-1.02f,.42f},{.96f,-.92f,.62f},{.98f,-.92f,.24f},
  {1.04f,-.58f,.14f},{1.12f,-.06f,.10f},{1.06f,.42f,.08f},{.92f,.84f,.08f},{1.04f,-.54f,.34f},{1.10f,.02f,.30f},{1.02f,.52f,.27f},{.88f,.95f,.24f},{1.0f,-.57f,.54f},{1.02f,-.02f,.50f},{.92f,.45f,.46f},{.78f,.86f,.42f},{.92f,-.64f,.72f},{.88f,-.16f,.70f},{.80f,.22f,.65f},{.70f,.56f,.60f}};
 static const v3 B[22]={{-.55f,-4.9f,2.10f},{-.02f,-2.5f,1.20f},{.10f,-1.72f,1.02f},{.34f,-1.02f,.78f},{.12f,-.92f,.96f},{.34f,-1.02f,.74f},
  {.42f,-.88f,.66f},{.60f,-.34f,.66f},{.74f,.10f,.60f},{.76f,.42f,.50f},{.32f,-.80f,.80f},{.46f,-.10f,.80f},{.54f,.44f,.72f},{.55f,.84f,.55f},{.18f,-.78f,.92f},{.22f,-.02f,.90f},{.26f,.54f,.82f},{.26f,.96f,.62f},{.02f,-.84f,1.0f},{-.04f,-.20f,.98f},{-.04f,.26f,.90f},{-.04f,.62f,.76f}};
 static const v3 TA[4]={{.94f,-.98f,.66f},{.84f,-.70f,.80f},{.68f,-.42f,.80f},{.54f,-.16f,.76f}},TB[4]={{.36f,-1.22f,.74f},{.58f,-1.10f,.58f},{.70f,-.90f,.50f},{.74f,-.72f,.44f}};
 v3 q[22],t[4];hpt(A,B,c,22,q);hpt(TA,TB,c,4,t);float bow=.35f*sinf(3.1416f*c);
 for(int i=0;i<26;i++){v3*z=i<22?&q[i]:&t[i-22];z->x+=dx+(i>1?bow:bow*.4f);float w=i<1?.0f:i<2?.5f:1.f;z->y-=(1-up)*3.4f*w;z->x+=(1-up)*.5f*w;z->z=z->z*g+(1-up)*.5f*g*w;*z=add(P0,toW(F,mul(*z,s)));}
 float rs=s;r*=s;if(SB){v3 so=bSh(SB,g);v3 pole=add(toW(SB->bF,V(-.15f,-1.f,.62f*g)),V(0,-.2f,0));v3 el=ik(so,q[2],AL1*rs,AL2*rs,pole);armB(so,el,q[2],rs,nrm(sub(el,mix3(so,q[2],.5f))));}
 else{int am=slv?slv:mat;v3 so=add(P0,toW(F,mul(V(-.72f,-2.98f,1.42f*g),s)));grp0();cap(so,q[0],.50f,.42f,am,r);grp1();grp0();cap(q[0],q[1],r*4.3f,r*3.0f,am,r);cap(q[1],mix3(q[1],q[2],.62f),r*2.7f,r*2.2f,am,r);grp1();grp0();cap(mix3(q[1],q[2],.5f),q[2],r*1.45f,r*1.3f,mat,r);grp1();}
 grp0();cap(q[2],q[2],r*1.25f,r*1.25f,mat,r);for(int f=0;f<4;f++)cap(q[2],q[6+4*f],r*.95f,r*.82f,mat,r*1.1f);cap(mix3(q[2],q[3],.35f),q[3],r*1.25f,r*1.35f,mat,r*1.4f);cap(q[2],t[0],r*1.0f,r*.95f,mat,r);grp1();
 for(int f=0;f<4;f++){v3*z=q+6+4*f;grp0();finger(z[0],z[1],z[2],z[3],r*(f==3?.56f:.63f),mat,r*claw);grp1();}
 grp0();finger(t[0],t[1],t[2],t[3],r*.66f,mat,r*claw);grp1();}
static void shHands(const Shy*S,float r,float c,float up){for(int i=0;i<2;i++)coverHand(S->bon?S:0,S->p,S->F,S->s,i?-1:1,r,c,up,0,M_SHY,0,1.1f);}
// clothes and arms of somebody who has changed; g = how long the arms got
static void shMan(const Shy*S,float g){float s=S->s;grp0();cap(shP(S,V(-.70f,-4.4f,0)),shP(S,V(-.75f,-10.f,0)),1.13f*s,1.05f*s,M_BLACK,.1f);grp1();for(int i=0;i<2;i++){float z=i?1:-1;v3 a=shP(S,V(-.72f,-2.98f,1.50f*z)),e=shP(S,V(-.78f,-6.3f,2.05f*z)),w=shP(S,V(-.1f,-8.6f-1.8f*g,2.0f*z));grp0();cap(a,e,.50f*s,.42f*s,M_BLACK,.1f);cap(e,mix3(e,w,.5f),.42f*s,.36f*s,M_BLACK,.1f);grp1();grp0();cap(e,w,.22f*s,.15f*s,M_SHY,.05f);grp1();}}
