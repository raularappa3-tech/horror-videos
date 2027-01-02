// new cast: Plague Doctor (Pd), SCP-966 (Sk), researcher (Wo), brass lens ring (Rg), loose limbs (capsule chains)
typedef struct{int on;v3 p;m3 F;float s;int miss;float glow;}Pd;typedef struct{int on;v3 p;m3 F;float s,jaw;}Sk;typedef struct{int on;v3 p;m3 F;float s,wide,mouth;v3 gaze;}Wo;typedef struct{int on;v3 c;m3 F;float R,r;}Ring;
static Pd D;static __thread Sk K;static Sk KS[6];static int nK=0;static Wo QS[10];static __thread int cQ=0;static Ring Rg;static float US=9.f;
typedef struct{int kind,fan,hair,cos,beard,glass,hat;float tear,white,dead,wet,smile,sad,goo,shut,splat;}Qx;static Qx QX[10];static struct{int o;v3 a,e,w,h;}AR[24];static int nAR=0;
#define Q QS[cQ]
#define qKind QX[cQ].kind
#define qFan QX[cQ].fan
#define qHair QX[cQ].hair   // 0 shaved 1 short 2 bun 3 grey, receding
#define qCos QX[cQ].cos     // 0 lab coat 1 soldier 2 black dress 3 prisoner 4 cardigan 5 dark shirt
#define qBeard QX[cQ].beard
#define qGlass QX[cQ].glass
#define qHat QX[cQ].hat     // 1 helmet 2 veil
#define qTear QX[cQ].tear
#define qWhite QX[cQ].white
#define qDead QX[cQ].dead
#define qWet QX[cQ].wet
#define qSmile QX[cQ].smile
#define qSad QX[cQ].sad
#define qGoo QX[cQ].goo
#define qShut QX[cQ].shut
#define qSplat QX[cQ].splat

static float qBulk[10];static float qPit[10],qYaw[10],qRol[10];static v3 qTon[10];
static v3 qL0(v3 p){v3 q=mul(toL(Q.F,sub(p,Q.p)),1/Q.s);float P=qPit[cQ],Y=qYaw[cQ],R=qRol[cQ];if(P==0&&Y==0&&R==0)return q;float w=sst(-2.35f,-1.0f,q.y);if(w<=0)return q;if(R!=0){float a=-R*w,cs=cosf(a),sn=sinf(a);float y=q.y+1.45f,z=q.z;q.y=y*cs-z*sn-1.45f;q.z=y*sn+z*cs;}if(Y!=0){float a=-Y*w,cs=cosf(a),sn=sinf(a);float x=q.x+.30f,z=q.z;q.x=x*cs-z*sn-.30f;q.z=x*sn+z*cs;}if(P!=0){float a=-P*w,cs=cosf(a),sn=sinf(a);float x=q.x+.40f,y=q.y+1.45f;q.x=x*cs-y*sn-.40f;q.y=x*sn+y*cs-1.45f;}return q;}
static int qBlk;static float qHs[10];static v3 qL(v3 p){v3 q=qL0(p);float s=qHs[cQ];if(s<=1.f)return q;float w=sst(-2.5f,-1.25f,q.y);if(w<=0)return q;float k=mixf(1.f,1.f/s,w);v3 c=V(-.25f,-1.55f,0);v3 d=mul(sub(q,c),k);if(qBlk)d.y*=mixf(1.f,1.16f,w);return add(c,d);}
static float wetZ(float az,float y){return az-.335f+.05f*sinf(y*4.f)+.10f*sst(-.2f,-.8f,y);}
static float wetE(float z){float w=z>0?qWet:qWet*1.12f-.22f;return -.13f-1.05f*w;}
typedef struct{v3 c,b;float r;int m;}Bx;static Bx BX[80];static int nBX=0;typedef struct{int on;float z,y,g,x0,x1,H;}Bars;static Bars BR;
typedef struct{v3 a,b;float r0,r1;int m;float k;}Cap;static Cap CP[1400];static int nCP=0;typedef struct{int s,e;v3 c;float r;}Grp;static Grp GP[200];static int nGP=0;
static void grp0(void){GP[nGP].s=nCP;}
static void cap(v3 a,v3 b,float r0,float r1,int m,float k){Cap c={a,b,r0,r1,m,k};CP[nCP++]=c;}
static void grp1(void){Grp*g=&GP[nGP++];g->e=nCP;v3 c=V(0,0,0);int n=0;for(int i=g->s;i<g->e;i++){c=add(c,add(CP[i].a,CP[i].b));n+=2;}c=mul(c,1.f/n);g->c=c;g->r=0;for(int i=g->s;i<g->e;i++){g->r=fmaxf(g->r,fmaxf(len(sub(CP[i].a,c)),len(sub(CP[i].b,c)))+fmaxf(CP[i].r0,CP[i].r1));}}
static void capsD(v3 p,hit*h){for(int g=0;g<nGP;g++){float bd=len(sub(p,GP[g].c))-GP[g].r;if(bd>.35f){uniB(h,bd,CP[GP[g].s].m);continue;}float d=1e9f;int m=CP[GP[g].s].m;for(int i=GP[g].s;i<GP[g].e;i++){Cap*c=&CP[i];float e=cone2(p,c->a,c->b,c->r0,c->r1);if(c->m!=m){uni(h,d,m);d=e;m=c->m;}else d=c->k>0?smin(d,e,c->k):fminf(d,e);}uni(h,d,m);}}
// one finger: base, knuckle, middle, tip + nail
static void finger(v3 b,v3 k,v3 m,v3 t,float r,int mat,float claw){cap(b,k,r*1.06f,r*1.02f,mat,r*.5f);cap(k,k,r*1.22f,r*1.22f,mat,r*.5f);cap(k,m,r*.94f,r*.86f,mat,r*.4f);cap(m,m,r*1.05f,r*1.05f,mat,r*.4f);cap(m,t,r*.84f,r*.62f,mat,r*.4f);if(claw>0){v3 d=nrm(sub(t,m));cap(sub(t,mul(d,r*.3f)),add(t,mul(d,claw)),r*.52f,r*.05f,M_BONE,0);}}

