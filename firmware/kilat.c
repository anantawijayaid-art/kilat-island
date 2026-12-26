#include "kilat.h"
#include "kilat_model.h"
static void lapis(const float*x,int n,const int8_t*w,const float*b,float s,float*y,int m,int relu){
  for(int j=0;j<m;j++){ float t=0; const int8_t*r=w+j*n; for(int i=0;i<n;i++) if(r[i]) t+=x[i]*(float)r[i]; t=t*s+b[j]; y[j]=(relu&&t<0)?0:t; }
}
static float net_daya(const float*x){
 float a0[24]; lapis(x,24,W_daya_0,B_daya_0,S_daya_0,a0,24,1);
 float a1[16]; lapis(a0,24,W_daya_1,B_daya_1,S_daya_1,a1,16,1);
 float a2[1]; lapis(a1,16,W_daya_2,B_daya_2,S_daya_2,a2,1,0);
 return a2[0];
}
static float net_daya_s(const float*x){
 float a0[8]; lapis(x,24,W_daya_s_0,B_daya_s_0,S_daya_s_0,a0,8,1);
 float a1[1]; lapis(a0,8,W_daya_s_1,B_daya_s_1,S_daya_s_1,a1,1,0);
 return a1[0];
}
static float net_energi(const float*x){
 float a0[16]; lapis(x,11,W_energi_0,B_energi_0,S_energi_0,a0,16,1);
 float a1[8]; lapis(a0,16,W_energi_1,B_energi_1,S_energi_1,a1,8,1);
 float a2[1]; lapis(a1,8,W_energi_2,B_energi_2,S_energi_2,a2,1,0);
 return a2[0];
}
static float net_energi_s(const float*x){
 float a0[8]; lapis(x,11,W_energi_s_0,B_energi_s_0,S_energi_s_0,a0,8,1);
 float a1[1]; lapis(a0,8,W_energi_s_1,B_energi_s_1,S_energi_s_1,a1,1,0);
 return a1[0];
}
static float maks(float a,float b){return a>b?a:b;}
void kilat_langkah(const float x[24],const float z[11],float L,float ct,float lim,KilatKeadaan*k,KilatHasil*h){
  float a=60*net_daya(x), s=60*maks(net_daya_s(x),0.005f), e=300*maks(net_energi(z),0), es=300*maks(net_energi_s(z),0.005f);
  h->tengah=a; h->batas=a+2*s; h->energi=e+es;
  int perlu = L-maks(h->batas,0)*0.25f/ct<0.20f || h->batas>lim;
  int cukup = (L-0.15f)*ct*0.96f>h->energi && L>0.25f && a<lim*0.95f;
  if(k->nyala){ k->sisa--; if(cukup&&k->sisa<=0) k->nyala=0; }
  else if(k->tunggu>=0){ k->tunggu--; if(k->tunggu<0){ k->nyala=1; k->sisa=6; } }
  else if(perlu) k->tunggu=1;   /* genset siap dalam 10 menit */
  h->nyala=k->nyala;
}
int kilat_tunda(float bersih,float lentur,float ada,float L,int nyala){ return lentur>0 && (bersih+lentur>0.95f*ada || (L<0.25f&&!nyala)); }
float kilat_jatah(float P,const float*c,const float*soc,float*q,int n){
  float t=0; for(int i=0;i<n;i++){ q[i]=c[i]*maks(P>0?soc[i]-0.15f:0.95f-soc[i],0); t+=q[i]; }
  for(int i=0;i<n;i++) q[i]=t>0?P*q[i]/t:0; return t; }
