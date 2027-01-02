static struct{int on;v3 p;m3 F;float s,jaw,eye;}KG;static float KCR=1;
// Walter the rabbit, the King's skin.  materials 200+
enum{X_FUR=200,X_DARK,X_RNOSE,X_REYE,X_RMOUTH,X_KING,X_HIDE,X_GLOWR,X_EARIN,X_BEAM};
typedef struct{int on;v3 p;m3 F;float s,mo,hp,hy,blood,ear,crouch,tw;}Rab;static Rab RB;
static void rabA(v3 p,v3 f,float s){memset(&RB,0,sizeof RB);RB.on=1;RB.p=p;RB.F=frameFU(nrm(f),V(0,1,0));RB.s=s;}
static float hdK=.95f;static v3 rHL(v3 q){v3 k=sub(q,V(.40f-.02f*RB.crouch,.98f-.30f*RB.crouch,0));float c=cosf(RB.hy),s=sinf(RB.hy);k=V(c*k.x-s*k.z,k.y,s*k.x+c*k.z);c=cosf(RB.hp);s=sinf(RB.hp);return V(c*k.x+s*k.y,-s*k.x+c*k.y,k.z);}
static float earD(v3 a,float*in){float L=RB.ear;v3 o=V(-.10f,.17f,.085f);v3 ax=nrm(V(-.26f-.5f*L,.96f-.25f*L,.20f+.10f*L));v3 fr=nrm(sub(V(.80f,.1f,.55f),mul(ax,dot(ax,V(.80f,.1f,.55f)))));v3 sd=cross(ax,fr);v3 r=sub(a,o);float u=dot(r,ax),v=dot(r,sd),w=dot(r,fr);w+=.9f*v*v;float d=elli(V(u,v,w),V(.37f,0,0),V(.42f,.125f,.046f));float ca=elli(V(u,v,w),V(.40f,0,.060f),V(.33f,.080f,.052f));*in=ca;return smax(d,-ca,.014f);}
static float furS(v3 q,float*cl){v3 w=V(q.x+.45f*q.y+.06f*sinf(q.z*9),q.y*.9f-.25f*q.x,q.z*(1+.25f*q.y));float a=vnoise(V(w.x*104,w.y*13.f,w.z*104)),b=vnoise(V(w.x*44+3,w.y*8.f,w.z*44)),c=vnoise(V(w.x*17+1,w.y*6.f,w.z*17));*cl=c;return .46f*a+.34f*b+.20f*c;}
static void rabD(v3 p,hit*h){v3 q=mul(toL(RB.F,sub(p,RB.p)),1/RB.s);float bd=len(sub(q,V(-.15f,.80f,0)))-1.30f;if(bd>.25f){uniB(h,bd*RB.s,X_FUR);return;}hit g={1e9f,0};v3 a=V(q.x,q.y,fabsf(q.z));float cr=RB.crouch;
 float fz=.010f*(vnoise(V(q.x*9,q.y*7,q.z*9))-.5f);
 float d=elli(q,V(-.36f,.47f,0),V(.60f,.50f,.45f));d=smin(d,elli(q,V(.10f,.52f-.10f*cr,0),V(.36f,.46f,.33f)),.22f);d=smin(d,elli(a,V(-.34f,.34f,.29f),V(.38f,.35f,.20f)),.10f);d=smin(d,cone2(q,V(.12f,.66f-.1f*cr,0),V(.32f-.02f*cr,.93f-.30f*cr,0),.29f,.20f),.16f);
 {float pw=.12f*sinf(RB.tw);d=smin(d,cone2(a,V(.24f,.36f,.14f),V(.36f,.07f+(q.z>0?fmaxf(pw,0):fmaxf(-pw,0)),.14f),.115f,.078f),.08f);d=smin(d,elli(a,V(.45f,.055f+(q.z>0?fmaxf(pw,0):fmaxf(-pw,0)),.14f),V(.13f,.060f,.082f)),.05f);}
 d=smin(d,elli(a,V(.02f,.065f,.31f),V(.34f,.075f,.10f)),.06f);d=smin(d,sph(q,V(-.98f,.48f,0),.15f),.05f);
 v3 k=rHL(q);v3 b=V(k.x,k.y,fabsf(k.z));float mo=RB.mo;
 float e=elli(k,V(-.02f,.02f,0),V(.335f,.265f,.235f));e=smin(e,elli(k,V(.235f,-.045f+.02f*mo,0),V(.175f,.145f,.150f)),.10f);e=smin(e,elli(b,V(.04f,-.06f,.125f),V(.20f,.17f,.125f)),.09f);e=smin(e,elli(b,V(.335f,-.070f+.035f*mo,.055f),V(.085f,.070f,.068f)),.035f);
 // jaw drops
 {v3 j=sub(k,V(.05f,-.10f,0));float an=1.05f*mo;float c=cosf(an),s=sinf(an);j=V(c*j.x-s*j.y,s*j.x+c*j.y,j.z);float jw=elli(j,V(.15f,-.055f,0),V(.19f,.070f,.105f+.03f*mo));e=smin(e,jw,.045f+.05f*mo);}
 if(mo>.02f){float hl=elli(k,V(.31f-.05f*mo,-.155f-.115f*mo,0),V(.20f+.05f*mo,.012f+.170f*mo,.050f+.085f*mo));e=smax(e,-hl,.018f);float md=elli(k,V(.17f,-.16f-.12f*mo,0),V(.20f,.03f+.19f*mo,.07f+.085f*mo));uni(&g,smax(elli(k,V(.10f,-.16f-.12f*mo,0),V(.20f,.03f+.20f*mo,.08f+.090f*mo)),-elli(k,V(.33f-.05f*mo,-.155f-.115f*mo,0),V(.20f+.05f*mo,.011f+.165f*mo,.048f+.083f*mo)),.01f)*.8f,X_RMOUTH);
  // the two long front teeth
  for(int s=-1;s<=1;s+=2)uni(&g,box(k,V(.345f,-.150f+.02f*mo-.030f,.022f*s),V(.012f,.050f,.019f),.008f),M_TOOTH);}
 else{float ln=elli(b,V(.395f,-.135f,.030f),V(.05f,.010f,.055f));e=smax(e,-ln,.010f);}
 d=smin(d,e,.10f);if(mo>.02f)d=smax(d,-elli(k,V(.31f-.05f*mo,-.155f-.115f*mo,0),V(.22f+.05f*mo,.012f+.170f*mo,.050f+.085f*mo)),.018f);float in;float er=earD(b,&in);if(er>0)er*=.42f;d=smin(d+fz,er,.030f);
 uni(&g,d*.80f,X_FUR);
 uni(&g,elli(b,V(.415f,.010f+.03f*mo,.016f),V(.022f,.024f,.030f)),X_RNOSE);
 uni(&g,sph(b,V(.140f,.066f,.186f),.078f),X_REYE);
 uni(h,g.d*RB.s,g.m);}