static float beakY(float x){return x<1.55f?-.28f-.24f*(x-.55f):-.52f-.63f*(x-1.55f);}
static void pdD(v3 p,hit*h){v3 q=mul(toL(D.F,sub(p,D.p)),1/D.s);float bd=cone2(q,V(.4f,-.6f,0),V(-.3f,-15.f,0),3.3f,3.3f);if(bd>.4f){uniB(h,bd*D.s,M_ROBE);return;}hit g={1e9f,0};v3 a=V(q.x,q.y,fabsf(q.z));
 float d=elli(q,V(.10f,-.05f,0),V(.92f,1.10f,.80f));d=smin(d,elli(a,V(.62f,.50f,.36f),V(.26f,.13f,.34f)),.14f);d=smin(d,elli(a,V(.50f,-.30f,.46f),V(.34f,.28f,.22f)),.16f);
 v3 z=V(q.x,q.y,q.z*1.14f);float bk=cone2(z,V(.50f,-.26f,0),V(1.55f,-.52f,0),.54f,.31f);bk=smin(bk,cone2(z,V(1.55f,-.52f,0),V(2.62f,-1.22f,0),.31f,.045f),.14f);d=smin(d,bk,.20f);
 if(d<.25f){float cy=beakY(q.x);float yl=cy-.085f*(2.75f-q.x);d+=.035f*expf(-powf((q.y-yl)/.028f,2))*sst(.80f,1.0f,q.x);float top=sst(.0f,.12f,q.y-cy)*sst(.95f,1.12f,q.x);d+=.022f*expf(-powf(q.z/.022f,2))*top;float st=sst(.55f,.85f,cosf(q.x*44.f));d-=.022f*st*expf(-powf(q.z/.085f,4))*top;
  // breathing slits
  for(int i=0;i<3;i++){v3 c=V(1.18f+.17f*i,beakY(1.18f+.17f*i)+.02f,.30f-.035f*i);d=smax(d,-elli(V(a.x-(a.y-c.y)*.45f,a.y,a.z),c,V(.026f,.12f,.12f)),.018f);}
  if(q.x<.42f)d-=.035f*sst(.105f,.075f,fabsf(q.y-.17f));}
 v3 ec=V(.80f,.15f,.39f),ax=nrm(V(.90f,.02f,.42f));v3 e=sub(a,ec);float u=dot(e,ax);float r=len(sub(e,mul(ax,u)));int ms=D.miss&&q.z*D.miss>0;
 d=smin(d,sqrtf(powf(fmaxf(r-.25f,0),2)+powf(u*.8f,2))-.10f,.06f);
 d=smax(d,-fmaxf(r-.235f,-(u+.34f)),.02f);
 if(!ms){float t=sqrtf((r-.262f)*(r-.262f)+(u-.085f)*(u-.085f))-.055f;t=fminf(t,sqrtf((r-.262f)*(r-.262f)+(u-.15f)*(u-.15f))-.030f);uni(&g,t,M_BRASS);uni(&g,fmaxf(r-.245f,fabsf(u-.06f-1.0f*(.055f-r*r))-.014f)*.8f,M_GLASS);}
 else{uni(&g,fmaxf(r-.30f,fabsf(u+.30f)-.03f),M_PIT);uni(&g,sph(a,add(ec,mul(ax,-.13f)),.105f),M_PIT);}
 uni(&g,d*.9f,M_PORC);
 // hood
 float th=atan2f(q.y,q.z);float hd=elli(q,V(-.26f,.06f,0),V(1.22f,1.50f,1.20f));hd=smin(hd,cone2(q,V(-.35f,1.15f,0),V(.22f,1.60f,0),.34f,.14f),.25f);hd+=.030f*sinf(th*7.f+q.x*3.4f)*sst(-.2f,.6f,q.x+.5f);float in=elli(q,V(-.12f,.0f,0),V(1.05f,1.30f,1.02f));float cut=elli(q,V(1.30f,-.12f,0),V(1.10f,1.32f,.98f));float sl=smax(smax(hd,-in,.05f),-cut,.07f);
 float bo=elli(q,V(-.18f,-1.62f,0),V(1.12f,.52f,1.35f));bo=smin(bo,cone2(a,V(-.35f,-2.05f,.50f),V(-.45f,-2.78f,1.72f),.72f,.50f),.35f);bo=smin(bo,cone2(q,V(-.35f,-2.2f,0),V(-.35f,-15.f,0),1.35f,2.7f),.35f);bo+=.045f*sinf(q.z*7.5f+q.y*1.6f+1.2f*sinf(q.y*2.f))*sst(-1.5f,-2.3f,q.y);
 uni(&g,smin(sl,bo,.18f)*.85f,M_ROBE);
 uni(h,g.d*D.s,g.m);}

static void skD(v3 p,hit*h){v3 q=mul(toL(K.F,sub(p,K.p)),1/K.s);float bd=len(sub(q,V(-.1f,-.8f,0)))-2.4f;if(bd>.35f){uniB(h,bd*K.s,M_PALE);return;}hit g={1e9f,0};v3 a=V(q.x,q.y,fabsf(q.z));float J=K.jaw,jy=-1.02f-.78f*J;
 float d=elli(q,V(-.12f,.52f,0),V(.90f,.88f,.66f));d=smin(d,elli(q,V(.34f,-.20f,0),V(.50f,.80f,.43f)),.24f);d=smin(d,elli(a,V(.70f,.33f,.21f),V(.15f,.085f,.23f)),.12f);d=smin(d,elli(a,V(.52f,-.12f,.35f),V(.24f,.11f,.13f)),.09f);
 d=smax(d,-elli(a,V(.86f,.10f,.245f),V(.30f,.205f,.175f)),.07f);d=smax(d,-elli(a,V(.30f,.22f,.76f),V(.40f,.34f,.17f)),.14f);d=smax(d,-elli(a,V(.42f,-.44f,.58f),V(.34f,.26f,.16f)),.12f);
 d=smin(d,cone2(q,V(.78f,.12f,0),V(.90f,-.20f,0),.055f,.065f),.07f);d=smax(d,-elli(a,V(.965f,-.24f,.052f),V(.09f,.11f,.026f)),.02f);
 d=smin(d,elli(q,V(.47f,-.52f,0),V(.44f,.20f,.37f)),.10f);
 float c=elli(q,V(.62f,-.70f+(jy+.72f)*.5f,0),V(.62f,.10f+.42f*J,.345f));d=smax(d,-c,.05f);
 float j2=cone2(a,V(-.06f,-.50f,.42f),V(.06f,jy+.20f,.40f),.115f,.105f);j2=smin(j2,cone2(a,V(.06f,jy+.20f,.40f),V(.62f,jy-.04f,.235f),.105f,.095f),.08f);j2=smin(j2,cone2(a,V(.62f,jy-.04f,.235f),V(.80f,jy-.04f,0),.095f,.115f),.07f);j2=smin(j2,elli(q,V(.35f,jy-.06f,0),V(.40f,.09f,.28f)),.08f);d=smin(d,j2,.09f);
 for(int i=0;i<4;i++){float x=.12f+.13f*i;d=smin(d,cone2(a,V(x,-.62f,.375f-.02f*i),V(x-.02f+.03f*(i&1),jy+.10f,.385f-.035f*i),.020f,.024f),.055f);}
 float nk=cone2(q,V(-.38f,-.25f,0),V(-.95f,-2.9f,0),.40f,.42f)+.035f*sinf(atan2f(q.z,q.x+.7f)*9.f);d=smin(d,nk,.16f);
 uni(&g,d,M_PALE);uni(&g,elli(q,V(.20f,-.70f+(jy+.72f)*.5f,0),V(.42f,.16f+.42f*J,.33f)),M_FLESH);uni(&g,cone2(V(q.x,q.y,q.z*.6f),V(.15f,jy+.12f,0),V(.62f,jy+.13f,0),.10f,.055f),M_FLESH);
 // needle teeth
 for(int s=0;s<2;s++){v3 o=s?V(.42f,jy+.045f,0):V(.50f,-.635f,0);float rx=s?.36f:.40f,rz=s?.255f:.30f;if(fabsf(q.y-o.y)>.75f)continue;float an=atan2f(q.z/rz,(q.x-o.x)/rx);float st=.185f;int i0=(int)roundf(an/st);for(int i=i0-1;i<=i0+1;i++){if(i<-9||i>9)continue;float t=i*st,L=(.20f+.24f*h1(i,s,5))*(.75f+.35f*J)*(1-.25f*fabsf(t)/1.7f);v3 b=add(o,V(rx*cosf(t),.015f,rz*sinf(t)));v3 e=add(b,V(.05f*cosf(t)+.04f*(h1(i,s,8)-.5f),s?L:-L,.03f*sinf(t)+.06f*(h1(i,s,9)-.5f)));uni(&g,cone2(q,b,e,.034f,.0035f)*.9f,M_TOOTH);}}
 uni(&g,sph(a,V(.735f,.095f,.245f),.098f),M_PIT);
 uni(h,g.d*K.s,g.m);}

