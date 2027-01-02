enum{DOC,SOL,WID,PRI,DOCH,LAB};
// a person in slot i.  costume, where the head is, which way it looks
static void who(int i,int k,v3 p,v3 f,v3 up,float wide,float mouth,v3 gz){cQ=i;memset(&QX[i],0,sizeof QX[i]);Q.on=1;Q.s=1;Q.p=p;Q.F=frameFU(f,up);Q.wide=wide;Q.mouth=mouth;Q.gaze=gz;qKind=1;
 static const int T[6][5]={{3,0,1,1,0},{1,1,0,0,1},{2,2,0,0,2},{0,3,0,0,0},{3,4,1,1,0},{2,0,0,1,0}};qHair=T[k][0];qCos=T[k][1];qBeard=T[k][2];qGlass=T[k][3];qHat=T[k][4];}
static v3 qW(v3 q){return add(Q.p,toW(Q.F,mul(q,Q.s)));}
static int qArmM(void){return qCos?M_CLOTH:M_COAT;}
// arm from the shoulder (g=+1 its left) to a wrist, elbow pushed towards pole
static void qArm(float g,v3 wr,v3 pole,int hand,v3 fw,v3 up,float curl){float k_=1+.24f*qBulk[cQ];v3 a=qW(V(-.50f,-2.72f-.25f*(qBulk[cQ]>0),(1.52f+.25f*qBulk[cQ])*g));v3 el=ik(a,wr,3.35f*Q.s,3.35f*Q.s,pole);int m=qBulk[cQ]>0?250:qArmM();if(nAR<24){AR[nAR].o=cQ;AR[nAR].a=a;AR[nAR].e=el;AR[nAR].w=wr;AR[nAR++].h=add(wr,mul(nrm(fw),1.6f));}grp0();cap(a,el,.50f*k_*Q.s,.40f*k_*Q.s,m,.15f);cap(el,mix3(el,wr,.90f),.40f*k_*Q.s,.31f*k_*Q.s,m,.12f);grp1();
 if(hand){float cu[4]={curl,curl*1.05f,curl*1.1f,curl*1.2f};openHand(mix3(el,wr,.94f),fw,up,.118f*(1+.20f*qBulk[cQ])*Q.s,cu,.16f,.35f,M_WSKIN,0);}}
static void qRest(void){for(int g=-1;g<=1;g+=2)qArm(g,qW(V(.25f,-9.0f,1.75f*g)),V(-.2f,0,(g>0?-1.f:1.f)*Q.F.a.z),1,V(0,-1,0),V((g>0?-1:1)*1.f,0,.1f),.35f);}
static void qLegs(float ph,float amp){v3 fw=nrm(V(Q.F.a.x,0,Q.F.a.z)),sd=cross(fw,V(0,1,0));for(int g=-1;g<=1;g+=2){float a=sinf(ph+(g>0?3.1416f:0))*amp,l=fmaxf(0,cosf(ph+(g>0?3.1416f:0)))*amp;v3 h=add(qW(V(-.45f,-8.2f,0)),mul(sd,g*(.55f+.20f*qBulk[cQ])*Q.s));v3 f0=add(V(h.x,.35f*Q.s+1.1f*l*Q.s,h.z),mul(fw,(2.6f*a)*Q.s));float ll=qBulk[cQ]>0?fmaxf(3.27f,len(sub(f0,h))*.5f+.02f):3.5f;v3 kn=ik(h,f0,ll*Q.s,ll*Q.s,fw);grp0();cap(h,kn,.72f*(1+.28f*qBulk[cQ])*Q.s,.50f*(1+.25f*qBulk[cQ])*Q.s,qCos==3||qCos==1?M_CLOTH:M_BLACK,.2f);cap(kn,f0,.48f*(1+.25f*qBulk[cQ])*Q.s,.34f*(1+.2f*qBulk[cQ])*Q.s,qCos==3||qCos==1?M_CLOTH:M_BLACK,.15f);grp1();grp0();cap(f0,add(f0,mul(fw,1.1f*Q.s)),.34f*Q.s,.28f*Q.s,M_GUN,.1f);grp1();}}
static void lit(v3 k,float i,v3 r){keyP=k;keyI=i;keySpot=0;rimD=r;}
static void people(float wz){US=9;farT=40*US;env=1|2|8;wallZ=wz;}
static void lookU(v3 p,v3 t,v3 up,float f){camP=p;camF=nrm(sub(t,p));camS=nrm(cross(camF,up));camU=cross(camS,camF);fl=f;}
static Shy*OM(v3 p,v3 f,v3 u,float s,float jaw){rot=1;AL1=3.3f;AL2=3.4f;return shyAdd(p,f,u,s,jaw,0,0);}
static void pil(v3 p,v3 f,v3 u,v3 b,v3 dent,float dr){Pil*P=&PL[nPL++];P->on=1;P->p=p;P->F=frameFU(f,u);P->b=b;P->dent=dent;P->dr=dr;}
static void strand(v3 a,v3 b,float r0,float r1){v3 m=mix3(a,b,.35f);grp0();cap(a,m,r0,(r0+r1)*.36f,M_TAR,.15f);cap(m,b,(r0+r1)*.36f,r1,M_TAR,.15f);grp1();}
static void dropB(v3 p,float r){grp0();cap(add(p,V(0,r*1.7f,0)),p,r*.12f,r,M_TAR,.1f);grp1();}

