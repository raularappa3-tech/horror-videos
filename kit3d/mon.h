typedef struct{v3 pel,chest,neck,head;v3 hf,hu;float jaw;v3 sh[2],el[2],wr[2];v3 ff[2],pn[2];float curl[2],spread;v3 hip[2],kn[2],an[2];v3 tail[4];v3 back;
 float armor,soft,stone,spike,claw,eye,pupil,glow;float on;m3 H,HA[2];v3 bc;float br;}Mon;
static void monFin(Mon*m){m->H=frameFU(m->hf,m->hu);for(int i=0;i<2;i++){m3 q;q.a=nrm(m->ff[i]);q.c=nrm(cross(q.a,m->pn[i]));q.b=cross(q.c,q.a);m->HA[i]=q;} // a=finger dir, b=palm normal, c=side
 m->bc=mul(add(add(m->pel,m->chest),add(m->head,m->an[0])),.25f);m->br=0;v3 pts[]={m->pel,m->chest,m->head,m->wr[0],m->wr[1],m->kn[0],m->kn[1],m->an[0],m->an[1],m->tail[1],m->tail[2],m->tail[3],m->el[0],m->el[1]};for(int i=0;i<14;i++){float l=len(sub(pts[i],m->bc));if(l>m->br)m->br=l;}m->br+=2.6f;}
static float headD(const Mon*M,v3 q,hit*h){ // q in head space, x forward
 float z=fabsf(q.z),s=M->soft;v3 a=V(q.x,q.y,z);
 float cran=elli(q,V(-.05f,.12f,0),V(.74f,.47f-.03f*s,.57f));
 v3 sq=V(q.x,q.y*1.28f,q.z);float sn=cone2(sq,V(.2f,.06f,0),V(1.72f,-.10f,0),.44f,.27f)*.82f;sn=smax(sn,-(q.y+.225f-.03f*q.x),.05f);
 float d=smin(cran,sn,.24f);
 d=smin(d,cone2(a,V(.10f,.47f,.30f),V(.80f,.335f,.36f),.15f-.07f*s,.105f-.05f*s),.07f+.10f*s);
 d=smin(d,cone2(a,V(-.3f,-.12f,.50f),V(.8f,-.10f,.35f),.18f,.13f),.12f);
 d=smin(d,sph(a,V(1.76f,.045f,.10f),.13f),.09f);
 d=smin(d,cone2(q,V(.55f,.36f,0),V(1.55f,.17f,0),.09f,.05f),.10f);
 float er=.118f+.060f*s;d=smax(d,-sph(a,V(.53f,.215f,.46f),er+.03f),.06f);
 d=smax(d,-sph(a,V(1.90f,.115f,.085f),.05f),.03f);
 // jaw
 float ca=cosf(M->jaw),sa=sinf(M->jaw);v3 hg=V(-.28f,-.2f,0);v3 r=sub(q,hg);v3 j=add(V(ca*r.x-sa*r.y,sa*r.x+ca*r.y,r.z),hg);v3 ja=V(j.x,j.y,fabsf(j.z));
 float jw=cone2(V(j.x,j.y*1.2f,j.z),V(-.18f,-.44f,0),V(1.58f,-.45f,0),.36f,.20f)*.84f;jw=smax(jw,(j.y+.275f),.04f);jw=smin(jw,cone2(ja,V(-.25f,-.28f,.42f),V(.35f,-.36f,.32f),.2f,.13f),.12f);
 d=smin(d,jw,.05f+.06f*(1-sst(0,.3f,M->jaw)));
 uni(h,d,M_SKIN);
 // mouth inside
 float tg=cone2(j,V(.0f,-.30f,0),V(1.15f,-.245f,0),.17f,.085f);uni(h,tg,M_FLESH);
 float gum=cone2(V(q.x,q.y,q.z),V(.1f,-.13f,0),V(1.6f,-.14f,0),.30f,.16f);gum=smax(gum,-(q.y+.26f),.03f);uni(h,gum,M_FLESH);
 float back=sph(q,V(-.12f,-.25f,0),.33f);uni(h,back,M_FLESH);
 // teeth
 float tk=1-.88f*s;
 if(d>.75f){uni(h,d-.42f,M_TOOTH);}else {
 {int i=(int)clampf(roundf((q.x-.30f)/.135f),0,10);for(int k=-1;k<=1;k++){int n=i+k;if(n<0||n>10)continue;float x=.30f+n*.135f,u=(x-.3f)/1.4f,ze=mixf(.40f,.205f,u*u),L=(.13f+.16f*h1(n,3,1)+(n==8||n==3?.15f:0))*tk;v3 b0=V(x,-.17f,ze),b1=V(x+.05f*(h1(n,5,2)-.5f)-.02f,-.17f-L-.03f,ze+.045f*(h1(n,9,4)-.2f));uni(h,cone2(a,b0,b1,.052f,.004f),M_TOOTH);}}
 {int i=(int)clampf(roundf((j.x-.26f)/.14f),0,9);for(int k=-1;k<=1;k++){int n=i+k;if(n<0||n>9)continue;float x=.26f+n*.14f,u=(x-.26f)/1.35f,ze=mixf(.345f,.165f,u*u),L=(.12f+.15f*h1(n,13,1)+(n==9||n==4?.16f:0))*tk;v3 b0=V(x,-.33f,ze),b1=V(x+.05f*(h1(n,15,2)-.5f),-.31f+L,ze+.05f*(h1(n,19,4)-.1f));uni(h,cone2(ja,b0,b1,.05f,.004f),M_TOOTH);}}
 }
 // horns
 float hk=(1-.86f*s)*(.75f+.55f*M->spike);
 if(d>1.3f*hk+.45f)uni(h,d-1.15f*hk-.1f,M_BONE);else
 {v3 H0[5]={V(-.32f,.44f,.30f),V(-.50f,.18f,.47f),V(-.18f,.53f,.10f),V(-.42f,-.14f,.50f),V(.10f,.54f,.27f)},D[5]={V(-.80f,.42f,.30f),V(-.68f,.10f,.52f),V(-.62f,.46f,.10f),V(-.55f,-.16f,.42f),V(-.36f,.34f,.10f)};float R0[5]={.15f,.13f,.11f,.10f,.085f};
  for(int i=0;i<5;i++){v3 t=add(H0[i],mul(D[i],hk));v3 md=add(mix3(H0[i],t,.55f),V(0,-.07f*hk,.03f));float c=fminf(cone2(a,H0[i],md,R0[i],R0[i]*.62f),cone2(a,md,t,R0[i]*.62f,.006f));uni(h,c,M_BONE);}}
 // eye + lids
 v3 ec=V(.52f,.220f,.395f-.02f*s);float e=sph(a,ec,er*.93f);uni(h,e,M_EYE);
 float lid=sph(a,ec,er*1.10f);float op=M->eye;v3 el=sub(a,ec);float up=el.y-er*(-.75f+1.45f*op)+.22f*(1-s)*(el.x),lo=-el.y-er*(.35f+.45f*op);float l1=smax(lid,-up,.015f),l2=smax(lid,-lo,.015f);uni(h,fminf(l1,l2),M_SKIN);
 return h->d;}