static int qBlk=0;
static const v3 WEC={.742f,.02f,.320f};

// a masked operator: helmet, gas mask, plate carrier.  no face to be seen
static void opD(v3 p,v3 q,hit*h){hit g={1e9f,0};v3 q0=q;q.y+=.38f;v3 a=V(q.x,q.y,fabsf(q.z));
 float d=elli(q,V(-.12f,.10f,0),V(.98f,1.0f,.82f));d=smin(d,cone2(q,V(-.28f,-.6f,0),V(-.42f,-2.3f,0),.52f,.66f),.15f);d+=.012f*sinf(q.y*16.f+3*sinf(q.z*3))*sst(-.8f,-1.1f,q.y);uni(&g,d*.9f,M_CLOTH);
 {float f=elli(q,V(.30f,-.24f,0),V(.70f,.76f,.62f));f=smin(f,cone2(q,V(.70f,-.52f,0),V(1.00f,-.62f,0),.33f,.25f),.10f);f=smin(f,elli(a,V(.72f,.10f,.33f),V(.26f,.31f,.32f)),.05f);f=smax(f,-elli(a,V(.98f,.11f,.36f),V(.18f,.225f,.235f)),.02f);
  float c=cone2(a,V(.66f,-.62f,.34f),V(.90f,-.86f,.68f),.20f,.215f);{v3 ax=nrm(V(.24f,-.24f,.34f));float u=dot(sub(a,V(.90f,-.86f,.68f)),ax);c=smax(c,u-.05f,.03f);c+=.012f*sinf(u*60.f)*(u>-.28f);}f=fminf(f,c);
  float sn=sqrtf(powf(q.y+.62f,2)+q.z*q.z);f=fminf(f,fmaxf(sn-.21f,fabsf(q.x-1.20f)-.06f));f=smax(f,-fmaxf(fabsf(fmodf(sn*14.f+8.f,1.f)-.5f)*.07f-.012f+.0f,1.235f-q.x),.004f);uni(&g,f*.85f,M_GUN);
  uni(&g,elli(a,V(.80f,.11f,.345f),V(.155f,.205f,.215f)),M_VISOR);}
 {float r=elli(q,V(-.16f,.42f,0),V(1.16f,.98f,1.00f));float cut=q.y-(.36f+.10f*q.x+.0f);cut=q.x<-.2f?q.y-(.32f+.55f*(q.x+.2f)):cut;float s=smax(r,-cut,.03f);s=smax(s,-(elli(q,V(-.16f,.42f,0),V(1.06f,.88f,.90f))),.02f);uni(&g,s*.8f,M_COAT);
  uni(&g,box(a,V(-.05f,.52f,1.00f),V(.46f,.075f,.045f),.02f),M_GUN);uni(&g,elli(a,V(-.10f,-.04f,.86f),V(.31f,.37f,.19f)),M_GUN);
  uni(&g,box(q,V(.97f,.80f,0),V(.09f,.17f,.17f),.04f),M_GUN);if(!qFan){float r2=sqrtf(powf(q.x+.36f,2)+powf(q.z*.95f,2));float tr=sqrtf(powf(r2-.66f,2)+powf((q.y+1.38f+.10f*q.x)*.50f,2))-.17f;tr+=.012f*sinf(q.y*22.f);uni(&g,tr*.8f,M_COAT);}for(int i=0;i<2;i++){v3 e0=V(1.02f,1.02f,i?.40f:.16f),e1=V(1.42f,1.24f,i?.48f:.17f);float t=cone2(a,e0,e1,.125f,.145f);v3 ax=nrm(sub(e1,e0));t=smax(t,dot(sub(a,e1),ax)-.03f,.02f);t=smax(t,-fmaxf(len(sub(a,add(e1,mul(ax,.03f))))-.11f,-1),.01f);uni(&g,t,M_GUN);}}
 q=q0;a=V(q.x,q.y,fabsf(q.z));
 {float bo=cone2(a,V(-.45f,-2.20f,.35f),V(-.50f,-2.72f,1.60f),.66f,.56f);bo=smin(bo,cone2(q,V(-.45f,-2.7f,0),V(-.45f,-8.3f,0),1.02f,.98f),.3f);bo+=.02f*fbm(V(q.x*3,q.y*2,q.z*3));uni(&g,bo*.9f,M_CLOTH);
  float ve=box(q,V(-.42f,-4.45f,0),V(1.20f,1.72f,1.22f),.42f);ve=smin(ve,cone2(a,V(.40f,-2.75f,.74f),V(-1.25f,-2.75f,.74f),.27f,.27f),.12f);ve=fminf(ve,box(q,V(.74f,-3.95f,0),V(.24f,1.02f,.86f),.10f));for(int i=0;i<3;i++)ve=fminf(ve,fabsf(q.y+3.35f+.42f*i)<.6f?box(q,V(.98f,-3.35f-.42f*i,0),V(.03f,.07f,.80f),.02f):1e9f);
  float z=clampf(roundf(q.z/.66f),-1,1)*.66f;ve=fminf(ve,box(q,V(1.02f,-5.35f,z),V(.26f,.66f,.27f),.07f));ve=fminf(ve,box(q,V(1.22f,-5.0f,z),V(.08f,.20f,.24f),.04f));ve=fminf(ve,box(q,V(-1.85f,-4.2f,0),V(.46f,1.55f,1.0f),.25f));uni(&g,ve*.85f,M_COAT);
  uni(&g,box(q,V(1.02f,-3.25f,.72f),V(.20f,.52f,.21f),.06f),M_GUN);uni(&g,cone2(q,V(1.0f,-2.8f,.80f),V(.72f,-1.1f,1.06f),.045f,.030f),M_GUN);
  uni(&g,fmaxf(fabsf(q.y+6.75f)-.24f,sqrtf(powf(q.x+.45f,2)+q.z*q.z)-1.10f),M_GUN);uni(&g,box(a,V(-.35f,-6.95f,1.10f),V(.34f,.42f,.20f),.08f),M_COAT);}
 if(qFan){v3 k=V(q.x-.02f,q.y-.10f,q.z);float an=atan2f(k.z,k.x+.45f),r=sqrtf(powf(k.x+.45f,2)+powf(k.z*.95f,2));float yy=k.y+1.95f+.10f*sinf(an*2.f)+.05f*sinf(an*5.f);float s=sqrtf(powf(r-.80f,2)+powf(yy*.58f,2))-.27f;float y2=yy+.42f+.12f*cosf(an);s=smin(s,sqrtf(powf(r-.98f,2)+powf(y2*.60f,2))-.22f,.06f);s+=.020f*sinf(yy*20.f+3*sinf(an*3.f));uni(&g,s*.75f,M_ROBE);}
 uni(h,g.d*Q.s,g.m);}