// the man in bed, head at h, body along +x under a duvet
static void sleeper(v3 h,v3 f,float wide,float mouth,v3 gz){who(0,SOL,h,f,V(-1,.10f,.03f),wide,mouth,gz);qHat=0;qCos=5;}
static void bedB(float x,float z,int man){ // headboard at x-4.4
 bx(V(x+6.5f,1.7f,z),V(11.2f,1.1f,5.0f),.15f,M_WOOD);bx(V(x+6.6f,3.7f,z),V(10.9f,1.25f,4.8f),.55f,M_LINEN);bx(V(x-4.75f,5.0f,z),V(.35f,5.0f,5.2f),.25f,M_WOOD);bx(V(x-4.55f,7.0f,z),V(.35f,2.2f,4.4f),.2f,M_WOOD);
 pil(V(x-.7f,5.55f,z),V(1,0,0),V(0,1,0),V(3.0f,1.05f,man?2.7f:2.2f),V(x+.05f,6.55f,z),man?1.05f:0);if(!man)PL[nPL-1].p.z=z-2.3f,pil(V(x-.7f,5.55f,z+2.3f),V(1,0,0),V(0,1,0),V(3.0f,1.05f,2.1f),V(0,0,0),0);
 DV.on=1;DV.p=V(x+(man?1.75f:2.6f),4.95f,z);DV.L=man?15.45f:14.6f;DV.W=5.15f;DV.bump=man?2.15f:0;}
static void lampB(float x,float z){bx(V(x,2.4f,z),V(1.7f,2.4f,1.7f),.12f,M_WOOD);grp0();cap(V(x,5.0f,z),V(x,5.4f,z),.8f,.35f,M_BRASS,.2f);cap(V(x,5.4f,z),V(x,6.8f,z),.16f,.16f,M_BRASS,.1f);grp1();grp0();cap(V(x,7.2f,z),V(x,9.0f,z),1.35f,.85f,M_LENS,0);grp1();}
static void roomB(float cy){ // bedroom shell; ceiling is CE
 bx(V(0,-1,0),V(60,1,40),.02f,M_WOOD);bx(V(0,15,-10.5f),V(60,20,.5f),.02f,M_HWALL);bx(V(0,.7f,-9.9f),V(60,.7f,.15f),.05f,M_BED);CE.on=1;CE.y=cy;}
static void windowW(float x,float g){corr=g;bx(V(x,13.5f,-9.95f),V(3.3f,4.9f,.10f),.05f,M_LENS);for(int i=-1;i<=1;i++)bx(V(x+3.3f*i,13.5f,-9.8f),V(.18f,5.1f,.22f),.05f,M_BED);for(int i=-1;i<=1;i++)bx(V(x,13.5f+4.95f*i,-9.8f),V(3.5f,.18f,.22f),.05f,M_BED);bx(V(x,8.3f,-9.6f),V(3.9f,.18f,.5f),.05f,M_BED);}
static void dome(v3 p,float g){corr=g;grp0();cap(add(p,V(0,-.1f,0)),add(p,V(0,-.12f,0)),1.75f,1.75f,M_BED,0);grp1();grp0();cap(add(p,V(0,-.75f,0)),add(p,V(0,-.76f,0)),1.45f,1.45f,M_LENS,0);grp1();}
static float rimR(v3 c,v3 d,float r0){for(int k=0;k<90;k++){if(stnF(add(c,mul(d,r0)))<0)break;r0+=.05f;}return r0;}
// a hand on the edge of the hole: x side, g 0 still inside .. 1 holding on, one = only this many fingers out
static v3 grip(Shy*S,float x,v3 dir,float g,float lift){v3 out=nrm(dir),c=V(CE.c.x,CE.y,CE.c.z);v3 e=add(c,mul(out,rimR(c,out,2.6f)));float r=.250f;v3 w=add(add(e,mul(out,-1.25f-2.6f*(1-g))),V(0,-.62f+lift+1.9f*(1-g),0));float o=1-g;float cu[4]={.20f+.5f*o,.13f+.7f*o,.16f+.6f*o,.26f+.6f*o};hSg=x<0?-1:1;bonyHand(w,add(mul(out,1),V(-x*.06f,-.24f-.9f*o,0)),add(V(0,-1,0),mul(out,.2f)),r,cu,.24f,.20f,M_SHY,.85f);hSg=1;
 if(!S){grp0();cap(w,add(w,V(-out.x*.9f,1.6f,-out.z*.9f)),.36f,.42f,M_SHY,.1f);cap(add(w,V(-out.x*.9f,1.6f,-out.z*.9f)),add(w,V(-out.x*.6f+x*.6f,7.f,-out.z*.6f)),.42f,.62f,M_SHY,.1f);grp1();}else armTo(S,bSh(S,1).x*x>0?1:-1,add(w,V(-out.x*.12f,.22f,-out.z*.12f)),V(x*.7f,1.f,-.1f));return w;}
