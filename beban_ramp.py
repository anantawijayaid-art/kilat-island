"""Beban desa dari RAMP (Lombardi dkk., 2019), dibangun dari peralatan tiap rumah. Daftar peralatan adalah asumsi Penulis."""
import sys,numpy as np,ramp
from ramp import UseCase,User
np.random.seed(int(sys.argv[1]));import random;random.seed(int(sys.argv[1]))
def a(u,n,P,t,w,c=5,v=.25,**k):
    d=dict(number=n,power=P,num_windows=len(w),func_time=t,time_fraction_random_variability=v,func_cycle=c)
    d.update({f'window_{i+1}':list(x) for i,x in enumerate(w)});d.update({f'random_var_w':.25});d.update(k);u.add_appliance(**d)
M=60
K=User('Rumah kecil',110);B=User('Rumah biasa',85);W=User('Warung',10);S_=User('Sekolah dan puskesmas',3);F=User('Fasilitas umum',1)
for u,l in((K,3),(B,5)):
    a(u,l,8,330,[(0,6*M+20),(17*M+30,1440)]);a(u,1,8,600,[(0,6*M+20),(18*M,1440)]);a(u,2,6,150,[(0,8*M),(17*M,1440)])
    a(u,1,60,270,[(12*M,15*M),(17*M+30,23*M+30)],10)
    a(u,1,38,420,[(0,6*M),(11*M,16*M),(18*M,1440)],30)
a(B,1,350,35,[(4*M+30,7*M),(16*M,19*M)],15);a(B,1,45,1200,[(0,1440)],60,.05);a(K,1,300,20,[(4*M+30,7*M)],15,occasional_use=.6);a(B,1,250,25,[(6*M,10*M)],15,occasional_use=.4)
a(W,4,8,360,[(17*M,1440)]);a(W,2,90,1200,[(0,1440)],60,.05);a(W,1,350,60,[(5*M,20*M)],15)
a(S_,12,12,300,[(7*M,14*M)]);a(S_,2,80,1300,[(0,1440)],60,.05);a(S_,3,60,240,[(7*M,14*M)],30)
a(F,40,20,690,[(0,6*M),(18*M,1440)],60,.02);a(F,1,500,1440,[(0,1440)],60,0.);a(F,1,1200,120,[(18*M,21*M)],30)
L=User('Pompa dan mesin es',6);a(L,1,2200,35,[(5*M,8*M),(15*M,21*M)],15,.4);a(L,1,1800,45,[(9*M,22*M)],20,.4,occasional_use=.6)
def g(U,h):
    c=UseCase(users=U,date_start='2025-01-01',date_end='2025-12-31');x=np.asarray(c.generate_daily_load_profiles(flat=True),float);return x[:525600].reshape(-1,5).mean(1)/1000
firm=g([K,B,W,S_,F],0);flex=g([L],0);np.savez(sys.argv[2],firm=firm,flex=flex);print(firm.sum()/12/365,flex.sum()/12/365,firm.max(),(firm+flex).max())
