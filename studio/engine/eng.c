// Small software 3D renderer: visibility buffer, 4x MSAA, shadow map, SSAO, textures.
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct{float*v;int nv;int*t;int nt;}Mesh;
typedef struct{int n;int w[12],h[12];uint8_t*p[12];}Tex;
typedef struct{int mesh,tex;float m[12];float col[3];float emis,spec;}Inst;
static Mesh M[4000];static int nM=0;static Tex T[2000];static int nT=0;
int add_mesh(const float*v,int nv,const int*t,int nt){Mesh*m=&M[nM];m->nv=nv;m->nt=nt;m->v=malloc(nv*32);memcpy(m->v,v,nv*32);m->t=malloc(nt*12);memcpy(m->t,t,nt*12);return nM++;}
int add_tex(const uint8_t*p,int w,int h){Tex*t=&T[nT];t->n=0;uint8_t*c=malloc(w*h*3);memcpy(c,p,w*h*3);
 while(1){t->w[t->n]=w;t->h[t->n]=h;t->p[t->n]=c;t->n++;if(t->n>=11||w<4||h<4)break;int W=w/2,H=h/2;uint8_t*d=malloc(W*H*3);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int k=0;k<3;k++)d[(y*W+x)*3+k]=(c[(2*y*w+2*x)*3+k]+c[(2*y*w+2*x+1)*3+k]+c[((2*y+1)*w+2*x)*3+k]+c[((2*y+1)*w+2*x+1)*3+k]+2)/4;c=d;w=W;h=H;}
 return nT++;}
typedef struct{float p[3],n[3],u,v;float c[3];}V; // world, view
typedef struct{float P[3][3],N[3][3],uv[3][2];float iz[3],sx[3],sy[3];float gn[3];int inst;float lod;}Tri;
static Tri*TR=0;static int cT=0,nTr=0;
#define SM 2048
static float *Z=0,*SZ=0,*AO=0,*AO2=0,*HD=0;static int*ID=0;static int gW=0,gH=0;
static inline void tri_raster(float*z,int*id,int W,int H,const float*x,const float*y,const float*iz,int i){
 float a=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);if(fabsf(a)<1e-9f)return;
 float mnx=fminf(x[0],fminf(x[1],x[2])),mxx=fmaxf(x[0],fmaxf(x[1],x[2])),mny=fminf(y[0],fminf(y[1],y[2])),mxy=fmaxf(y[0],fmaxf(y[1],y[2]));
 if(mxx<0||mxy<0||mnx>=W||mny>=H)return;
 int x0=mnx<0?0:(int)mnx,x1=mxx>=W-1?W-1:(int)mxx,y0=mny<0?0:(int)mny,y1=mxy>=H-1?H-1:(int)mxy;
 double ia=1.0/a;
 double A1=(y[2]-y[0])*ia,B1=-(x[2]-x[0])*ia,A2=-(y[1]-y[0])*ia,B2=(x[1]-x[0])*ia;
 for(int yy=y0;yy<=y1;yy++){double py=yy+.5-y[0];
  double w1c=B1*py-A1*x[0],w2c=B2*py-A2*x[0];
  // solve x range for w1>=0,w2>=0,w1+w2<=1
  double lo=x0+.5,hi=x1+.5;double AA[3]={A1,A2,-(A1+A2)},CC[3]={w1c,w2c,1-(w1c+w2c)};int ok=1;
  for(int k=0;k<3;k++){if(AA[k]>1e-14){double t=-CC[k]/AA[k];if(t>lo)lo=t;}else if(AA[k]<-1e-14){double t=-CC[k]/AA[k];if(t<hi)hi=t;}else if(CC[k]<0){ok=0;break;}}
  if(!ok||lo>hi)continue;int a0=(int)ceil(lo-.5),a1=(int)floor(hi-.5);if(a0<x0)a0=x0;if(a1>x1)a1=x1;if(a0>a1)continue;
  double g=(iz[1]-iz[0])*A1+(iz[2]-iz[0])*A2;double q=iz[0]+(iz[1]-iz[0])*(w1c+A1*(a0+.5))+(iz[2]-iz[0])*(w2c+A2*(a0+.5));
  float*zr=z+(size_t)yy*W;int*ir=id?id+(size_t)yy*W:0;
  for(int xx=a0;xx<=a1;xx++,q+=g)if((float)q>zr[xx]){zr[xx]=(float)q;if(ir)ir[xx]=i;}
 }}