static void frmD(v3 p,v3 q,hit*h);static void capD(v3 p,v3 q,hit*h);
static void woD(v3 p,hit*h){v3 q=qL(p);float bd=cone2(q,V(-.1f,-.6f,0),V(-.45f,qBulk[cQ]>0?-12.6f:-9.f,0),2.7f+.3f*qBulk[cQ],2.7f+.3f*qBulk[cQ]);if(bd>.35f){uniB(h,bd*Q.s,M_COAT);return;}if(qHat==5){opD(p,q,h);return;}if(qHat==6){frmD(p,q,h);return;}if(qHat==7){capD(p,q,h);return;}hit g={1e9f,0};v3 a=V(q.x,q.y,fabsf(q.z));
 float d=elli(q,V(-.14f,.30f,0),V(.98f,.92f,.78f));d=smin(d,elli(q,V(.26f,-.22f,0),V(.66f,.86f,.60f)),.22f);d=smin(d,elli(q,V(.30f,-.74f,0),V(.45f,.37f,.355f)),.16f);d=smin(d,elli(q,V(.60f,-1.04f-.05f*Q.mouth,0),V(.15f,.12f,.15f)),.20f);
 d=smin(d,elli(a,V(.50f,-.24f,.38f),V(.24f,.17f,.20f)),.14f);d=smin(d,elli(a,V(.76f,.235f,.24f),V(.13f,.07f,.24f)),.10f);
 d=smax(d,-elli(a,V(1.04f,.0f,.335f),V(.20f+.05f*qSad,.135f+.06f*qSad,.20f+.04f*qSad)),.10f);if(qSmile>0)d=smin(d,elli(a,V(.70f,-.30f,.40f),V(.17f,.13f,.15f)),.10f+.0f*qSmile);if(qSad>0){d=smax(d,-elli(a,V(.62f,-.50f,.60f),V(.34f,.24f,.17f*qSad)),.14f);}
 // nose
 d=smin(d,cone2(q,V(.86f,.10f,0),V(1.055f,-.29f,0),.050f,.064f),.09f);d=smin(d,elli(q,V(1.045f,-.318f,0),V(.066f,.056f,.060f)),.05f);d=smin(d,elli(a,V(.975f,-.352f,.082f),V(.068f,.050f,.042f)),.035f);d=smax(d,-elli(a,V(1.035f,-.415f,.052f),V(.050f,.030f,.026f)),.018f);
 // eyes, lids, bags
 float er=qBlk?.205f:.176f;v3 ec=WEC;float ball=sph(a,ec,er),lid=ball-.017f;float z=(a.z-ec.z)/er;float up=(a.y-ec.y)-er*(mixf(.22f,.66f,Q.wide)-.42f*z*z+.05f*z),lo=-(a.y-ec.y)-er*(mixf(.34f,.50f,Q.wide)-.36f*z*z-.03f*z);float l=fminf(smax(lid,-up,.010f),smax(lid,-lo,.010f));d=smin(d,l,.030f+.05f*qShut);if(qShut>0)d=smin(d,elli(a,V(.735f,.015f,.335f),V(.150f,.150f,.215f)),.10f*qShut);
 {float yy=a.y-(ec.y-er*.86f-.02f+.05f*z*z*2.f);d-=.011f*expf(-(yy*yy)*900.f)*expf(-z*z*.9f)*(q.x>.5f);float y3=a.y-(ec.y-er*1.25f+.06f*z*z);d+=.011f*expf(-(y3*y3)*1500.f)*expf(-z*z*.8f)*(q.x>.5f);}
 // mouth: a ring of lip around the opening, corners pulled down
 {float mo=Q.mouth;float hh=.022f+.095f*mo,wd=.165f-.030f*mo+(.055f+.020f*mo)*qSad+.035f*qSmile,yc=-.665f-.055f*mo;float zz=q.z,yy=q.y-yc+mixf(.9f*(.35f+.65f*mo),-2.6f,qSmile)*zz*zz;float sx=.845f-.9f*zz*zz-.10f*mo*fmaxf(0,-(yy))*4.f;float ex=zz/wd,ey=yy/hh;float e=sqrtf(ex*ex+ey*ey)+1e-5f;float gr=sqrtf(ex*ex/(wd*wd)+ey*ey/(hh*hh))/e;float de=(e-1.f)/gr;float tr=(yy>0?.030f:.040f)*(1-.35f*ex*ex*.8f);float dx=(q.x-sx)*.62f;float dp=.012f*expf(-powf(zz/.035f,2))*(yy>0);float rg=sqrtf(powf(de-tr*.55f,2)+dx*dx)-tr+dp;d=smin(d,rg*.8f,.028f);
  float hole=fmaxf(de,-(q.x-.45f));d=smax(d,-hole,.014f);
  if(mo>.05f){uni(&g,fmaxf(elli(q,V(.50f,yc,0),V(.20f,.22f,.24f)),-1),M_PIT);float tx=.775f-1.3f*zz*zz;uni(&g,box(V(q.x-tx,q.y-(yc+hh*.62f)+.5f*zz*zz,zz),V(0,0,0),V(.020f,.036f,.110f),.012f)*.8f,M_TOOTH);uni(&g,elli(q,V(.62f,yc-hh*.75f,0),V(.13f,.05f,.10f)),M_BMOUTH);}}
 // neck
 float nk=cone2(q,V(-.20f,-.62f,0),V(-.42f,-2.1f,0),.40f+.17f*qBulk[cQ],.43f+.32f*qBulk[cQ]);nk=smin(nk,cone2(a,V(-.25f,-.55f,.42f),V(.02f,-1.95f,.10f),.09f,.08f),.10f);d=smin(d,nk,.14f);
 // ears
 d=smin(d,elli(a,V(-.10f,-.02f,.76f),V(.13f,.21f,.055f)),.04f);
 if(qWet>0&&q.x>.35f&&q.y<-.05f&&q.y>-1.35f){float ye=wetE(q.z),zz=wetZ(a.z,q.y);if(ye<-.16f){float w=.0125f+.005f*vnoise(V(q.y*8,q.z>0?1:5,0));d-=.0065f*sst(w*1.2f,w*.3f,fabsf(zz))*sst(ye-.01f,ye+.03f,q.y)*sst(-.07f,-.26f,q.y);float by=q.y-ye;d-=.020f*sst(-.14f,-.26f,q.y)*expf(-(by*by/(by>0?.0022f:.0008f)+zz*zz/.00045f));}}
 uni(&g,d,M_WSKIN);uni(&g,ball,M_WEYE);
 // brows
 if(!qBlk){float w=fmaxf(Q.wide,.12f);v3 b0=V(.875f,.265f+.075f*w,.105f),b1=V(.865f,.315f+.045f*w,.285f),b2=V(.70f,.265f+.02f*w,.505f);float b=fminf(cone2(a,b0,b1,.022f,.027f),cone2(a,b1,b2,.027f,.009f));uni(&g,b*.8f,M_HAIR);}
 // glasses
 if(qGlass){v3 gc=V(1.03f,-.005f,.335f);v3 e=sub(a,gc);e.x+=e.z*.24f;float r=sqrtf(e.y*e.y*1.10f+e.z*e.z);float t=sqrtf(powf(r-.262f,2)+e.x*e.x)-.0105f;t=fminf(t,cone2(a,V(1.055f,.04f,.07f),V(1.085f,.055f,0),.010f,.010f));t=fminf(t,cone2(a,V(.965f,.05f,.595f),V(-.05f,.10f,.80f),.010f,.010f));uni(&g,t,M_GUN);}
 // hair: cap with a parting, side locks, bun
 if(qBeard){float yb=mixf(-.50f,-.02f,sst(.62f,.20f,q.x));float mo=Q.mouth,yc=-.665f-.055f*mo;float mh=sqrtf(powf(q.z/.20f,2)+powf((q.y-yc)/(.072f+.10f*mo),2))-1.f;float st=.018f*sinf(q.z*70.f+3.f*sinf(q.y*9.f))+.014f*sinf(atan2f(q.z,q.x)*60.f+q.y*7.f);float bd=d-.055f-.05f*sst(-.75f,-1.05f,q.y)+st*.6f;bd=smax(bd,q.y-yb,.05f);bd=smax(bd,-mh*.10f,.03f);bd=smax(bd,-(q.x-.02f),.04f);bd=smax(bd,-(q.y+1.42f),.05f);uni(&g,bd*.7f,M_HAIR);}
 if(qHair==1||qHair==3){float hr=elli(q,V(-.17f,.36f,0),V(1.05f,1.02f,.865f));float fc=elli(q,V(1.02f,qHair==3?-.24f:-.42f,0),V(.90f,1.10f,.88f));{float an=atan2f(q.z,q.y-.15f);fc-=.20f*(vnoise(V(an*7.f,q.x*1.2f,5))-.5f)+.10f*(vnoise(V(an*22.f,q.x*1.5f,9))-.5f);}hr=smax(hr,-fc,.03f);hr=smax(hr,-(q.y+.42f+.5f*q.x+.14f*(vnoise(V(q.x*6.f,q.z*6.f,2))-.5f)),.05f);float t=atan2f(q.z,q.x+.6f);hr-=.05f*fabsf(vnoise(V(q.x*4,q.y*3,q.z*4))-.5f);{float an=atan2f(q.z,q.y-.15f),w=vnoise(mul(q,1.7f));float n1=vnoise(V(an*5.5f+2.2f*w,q.x*1.3f,3)),n2=vnoise(V(an*17.f+5.f*w,q.x*2.4f,7)),n3=vnoise(V(an*46.f+9.f*w,q.x*4.f,1));hr-=.120f*(n1-.5f)+.065f*(n2-.5f)+.022f*(n3-.5f);float ed=hr+.03f;(void)ed;}uni(&g,hr*.7f,M_HAIR);}
 else if(qHair==2){float hr=elli(q,V(-.20f,.38f,0),V(1.09f,1.02f,.93f));float fc=elli(q,V(1.10f,-.34f,0),V(.92f,1.09f,.80f));hr=smax(hr,-fc,.05f);hr=smin(hr,elli(a,V(.12f,-.30f,.80f),V(.24f,.74f,.13f)),.10f);hr=smin(hr,elli(q,V(-1.05f,.98f,0),V(.46f,.42f,.46f)),.10f);hr=smax(hr,-(q.y+1.0f),.1f);float t=atan2f(q.z,q.y-.1f);hr+=.012f*sinf(t*58.f+4.f*sinf(q.x*5.f))+.022f*sinf(t*17.f+q.x*4.f);hr=fminf(hr,cone2(q,V(.55f,1.02f,.10f),V(.92f,.52f,.42f),.018f,.010f));hr=fminf(hr,cone2(q,V(.92f,.52f,.42f),V(.86f,-.20f,.66f),.010f,.006f));hr=fminf(hr,cone2(q,V(.50f,1.0f,-.22f),V(.88f,.50f,-.50f),.016f,.007f));uni(&g,hr*.75f,M_HAIR);}
 if(qHat==1){float hm=elli(q,V(-.10f,.40f,0),V(1.20f,1.02f,1.04f));hm=smax(hm,-(q.y-.28f-.10f*q.x),.04f);float br=elli(q,V(-.05f,.36f,0),V(1.36f,.10f,1.16f));hm=smin(hm,br,.06f);hm=smax(hm,-elli(q,V(-.10f,.30f,0),V(1.10f,.95f,.95f)),.02f);uni(&g,hm*.8f,M_GLASS);uni(&g,cone2(a,V(.10f,.35f,1.0f),V(.42f,-1.02f,.30f),.035f,.035f),M_BLACK);}
 if(qHat==2){v3 k=V(q.x*.985f+q.y*.17f,q.y*.985f-q.x*.17f,q.z);float ht=elli(k,V(-.02f,.60f,0),V(1.62f,.085f,1.55f));ht+=.05f*sinf(atan2f(k.z,k.x)*2.f+.6f)*sst(.8f,1.5f,sqrtf(k.x*k.x+k.z*k.z));ht=smin(ht,elli(k,V(-.10f,.80f,0),V(1.08f,.74f,1.0f)),.10f);ht=smax(ht,-elli(k,V(-.10f,.42f,0),V(.97f,.60f,.80f)),.03f);uni(&g,ht*.7f,M_BLACK);float rb=fmaxf(fabsf(k.y-.74f)-.09f,elli(k,V(-.10f,.80f,0),V(1.11f,.77f,1.03f)));uni(&g,rb*.8f,M_GUN);}
 if(qHat==3){float ph=cone2(q,V(-.22f,1.02f,0),V(-.52f,2.75f,0),.66f,.03f);ph=smax(ph,-(q.y-1.05f+.18f*q.x),.02f);uni(&g,ph*.8f,M_BRASS);uni(&g,sph(q,V(-.54f,2.85f,0),.17f),M_GUN);}
 if(qHat==4){float hr=elli(q,V(-.14f,.56f,0),V(1.09f,1.02f,.92f));hr=smax(hr,-(q.y-.40f-.12f*q.x),.05f);float tb=sqrtf(powf(sqrtf(powf((q.x+.12f)/1.04f,2)+powf(q.z/.90f,2))-1.f,2)*.7f+powf((q.y-.46f-.10f*q.x)*.62f,2))-.085f;hr=smin(hr,tb,.03f);hr+=.012f*sinf(atan2f(q.z,q.x+.1f)*40.f);uni(&g,hr*.8f,M_BED);uni(&g,sph(q,V(-.20f,1.72f,0),.24f),M_BED);}
 // lab coat, dark top
 {float bo=cone2(a,V(-.45f,-2.35f,.45f),V(-.50f,-2.72f,1.62f),.52f,.44f);bo=smin(bo,cone2(q,V(-.45f,-2.6f,0),V(-.45f,-9.f,0),1.0f,1.15f),.3f);if(qBulk[cQ]>0){bo=cone2(a,V(-.42f,-2.25f,.45f),V(-.46f,-2.65f,1.45f),.46f,.38f);bo=smin(bo,cone2(V(q.x,q.y,q.z*.84f),V(-.42f,-2.7f,0),V(-.42f,-9.f,0),.90f,.84f),.3f);}float in=bo+.06f;float vc=fabsf(q.z)-(.18f+.34f*(q.y+2.9f));float ct=smax(bo-.06f,-fmaxf(vc,-(q.x-.0f)),.03f);ct=smin(ct,cone2(a,V(.10f,-1.75f,.52f),V(.62f,-2.85f,.22f),.09f,.12f),.05f);ct=smin(ct,cone2(a,V(-.70f,-1.62f,.38f),V(.10f,-1.75f,.52f),.10f,.09f),.05f);if(qCos>=5&&q.y<-2.0f)in-=.075f*powf(fabsf(sinf(q.y*2.35f+.25f*sinf(q.z*3.f))),.6f);if(qCos>=5){float co=sqrtf(powf(sqrtf(powf(q.x+.42f,2)+powf(q.z*.96f,2))-.66f,2)+powf((q.y+2.02f+.18f*(q.x+.4f))*.62f,2))-.17f;in=smin(in,co,.10f);in=smax(in,-(sqrtf(q.z*q.z+powf(fminf(q.x-.3f,0),2))-.022f),.02f);}if(qCos>=5)in=smax(in,-(q.y+8.6f),.12f);if(qBulk[cQ]>0)in=smax(in,-(q.y+8.35f+.10f*sinf(q.z*2+1)),.10f);uni(&g,(qCos?in-.03f:ct)*(qCos>=5?.72f:.9f),qCos?M_CLOTH:M_COAT);uni(&g,smin(in,cone2(q,V(-.38f,-1.75f,0),V(-.42f,-2.3f,0),.52f,.62f),.06f),M_BLACK);if(qCos>=5)uni(&g,cone2(q,V(-.42f,-7.6f,0),V(-.42f,-8.9f,0),.95f,.80f),M_BLACK);if(qBulk[cQ]>0){uni(&g,cone2(V(q.x,q.y,q.z*.84f),V(-.42f,-7.9f,0),V(-.42f,-9.0f,0),.86f,.80f),M_BLACK);
  float an=atan2f(q.z*.8f,q.x+.42f);v3 z=V(q.x,q.y,q.z*.74f);float fo=sst(-5.6f,-10.5f,q.y);float co=cone2(z,V(-.42f,-2.95f,0),V(-.40f,-5.9f,0),1.10f,1.00f);co=smin(co,cone2(z,V(-.36f,-5.9f,0),V(-.12f,-12.6f,0),1.04f,1.62f),.30f);co=smin(co,cone2(a,V(-.44f,-2.20f,.55f),V(-.48f,-2.66f,1.72f),.50f,.52f),.34f);
  co-=.050f*fo*sinf(an*8.f+.7f*sinf(q.y*.8f))+.018f*sinf(q.y*2.1f+3*fbm(V(q.x*1.2f,q.y*.5f,q.z*1.2f)))*sst(-3.f,-5.f,q.y);co=smax(co,-(q.y+12.35f+.06f*sinf(an*3)),.05f);
  float w=q.y>-5.2f?mixf(.07f,.60f,sst(-5.2f,-2.0f,q.y)):mixf(.07f,.62f,sst(-6.6f,-12.3f,q.y));float ct=smax(co,-fmaxf(fabsf(q.z)-w,-(q.x-.0f)),.05f);
  {v3 l0=V(.50f,-1.95f,.60f),l1=V(.78f,-5.0f,.17f);float l=cone2(V(a.x,a.y,a.z),l0,l1,.085f,.055f);v3 m0=V(.62f,-2.5f,.82f),m1=V(.80f,-3.4f,.60f);l=smin(l,cone2(a,m0,m1,.10f,.06f),.16f);ct=smin(ct,l,.10f);}
  {float cl=fminf(cone2(a,V(-1.02f,-1.62f,0),V(-.72f,-1.66f,.50f),.19f,.18f),cone2(a,V(-.72f,-1.66f,.50f),V(.42f,-2.05f,.60f),.18f,.11f));ct=smin(ct,cl,.12f);}
  ct=smin(ct,box(V(a.x-.10f,a.y+7.25f,a.z-1.42f),V(0,0,0),V(.40f,.06f,.12f),.05f),.06f);
  uni(&g,ct*.78f,250);for(int i=0;i<2;i++)uni(&g,sph(q,V(.72f+.03f*i,-5.45f-.75f*i,-.24f),.085f),M_GUN);}}
 if(qFan){v3 k=V(q.x-.10f,q.y-.28f,q.z);float r=sqrtf(powf(k.x+.50f,2)+powf(k.z*.94f,2));float yy=k.y+2.24f+.04f*sinf(atan2f(k.z,k.x+.5f)*3.f);float sc=sqrtf(powf(r-.62f,2)+powf(yy*.62f,2))-.20f;sc=smin(sc,cone2(V(k.x*1.35f,k.y,k.z),V(.24f,-2.4f,.34f),V(.42f,-4.4f,.52f),.21f,.23f),.10f);sc+=.012f*sinf(yy*28.f);uni(&g,sc*.8f,M_COAT);}
 uni(h,g.d*Q.s,g.m);}