static void kingD(v3 p,hit*h){v3 q=mul(toL(KG.F,sub(p,KG.p)),1/KG.s);float bd=len(sub(q,V(0,.25f,0)))-2.9f;if(bd>.4f){uniB(h,bd*KG.s,X_KING);return;}hit g={1e9f,0};v3 a=V(q.x,q.y,fabsf(q.z));
 float d=elli(q,V(-.10f,.38f,0),V(.86f,.92f,.74f));float jy=-.62f-.30f*KG.jaw;d=smin(d,elli(q,V(.30f,-.30f,0),V(.52f,.62f,.46f)),.30f);d=smin(d,elli(q,V(.36f,jy-.34f,0),V(.40f,.46f,.25f)),.14f);
 d=smin(d,cone2(a,V(.86f,.36f,.07f),V(.56f,.66f,.66f),.15f,.09f),.12f);d=smin(d,cone2(a,V(.72f,-.10f,.26f),V(.22f,.06f,.74f),.12f,.10f),.12f);d=smin(d,cone2(q,V(.84f,.34f,0),V(.92f,-.20f,0),.09f,.07f),.10f);
 d=smax(d,-elli(a,V(.84f,.20f,.33f),V(.34f,.17f,.21f)),.05f);d=smax(d,-elli(a,V(.74f,.76f,.26f),V(.26f,.075f,.12f)),.04f);d=smax(d,-elli(a,V(.58f,-.20f,.55f),V(.22f,.07f,.11f)),.04f);d=smax(d,-elli(a,V(.96f,-.24f,.055f),V(.14f,.13f,.032f)),.03f);d=smax(d,-elli(a,V(.50f,-.46f,.56f),V(.34f,.30f,.17f)),.14f);
 {float hl=elli(q,V(.78f,-.66f-.14f*KG.jaw,0),V(.34f,.10f+.24f*KG.jaw,.29f));d=smax(d,-hl,.04f);for(int i=0;i<7;i++){float z=(i-3)*.088f;float x=.80f-.9f*z*z;float L=.15f+.07f*h1(i,4,1);uni(&g,cone2(q,V(x,-.57f,z),V(x+.02f,-.57f-L,z),.040f,.006f),M_TOOTH);uni(&g,cone2(q,V(x-.03f,-.76f-.38f*KG.jaw,z+.03f),V(x,-.76f-.38f*KG.jaw+L,z+.03f),.038f,.006f),M_TOOTH);}}
 // a crown that grew out of the skull
 {static const float C[5][6]={{.45f,1.12f,.0f,.50f,2.35f,.0f},{.30f,1.10f,.34f,.45f,2.15f,.62f},{.0f,1.0f,.60f,-.05f,2.20f,1.25f},{-.30f,.70f,.72f,-.30f,1.60f,1.75f},{-.25f,.25f,.74f,.10f,.10f,1.75f}};for(int i=0;i<5;i++){v3 A=V(C[i][0],C[i][1]-.15f,C[i][2]),B_=V(C[i][3],C[i][4],C[i][5]),md=add(mix3(A,B_,.5f),V(.10f,-.10f,.12f*(i>1)));float c=smin(cone2(a,A,md,.15f,.09f),cone2(a,md,B_,.09f,.008f),.03f);d=smin(d,c,.06f);}}
 uni(&g,d*.85f,X_KING);float e=KG.eye;if(e>.03f){v3 b1=V(a.x,a.y-.34f*(a.z-.33f),a.z),b2=V(a.x,a.y-.30f*(a.z-.26f),a.z),b3=V(a.x,a.y-.45f*(a.z-.53f),a.z);uni(&g,elli(b1,V(.69f,.185f,.33f),V(.10f,.055f*e,.135f)),X_GLOWR);uni(&g,elli(b2,V(.64f,.755f,.26f),V(.07f,.024f*e,.085f)),X_GLOWR);uni(&g,elli(b3,V(.50f,-.20f,.55f),V(.06f,.022f*e,.075f)),X_GLOWR);}
 uni(&g,cone2(q,V(-.2f,-.5f,0),V(-2.6f,-1.6f,0),.55f,.9f),X_KING);uni(h,g.d*KG.s,g.m);}