static inline void nrm(float*a){float l=1/sqrtf(a[0]*a[0]+a[1]*a[1]+a[2]*a[2]+1e-20f);a[0]*=l;a[1]*=l;a[2]*=l;}
#define DOT(a,b) ((a)[0]*(b)[0]+(a)[1]*(b)[1]+(a)[2]*(b)[2])
static void cross(const float*a,const float*b,float*o){o[0]=a[1]*b[2]-a[2]*b[1];o[1]=a[2]*b[0]-a[0]*b[2];o[2]=a[0]*b[1]-a[1]*b[0];}
static void texs(const Tex*t,float u,float v,float lod,float*o){int l=(int)(lod+.5f);if(l<0)l=0;if(l>=t->n)l=t->n-1;int w=t->w[l],h=t->h[l];
 u=u*w-.5f;v=v*h-.5f;if(u<0)u=0;if(v<0)v=0;if(u>w-1.001f)u=w-1.001f;if(v>h-1.001f)v=h-1.001f;int x=(int)u,y=(int)v;float a=u-x,b=v-y;const uint8_t*p=t->p[l]+(y*w+x)*3;int dx=x<w-1?3:0,dy=y<h-1?w*3:0;
 for(int k=0;k<3;k++)o[k]=((p[k]*(1-a)+p[k+dx]*a)*(1-b)+(p[k+dy]*(1-a)+p[k+dx+dy]*a)*b)/255.f;}
static inline float tm(float x){ // filmic shoulder, keeps colours bright
 if(x<0)x=0;return x<.6f?x:.6f+.4f*(1-expf(-(x-.6f)/.4f));}
