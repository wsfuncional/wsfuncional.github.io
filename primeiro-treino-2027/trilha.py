# Boom bap original a 90 BPM: python3 trilha.py saida.wav (precisa de numpy e scipy)
import sys,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;bt=60/90;bar=4*bt;rng=np.random.default_rng(94)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=sr,output='sos'),x,axis=0)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=sr,output='sos'),x,axis=0)
def bp(x,a,b):return hp(lp(x,b),a)
def T(d):return np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
nz=lambda t:rng.normal(size=len(t))
def kick():
    t=T(.38);b=np.sin(2*np.pi*(54*t+75/45*(1-np.exp(-45*t))))*np.exp(-9*t);return np.tanh(2.6*b+bp(nz(t),900,4000)*np.exp(-130*t)*.7)
def snare():
    t=T(.34);b=(np.sin(2*np.pi*192*t)+.6*np.sin(2*np.pi*286*t))*np.exp(-26*t)
    n=bp(nz(t),1100,8200)*np.exp(-15*t)+bp(nz(t),500,2500)*np.exp(-38*t);return np.tanh(1.9*(b*.6+n*1.15))
def hat(d):t=T(.3);return bp(nz(t),6000,12000)*np.exp(-d*t)
def ep(m,d):                       # piano de sampler: martelo + harmonicos levemente inarmonicos
    t=T(d);f=hz(m);o=0
    for k,a in enumerate((1,.55,.32,.2,.12,.07),1):o=o+a*np.sin(2*np.pi*f*k*np.sqrt(1+.0006*k*k)*(t+.00012*np.sin(2*np.pi*.9*t))+k)*np.exp(-(1.5+.9*k)*t)
    return (o+bp(nz(t),800,3500)*np.exp(-90*t)*.12)*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.03)
def ub(m,d):                       # baixo acustico
    t=T(d);f=hz(m);p=f*t+.35*(1-np.exp(-30*t))
    o=np.sin(2*np.pi*p)+.5*np.sin(4*np.pi*p)*np.exp(-5*t)+.28*np.sin(6*np.pi*p)*np.exp(-9*t)
    return np.tanh(1.5*o*np.exp(-1.9*t)+bp(nz(t),500,2000)*np.exp(-110*t)*.3)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.04)
def strg(ms,d):
    t=T(d);o=0
    for m in ms:
        for dt in(-.08,.07):o=o+2*((hz(m+dt)*(t+.00010*np.sin(2*np.pi*5*t))+rng.random())%1)-1
    return bp(o,350,2600)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25)/len(ms)
def horn(ms,d=.42):
    t=T(d);o=0
    for m in ms:o=o+2*((hz(m)*(t+.0012*np.exp(-30*t))+rng.random())%1)-1
    return np.tanh(bp(o,250,3000)*.8)*np.minimum(1,t/.012)*np.exp(-5*t)
def scratch(pat):                  # vinil indo e voltando sobre uma "silaba" de ruido+formante
    L=int(.5*sr);u=np.arange(L)/sr;src=(2*((150*u)%1)-1)*.6+rng.normal(size=L)*.5
    src=bp(src,600,1500)+.8*bp(src,2200,3800);src*=np.minimum(1,u/.01);o=[]
    for d,a,b in pat:
        n=int(d*sr);x=np.linspace(0,1,n);p=(a+(b-a)*(x*x*(3-2*x)))*L*.95;o.append(np.interp(p,np.arange(L),src)*np.sin(np.pi*x)**.4)
    return np.concatenate(o)
def boom():
    t=T(2.4);return np.sin(2*np.pi*(36*t+50/10*(1-np.exp(-10*t))))*np.exp(-2*t)+lp(nz(t),700)*np.exp(-7*t)*.6
