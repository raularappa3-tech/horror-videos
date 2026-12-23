typedef struct{int on;v3 p;m3 F;float s;v3 el[2],ha[2];float laugh,cry,look,sleep;m3 HF;v3 hoff;int blanket;float grip[2];}Bab;
static void babyD(const Bab*B,v3 p,hit*h){v3 q=mul(toL(B->F,sub(p,B->p)),1/B->s);float bd=len(sub(q,V(.1f,.36f,0)))-.85f;if(bd>.25f){uni(h,bd*B->s,M_BABY);return;}
 hit g={1e9f,0};
 v3 hc=add(V(.02f,.60f,0),B->hoff);v3 k=toL(B->HF,sub(q,hc));v3 a=V(k.x,k.y,fabsf(k.z));
 float d=elli(k,V(-.020f,.035f,0),V(.215f,.200f,.190f));d=smin(d,elli(k,V(.070f,.060f,0),V(.128f,.125f,.150f)),.06f);
 d=smin(d,sph(a,V(.092f,-.070f+.008f*B->laugh,.078f),.085f+.006f*B->laugh),.055f);d=smin(d,elli(k,V(.112f,-.128f,0),V(.056f,.040f,.056f)),.05f);
 d=smin(d,elli(k,V(.196f,-.040f,0),V(.019f,.016f,.020f)),.022f);d=smin(d,sph(a,V(.188f,-.043f,.015f),.010f),.012f);
 d=smax(d,-elli(a,V(.222f,-.004f,.074f),V(.034f,.026f,.044f)),.045f);
 float shut=fmaxf(B->sleep,fmaxf(B->laugh,B->cry));v3 ec=V(.139f,-.005f,.071f);float er=.047f;float ball=sph(a,ec,er);float lid=ball-.0032f;float arch=-.30f*(a.z-ec.z)*(a.z-ec.z)/er;float up=(a.y-ec.y)-er*mixf(.74f,-.20f,shut)-arch*(1-.5f*(1-shut))+(shut*.45f*(a.z-ec.z)*(a.z-ec.z)/er)*(B->laugh>B->cry?1.6f:-.6f),lo=-(a.y-ec.y)-er*mixf(.58f,.20f,shut);
 float l=fminf(smax(lid,-up,.003f),smax(lid,-lo,.003f));if(shut>.75f){float cv=(a.z-ec.z)/er;float ly=ec.y+er*(B->laugh>=B->cry?(-.06f-.28f*cv*cv+.10f):(-.12f+.16f*cv*cv));l=smax(lid,-(fabsf(a.y-ly)-.0022f),.004f);}d=smin(d,l,.012f);
 d=smin(d,cone2(a,V(.172f,.062f+.004f*B->cry,.036f),V(.146f,.066f-.018f*B->cry,.106f),.009f,.008f),.035f);
 float mo=fmaxf(B->laugh*.8f,B->cry);if(mo>.02f){float mz=k.z*k.z;float cy=-.095f-.004f*mo;float yy=k.y-cy-(B->laugh>=B->cry?5.0f:-3.0f)*mz;float c=elli(V(k.x,yy,k.z),V(.170f,0,0),V(.055f,.004f+.027f*mo,.047f));d=smax(d,-c,.012f);uni(&g,elli(V(k.x,yy,k.z),V(.108f,0,0),V(.055f,.05f,.062f)),M_BMOUTH);uni(&g,elli(V(k.x,yy,k.z),V(.142f,-.022f,0),V(.034f,.010f,.026f)),M_FLESH);}
 else{float c=elli(V(k.x,k.y-9.f*k.z*k.z,k.z),V(.182f,-.099f,0),V(.034f,.0040f,.043f));d=smax(d,-c,.010f);d=smin(d,elli(k,V(.158f,-.103f,0),V(.018f,.009f,.024f)),.010f);d=smin(d,elli(k,V(.162f,-.083f,0),V(.016f,.007f,.026f)),.010f);}
 // ears
 float ea=elli(a,V(-.015f,-.005f,.186f),V(.036f,.050f,.018f));ea=smax(ea,-elli(a,V(-.004f,.0f,.206f),V(.022f,.034f,.014f)),.01f);d=smin(d,ea,.012f);
 uni(&g,d,M_BABY);uni(&g,ball,M_BEYE);
 // neck + body
 float b=elli(q,V(0,.27f,0),V(.165f,.215f,.165f));b=smin(b,elli(q,V(.015f,.12f,0),V(.19f,.13f,.185f)),.06f);
 float nk=cone2(q,V(0,.40f,0),add(hc,V(-.02f,-.08f,0)),.075f,.085f);
 float sl=1e9f;for(int i=0;i<2;i++){float sg=i?1:-1;v3 sh=V(0,.395f,.125f*sg);b=smin(b,cone2(q,sh,B->el[i],.072f,.060f),.04f);v3 w=mix3(B->el[i],B->ha[i],.74f);b=smin(b,cone2(q,B->el[i],w,.058f,.050f),.02f);sl=fminf(sl,cone2(q,B->el[i],B->ha[i],.045f,.034f));
  v3 kn=V(.27f,.135f,.17f*sg),an=V(.40f,.075f,.085f*sg);if(!B->blanket||1){b=smin(b,cone2(q,V(.03f,.10f,.10f*sg),kn,.095f,.075f),.04f);b=smin(b,cone2(q,kn,an,.075f,.052f),.03f);}
  v3 ft=add(an,V(.045f,.030f,-.004f*sg));b=smin(b,elli(q,ft,V(.050f,.070f,.043f)),.025f);
  // hand
  v3 dr=nrm(sub(B->ha[i],B->el[i]));v3 sd=nrm(cross(dr,V(0,1,.01f)));v3 un=cross(sd,dr);v3 pc=add(B->ha[i],mul(dr,.03f));sl=smin(sl,sph(q,pc,.034f),.02f);float gr=B->grip[i];
  for(int f=0;f<4;f++){v3 o=add(pc,add(mul(dr,.024f),mul(sd,(f-1.5f)*.0165f)));v3 m1=add(o,mul(nrm(add(mul(dr,1-.45f*gr),mul(un,-.75f*gr+.1f))),.027f)),m2=add(m1,mul(nrm(add(mul(dr,1-1.7f*gr),mul(un,-.8f*gr))),.022f));sl=smin(sl,fminf(cone2(q,o,m1,.0115f,.0105f),cone2(q,m1,m2,.0105f,.0085f)),.005f);}
  v3 th=add(pc,mul(sd,-.028f*sg));sl=smin(sl,cone2(q,th,add(th,add(mul(dr,.028f),mul(un,-.022f*gr))),.012f,.009f),.006f);}
 b=smin(b,fabsf(len(V(q.x-.0f,(q.y-.435f)*2.2f,q.z))-.108f)-.012f,.012f);uni(&g,fminf(nk,sl),M_BABY);uni(&g,b,M_CLOTH);
 if(B->blanket){v3 f=sub(q,V(.22f,.07f,0));float bl=elli(f,V(0,0,0),V(.36f,.12f,.33f))+.012f*sinf(q.x*31+q.z*17)*sinf(q.z*23);uni(&g,bl*.8f,M_BED);}
 uni(h,g.d*B->s,g.m);}