static float kilRel(v3 p,int m){
 if(m==X_FUR){v3 q=mul(toL(RB.F,sub(p,RB.p)),1/RB.s);float c_;return RB.s*(.0035f*furS(q,&c_));;}
 if(m==X_KING){float id;v3 w=add(mul(p,.17f),mul(V(fbm(mul(p,.2f)),fbm(add(mul(p,.2f),V(5,1,2))),fbm(add(mul(p,.2f),V(1,7,3)))),.8f));float e=voro(w,&id);float i2;float e2=voro(mul(w,3.1f),&i2);return .9f*sst(0,.16f,e)*(.6f+.5f*id)+.22f*sst(0,.2f,e2)+.5f*fbm(mul(p,.35f));}
 if(m==X_BEAM)return .06f*fbm(mul(p,1.6f));if(m==X_HIDE){float id;float e=voro(mul(p,hdK),&id);return (.13f*sst(0,.18f,e)+.12f*fbm(mul(p,hdK*.7f)))/hdK;}
 return 0;}
static v3 kilAlb(v3 p,int m,float*sp,float*sh,float*sss,v3*em){*sp=.1f;*sh=14;*sss=0;*em=V(0,0,0);v3 q=mul(toL(RB.F,sub(p,RB.p)),1/RB.s);
 switch(m){
 case X_FUR:{v3 k=rHL(q);v3 b=V(k.x,k.y,fabsf(k.z));float n=vnoise(V(q.x*60,q.y*22,q.z*60)),n2=fbm(mul(q,5));float cl,st=furS(q,&cl);float sh3=.74f+.36f*sst(.25f,.68f,st);v3 w=mul(mix3(V(.37f,.355f,.33f),V(.25f,.232f,.21f),n2),sh3);v3 dk=mul(V(.012f,.011f,.012f),.4f+1.4f*st);
  float j=.035f*(n2-.47f)*3+.012f*(n-.5f);float bl=0;float in;float ed=earD(b,&in);bl=fmaxf(bl,sst(.03f,-.01f,ed-.01f)*sst(.20f,.27f,b.y+j));
  bl=fmaxf(bl,sst(.0f,-.02f,elli(b,V(.13f,.065f,.19f),V(.115f,.105f,.10f))+j));bl=fmaxf(bl,sst(.0f,-.03f,elli(b,V(.40f,-.02f,.05f),V(.10f,.075f,.075f))+j));
  v3 a=V(q.x,q.y,fabsf(q.z));bl=fmaxf(bl,sst(.0f,-.05f,elli(a,V(-.52f,.66f,.34f),V(.24f,.20f,.22f))+2*j));bl=fmaxf(bl,sst(0,-.04f,elli(q,V(-.15f,.98f,0),V(.55f,.14f,.07f))+j));
  v3 c=mix3(w,dk,bl);if(in<.045f&&ed<.06f)c=mix3(c,mul(V(.20f,.085f,.078f),.75f+.4f*n),.92f*sst(.045f,.022f,in));
  if(RB.blood>0){float r=len(V((k.x-.36f)*.9f,(k.y+.16f)*1.1f,k.z));float n3=fbm(mul(k,15));float f=sst(.17f,.07f,r+.16f*(n3-.47f)*2)*RB.blood*.85f;float dr=sst(.07f,.02f,fabsf(fmodf(fabsf(q.z*9+2.5f*n2+20),1.f)-.5f)*.5f)*sst(.30f,.12f,fabsf(q.z))*sst(.30f,.62f,q.y)*sst(.86f,.74f,q.y)*(q.x>.25f)*RB.blood;(void)dr;c=mix3(c,mul(V(.060f,.0045f,.004f),.6f+.8f*n),f);*sp+=.35f*f;*sh+=20*f;}
  *sss=.35f*(1-bl);return c;}
 case X_BEAM:{float n3=fbm(mul(p,.9f));v3 c=mix3(V(.085f,.090f,.098f),V(.16f,.165f,.175f),n3);c=mix3(c,V(.13f,.055f,.028f),sst(.52f,.62f,fbm(add(mul(p,.55f),V(3,1,2)))));*sp=1.1f;*sh=36;return c;}
 case X_RNOSE:*sp=.8f;*sh=40;return V(.16f,.055f,.055f);
 case X_REYE:*sp=5;*sh=260;{return V(.006f,.004f,.004f);}
 case X_RMOUTH:*sp=.5f;*sh=40;return V(.012f,.001f,.001f);
 case X_KING:{float id;v3 w=add(mul(p,.17f),mul(V(fbm(mul(p,.2f)),fbm(add(mul(p,.2f),V(5,1,2))),fbm(add(mul(p,.2f),V(1,7,3)))),.8f));float e=voro(w,&id);v3 c=mix3(V(.040f,.010f,.010f),V(.11f,.018f,.014f),fbm(mul(p,.5f)));*sp=.8f;*sh=34;*em=mul(V(1.6f,.13f,.03f),sst(.055f,.0f,e)*.9f*KCR*sst(.35f,.60f,fbm(add(mul(p,.09f),V(3,1,2)))));return mul(c,.5f+.7f*id);}
 case X_HIDE:{float id;float e=voro(mul(p,hdK),&id);*sp=.9f;*sh=40;return mul(mix3(V(.030f,.031f,.032f),V(.075f,.072f,.066f),id),.2f+.8f*sst(0,.15f,e));}
 case X_GLOWR:{v3 g=mul(toL(KG.F,sub(p,KG.p)),1/KG.s);float z=fabsf(g.z);float sl=g.y>.5f||g.y<-.05f?1:sst(.010f,.030f,fabsf(z-.335f));*em=mul(V(3.4f,.62f,.10f),.03f+.97f*sl);}return V(.02f,0,0);}
 return V(.2f,.2f,.2f);}

// ---- hair: every one grows from a fixed spot on him, so it does not crawl when he moves
typedef struct{float z;v3 a,b,c;float w,g;int i;}Hr;static int hrC(const void*a,const void*b){float x=((const Hr*)a)->z,y=((const Hr*)b)->z;return x<y?1:x>y?-1:0;}
static float rabSm(v3 q){hit g={1e9f,0};rabD(add(RB.p,toW(RB.F,mul(q,RB.s))),&g);return g.m==X_FUR||g.b?g.d/RB.s:9.f;}