static void ringD(v3 p,hit*h){v3 q=toL(Rg.F,sub(p,Rg.c));float r=sqrtf(q.y*q.y+q.z*q.z),th=atan2f(q.y,q.z);float u=q.x;float t=box(V(r-Rg.R,u,0),V(0,0,0),V(Rg.r,Rg.r*.62f,1),Rg.r*.3f);t=fminf(t,sqrtf(powf(r-Rg.R+Rg.r*.8f,2)+powf(u-Rg.r*.62f,2))-Rg.r*.26f);t=fminf(t,sqrtf(powf(r-Rg.R-Rg.r*.8f,2)+powf(u-Rg.r*.62f,2))-Rg.r*.22f);float st=6.2832f/16;float a=th-roundf(th/st)*st;v3 rv=V(u-Rg.r*.66f,r-Rg.R,a*Rg.R);t=fminf(t,elli(rv,V(0,0,0),V(Rg.r*.22f,Rg.r*.26f,Rg.r*.26f)));uni(h,t,M_BRASS);if(Rg.on==2)uni(h,fmaxf(r-Rg.R,fabsf(u-.35f*(Rg.R*Rg.R-r*r)*.25f)-.012f)*.8f,M_LENS);}
static void rowU(const Row*R,v3 p,hit*h){hit g={1e9f,0};rowD(R,add(R->p,mul(sub(p,R->p),1/US)),&g);uniG(h,g.d*US,g.m,g.b);}
static void barsD(v3 p,hit*h){float x=clampf(roundf(p.x/BR.g)*BR.g,BR.x0,BR.x1);float y=clampf(p.y,BR.y,BR.y+BR.H);v3 a=V(p.x-x,p.y-y,p.z-BR.z);float d=len(a)-.21f;float xx=clampf(p.x,BR.x0-.4f,BR.x1+.4f);for(int i=0;i<3;i++){float yy=BR.y+.8f+(BR.H-1.6f)*i*.5f;d=fminf(d,box(V(p.x-xx,p.y-yy,p.z-BR.z),V(0,0,0),V(.05f,.36f,.17f),.05f));}uni(h,d,M_METAL);}
#include "shy.h"
#include "slimy.h"
static int TR=0;static v3 TP;static m3 TF;static v3 tw(v3 q){return add(TP,toW(TF,q));}
static void castD(v3 p,hit*h){v3 pb=TR?toL(TF,sub(p,TP)):p;for(int i=0;i<nBX;i++){if(BX[i].r<0){v3 e=sub(pb,BX[i].c);float rr=sqrtf(e.x*e.x+e.y*e.y)-BX[i].b.x+.1f,zz=fabsf(e.z)-BX[i].b.z+.1f;uni(h,fminf(fmaxf(rr,zz),0)+sqrtf(powf(fmaxf(rr,0),2)+powf(fmaxf(zz,0),2))-.1f,BX[i].m);}else uni(h,box(pb,BX[i].c,BX[i].b,BX[i].r),BX[i].m);}if(BR.on)barsD(p,h);if(D.on)pdD(p,h);for(int i=0;i<nK;i++){K=KS[i];skD(p,h);}{int o=cQ;for(int i=0;i<8;i++){cQ=i;if(Q.on&&Q.on<9)woD(p,h);}cQ=o;}if(Rg.on)ringD(p,h);if(nSY)shyAll(p,h);slD(p,h);if(nGP)capsD(p,h);}