static void handD(const Mon*M,int i,v3 p,hit*h){v3 q=toL(M->HA[i],sub(p,M->wr[i]));if(i)q.z=-q.z;// x along fingers, y palm normal, z side
 float bs=len(sub(q,V(.55f,0,0)));if(bs>1.75f){uni(h,bs-1.5f,M_SKIN);return;}
 float s=M->soft;float d=elli(q,V(.24f,0,0),V(.34f,.16f,.36f));float cu=M->curl[i];float ck=M->claw;
 for(int f=0;f<4;f++){float zf=(f-1.5f)*.185f,sp=(f-1.5f)*.16f*M->spread;v3 b=V(.44f,.0f,zf);float a1=cu*.55f;v3 d1=nrm(V(cosf(a1),sinf(a1),sp));float l1=.40f-(f==0||f==3?.05f:0);v3 k=add(b,mul(d1,l1));float a2=cu*1.35f;v3 d2=nrm(V(cosf(a2),sinf(a2),sp*.8f));v3 t=add(k,mul(d2,.32f));d=smin(d,cone2(q,b,k,.115f,.10f),.07f);d=smin(d,sph(q,k,.118f),.04f);d=smin(d,cone2(q,k,t,.098f,.078f),.03f);
  float a3=a2+.45f;v3 d3=nrm(V(cosf(a3),sinf(a3),sp*.6f));float cl=.10f+.62f*ck;v3 cm=add(t,mul(nrm(V(cosf(a2+.15f),sinf(a2+.15f),sp*.7f)),cl*.5f)),ce=add(cm,mul(d3,cl*.55f));float c=fminf(cone2(q,add(t,mul(d2,.02f)),cm,.070f,.05f),cone2(q,cm,ce,.05f,.004f));uni(h,c,M_BONE);}
 {v3 b=V(.12f,.03f,-.32f),k=V(.36f,.10f+.18f*cu,-.52f),t=add(k,V(.20f,.10f*cu,-.06f));d=smin(d,cone2(q,b,k,.13f,.10f),.07f);d=smin(d,cone2(q,k,t,.10f,.07f),.03f);float cl=.10f+.42f*ck;v3 e=add(t,V(cl*.85f,cl*.45f*cu,.03f));uni(h,cone2(q,add(t,mul(sub(e,t),.06f)),e,.060f,.004f),M_BONE);}
 uni(h,d,M_SKIN);}
