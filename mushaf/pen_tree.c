// Grows the decision tree for one kind of number of our mushaf, see apps/web/pen.js. Run by pen_pack.js.
// pen_tree ROWS.bin OUT.bin COST [OTHER_ROWS.bin]   a split is kept only if it saves more bits than COST
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define F 32
#define NB 48
#define NT 64
typedef short S;static S*D;static int N;static unsigned char*bin,*tok;static int nb[F];static int thr[F][NB];static int*ix;static float*NL;static unsigned char*ex;
static int token(int v,int*e){unsigned u=v>=0?2u*v:-2*v-1;if(u<16){*e=0;return u;}int k=31-__builtin_clz(u);*e=k-2;return 16+(k-4)*4+((u>>(k-2))&3);}
static inline float nl(int n){return NL[n];}
static int cmp(const void*a,const void*b){return *(S*)a-*(S*)b;}
typedef struct{int a,n,f,t,l,r;double gain;double H;}Nd;static Nd*T;static int nT;
static double ent(int*h,int n){double s=nl(n);for(int i=0;i<NT;i++)if(h[i])s-=nl(h[i]);return s;}
static int H[F][NB+1][NT];
static void best(int q){Nd*d=&T[q];d->gain=-1;if(d->n<200)return;memset(H,0,sizeof H);for(int i=d->a;i<d->a+d->n;i++){int r=ix[i],t=tok[r];unsigned char*b=bin+(size_t)r*F;for(int f=0;f<F;f++)H[f][b[f]][t]++;}
 int tot[NT]={0};for(int b=0;b<=NB;b++)for(int t=0;t<NT;t++)tot[t]+=H[0][b][t];d->H=ent(tot,d->n);
 for(int f=0;f<F;f++){if(nb[f]<2)continue;int l[NT]={0},r[NT],n=0;for(int b=0;b<nb[f]-1;b++){int c=0;for(int t=0;t<NT;t++){l[t]+=H[f][b][t];c+=H[f][b][t];r[t]=tot[t]-l[t];}if(!c)continue;n+=c;if(n==d->n)break;if(n<60||d->n-n<60)continue;double g=d->H-ent(l,n)-ent(r,d->n-n);if(g>d->gain){d->gain=g;d->f=f;d->t=b;}}}}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");fseek(f,0,2);N=ftell(f)/66;rewind(f);D=malloc((size_t)N*66+2);if(fread(D,66,N,f)!=N)return 1;fclose(f);double cost=atof(v[3]);if(N<1)return 1;
 NL=malloc((N+1)*4);NL[0]=0;for(int i=1;i<=N;i++)NL[i]=i*log2(i);bin=malloc((size_t)N*F);tok=malloc(N);ix=malloc(N*4);double raw=0;for(int i=0;i<N;i++){int e;tok[i]=token(D[(size_t)i*33],&e);raw+=e;ix[i]=i;}
 int m=N<60000?N:60000;S*s=malloc(m*2);for(int k=0;k<F;k++){for(int i=0;i<m;i++)s[i]=D[(size_t)((long long)i*N/m)*33+1+k];qsort(s,m,2,cmp);int n=0;
   // thresholds at even shares, every small value kept apart
   int u=1;for(int i=1;i<m;i++)u+=s[i]!=s[i-1];if(u<=NB){for(int i=1;i<m;i++)if(s[i]!=s[i-1])thr[k][n++]=s[i-1];}else for(int j=1;j<NB;j++){int t=s[(long long)j*m/NB];if(t!=s[m-1]&&(!n||t>thr[k][n-1]))thr[k][n++]=t;}
   nb[k]=n+1;for(int i=0;i<N;i++){int x=D[(size_t)i*33+1+k],b=0,h=n;while(b<h){int q=(b+h)/2;if(x>thr[k][q])b=q+1;else h=q;}bin[(size_t)i*F+k]=b;}}
 T=malloc(sizeof(Nd)*200000);T[0]=(Nd){0,N,0,0,-1,-1,0,0};nT=1;best(0);int*tmp=malloc(N*4);
 // the best split first
 for(;;){int q=-1;double g=cost;for(int i=0;i<nT;i++)if(T[i].l<0&&T[i].gain>g){g=T[i].gain;q=i;}if(q<0||nT>190000)break;Nd*d=&T[q];int a=d->a,b=0,i;for(i=d->a;i<d->a+d->n;i++){int r=ix[i];if(bin[(size_t)r*F+d->f]<=d->t)ix[a++]=r;else tmp[b++]=r;}memcpy(ix+a,tmp,b*4);d->l=nT;d->r=nT+1;T[nT]=(Nd){d->a,a-d->a,0,0,-1,-1,0,0};T[nT+1]=(Nd){a,b,0,0,-1,-1,0,0};nT+=2;best(nT-2);best(nT-1);}
 double tr=0;int lv=0;f=fopen(v[2],"wb");static int h[NT];static float(*P)[NT];P=malloc(nT*sizeof*P);
 for(int i=0;i<nT;i++){int o[4]={T[i].l<0?-1:T[i].f,T[i].l<0?lv:thr[T[i].f][T[i].t],T[i].l,T[i].r};fwrite(o,4,4,f);if(T[i].l<0){lv++;memset(h,0,sizeof h);for(int j=T[i].a;j<T[i].a+T[i].n;j++)h[tok[ix[j]]]++;tr+=ent(h,T[i].n);for(int t=0;t<NT;t++)P[i][t]=-log2((h[t]+.05)/(T[i].n+.05*NT));}}fclose(f);
 double use[F]={0};for(int i=0;i<nT;i++)if(T[i].l>=0)use[T[i].f]+=T[i].gain;
 printf("%-10s n %8d leaves %5d bits %.3f raw %.3f",v[1],N,lv,tr/N,raw/N);
 if(c>4){f=fopen(v[4],"rb");S r[33];double b=0;int n=0;while(fread(r,66,1,f)==1){int q=0,e;while(T[q].l>=0)q=r[1+T[q].f]<=thr[T[q].f][T[q].t]?T[q].l:T[q].r;b+=P[q][token(r[0],&e)]+e;n++;}printf(" | new pages %.3f bits, %.0f bytes",b/n,b/8);fclose(f);}
 printf(" |");for(int k=0;k<6;k++){int b=0;for(int i=1;i<F;i++)if(use[i]>use[b])b=i;printf(" f%d:%.2f",b,use[b]/N);use[b]=0;}puts("");}