// pick the 966 nearest to a point (for its skin and eyes)
static float kNear(v3 p){float b=1e9f;int j=0;for(int i=0;i<nK;i++){float l=len(sub(p,KS[i].p))/KS[i].s;if(l<b){b=l;j=i;}}if(nK)K=KS[j];else K.on=0;return b;}
static v3 kP(const Sk*k,v3 q){return add(k->p,toW(k->F,mul(q,k->s)));}
static int kAdd(v3 p,v3 f,v3 u,float s,float jaw){Sk k={1,p,frameFU(f,u),s,jaw};KS[nK]=k;return nK++;}
// tall starved body; returns shoulders
static void kBody(int i,v3 lean,int legs,v3*shL,v3*shR){Sk*k=&KS[i];float s=k->s;v3 nb=kP(k,V(-.95f,-2.8f,0));v3 fw=nrm(V(k->F.a.x,0,k->F.a.z)),sd=cross(fw,V(0,1,0));v3 dn=nrm(add(V(0,-1,0),lean));v3 ch=add(nb,mul(dn,2.0f*s)),wa=add(ch,mul(dn,2.9f*s)),pe=add(wa,mul(dn,1.4f*s));
 v3 a=add(add(nb,mul(dn,.75f*s)),mul(sd,-1.55f*s)),b=add(add(nb,mul(dn,.75f*s)),mul(sd,1.55f*s));*shL=a;*shR=b;v3 m=add(nb,mul(dn,.8f*s));
 grp0();cap(kP(k,V(-.6f,-1.6f,0)),nb,.40f*s,.46f*s,M_PALE,.2f*s);cap(nb,ch,.55f*s,.86f*s,M_PALE,.3f*s);cap(ch,wa,.84f*s,.40f*s,M_PALE,.3f*s);cap(wa,pe,.42f*s,.56f*s,M_PALE,.2f*s);cap(m,a,.42f*s,.34f*s,M_PALE,.25f*s);cap(m,b,.42f*s,.34f*s,M_PALE,.25f*s);
 for(int r=0;r<5;r++){v3 c=add(nb,mul(dn,(1.15f+.42f*r)*s));float w=(.74f+.06f*r-.05f*(r>2)*(r-2))*s;for(int q=-1;q<=1;q+=2){v3 f0=add(c,add(mul(fw,.80f*s),mul(sd,q*.10f*s))),f1=add(add(c,mul(dn,.16f*s)),add(mul(fw,.50f*s),mul(sd,q*w))),f2=add(add(c,mul(dn,-.06f*s)),add(mul(fw,-.10f*s),mul(sd,q*w*1.12f)));cap(f0,f1,.075f*s,.080f*s,M_PALE,.09f*s);cap(f1,f2,.080f*s,.07f*s,M_PALE,.09f*s);}}
 grp1();if(legs)for(int q=-1;q<=1;q+=2){v3 hp=add(pe,mul(sd,q*.42f*s)),kn=add(add(hp,mul(dn,3.6f*s)),add(mul(fw,.55f*s),mul(sd,q*.25f*s))),an=add(add(kn,mul(dn,3.6f*s)),mul(fw,-.55f*s));grp0();cap(hp,kn,.36f*s,.24f*s,M_PALE,.15f*s);cap(kn,kn,.27f*s,.27f*s,M_PALE,.1f*s);cap(kn,an,.22f*s,.14f*s,M_PALE,.1f*s);cap(an,add(an,V(fw.x*.9f*s,-.25f*s,fw.z*.9f*s)),.15f*s,.10f*s,M_PALE,.1f*s);grp1();}}
