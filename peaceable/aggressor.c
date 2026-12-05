// Search for counterexamples to the OEIS A308632 conjecture (Kamenetsky 2019):
//   "a(n) - A250000(n) <= 2 for all n"
// i.e. with m = A250000(n) white queens on an n x n board, at most m+2 black
// queens can coexist peacefully.  We fix m white queens and maximise the number
// U of squares lying on no white-occupied row/column/diagonal (those squares can
// all hold black queens).  A counterexample is U >= m+3.
// Simulated annealing with incremental line bookkeeping.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MAXN 64
static int n, m;
static int rowc[MAXN], colc[MAXN], dc[2*MAXN], ac[2*MAXN];
static int blk[MAXN][MAXN];   // number of white-occupied lines through square
static char occ[MAXN][MAXN];
static int U;
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double urand(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
static inline void bump(int r,int c,int d){int o=blk[r][c];blk[r][c]=o+d;if(o==0)U--;else if(o+d==0)U++;}
static void lineRow(int r,int d){for(int c=0;c<n;c++)bump(r,c,d);}
static void lineCol(int c,int d){for(int r=0;r<n;r++)bump(r,c,d);}
static void lineD(int k,int d){for(int r=0;r<n;r++){int c=r-k+n-1; if(c>=0&&c<n)bump(r,c,d);}} // k=r-c+n-1
static void lineA(int k,int d){for(int r=0;r<n;r++){int c=k-r; if(c>=0&&c<n)bump(r,c,d);}}     // k=r+c
static void add(int r,int c){occ[r][c]=1;
 if(rowc[r]++==0)lineRow(r,1); if(colc[c]++==0)lineCol(c,1);
 if(dc[r-c+n-1]++==0)lineD(r-c+n-1,1); if(ac[r+c]++==0)lineA(r+c,1);}
static void del(int r,int c){occ[r][c]=0;
 if(--rowc[r]==0)lineRow(r,-1); if(--colc[c]==0)lineCol(c,-1);
 if(--dc[r-c+n-1]==0)lineD(r-c+n-1,-1); if(--ac[r+c]==0)lineA(r+c,-1);}
int main(int argc,char**argv){
 if(argc<5){fprintf(stderr,"usage: n m target seed [iters] [T0] [T1]\n");return 1;}
 n=atoi(argv[1]);m=atoi(argv[2]);int target=atoi(argv[3]);uint64_t seed=atoll(argv[4]);
 long iters=argc>5?atol(argv[5]):200000000L; double T0=argc>6?atof(argv[6]):1.0,T1=argc>7?atof(argv[7]):0.15;
 s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed^0xD1B54A32D192ED03ULL;for(int i=0;i<20;i++)rnd();
 int best=-1; int qr[MAXN*MAXN],qc[MAXN*MAXN];
 for(int restart=0;;restart++){
  memset(rowc,0,sizeof rowc);memset(colc,0,sizeof colc);memset(dc,0,sizeof dc);memset(ac,0,sizeof ac);
  memset(blk,0,sizeof blk);memset(occ,0,sizeof occ);U=n*n;
  for(int i=0;i<m;i++){int r,c;do{r=rnd()%n;c=rnd()%n;}while(occ[r][c]);qr[i]=r;qc[i]=c;add(r,c);}
  for(long it=0;it<iters;it++){
   double T=T0*pow(T1/T0,(double)it/iters);
   int i=rnd()%m; int r,c;
   if(rnd()&1){ // local move: neighbour square
     r=qr[i]+(int)(rnd()%3)-1;c=qc[i]+(int)(rnd()%3)-1; if(r<0||r>=n||c<0||c>=n)continue;
   } else {r=rnd()%n;c=rnd()%n;}
   if(occ[r][c])continue;
   int old=U,or_=qr[i],oc=qc[i];
   del(or_,oc);add(r,c);
   int dE=U-old;
   if(dE>=0||urand()<exp(dE/T)){qr[i]=r;qc[i]=c;
     if(U>best){best=U;fprintf(stderr,"n=%d m=%d seed=%llu restart=%d best U=%d (target %d)\n",n,m,(unsigned long long)seed,restart,U,target);}
     if(U>=target){
       printf("FOUND n=%d white=%d black=%d\n",n,m,U);
       for(int a=0;a<n;a++){for(int b=0;b<n;b++)putchar(occ[a][b]?'W':(blk[a][b]==0?'B':'.'));putchar('\n');}
       fflush(stdout);return 0;}
   } else {del(r,c);add(or_,oc);}
  }
 }
}
