"""python3 sound.py -> audio/ar.wav : battle recordings (CC0) + synthesised hooves, drums, wind and score, timed to film.js"""
import numpy as np,subprocess,glob,os,wave
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;D=55;n=sr*D;r=np.random.default_rng(5);bed=np.zeros((n,2));mus=np.zeros((n,2))
rd=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
S={os.path.basename(p)[:-4]:(lambda x:x/(np.sqrt((x**2).mean())+1e-9)*.1)(rd(p)) for p in glob.glob('sfx/*.ogg')};SW=[k for k in S if k.startswith('sword')]
def f(x,lo=None,hi=None):
    if lo:x=sosfilt(butter(2,lo,'hp',fs=sr,output='sos'),x)
    if hi:x=sosfilt(butter(2,hi,'lp',fs=sr,output='sos'),x)
    return x
pit=lambda x,k:np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x);T=lambda d:np.arange(int(d*sr))/sr;N=lambda t:r.normal(size=len(t))
def fade(x,a=.01,b=.05):
    x=x.copy();a,b=min(int(a*sr),len(x)//2),min(int(b*sr),len(x)//2);x[:a]*=np.linspace(0,1,a);x[len(x)-b:]*=np.linspace(1,0,b);return x
def put(t,x,g=1,p=0,B=None):
    B=bed if B is None else B;i=int(t*sr);x=x[:max(0,n-i)]
    B[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.41;B[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.41
def hoof():
    t=T(.12);return f(N(t),70,r.uniform(500,1500))*np.exp(-t*45)+.8*np.sin(2*np.pi*r.uniform(60,95)*t)*np.exp(-t*38)
HF=[hoof() for _ in range(24)]
def gallop(a,b,g,horses,shape=lambda u:np.sin(np.pi*u)**.5):
    for _ in range(horses):
        p=r.uniform(-.9,.9);per=r.uniform(.42,.5);t=a+r.uniform(0,per);far=r.uniform(.35,1)
        while t<b:
            for d in(0,.09,.18):put(t+d+r.normal()*.008,HF[r.integers(24)],g*far*shape(np.clip((t-a)/(b-a),0,1))*r.uniform(.6,1),p)
            t+=per
def boom():
    t=T(3);return np.tanh(2*np.sin(2*np.pi*(34*t+70*(1-np.exp(-t*9))/9))*np.exp(-t*1.7)+.5*f(N(t),40,900)*np.exp(-t*6))*.5
def drum(k):
    t=T(.9);return (np.sin(2*np.pi*(62*k*t+3.2*(1-np.exp(-t*22))))*np.exp(-t*7)+.35*f(N(t),120,1400)*np.exp(-t*40))*.42
def whoosh(d=1.2):
    t=T(d);return f(N(t),250,2600)*np.sin(np.pi*(t/d)**1.6)**2*.16
def riser(d):
    t=T(d);return (f(N(t),500,5000)*.5+np.sin(2*np.pi*(90*t+60*t*t/d))*.3)*(t/d)**2.6*.3
def pad(fs,d,br=750):
    t=T(d);x=np.zeros(len(t))
    for q in fs:
        for e in(-.005,-.002,.003,.0055):x+=(q*(1+e)*t+r.random())%1-.5
    return f(x,45,br)*np.minimum(t/.9,1)*np.minimum((d-t)/.9,1)
def horn(q,d=1.9):
    t=T(d);v=q*(1+.004*np.sin(2*np.pi*5*t))*np.minimum(1,.94+t*.4);ph=2*np.pi*np.cumsum(v)/sr
    return f(sum(np.sin(ph*k)/k**1.1 for k in range(1,9)),90,1700)*np.minimum(t/.12,1)*np.minimum((d-t)/.4,1)*.09
# score in D minor with a lowered second (Phrygian colour)
d2,eb,f2,g2,a2,bb,c3,d3=73.4,77.8,87.3,98,110,116.5,130.8,146.8
for a,b,c in[(0,4,(d2/2,d2,a2)),(3.3,9.6,(d2,a2,d3)),(9,13,(eb,bb,d3)),(12.5,16.8,(g2,bb,d3)),(16.2,21.6,(d2,a2,f2*2)),(21,25,(bb/2,bb,d3)),(24.3,28.4,(f2,c3,f2*2)),(27.8,32.3,(g2,d3,g2*2)),(31.8,36,(d2/2,d2,a2)),(35.6,40.2,(eb,bb,eb*2)),(39.8,42.8,(d2/2,d2)),(42.4,49.6,(d2/2,d2,f2,a2)),(49,55,(d2,a2,d3,185))]:put(a,pad(c,b-a,1400 if a>48 else 750),.03,0,mus)
def beat(a,b,bpm,g,pat):
    s=60/bpm/2;t=a;i=0
    while t<b:
        h=pat[i%len(pat)]
        if h:put(t,drum(1 if h>.7 else 1.7),g*h,r.uniform(-.25,.25),mus)
        t+=s;i+=1
beat(9.6,16.6,92,.7,[1,0,.5,0,1,0,.6,.4]);beat(28,31.7,104,.75,[1,0,.5,.5,1,.4,.6,.5]);beat(32.9,39.6,120,.8,[1,.4,.5,.5]);beat(42.4,48.6,128,.95,[1,.5,.6,.5,1,.5,.9,.9])
for t,g in[(0,1),(1.8,.8),(6.3,.8),(15.1,.7),(16.6,.6),(21.3,.5),(24.9,.5),(32.05,.9),(42.5,1.2),(45.7,.7),(50.4,.9)]:put(t,boom(),g,0,mus)
for t,d in[(2.6,.9),(31,1),(41.3,1.2),(49.4,1)]:put(t,riser(d),.7,0,mus)
for t in(3.3,5.6,8.8,15.8,20.7,23.7,27.6,35.5,39.7,48.9):put(t,whoosh(),.9)
for a in(5.6,15.7,24):   # stones of the rising city
    for i in range(34):
        t=T(.35);put(a+2.2*(i/34)**.9,(f(N(t),90,1100)*np.exp(-t*22)+.6*np.sin(2*np.pi*80*t)*np.exp(-t*20))*.35*r.uniform(.3,.7),1,r.uniform(-.7,.7))
wind=lambda d:f(N(T(d)),120,700)*(.6+.4*np.sin(np.cumsum(r.normal(size=int(d*sr)))/sr*30))*.05
for a,b in((3.5,9),(17,28),(39.7,42.5),(49,55)):put(a,fade(wind(b-a),.8,.8),1,r.uniform(-.3,.3))
gallop(9.4,17,.16,9);gallop(28,32,.18,9)
gallop(32.8,41.5,.34,26);gallop(35.2,42.2,.36,28);gallop(40.7,45,.42,30)
def crowd(a,b,g):
    x=S['crowd_shouting_0']
    for k,p in((.86,-.7),(1,.6),(.78,-.1)):
        y=pit(x,k);y=np.tile(y,int((b-a)*sr/len(y))+2);o=r.integers(len(x)//2);put(a,fade(f(y[o:o+int((b-a)*sr)],180,4200),.6,.8),g,p)
def fight(a,b,g,dens):
    crowd(a,b,g*.5)
    for _ in range(int((b-a)*dens)):
        t=a+(b-a)*r.random();e=np.sin(np.pi*(t-a)/(b-a))**.4;far=r.random();put(t,f(fade(pit(S[SW[r.integers(len(SW))]],r.uniform(.75,1.25)),.002,.08),300,9000-6500*far),g*e*(.75-.6*far),r.uniform(-.9,.9))
fight(0,3.6,.9,14);crowd(33,36,.3);crowd(37,40,.25);fight(42.4,48.9,1,16)
put(32.6,horn(g2),1.1,-.3,mus);put(33.9,horn(a2*.98),.9,.3,mus);put(40.9,horn(d3),1.3,-.4,mus);put(41.5,horn(a2),1.3,.4,mus);put(50.3,horn(d3,2.6),.7,0,mus)
def verb(X,g):
    m=int(1.8*sr);ir=r.normal(size=(m,2))*np.exp(-np.arange(m)/sr*3.2)[:,None];w=np.stack([f(fftconvolve(X[:,c],ir[:,c])[:n],160,4500) for c in(0,1)],1);return X+w/np.abs(w).max()*np.abs(X).max()*g
M=verb(bed,.2)+verb(mus,.25)*1.4
sm=lambda x,c:sosfilt(butter(1,c,'lp',fs=sr,output='sos'),x)
lev=10*np.log10(np.maximum(sm((M**2).mean(1),1.2),1e-9));M*=(10**(sm(np.clip(.55*(-18-lev),-9,8),1.5)/20))[:,None]
M[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))[:,None];M=np.tanh(M*1.1)*.9
w=wave.open('audio/ar.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((M*32000).astype('<i2').tobytes());w.close()
print([round(20*np.log10(np.sqrt((M[int(t*sr):int((t+1)*sr)]**2).mean())),1) for t in range(0,55,3)])