/* P: 0-2 eye,3-5 target,6 focal(f/halfheight),7-9 sunDir(to sun),10-12 sunCol,13-15 skyAmb,16-18 groundAmb,19-21 skyTop,22-24 skyHor,25 fogDensity,26 shadowRadius,27-29 shadow centre,30 nLights, then 8 each: pos3 col3 radius pad; roll at 79*/
void render(const Inst*I,int n,const float*P,int W,int H,uint8_t*out){
 int SW=W*2,SH=H*2;if(gW!=W||gH!=H){free(Z);free(ID);free(AO);free(AO2);free(HD);Z=malloc((size_t)SW*SH*4);ID=malloc((size_t)SW*SH*4);AO=malloc(W*H);AO2=malloc(W*H);HD=malloc(W*H);gW=W;gH=H;}
 if(!SZ)SZ=malloc(SM*SM*4);
 memset(Z,0,(size_t)SW*SH*4);memset(ID,255,(size_t)SW*SH*4);for(int i=0;i<SM*SM;i++)SZ[i]=-1e9f;
 float f[3]={P[3]-P[0],P[4]-P[1],P[5]-P[2]};nrm(f);float up[3]={0,1,0},r[3],u[3];cross(f,up,r);nrm(r);cross(r,f,u);
 {float c=cosf(P[79]),s=sinf(P[79]),a[3];for(int k=0;k<3;k++){a[k]=r[k]*c+u[k]*s;u[k]=u[k]*c-r[k]*s;r[k]=a[k];}}
 float F=P[6]*SH*.5f;const float*L=P+7;float lr[3],lu[3],y0[3]={0,1,0};cross(y0,L,lr);nrm(lr);cross(L,lr,lu);
 float R=P[26],sc=SM/(2*R),cx=DOT(P+27,lr),cy=DOT(P+27,lu);
 nTr=0;static float*wp=0;static int cw=0;
 for(int i=0;i<n;i++){const Mesh*m=&M[I[i].mesh];const float*A=I[i].m;if(m->nv>cw){cw=m->nv*2;wp=realloc(wp,cw*36);}
  float c0[3]={A[5]*A[10]-A[6]*A[9],A[6]*A[8]-A[4]*A[10],A[4]*A[9]-A[5]*A[8]},c1[3]={A[2]*A[9]-A[1]*A[10],A[0]*A[10]-A[2]*A[8],A[1]*A[8]-A[0]*A[9]},c2[3]={A[1]*A[6]-A[2]*A[5],A[2]*A[4]-A[0]*A[6],A[0]*A[5]-A[1]*A[4]};
  for(int k=0;k<m->nv;k++){const float*v=m->v+k*8;float*o=wp+k*9;
   for(int j=0;j<3;j++)o[j]=A[j*4]*v[0]+A[j*4+1]*v[1]+A[j*4+2]*v[2]+A[j*4+3];
   o[3]=DOT(c0,v+3);o[4]=DOT(c1,v+3);o[5]=DOT(c2,v+3);nrm(o+3);
   float d[3]={o[0]-P[0],o[1]-P[1],o[2]-P[2]};o[6]=DOT(d,r);o[7]=DOT(d,u);o[8]=DOT(d,f);}
  for(int t=0;t<m->nt;t++){const int*q=m->t+t*3;const float*a[3]={wp+q[0]*9,wp+q[1]*9,wp+q[2]*9};
   if(I[i].emis<2){float x[3],y[3],z[3];for(int k=0;k<3;k++){x[k]=(DOT(a[k],lr)-cx)*sc+SM/2;y[k]=(DOT(a[k],lu)-cy)*sc+SM/2;z[k]=DOT(a[k],L)+1e4f;}
    // depth stored offset so larger = nearer the sun
    tri_raster(SZ,0,SM,SM,x,y,z,0);}
   float e1[3],e2[3],g[3];for(int k=0;k<3;k++){e1[k]=a[1][k]-a[0][k];e2[k]=a[2][k]-a[0][k];}cross(e1,e2,g);
   float d[3]={P[0]-a[0][0],P[1]-a[0][1],P[2]-a[0][2]};if(DOT(g,d)<=0)continue;nrm(g);
   const float nr=.12f;int in=(a[0][8]>nr)+(a[1][8]>nr)+(a[2][8]>nr);if(!in)continue;
   float pl[4][11];int np=0;const float*uv[3]={m->v+q[0]*8+6,m->v+q[1]*8+6,m->v+q[2]*8+6};
   for(int k=0;k<3;k++){int k2=(k+1)%3;float da=a[k][8]-nr,db=a[k2][8]-nr;
    if(da>0){memcpy(pl[np],a[k],36);pl[np][9]=uv[k][0];pl[np][10]=uv[k][1];np++;}
    if((da>0)!=(db>0)){float s=da/(da-db);for(int j=0;j<9;j++)pl[np][j]=a[k][j]+(a[k2][j]-a[k][j])*s;pl[np][9]=uv[k][0]+(uv[k2][0]-uv[k][0])*s;pl[np][10]=uv[k][1]+(uv[k2][1]-uv[k][1])*s;np++;}}
   for(int k=1;k+1<np;k++){if(nTr>=cT){cT=cT?cT*2:200000;TR=realloc(TR,(size_t)cT*sizeof(Tri));}Tri*tr=&TR[nTr];int ii[3]={0,k,k+1};
    for(int j=0;j<3;j++){float*p=pl[ii[j]];memcpy(tr->P[j],p,12);memcpy(tr->N[j],p+3,12);tr->uv[j][0]=p[9];tr->uv[j][1]=p[10];float iz=1/p[8];tr->iz[j]=iz;tr->sx[j]=SW*.5f+p[6]*iz*F;tr->sy[j]=SH*.5f-p[7]*iz*F;}
    memcpy(tr->gn,g,12);tr->inst=i;
    if(I[i].tex>=0){Tex*tx=&T[I[i].tex];float ua=fabsf((tr->uv[1][0]-tr->uv[0][0])*(tr->uv[2][1]-tr->uv[0][1])-(tr->uv[2][0]-tr->uv[0][0])*(tr->uv[1][1]-tr->uv[0][1]))*tx->w[0]*tx->h[0];
     float sa=fabsf((tr->sx[1]-tr->sx[0])*(tr->sy[2]-tr->sy[0])-(tr->sx[2]-tr->sx[0])*(tr->sy[1]-tr->sy[0]))*.25f;tr->lod=.5f*log2f((ua+1e-6f)/(sa+1e-6f))-.35f;}
    tri_raster(Z,ID,SW,SH,tr->sx,tr->sy,tr->iz,nTr);nTr++;}
  }}
 // ambient occlusion at half size
 int hw=W/2,hh=H/2;float Fh=F/4;
 for(int y=0;y<hh;y++)for(int x=0;x<hw;x++)HD[y*hw+x]=Z[(size_t)(y*4+1)*SW+x*4+1];
 static float ks[12][3];static int init=0;if(!init){init=1;srand(5);for(int i=0;i<12;i++){float a=i*2.39996f,z=.15f+.85f*(i+.5f)/12,q=sqrtf(1-z*z),s=.25f+.75f*((i*5)%12)/12.f;ks[i][0]=cosf(a)*q*s;ks[i][1]=sinf(a)*q*s;ks[i][2]=z*s;}}
 for(int y=0;y<hh;y++)for(int x=0;x<hw;x++){int id=ID[(size_t)(y*4+1)*SW+x*4+1];if(id<0){AO[y*hw+x]=1;continue;}
  float iz=HD[y*hw+x],z=1/iz,vx=(x+.375f-hw*.5f)*z/Fh,vy=-(y+.375f-hh*.5f)*z/Fh;const float*g=TR[id].gn;float N[3]={DOT(g,r),DOT(g,u),DOT(g,f)};
  float ang=((x&3)*4+(y&3)*7)%16*.3927f,ca=cosf(ang),sa=sinf(ang);float a[3]={ca,sa,.13f};float d=DOT(a,N);for(int k=0;k<3;k++)a[k]-=N[k]*d;nrm(a);float b[3];cross(N,a,b);
  float rad=.75f,oc=0;for(int s=0;s<12;s++){float q[3];for(int k=0;k<3;k++)q[k]=(a[k]*ks[s][0]+b[k]*ks[s][1]+N[k]*ks[s][2])*rad+N[k]*.03f;
   float pz=z+q[2];if(pz<.1f)continue;int px=(int)((vx+q[0])/pz*Fh+hw*.5f),py=(int)(hh*.5f-(vy+q[1])/pz*Fh);if(px<0||py<0||px>=hw||py>=hh)continue;float si=HD[py*hw+px];if(si<=0)continue;float sz=1/si;float df=pz-sz;if(df>.07f+z*.003f&&df<rad*1.6f)oc+=1;}
  AO[y*hw+x]=1-oc/12;}
 for(int y=0;y<hh;y++)for(int x=0;x<hw;x++){float z=HD[y*hw+x],s=0,w=0;for(int j=-2;j<2;j++)for(int i=-2;i<2;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=hw||Y>=hh)continue;float q=HD[Y*hw+X];if(fabsf(q-z)<z*.04f){s+=AO[Y*hw+X];w+=1;}}AO2[y*hw+x]=w>0?s/w:AO[y*hw+x];}
 int nl=(int)P[30];
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int s[4]={ID[(size_t)(2*y)*SW+2*x],ID[(size_t)(2*y)*SW+2*x+1],ID[(size_t)(2*y+1)*SW+2*x],ID[(size_t)(2*y+1)*SW+2*x+1]};float acc[3]={0,0,0};int done=0;
  float ao;{int ax=x/2,ay=y/2;if(ax>=hw)ax=hw-1;if(ay>=hh)ay=hh-1;ao=AO2[ay*hw+ax];}
  for(int k=0;k<4;k++){if(done>>k&1)continue;float px=0,py=0;int c=0;for(int j=k;j<4;j++)if(s[j]==s[k]){done|=1<<j;px+=2*x+(j&1)+.5f;py+=2*y+(j>>1)+.5f;c++;}px/=c;py/=c;float col[3];
   if(s[k]<0){float dy=-(py-SH*.5f)/F,dx=(px-SW*.5f)/F;float d[3]={f[0]+r[0]*dx+u[0]*dy,f[1]+r[1]*dx+u[1]*dy,f[2]+r[2]*dx+u[2]*dy};nrm(d);float t=d[1]*2.2f;t=t<0?0:t>1?1:t;t=sqrtf(t);
    float sd=DOT(d,L);float gl=sd>0?powf(sd,60)*.35f+powf(sd,900)*2:0;for(int j=0;j<3;j++)col[j]=P[22+j]*(1-t)+P[19+j]*t+gl*P[10+j]*.5f;}
   else{const Tri*t=&TR[s[k]];const Inst*in=&I[t->inst];float a=(t->sx[1]-t->sx[0])*(t->sy[2]-t->sy[0])-(t->sx[2]-t->sx[0])*(t->sy[1]-t->sy[0]);
    float w1=((px-t->sx[0])*(t->sy[2]-t->sy[0])-(t->sx[2]-t->sx[0])*(py-t->sy[0]))/a,w2=((t->sx[1]-t->sx[0])*(py-t->sy[0])-(px-t->sx[0])*(t->sy[1]-t->sy[0]))/a,w0=1-w1-w2;
    w0*=t->iz[0];w1*=t->iz[1];w2*=t->iz[2];float iz=w0+w1+w2,q=1/iz;w0*=q;w1*=q;w2*=q;float p[3],N[3];for(int j=0;j<3;j++){p[j]=t->P[0][j]*w0+t->P[1][j]*w1+t->P[2][j]*w2;N[j]=t->N[0][j]*w0+t->N[1][j]*w1+t->N[2][j]*w2;}nrm(N);
    float al[3]={in->col[0],in->col[1],in->col[2]};if(in->tex>=0){float tc[3];texs(&T[in->tex],t->uv[0][0]*w0+t->uv[1][0]*w1+t->uv[2][0]*w2,t->uv[0][1]*w0+t->uv[1][1]*w1+t->uv[2][1]*w2,t->lod,tc);for(int j=0;j<3;j++)al[j]*=tc[j];}
    for(int j=0;j<3;j++)al[j]*=al[j];
    if(in->emis>=1){for(int j=0;j<3;j++)col[j]=al[j]*(in->emis>=2?in->emis-1:in->emis);}
    else{float nd=DOT(N,L),sh=0;if(nd>0){float tx=2*R/SM;float b=.03f+tx*(1.5f+3*(1-nd));float po[3];for(int j=0;j<3;j++)po[j]=p[j]+N[j]*tx*2.2f;float X=(DOT(po,lr)-cx)*sc+SM/2,Y=(DOT(po,lu)-cy)*sc+SM/2,zz=DOT(po,L)-0+1e4f+b;
      if(X<4||Y<4||X>SM-5||Y>SM-5)sh=1;else{for(int j=-1;j<=2;j++)for(int i=-1;i<=2;i++)sh+=SZ[(int)(Y+j-.5f)*SM+(int)(X+i-.5f)]<=zz;sh/=16;}}
     float V[3]={P[0]-p[0],P[1]-p[1],P[2]-p[2]};nrm(V);float h=.5f+.5f*N[1];float a2=ao*ao*.6f+ao*.4f;
     float Hh[3]={L[0]+V[0],L[1]+V[1],L[2]+V[2]};nrm(Hh);float nh=DOT(N,Hh);float sp=nh>0?powf(nh,48)*in->spec*sh:0;float rim=1-DOT(N,V);rim=rim<0?0:rim*rim*rim*.16f*h*a2;
     for(int j=0;j<3;j++){float am=(P[16+j]*(1-h)+P[13+j]*h)*a2+rim;col[j]=al[j]*(am+P[10+j]*(nd>0?nd:0)*sh)+sp*P[10+j]*.5f;}
     for(int l=0;l<nl;l++){const float*q2=P+31+l*8;float d[3]={q2[0]-p[0],q2[1]-p[1],q2[2]-p[2]};float ds=DOT(d,d);float R2=q2[6]*q2[6];if(ds>R2)continue;nrm(d);float ndl=DOT(N,d);if(ndl<=0)continue;float at=1-ds/R2;at=at*at*ndl*(.4f+.6f*ao);for(int j=0;j<3;j++)col[j]+=al[j]*q2[3+j]*at;}
     for(int j=0;j<3;j++)col[j]+=al[j]*in->emis;}
    float fg=1-expf(-q*P[25]);if(in->emis<2)for(int j=0;j<3;j++)col[j]=col[j]*(1-fg)+P[22+j]*fg;}
   for(int j=0;j<3;j++)acc[j]+=sqrtf(tm(col[j]))*c;}
  uint8_t*o=out+(y*W+x)*3;for(int j=0;j<3;j++){float v=acc[j]*63.75f+.5f;o[j]=v>255?255:v;}}
}
