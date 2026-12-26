"""Simulasi KILAT-ISLAND versi 2. Beban dan awan SINTETIS, langit cerah dari pvlib. Langkah 5 menit.
Jalankan: python simulasi.py   (butuh gcc, numpy, pandas, pvlib, scikit-learn). Hasil: hasil-uji.csv
Pemisahan data: tahun latih 101-103, tahun penyetelan 201-204, tahun uji 1-30. Setelan dikunci sebelum pengujian."""
import os,subprocess,ctypes,numpy as np,pandas as pd,pvlib
from numpy.lib.stride_tricks import sliding_window_view as sw
from sklearn.neural_network import MLPRegressor
D=ctypes.POINTER(ctypes.c_double);ptr=lambda a:a.ctypes.data_as(D);cd=ctypes.c_double
KEY='fuel uns events starts curt dg defer delay late days bad'.split();LB={}
for NM in (24,36):
    c=open('inti.c').read().replace('#define N 24',f'#define N {NM}');open(f'_{NM}.c','w').write(c)
    subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-o',f'_{NM}.so',f'_{NM}.c','-lm'],check=True);LB[NM]=ctypes.CDLL(os.path.abspath(f'_{NM}.so'))
idx=pd.date_range('2026-01-01','2026-12-31 23:55',freq='5min',tz='Asia/Makassar');n=len(idx)
h=idx.hour.values+idx.minute.values/60;day=idx.dayofyear.values
ghi=pvlib.location.Location(.7,118.,'Asia/Makassar',5).get_clearsky(idx,model='haurwitz')['ghi'].values;clr=100*.8*ghi/1000
def tahun(seed,skala=1.,mendung=0.,lentur=.6):
    rng=np.random.default_rng(seed)
    PM=np.array([[.965,.03,.005],[.04,.93,.03],[.01,.05,.94]]);mu=[.95,.65,.28];sd=[.03,.13,.09]
    if mendung: PM[0]=[.965-mendung,.03,.005+mendung]
    cs=PM.cumsum(1);u=rng.random(n);e=rng.normal(size=n);k=np.zeros(n);s=0;x=0
    for i in range(n):
        s=min(2,int(np.searchsorted(cs[s],u[i])));x=.8*x+.6*e[i];k[i]=mu[s]+sd[s]*x
    k=np.clip(pd.Series(k).rolling(3,min_periods=1).mean().values,.08,1.05);pv=clr*k
    g=lambda c,w,a:a*np.exp(-((h-c+12)%24-12)**2/(2*w*w))
    base=7+g(5.5,1.,6)+g(12.5,2.5,5)+g(19.3,1.6,27)+g(22,1.8,7)
    df=1+.07*np.sin(2*np.pi*(day-100)/365)+rng.normal(0,.05,366)[day-1]+.05*(idx.dayofweek.values>=5)
    e=rng.normal(0,.018,n);ar=np.zeros(n)
    for i in range(1,n):ar[i]=.96*ar[i-1]+e[i]
    fi=np.zeros(n);fl=np.zeros(n)
    for i in rng.choice(n,900,replace=False):
        if 16<=h[i]<=22.5 or rng.random()<.25:
            (fl if rng.random()<lentur else fi)[i:i+rng.integers(4,14)]+=rng.uniform(4,13)
    firm=np.clip(base*df*(1+ar)+fi,4,None)
    return firm*skala,fl*skala,pv,np.random.default_rng(seed+5000).uniform(.65,.85,24)
LAG=9;H=3;HZ=192
tt=np.stack([np.sin(2*np.pi*h/24),np.cos(2*np.pi*h/24),np.sin(4*np.pi*h/24),np.cos(4*np.pi*h/24)],1)
def fitur(ld,pv):
    F=lambda z,s:np.stack([np.roll(z,j)/s for j in range(LAG)],1)
    return np.hstack([F(pv,100),F(ld,60),tt,clr[:,None]/100,np.roll(clr,-H)[:,None]/100])
def target(ld,pv):  # beban bersih tertinggi pada 15 menit ke depan
    z=ld-pv;return np.max([np.roll(z,-j) for j in (1,2,3)],0)
def R_target(ld,pv):
    z=np.r_[ld-pv,(ld-pv)[:HZ]];c=np.r_[0,np.cumsum(z)]/12
    mx=sw(c,HZ+1).max(1)[:n];return np.clip(mx-c[:n],0,None)
def fitur2(ld,pv):
    a=lambda z,k:pd.Series(z).rolling(k,min_periods=1).mean().values
    cs=pd.Series(clr).rolling(288,min_periods=1).mean().values
    return np.hstack([np.stack([a(ld,288)/60,a(ld,36)/60,ld/60,a(pv,288)/np.maximum(cs,1),pv/100,a(pv,36)/100],1),tt,clr[:,None]/100])
