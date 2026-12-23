#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{float x,y,z;}v3;
#define V(a,b,c) ((v3){(a),(b),(c)})
static inline v3 add(v3 a,v3 b){return V(a.x+b.x,a.y+b.y,a.z+b.z);} static inline v3 sub(v3 a,v3 b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline v3 mul(v3 a,float s){return V(a.x*s,a.y*s,a.z*s);} static inline v3 had(v3 a,v3 b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(v3 a,v3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline v3 cross(v3 a,v3 b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float len(v3 a){return sqrtf(dot(a,a));} static inline v3 nrm(v3 a){return mul(a,1.f/(len(a)+1e-9f));}
static inline v3 mix3(v3 a,v3 b,float t){return add(mul(a,1-t),mul(b,t));}
static inline float mixf(float a,float b,float t){return a+(b-a)*t;} static inline float clampf(float v,float a,float b){return v<a?a:v>b?b:v;}
static inline float sst(float a,float b,float x){float t=clampf((x-a)/(b-a),0,1);return t*t*(3-2*t);}
static inline float smin(float a,float b,float k){float h=clampf(.5f+.5f*(b-a)/k,0,1);return mixf(b,a,h)-k*h*(1-h);}
static inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
typedef struct{v3 a,b,c;}m3; // rows = local axes in world
static inline v3 toL(m3 m,v3 p){return V(dot(m.a,p),dot(m.b,p),dot(m.c,p));}
static inline v3 toW(m3 m,v3 p){return add(add(mul(m.a,p.x),mul(m.b,p.y)),mul(m.c,p.z));}
static m3 frameFU(v3 f,v3 u){m3 m;m.a=nrm(f);m.c=nrm(cross(m.a,u));m.b=cross(m.c,m.a);return m;} // a=fwd b=up c=side
static inline float sph(v3 p,v3 c,float r){return len(sub(p,c))-r;}
static inline float elli(v3 p,v3 c,v3 r){v3 q=sub(p,c);float k0=len(V(q.x/r.x,q.y/r.y,q.z/r.z)),k1=len(V(q.x/(r.x*r.x),q.y/(r.y*r.y),q.z/(r.z*r.z)));return k0*(k0-1.f)/(k1+1e-6f);}
static inline float cone2(v3 p,v3 a,v3 b,float r1,float r2){v3 pa=sub(p,a),ba=sub(b,a);float h=clampf(dot(pa,ba)/(dot(ba,ba)+1e-9f),0,1);return len(sub(pa,mul(ba,h)))-mixf(r1,r2,h);}
static inline float box(v3 p,v3 c,v3 b,float r){v3 q=sub(p,c);q=V(fabsf(q.x)-b.x+r,fabsf(q.y)-b.y+r,fabsf(q.z)-b.z+r);v3 m=V(fmaxf(q.x,0),fmaxf(q.y,0),fmaxf(q.z,0));return len(m)+fminf(fmaxf(q.x,fmaxf(q.y,q.z)),0)-r;}
static inline unsigned hsh(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static inline float h1(int x,int y,int z){return (hsh(x,y,z)&0xffff)/65535.f;}
static float vnoise(v3 p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float fx=p.x-x,fy=p.y-y,fz=p.z-z;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);
 #define L3(a,b,t) ((a)+((b)-(a))*(t))
 return L3(L3(L3(h1(x,y,z),h1(x+1,y,z),fx),L3(h1(x,y+1,z),h1(x+1,y+1,z),fx),fy),L3(L3(h1(x,y,z+1),h1(x+1,y,z+1),fx),L3(h1(x,y+1,z+1),h1(x+1,y+1,z+1),fx),fy),fz);}
static float fbm(v3 p){return .5f*vnoise(p)+.27f*vnoise(mul(p,2.1f))+.14f*vnoise(mul(p,4.3f))+.08f*vnoise(mul(p,8.7f));}
static float voro(v3 p,float*id){int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);float f1=9,f2=9;unsigned best=0;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)for(int k=-1;k<=1;k++){unsigned h=hsh(X+i,Y+j,Z+k);float dx=X+i+(h&1023)/1023.f-p.x,dy=Y+j+((h>>10)&1023)/1023.f-p.y,dz=Z+k+((h>>20)&1023)/1023.f-p.z,d=dx*dx+dy*dy+dz*dz;if(d<f1){f2=f1;f1=d;best=h;}else if(d<f2)f2=d;}*id=(best&0xfff)/4095.f;return sqrtf(f2)-sqrtf(f1);}
enum{M_SKIN=1,M_BONE,M_FLESH,M_EYE,M_BABY,M_CLOTH,M_METAL,M_BED,M_WALL,M_FLOOR,M_HAIR,M_VISOR,M_BLACK,M_COAT,M_GUN,M_BEYE,M_BMOUTH,M_PLATE,M_MASK,M_LENS,M_MSKIN,M_TOOTH};
typedef struct{float d;int m;}hit;
static inline void uni(hit*h,float d,int m){if(d<h->d){h->d=d;h->m=m;}}