static void arm(v3 sh,v3 el,v3 wr,float s){grp0();cap(sh,el,.27f*s,.19f*s,M_PALE,.12f*s);cap(el,el,.23f*s,.23f*s,M_PALE,.1f*s);cap(el,wr,.19f*s,.13f*s,M_PALE,.1f*s);grp1();}
static void sleeve(v3 sh,v3 el,v3 wr,float s){grp0();cap(sh,el,.48f*s,.48f*s,M_ROBE,.2f*s);cap(el,mix3(el,wr,.86f),.50f*s,.44f*s,M_ROBE,.2f*s);grp1();}
// a hand closing around a ball at c (radius R): s0 side it comes from, s1 where the tips go, sp spread, g 0 open .. 1 closed
static void wrapHand(v3 w,v3 c,float R,v3 s0,v3 s1,v3 sp,float g,float r,int mat,float claw){float lf=(1-g)*(R*.55f+r*5);v3 pc=add(c,mul(nrm(s0),R+r*2.0f+lf*.6f));grp0();cap(w,pc,r*1.75f,r*2.5f,mat,r);for(int q=-1;q<=1;q+=2)cap(pc,add(pc,mul(sp,q*r*2.6f)),r*2.0f,r*1.5f,mat,r);grp1();
 for(int f=0;f<4;f++){float o=(f-1.5f);v3 a=nrm(add(nrm(s0),mul(sp,o*r*1.75f/R))),b=nrm(add(nrm(s1),mul(sp,o*r*(3.1f)/R)));v3 P[4];float U[4]={.12f,.42f+.03f*(f&1),.74f,1.0f-.05f*(f==0||f==3)};for(int i=0;i<4;i++){v3 d=nrm(mix3(a,b,U[i]));float rr=R+r*(i==1?1.7f:i==2?1.25f:.75f)+lf*(.5f+.9f*U[i]);P[i]=add(c,mul(d,rr));}grp0();finger(P[0],P[1],P[2],P[3],r*(1-.07f*fabsf(o)),mat,claw);grp1();}
 {v3 a=nrm(add(nrm(s0),mul(sp,-r*3.f/R))),b=nrm(add(add(mul(nrm(s0),.75f),mul(nrm(s1),.45f)),mul(sp,-.75f)));v3 p0=add(c,mul(a,R+r*1.4f+lf*.6f)),p1=add(c,mul(nrm(mix3(a,b,.55f)),R+r*1.6f+lf)),p2=add(c,mul(b,R+r*.8f+lf*1.2f));grp0();finger(p0,mix3(p0,p1,.6f),p1,p2,r*1.05f,mat,claw*.7f);grp1();}}