LATIH=[101,102,103];A=[tahun(s) for s in LATIH];kw=dict(early_stopping=True,batch_size=512,random_state=1)
X=np.vstack([fitur(a[0],a[2])[LAG:-H] for a in A]);Y=np.concatenate([target(a[0],a[2])[LAG:-H] for a in A])/60
m1=MLPRegressor(hidden_layer_sizes=(24,16),max_iter=100,**kw).fit(X,Y);m2=MLPRegressor(hidden_layer_sizes=(8,),max_iter=50,**kw).fit(X,np.abs(Y-m1.predict(X)))
X3=np.vstack([fitur2(a[0]+a[1],a[2])[288:-HZ] for a in A]);Y3=np.concatenate([R_target(a[0]+a[1],a[2])[288:-HZ] for a in A])/300
m3=MLPRegressor(hidden_layer_sizes=(16,8),max_iter=100,**kw).fit(X3,Y3);m4=MLPRegressor(hidden_layer_sizes=(8,),max_iter=50,**kw).fit(X3,np.abs(Y3-m3.predict(X3)))
def q8(m):
    W=[]
    for w in m.coefs_:
        s=np.abs(w).max()/127;W.append(np.round(w/s)*s)
    return W
Q1,Q2,Q3,Q4=map(q8,(m1,m2,m3,m4))
def maju(X,W,B):
    a=X
    for i,(w,b) in enumerate(zip(W,B)):
        a=a@w+b
        if i<len(W)-1:a=np.maximum(a,0)
    return a[:,0]
def ramal(ld,pv):
    x=fitur(ld,pv);return 60*maju(x,Q1,m1.intercepts_),60*np.clip(maju(x,Q2,m2.intercepts_),.005,None)
def ramalE(ld,pv):
    x=fitur2(ld,pv);return 300*np.clip(maju(x,Q3,m3.intercepts_),0,None),300*np.clip(maju(x,Q4,m4.intercepts_),.005,None)
SOH=lambda seed,NM:np.random.default_rng(seed+5000).uniform(.65,.85,NM)
def jalan(sd,share,mode,geser,z=2.,zE=1.,thr=1.,start=2,log=False,INV=60.,efis=1,slo=.20,shi=.45,NM=36,mr=12):
    seed,(firm,fl,pv,_)=sd;soh=SOH(seed,NM);up=np.zeros(n);mn_=np.zeros(n);eb=None
    if mode==1:
        k=(id(firm),geser)
        if k not in FC: FC[k]=ramal(firm if geser else firm+fl,pv)+ramalE(firm+fl,pv)
        a,s,e,se=FC[k];up=a+z*s;mn_=a.copy();up[:LAG]=mn_[:LAG]=(firm-pv)[:LAG];eb=e+zE*se
    o=np.zeros(11);lg=np.zeros((n,6)) if log else None;cd=ctypes.c_double
    LB[NM].run(n,ptr(firm),ptr(fl),ptr(pv),ptr(up),ptr(soh),share,mode,geser,cd(thr),start,mr,efis,ptr(mn_),ptr(eb) if mode==1 else None,cd(slo),cd(shi),cd(INV),cd(40.),ptr(o),ptr(lg) if log else None)
    r=dict(zip(KEY,o));return (r,lg) if log else r
def diesel(d):
    L=d[0]+d[1];D=np.where(L<=25,25,65);g=np.clip(L,.3*D,D);return float(((.246*g+.08415*D)/12).sum())
FC={}
SK=dict(awal=dict(a=(0,0,0),k=dict(INV=40.,NM=24,efis=0)),reaktif=dict(a=(0,0,0),k=dict(efis=0)),soh=dict(a=(1,0,0),k=dict(efis=0)),geser=dict(a=(1,0,1),k=dict(efis=0)),ahli=dict(a=(1,0,1),k=dict(shi=.27,mr=6)),kilat=dict(a=(1,1,1),k=dict(mr=6)))
if __name__=='__main__':
    rows=[]
    for s in range(1,31):
        FC.clear();sd=(s,tahun(s));r=dict(tahun_uji=s,solar_genset_penuh_liter=round(diesel(sd[1])))
        for nm,q in SK.items():
            x=jalan(sd,*q['a'],**q['k']);r[f'{nm}_hari_gagal']=int(x['days']+(x['late']>0));r[f'{nm}_solar_liter']=round(x['fuel'])
        rows.append(r)
    U=pd.DataFrame(rows);U.to_csv('hasil-uji.csv',index=False);print(U.mean().round(2).to_string())
