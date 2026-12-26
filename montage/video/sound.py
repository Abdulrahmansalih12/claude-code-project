# Synthesised sound, timed to the same events as index.html. Needs numpy only.
import numpy as np, wave, sys
SR=48000; N=SR*15; m=np.zeros(N); rg=np.random.default_rng(4)
def add(t,s,g):
    i=int(t*SR); s=s[:N-i]; m[i:i+len(s)]+=g*s
def tt(d): return np.arange(int(d*SR))/SR
def thud(f=70,d=.4):
    t=tt(d); return np.sin(2*np.pi*(f*t+f*1.6*.05*(1-np.exp(-t/.05))))*np.exp(-t/.11)+.25*rg.normal(size=len(t))*np.exp(-t/.012)
def tick(f=1500):
    t=tt(.09); return np.sin(2*np.pi*f*t)*np.exp(-t/.016)
def swish(d=.45):
    t=tt(d); n=rg.normal(size=len(t)); n=np.convolve(n,np.ones(14)/14,'same')*2.2; return n*np.sin(np.pi*t/d)**2
def bell(f,d=1.4):
    t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t/.35)
for i in range(6,16): add(-.75+i*.13+.02,tick(1100-45*i),.16)
add(.02,thud(60),.6); add(.4,thud(80),.35)
for t in (2.25,6.8,11.45): add(t,swish(),.34)
for i,t in enumerate((3.9,4.4,4.9,5.4,5.9)): add(t,thud(82-7*i,.5),.75)
add(6.05,thud(42,.9),.8)
for i in range(8): add(7.5+i*.06,tick(900+90*i),.16)
for t in (9.0,9.4,9.8,10.2,10.6): add(t,thud(120,.2),.32); add(t,tick(700),.12)
add(10.95,bell(587),.16)
for t,f in ((11.9,392),(12.4,494),(12.95,587)): add(t,bell(f,2),.2)
# quiet pulse, silent while the first account is dead
for k in range(30):
    t=k*.5
    if not 5.9<t<7.4 and t<13.5: add(t,thud(50,.25),.13)
m*=np.minimum(1,(15-np.arange(N)/SR)/.5); m=np.tanh(m*1.3); m*=.8/np.abs(m).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
