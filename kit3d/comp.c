#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef unsigned char u8;
static float L[256];static u8 TM[8193];static int init=0;
static void ini(void){for(int i=0;i<256;i++)L[i]=powf(i/255.f,2.2f);for(int i=0;i<=8192;i++){float s=i/8192.f*8.f;s=(s*(2.51f*s+.03f))/(s*(2.43f*s+.59f)+.14f);if(s<0)s=0;if(s>1)s=1;TM[i]=(u8)(powf(s,1/2.2f)*255.f+.5f);}init=1;}
// layers hold the light in gamma 2.2; add/over are screen-space at half size
void comp(const u8*k,const u8*r,const u8*f,const u8*e,const u8*m,int w,int h,const float*M,const float*c,float fk,const float*fc,float expo,const u8*add,int aw,int ah,float sat,float vig,int seed,float gr,u8*out,int W,int H){if(!init)ini();
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float sx=M[0]*x+M[1]*y+M[2],sy=M[3]*x+M[4]*y+M[5];if(sx<0)sx=0;if(sy<0)sy=0;if(sx>w-1.01f)sx=w-1.01f;if(sy>h-1.01f)sy=h-1.01f;int ix=sx,iy=sy;float fx=sx-ix,fy=sy-iy;int i=(iy*w+ix)*3,j=i+w*3;float a=(1-fx)*(1-fy),b=fx*(1-fy),g=(1-fx)*fy,d=fx*fy;float z=(m[i]*a+m[i+3]*b+m[j]*g+m[j+3]*d)/255.f;float hz=1-expf(-fk*z*z*40.f);
  float o[3];for(int q=0;q<3;q++){
#define S(p) (L[p[i+q]]*a+L[p[i+3+q]]*b+L[p[j+q]]*g+L[p[j+3+q]]*d)
   float v=S(k)*c[q]+S(r)*c[3+q]+S(f)*c[6+q]+S(e)*c[9+q];v=v*(1-hz)+fc[q]*hz;o[q]=v;}
  if(add){float ax=(x+.5f)*aw/W-.5f,ay=(y+.5f)*ah/H-.5f;if(ax<0)ax=0;if(ay<0)ay=0;int jx=ax,jy=ay;if(jx>aw-2)jx=aw-2;if(jy>ah-2)jy=ah-2;float gx=ax-jx,gy=ay-jy;const u8*p=add+(jy*aw+jx)*3;for(int q=0;q<3;q++){float v=(L[p[q]]*(1-gx)+L[p[q+3]]*gx)*(1-gy)+(L[p[aw*3+q]]*(1-gx)+L[p[aw*3+q+3]]*gx)*gy;o[q]+=v*1.6f;}}
  float dx=(x-W*.5f)/(W*.5f),dy=(y-H*.47f)/(H*.5f),rr=dx*dx*.55f+dy*dy*.75f;float vg=1-vig*rr/(1+.35f*rr);if(vg<0)vg=0;float lu=o[0]*.11f+o[1]*.59f+o[2]*.30f;unsigned hh=(x*73856093u)^(y*19349663u)^(seed*83492791u);hh=(hh^(hh>>13))*1274126177u;float n=((hh>>16&255)/255.f-.5f)*gr;
  u8*t=out+(y*W+x)*3;for(int q=0;q<3;q++){float v=(lu+(o[q]-lu)*sat)*vg*expo;if(v<0)v=0;int id=v*1024.f;if(id>8192)id=8192;float u=TM[id]+n*(.35f+.65f*(1-TM[id]/255.f));t[q]=u<0?0:u>255?255:(u8)u;}}}