static void rimGoo(float T,int n,int sd){v3 c=V(CE.c.x,CE.y,CE.c.z);for(int i=0;i<n;i++){float a=i*6.2832f/n+.25f*h1(i,8+sd,1);v3 d=V(cosf(a),0,sinf(a));float R0=rimR(c,d,2.6f);v3 e=add(add(c,mul(d,R0+.12f)),V(0,-.10f,0));if(fabsf(d.x)<.86f&&fabsf(d.x)>.40f&&d.z<0)continue;float L=(.35f+1.25f*powf(h1(i,8+sd,2),2))*(1+.35f*sinf(T*2.1f+i*1.7f));grp0();cap(add(e,V(0,.2f,0)),add(e,V(0,-L*.4f,0)),.26f,.085f,M_TAR,.2f);cap(add(e,V(0,-L*.4f,0)),add(e,V(0,-L,0)),.060f,.035f,M_TAR,.1f);cap(add(e,V(0,-L,0)),add(e,V(0,-L-.05f,0)),.095f,.095f,M_TAR,.1f);grp1();}}
static void chinDrip(Shy*S,float L){v3 ch=shP(S,V(.72f,-1.23f-.62f*S->jaw,.03f)),en=V(ch.x-.02f,ch.y-L,ch.z+.10f);{float q=S->s/2.3f;strand(add(ch,V(0,.16f*q,0)),en,.16f*q,.030f*q);dropB(add(en,V(0,-.12f*q,0)),.12f*q);}}
// the old man standing: head p, facing f; hands given
static Shy*stand(v3 p,v3 f,float s,float jaw,v3 lh,v3 rh,float step,float roll){v3 fw=nrm(V(f.x,0,f.z)),sd=cross(fw,V(0,1,0));Shy*S=OM(p,f,V(sd.x*roll,1,sd.z*roll),s,jaw);bodH(S,nrm(add(fw,V(0,-.30f,0))),nrm(V(fw.x*.30f,1,fw.z*.30f)));
 for(int i=0;i<2;i++){float g=i?1:-1;v3 w=i?rh:lh;armTo(S,g,w,add(mul(sd,g*.6f),mul(fw,-.8f)));float cu[4]={.25f,.32f,.28f,.42f};bonyHand(w,nrm(add(V(0,-1,0),mul(fw,.35f))),add(mul(sd,g*.9f),mul(fw,.3f)),.105f*s,cu,.16f,.3f,M_SHY,.22f*s);
  v3 hp=bP(S,V(-.10f,-3.92f,.46f*g));float a=sinf(step+(i?3.14159f:0));v3 an=add(add(V(hp.x,.42f*s,hp.z),mul(fw,(1.5f*a+.4f)*s)),V(0,.5f*s*fmaxf(0,cosf(step+(i?3.14159f:0))),0));legTo(S,g,an,fw,fw);}return S;}
static void runner(v3 h,float ph,float lean,v3 gz){who(0,SOL,h,V(0,-.08f,1),V(.05f*sinf(ph),1,lean),1.05f,.75f+.15f*sinf(ph*2),gz);qHat=0;qCos=5;qSad=.2f;for(int g=-1;g<=1;g+=2){float a=sinf(ph+(g>0?0:3.1416f)),f=.5f+.5f*a;v3 w=add(h,V(-g*mixf(2.35f,1.35f,f),mixf(-7.0f,-4.0f,f),mixf(-1.5f,3.1f,f)));qArm(g,w,V(-g*.35f,-.75f,-1),1,nrm(V(g*.18f,mixf(-.25f,.75f,f),mixf(.9f,.55f,f))),V(-g*1.f,.15f,.0f),1.15f);}qLegs(ph,.95f);}

#include "lgs.h"
#include "dau.h"
