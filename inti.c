
#include <math.h>
#define N 24
/* satu tahun, langkah 5 menit. out: fuel,uns,events,starts,curt,dg,defer_kwh,delay_kwhh,late,days_bad,bad_steps */
void run(int n,const double*firm,const double*flex,const double*pv,const double*up,const double*soh,
 int share,int mode,int geser,double thr,int start,int mr,int efis,const double*mn_,const double*eb_,double slo,double shi,double INV,double DG,double*out,double*log){
 double cap[N],soc[N],ct=0,cmin=1e9,dt=1./12;int j,i;
 for(j=0;j<N;j++){cap[j]=15*soh[j];soc[j]=.6;ct+=cap[j];if(cap[j]<cmin)cmin=cap[j];}
 double lim=fmin(INV,share?.35*ct:N*.35*cmin);
 static double q[200000];static int qt[200000];int qa=0,qb=0;
 int on=0,wait=-1,minrun=0,prev=0,starts=0,ev=0,bads=0,dbad=0,days=0;
 double fuel=0,uns=0,curt=0,dg=0,dfr=0,dly=0,late=0;
 for(i=0;i<n;i++){
  double low=1,e=0;for(j=0;j<N;j++){if(soc[j]<low)low=soc[j];e+=cap[j]*soc[j];}
  double eb=e/ct; double L=share?eb:low;
  double fx=flex[i];
  double netf=firm[i]-pv[i], net=netf+fx, dec=geser?netf:net;
  int need,stop;double f=mode==1?up[i]:dec;
  if(mode==1){double ea=L-fmax(f,0)*.25/ct;need=ea<slo||f>lim;}
  else need=L<.22||dec>lim*thr;
  {double fs=mode==1?mn_[i]:dec;stop=(eb_?((L-.15)*ct*.96>eb_[i]&&L>slo+.05):L>shi)&&fs<lim*(eb_?.95:.8);}
  if(on){minrun--;if(stop&&minrun<=0)on=0;}
  else if(wait>=0){wait--;if(wait<0){on=1;minrun=mr;starts++;}}
  else if(need)wait=start-1;
  double avail=lim+(on?DG:0);
  /* penggeseran: tahan beban lentur bila ruang daya kurang, layani antrean bila longgar */
  if(geser){
   if(fx>0&&(netf+fx>.95*avail||(L<.25&&!on))){q[qb]=fx*dt;qt[qb++]=i;dfr+=fx*dt;fx=0;}
   double room=.8*avail-(netf+fx);
   if(L>.3||on) while(qa<qb&&room>0){double x=fmin(q[qa],room*dt);q[qa]-=x;room-=x/dt;fx+=x/dt;dly+=x*(i-qt[qa])*dt;if(q[qa]<1e-9)qa++;}
   while(qa<qb&&i-qt[qa]>72){late+=q[qa];uns+=q[qa];ev++;qa++;}   /* lebih dari 6 jam = gagal */
  }
  net=netf+fx;double g=0;
  if(on){g=efis?DG:net+(L<.8?8:0);if(g<.3*DG)g=.3*DG;if(g>DG)g=DG;if(efis){double ab=0;for(j=0;j<N;j++)ab+=cap[j]*fmax(.95-soc[j],0);ab=fmin(ab/dt/.96,lim);if(g>net+ab)g=fmax(net+ab,.3*DG);}fuel+=(.246*g+.08415*DG)*dt;dg+=g*dt;}
  double b=net-g,sh=0,w[N],s=0,mn=1e9;
  for(j=0;j<N;j++){double r=b>0?soc[j]-.15:.95-soc[j];if(r<0)r=0;w[j]=cap[j]*r;s+=w[j];if(w[j]<mn)mn=w[j];}
  double P=fmin(fabs(b),lim);P=fmin(P,(share?s:N*mn)/dt);
  for(j=0;j<N;j++){double p=share?(s>0?P*w[j]/s:0):P/N;soc[j]+=b>0?-p*dt/.96/cap[j]:p*dt*.96/cap[j];}
  if(b>0)sh=b-P;else curt+=(-b-P)*dt;
  int bad=sh>.5;uns+=sh*dt;bads+=bad;if(bad&&!prev)ev++;prev=bad;dbad|=bad;
  if(i%288==287){days+=dbad;dbad=0;}
  if(log){log[i*6]=firm[i]+flex[i];log[i*6+1]=firm[i]+fx;log[i*6+2]=pv[i];log[i*6+3]=g;log[i*6+4]=eb*100;log[i*6+5]=sh;}
 }
 double o[]={fuel,uns,ev,starts,curt,dg,dfr,dly,late,days,bads};for(j=0;j<11;j++)out[j]=o[j];
}