// an open or pointing hand: fw along fingers, up = back of the hand; curl per finger
static void openHand(v3 w,v3 fw,v3 up,float r,const float*cu,float sprd,float th,int mat,float claw){fw=nrm(fw);v3 sd=nrm(cross(fw,up));up=cross(sd,fw);v3 pc=add(w,mul(fw,r*4.4f));grp0();cap(w,pc,r*1.75f,r*2.1f,mat,r);cap(add(w,mul(fw,r*1.6f)),add(pc,mul(sd,r*1.9f)),r*1.7f,r*1.55f,mat,r*1.2f);cap(add(w,mul(fw,r*1.6f)),add(pc,mul(sd,-r*1.9f)),r*1.7f,r*1.6f,mat,r*1.2f);grp1();
 for(int f=0;f<4;f++){float o=f-1.5f;v3 b=add(add(pc,mul(fw,r*(1.3f-.35f*fabsf(o-.3f)))),mul(sd,-o*r*1.55f));v3 d=nrm(add(fw,mul(sd,-o*sprd)));float L=(f==0?4.6f:f==1?5.2f:f==2?4.9f:3.9f)*r;float a=cu[f]*.8f,a2=a+cu[f]*1.1f,a3=a2+cu[f]*.8f;v3 k=add(b,mul(add(mul(d,cosf(a)),mul(up,-sinf(a))),L)),m=add(k,mul(add(mul(d,cosf(a2)),mul(up,-sinf(a2))),L*.72f)),t=add(m,mul(add(mul(d,cosf(a3)),mul(up,-sinf(a3))),L*.58f));grp0();finger(b,k,m,t,r*(f==3?.86f:1.f),mat,claw);grp1();}
 {v3 b=add(add(w,mul(fw,r*1.8f)),mul(sd,r*2.3f));v3 d=nrm(add(add(mul(fw,.75f),mul(sd,.85f*(1-th))),mul(up,-.45f*th-.15f)));v3 k=add(b,mul(d,r*3.6f)),m=add(k,mul(nrm(add(d,add(mul(fw,.35f),mul(sd,-.6f*th)))),r*3.0f)),t=add(m,mul(nrm(add(d,add(mul(fw,.6f),mul(sd,-1.2f*th)))),r*2.3f));grp0();finger(b,k,m,t,r*1.15f,mat,claw*.7f);grp1();}}
static void bx(v3 c,v3 b,float r,int m){Bx q={c,b,r,m};BX[nBX++]=q;}