CH=[([53,57,60,64],38),([53,58,62,69],34),([55,58,62,65],31),([55,58,61,64],33)]       # Dm9 Bbmaj7 Gm7 A7(b9)
ML=[[(0,81),(1.5,77),(2.5,76),(3.5,74)],[(0,77),(1.5,74),(2.75,72)],[(0,82),(1.5,79),(2.5,77),(3.5,74)],[(0,76),(1,73),(2.5,70),(3.25,69)]]
SW=.09*bt                                    # swing: semicolcheias pares atrasam
def make(form,out):
    n=len(form);N=int(round(sr*bar*n));B={k:np.zeros(N) for k in('dr','bs','mu','st','fx')};kk=[]
    def put(b,t,x,g):
        i=int(round(t*sr));e=min(N,i+len(x))
        if e>i>=0:B[b][i:e]+=x[:e-i]*g
    pos=lambda b,s:b*bar+s*bt/4+(SW if s%2 else 0)     # s em semicolcheias
    Kk,Sn=kick(),snare()
    for b,c in enumerate(form):
        ch,r=CH[b%4];t0=b*bar;last=b+1<n and form[b+1]!=c
        if c in'IFTBRP':
            for q in(0,) if c in'IB' else (0,6):
                for i,m in enumerate(ch):put('mu',pos(b,q)+i*.009,ep(m,bar*.9 if c in'IB' else 1.3),.21 if q==0 else .13)
            for q,m in ML[b%4]:put('mu',pos(b,round(q*4)),ep(m,1.4),.26 if c!='B' else .32)
        if c in'BRTO':put('st',t0,strg([ch[1]+12,ch[3]+12],bar),.10)
        if c in'FTRP':
            K=[0,7,10] if b%2==0 else [0,3,10,13]
            if c=='R':K=[0,10]
            for s in K:put('dr',pos(b,s),Kk,.95);kk.append(pos(b,s))
            for s in(4,12):put('dr',pos(b,s)+.004,Sn,.80)
            for s in(7,9):put('dr',pos(b,s),Sn,.10)
            for s in range(0,16,2):put('dr',pos(b,s),hat(16 if s==14 else 48),.30 if s%4==0 else .22)
            for s in(5,15):put('dr',pos(b,s),hat(70),.13)
            for s,m,d in((0,r,.5),(3,r+12,.18),(6,r+7,.3),(10,r,.4),(14,CH[(b+1)%4][1]+(1 if b%2 else 2),.22)):put('bs',pos(b,s),ub(m+(12 if m<31 else 0),d+.12),.55)
            if last and c!='P':
                for s,g in((13,.35),(14,.6),(15,.8)):put('dr',pos(b,s),Sn,g)
        if c=='B':
            put('bs',t0,ub(r+(12 if r<33 else 0),1.4),.5)
            for s in(4,12):put('dr',pos(b,s),hat(30),.2)
        if c=='T':
            for s in(0,8):put('fx',pos(b,s),horn([50,57,62,65]),.42)
        if c=='O':
            for i,m in enumerate(ch):put('mu',t0+i*.02,ep(m,bar),.24)
            for q,m in ML[b%4][:3]:put('mu',pos(b,round(q*4)),ep(m,1.6),.3)
        if c in'ISO' :put('fx',t0,boom(),.6)
        if c in'FT' and (b==0 or form[b-1] not in'FT'):put('fx',t0,boom(),.6);put('fx',t0-.5*bt,scratch([(.11,0,.7),(.10,.7,.1),(.12,.1,.9)]),.55)
        if c=='L' and form[b-1]!='L':
            put('fx',t0-.5*bt,scratch([(.11,0,.7),(.10,.7,.1),(.12,.1,.9)]),.55)
            put('fx',t0,boom(),.75);put('dr',t0,Sn,.6)
            for i,m in enumerate([50,57,62,65,69,76]):put('mu',t0+i*.02,ep(m,4.5),.24)
            put('fx',t0,horn([50,57,62,65],.9),.3);put('st',t0,strg([69,74],4.6),.09)
    tt=np.arange(N)/sr;duck=np.ones(N)
    for k in kk:
        d=tt-k;duck=np.minimum(duck,np.where((d>=0)&(d<.2),.6+.4*d/.2,1))
    smp=lp(B['mu']+B['st'],5200)*duck                                  # sample abafado
    ir=nz(T(.9))*np.exp(-7*T(.9));ir=bp(ir,300,5000);ir/=np.sqrt((ir**2).sum())
    m=B['dr']*.95+B['bs']*duck*.85+smp*1.25+B['fx']*.8+fftconvolve(smp*.5+B['dr']*.18+B['fx']*.3,ir)[:N]*.5
    # parada de toca-discos antes do silencio
    for b in range(1,n):
        if form[b]=='S':
            L=int(1.5*bt*sr);e=int(round(b*bar*sr));s=m[e-L:e].copy();x=np.arange(L)/L
            m[e-L:e]=np.interp((x-x**2/2)*L,np.arange(L),s)*(1-x**6)
            m[e:e+int(bar*sr)]=0;bo=boom();q=min(len(bo),int(bar*sr));m[e:e+q]+=bo[:q]*.5
    m=np.tanh(1.35*m/np.percentile(np.abs(m),99.5))
    h=np.repeat(m[::2],2)[:N];h=np.round(h*2048)/2048;m=lp(.55*h+.45*m,12500,3)          # crocancia 12-bit
    cr=np.zeros(N);p=rng.integers(0,N,int(N/sr*16));cr[p]=rng.normal(size=len(p))*rng.random(len(p))**2;cr=bp(cr,900,7000)*2.4+bp(rng.normal(size=N),400,6000)*.006
    m=m-lp(m,95,1)*.22+hp(m,2500,1)*.15;m=hp(m,34)+cr*.5
    w=lp(rng.normal(size=N),6000)*0;side=hp(np.roll(smp,int(.011*sr)),300)*.22
    st=np.stack([m+side,m-side],1);f=np.clip((n*bar-tt)/1.6,0,1);st*=f[:,None]
    st/=np.abs(st).max();wavfile.write(out,sr,(st*.89*32767).astype(np.int16))
    return tt,m
make('IFFTTFL',sys.argv[1])
