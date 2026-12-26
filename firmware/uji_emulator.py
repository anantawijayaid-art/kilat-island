
import sys,time,json,struct;sys.path.insert(0,'.')
from emulator import *
D=np.load('data-uji.npz');C=Cip('kilat_rv32imc.elf');M=C.RAM;AX,AZ,AK,AH,AC,AS,AQ=[M+k*512 for k in range(7)]
w=lambda ad,v:C.u.mem_write(ad,np.asarray(v,'<f4').tobytes());rf=lambda ad,n:np.frombuffer(bytes(C.u.mem_read(ad,4*n)),'<f4')
fp=lambda q:struct.unpack('<I',struct.pack('<f',float(q)))[0]
firm,fl,pv,Xa,Xb,soh,lg=[D[k] for k in('firm','fl','pv','Xa','Xb','soh','lg')];n=36;cap=15*soh;soc=np.full(n,.6);ct=cap.sum();lim=60.;DG=40.;dt=1/12;w(AC,cap)
C.u.mem_write(AK,struct.pack('<iii',0,-1,0));Q=[];HARI=int(sys.argv[1]);g_=[];soc_=[];sh_=[];dv=[];ins=[];t0=time.time()
for i in range(HARI*288):
    L=float((cap*soc).sum()/ct);w(AX,Xa[i]);w(AZ,Xb[i]);hit=i%7919==0
    C.panggil('kilat_langkah',[AX,AZ,fp(L),fp(ct),fp(lim),AK,AH],hit)
    if hit:ins.append((C.n,C.TOP-C.lo))
    a,b,e=rf(AH,3);on=struct.unpack('<i',bytes(C.u.mem_read(AH+12,4)))[0]
    if i>=9:dv.append((abs(a-D['a'][i]),abs(b-D['up'][i]),abs(e-D['eb'][i])))
    nf=firm[i]-pv[i];fx=fl[i];A=lim+(DG if on else 0)
    if fx>0 and C.panggil('kilat_tunda',[fp(q) for q in(nf,fx,A,L)]+[on]):Q.append([fx*dt,i]);fx=0
    rm=.8*A-(nf+fx)
    if L>.3 or on:
        while Q and rm>0:
            x=min(Q[0][0],rm*dt);Q[0][0]-=x;rm-=x/dt;fx+=x/dt
            if Q[0][0]<1e-9:Q.pop(0)
    net=nf+fx;g=0.
    if on:
        g=DG;ab=min((cap*np.clip(.95-soc,0,None)).sum()/dt/.96,lim)
        if g>net+ab:g=max(net+ab,.3*DG)
    b=net-g;w(AS,soc)
    ruang=(cap*np.clip(soc-.15 if b>0 else .95-soc,0,None)).sum();P=min(abs(b),lim,ruang/dt)
    C.panggil('kilat_jatah',[fp(P if b>0 else -P),AC,AS,AQ,n]);q=np.abs(rf(AQ,n).astype(float));soc=soc-q*dt/.96/cap if b>0 else soc+q*dt*.96/cap
    g_.append(g);soc_.append(L*100);sh_.append(max(b-P,0) if b>0 else 0)
g_=np.array(g_);m=len(g_);R=lg[:m]
fu=lambda g:float(np.where(g>0,(.246*g+.08415*40)/12,0).sum())
dv=np.array(dv);ins=np.array(ins)
json.dump(dict(langkah=m,hari=HARI,keputusan_sama=float(np.mean((g_>0)==(R[:,3]>0))*100),selisih_muatan_maks=float(np.abs(np.array(soc_)-R[:,4]).max()),solar_emulator=fu(g_),solar_simulasi=fu(R[:,3]),beda_kW=float(dv[:,:2].max()),beda_kWh=float(dv[:,2].max()),instruksi_rata=float(ins[:,0].mean()),instruksi_maks=int(ins[:,0].max()),tumpukan_byte=int(ins[:,1].max()),flash_byte=int(C.flash),gagal=int((np.array(sh_)>.5).sum()),detik=time.time()-t0),open('hasil-ulang.json','w'),indent=1);print(open('hasil-ulang.json').read())
