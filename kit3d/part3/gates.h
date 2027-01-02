static void gateS(const char*id,float t,float u){
 if(IS("zg1")){farT=900;ggA(V(0,0,-150),V(0,0,1),17.f);ggPre();hasM=1;stnd(&M,t);M.armor=.8f;M.spike=1.1f;M.glow=2;M.eye=1;M.hf=V(.05f,.45f,1);M.jaw=.25f;mtS(1.9f,V(-4.4f,0,2),3.25f);look(V(4.6f,1.4f,38-2*u),V(1.0f,92.0f,-110),1.42f,0);sun(V(0,66,-112),20,V(.30f,.60f,-.80f));}
 if(IS("zg2")){farT=700;ggA(V(0,0,-60),V(0,0,1),14.5f);ggPre();GG.gap=.55f;look(V(-12+4*u,92,2),V(1.0f,119.5f,-52),2.15f,.03f);sun(V(-4,84,-28),5.2f,V(.55f,.60f,-.70f));}
 if(IS("zg3")){farT=700;ggA(V(0,0,-60),V(0,0,1),14.5f);ggPre();GG.gap=.55f;GG.mouth=t;look(V(-5+2*u,110,-14),V(0.0f,122.0f,-50),2.5f,.05f);sun(V(-3.5f,99,-31),2.3f,V(.55f,.60f,-.70f));}
 if(IS("zs1")){nSY=0;rot=0;env=0;farT=60;D.on=Q.on=0;nK=0;nGP=nCP=0;Shy*S=shyAdd(V(0,.55f,0),V(.22f,.02f,1),V(-.15f,1,0),1,.78f,0,0);S->gy=.0f;bodH(S,V(.05f,-.05f,1),V(.04f,1,0));look(V(.1f,-.35f,13),V(.1f,-.35f,0),6.6f,0);keyP=V(-3.6f,5.5f,6.0f);keyI=2.4f;keySpot=0;rimD=V(.75f,.75f,-.55f);}
}