static void monD(const Mon*M,v3 p,hit*h){float bd=len(sub(p,M->bc))-M->br;if(bd>.6f){uni(h,bd,M_SKIN);return;}
 float s=M->soft;
 // torso
 float d=cone2(p,M->pel,M->chest,.80f,1.08f);d=smin(d,cone2(p,M->chest,M->neck,1.0f,.60f),.4f);d=smin(d,cone2(p,M->neck,M->head,.60f,.47f),.25f);
 for(int i=0;i<2;i++){d=smin(d,sph(p,M->sh[i],.60f),.28f);d=smin(d,cone2(p,M->sh[i],M->el[i],.45f,.30f),.18f);d=smin(d,sph(p,M->el[i],.31f),.10f);d=smin(d,cone2(p,M->el[i],M->wr[i],.36f,.20f),.12f);
  d=smin(d,cone2(p,M->hip[i],M->kn[i],.62f,.40f),.3f);d=smin(d,cone2(p,M->kn[i],M->an[i],.40f,.22f),.12f);v3 toe=add(M->an[i],V(0,-.06f,.55f));d=smin(d,cone2(p,M->an[i],toe,.26f,.16f),.1f);}
 d=smin(d,cone2(p,M->pel,M->tail[0],.66f,.46f),.3f);d=smin(d,cone2(p,M->tail[0],M->tail[1],.46f,.32f),.15f);d=smin(d,cone2(p,M->tail[1],M->tail[2],.32f,.18f),.12f);d=smin(d,cone2(p,M->tail[2],M->tail[3],.18f,.04f),.1f);
 if(d<1.2f){// ribs and muscle strain
  v3 ax=nrm(sub(M->chest,M->pel));float u=dot(sub(p,M->pel),ax);if(u>.2f&&u<2.6f)d+=.028f*(1-.5f*s)*sinf(u*13.f)*sst(1.6f,.9f,fabsf(d)+.9f);}
 uni(h,d,M_SKIN);
 // spine spikes
 float hk=(1-.92f*s)*(.55f+.85f*M->spike);
 if(d<2.6f*hk+.4f){v3 C[5]={M->head,M->neck,M->chest,M->pel,M->tail[0]};float RR[5]={.42f,.55f,.98f,.74f,.42f};int per=4;for(int g=0;g<4;g++){float bb=cone2(p,C[g],C[g+1],RR[g]+1.6f*hk,RR[g+1]+1.6f*hk);if(bb>.3f)continue;for(int i=0;i<per;i++){float t=(i+.5f)/per;v3 c=mix3(C[g],C[g+1],t),ax=nrm(sub(C[g+1],C[g]));v3 b=nrm(sub(M->back,mul(ax,dot(M->back,ax))));float r=mixf(RR[g],RR[g+1],t);v3 sd=cross(ax,b);float L=(.55f+.65f*sinf(3.14f*(g+t)/4.f)+.25f*h1(g,i,7))*hk;for(int k=-1;k<=1;k++){v3 dir=nrm(add(b,mul(sd,k*.62f)));float l2=L*(k?.62f:1);v3 b0=add(c,mul(dir,r-.12f)),b1=add(b0,add(mul(dir,l2+.1f),mul(ax,l2*.45f)));uni(h,cone2(p,b0,b1,.15f*(k?.8f:1),.006f),M_BONE);}}}}
 for(int i=0;i<2;i++){// elbow and shoulder spikes
  if(hk>.2f){v3 o=nrm(sub(M->el[i],mix3(M->sh[i],M->wr[i],.5f)));uni(h,cone2(p,add(M->el[i],mul(o,.2f)),add(M->el[i],mul(o,.3f+.7f*hk)),.12f,.005f),M_BONE);v3 so=nrm(add(sub(M->sh[i],M->chest),mul(M->back,.6f)));for(int k=-1;k<=1;k++){v3 dd=nrm(add(so,mul(cross(so,M->back),k*.5f)));uni(h,cone2(p,add(M->sh[i],mul(dd,.45f)),add(M->sh[i],mul(dd,.55f+.75f*hk)),.13f,.005f),M_BONE);}}
  handD(M,i,p,h);}
 v3 q=toL(M->H,sub(p,M->head));float hb=len(sub(q,V(.6f,0,0)))-2.3f;if(hb>.5f)uni(h,hb,M_SKIN);else{hit e={1e9f,0};headD(M,q,&e);if(e.m==M_SKIN){float o=h->m==M_SKIN?smin(h->d,e.d,.18f):fminf(h->d,e.d);if(o<h->d||h->m==M_SKIN){if(e.d<h->d||h->m==M_SKIN){h->m=(o<h->d)?M_SKIN:h->m;h->d=fminf(h->d,o);}}}else uni(h,e.d,e.m);}}