typedef struct{int on;v3 p;m3 F;float s;int side;}Crib; // x long, y up, z short
static float bars(v3 q,float n,float half,float top,float bot,float r){float st=2*half/n;float x=clampf(roundf((q.x+half)/st),0,n)*st-half;v3 a=V(q.x-x,q.y,q.z);float y=clampf(q.y,bot,top);return len(V(a.x,q.y-y,a.z))-r;}
static void cribD(const Crib*C,v3 p,hit*h){v3 q=mul(toL(C->F,sub(p,C->p)),1/C->s);float bd=box(q,V(0,.52f,0),V(.80f,.56f,.52f),.02f);if(bd>.25f){uni(h,bd*C->s,M_METAL);return;}
 float d=1e9f;const float L=.72f,Z=.42f,T=.92f,Bo=.36f;
 if(C->on!=2)for(int s=-1;s<=1;s+=2){int fr=(C->on==3&&s==1);if(!fr)d=fminf(d,bars(V(q.x,q.y,q.z-s*Z),10,L,T,Bo,.0135f));d=fminf(d,bars(V(q.z,q.y,q.x-s*L),6,Z,T+.06f,Bo,.0135f));
  if(!fr)d=fminf(d,cone2(q,V(-L,T,s*Z),V(L,T,s*Z),.024f,.024f));d=fminf(d,cone2(q,V(-L,Bo,s*Z),V(L,Bo,s*Z),.02f,.02f));d=fminf(d,cone2(q,V(s*L,T+.06f,-Z),V(s*L,T+.06f,Z),.026f,.026f));d=fminf(d,cone2(q,V(s*L,Bo,-Z),V(s*L,Bo,Z),.02f,.02f));
  for(int k=-1;k<=1;k+=2){d=fminf(d,cone2(q,V(s*L,.09f,k*Z),V(s*L,T+.06f,k*Z),.026f,.026f));d=fminf(d,box(q,V(s*L,.05f,k*Z),V(.05f,.05f,.018f),.014f));}}
 if(C->on!=2)uni(h,d*C->s,M_METAL);float w=.008f*sinf(q.x*9)*sinf(q.z*11+q.x*4);uni(h,(box(q,V(0,.43f,0),V(L-.03f,.055f,Z-.03f),.035f)-w)*C->s*.9f,M_BED);}
typedef struct{int n;v3 p;m3 F;float gap;int gun;float aim;int kind;}Row; // kind 0 soldier 1 doctor
static void rowD(const Row*R,v3 p,hit*h){v3 q=toL(R->F,sub(p,R->p));float half=(R->n-1)*.5f;float i=clampf(roundf(q.z/R->gap+half),0,R->n-1);q.z-=(i-half)*R->gap;float bd=box(q,V(.25f,.95f,0),V(.75f,1.05f,.45f),.05f);if(bd>.3f){uni(h,bd,M_BLACK);return;}
 float j=h1((int)i,7,3)-.5f;q.x+=j*.10f;q.y-=.04f*j;v3 a=V(q.x,q.y,fabsf(q.z));
 if(R->kind==0){float hd=sph(q,V(.02f,1.70f,0),.155f);hd=smin(hd,cone2(a,V(.0f,1.64f,.11f),V(.05f,1.58f,.10f),.06f,.055f),.03f);uni(h,hd,M_VISOR);
  float bo=box(q,V(0,1.22f,0),V(.155f,.29f,.21f),.10f);bo=smin(bo,cone2(q,V(0,1.5f,0),V(.01f,1.6f,0),.09f,.09f),.05f);bo=smin(bo,cone2(a,V(0,1.42f,.23f),V(.10f,1.13f,.30f),.095f,.075f),.04f);bo=smin(bo,cone2(a,V(.10f,1.13f,.30f),V(.36f,1.33f,q.z>0?.08f:.03f),.07f,.05f),.03f);
  for(int k=0;k<3;k++)bo=fminf(bo,box(q,V(.17f,1.10f,(k-1)*.12f),V(.05f,.085f,.05f),.015f));bo=smin(bo,cone2(a,V(0,.95f,.10f),V(.06f,.50f,.14f),.115f,.085f),.05f);bo=smin(bo,cone2(a,V(.06f,.50f,.14f),V(0,.08f,.15f),.085f,.065f),.03f);bo=smin(bo,box(a,V(.05f,.05f,.15f),V(.14f,.055f,.055f),.03f),.02f);uni(h,bo,M_BLACK);
  if(R->gun){v3 g=sub(q,V(.42f,1.46f+R->aim,.06f));float r=box(g,V(-.02f,-.01f,0),V(.26f,.045f,.026f),.012f);r=fminf(r,cone2(g,V(.2f,0,0),V(.62f,.0f,0),.016f,.014f));r=fminf(r,cone2(g,V(.55f,0,0),V(.66f,0,0),.024f,.024f));r=fminf(r,box(g,V(.02f,-.14f,0),V(.035f,.10f,.018f),.01f));r=fminf(r,box(g,V(-.30f,-.035f,0),V(.12f,.05f,.022f),.02f));r=fminf(r,cone2(g,V(-.06f,.075f,0),V(.12f,.075f,0),.026f,.026f));uni(h,r,M_GUN);}}
 else{float hd=elli(q,V(0,1.70f,0),V(.115f,.140f,.10f));hd=smin(hd,cone2(q,V(0,1.5f,0),V(0,1.62f,0),.065f,.06f),.03f);hd=smin(hd,sph(a,V(.0f,1.68f,.100f),.028f),.01f);uni(h,hd,M_MSKIN);float hr=smax(elli(q,V(-.018f,1.725f,0),V(.125f,.140f,.112f)),-(-q.x*.62f+(q.y-1.68f)),.02f);uni(h,hr,M_HAIR);
  float bo=box(q,V(0,1.22f,0),V(.12f,.28f,.19f),.10f);bo=smin(bo,cone2(a,V(0,1.43f,.21f),V(-.01f,1.12f,.27f),.085f,.068f),.03f);bo=smin(bo,cone2(a,V(-.01f,1.12f,.27f),V(.12f,.88f,.24f),.066f,.052f),.02f);float sk=box(q,V(0,.72f,0),V(.13f+.02f*(1-q.y),.36f,.19f+.05f*(1-q.y)),.08f);bo=smin(bo,sk,.05f)+.004f*sinf(q.z*46+q.y*3);uni(h,bo*.9f,M_COAT);uni(h,cone2(a,V(0,.4f,.09f),V(0,.05f,.10f),.075f,.06f),M_BLACK);uni(h,box(a,V(.05f,.05f,.10f),V(.13f,.045f,.05f),.03f),M_GUN);uni(h,sph(a,V(.14f,.83f,.235f),.05f),M_MSKIN);}}
