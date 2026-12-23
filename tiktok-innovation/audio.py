"""Original soundtrack, synthesised from scratch and locked to the scene's 120 bpm timeline."""
import sys, wave, numpy as np
SR=48000; DUR=20.0; N=int(SR*DUR); rng=np.random.default_rng(7)
mix=np.zeros((N,2))
def add(sig,t,vol=1.0,pan=0.0):
    i=int(round(t*SR))
    if i<0: sig=sig[-i:]; i=0
    sig=sig[:max(0,N-i)]
    mix[i:i+len(sig),0]+=sig*vol*np.sqrt((1-pan)/2)*1.414; mix[i:i+len(sig),1]+=sig*vol*np.sqrt((1+pan)/2)*1.414
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def fade(x,a=.002,r=.01):
    n=int(a*SR);x=x.copy();x[:n]*=np.linspace(0,1,n);n=int(r*SR);x[-n:]*=np.linspace(1,0,n);return x
def sweep(f0,f1,d,c=30):
    t=T(d);f=f1+(f0-f1)*np.exp(-t*c);return t,np.sin(2*np.pi*np.cumsum(f)/SR)
def noise(d,lo,hi):
    n=int(d*SR);F=np.fft.rfft(rng.standard_normal(n));fr=np.fft.rfftfreq(n,1/SR);F*=(fr>lo)&(fr<hi);x=np.fft.irfft(F,n);return x/np.abs(x).max()
def kick():t,x=sweep(170,48,.28);return fade(x*np.exp(-t*12))
def clap():
    t=T(.2);x=noise(.2,900,6500);return fade(x*(np.exp(-t*28)+.6*np.exp(-np.abs(t-.012)*400)))
def hat(d=.05):return fade(noise(d,7000,16000)*np.exp(-T(d)*70))
def marimba(m,d=.45):t=T(d);f=hz(m);return fade((np.sin(2*np.pi*f*t)*np.exp(-t*8)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*26)))
def bass(m,d=.22):t=T(d);f=hz(m);return fade(np.tanh(1.8*(np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t)))*np.exp(-t*6))
def thunk():
    t,x=sweep(260,70,.3,40);return fade(x*np.exp(-t*13)+.45*noise(.3,200,2400)*np.exp(-t*45))
def hop(step):
    t=T(.2);f=260*(1+.06*step)*(1+1.4*(t/.2)**2);return fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.2)**.6)
def uh(f,d,robot=False):                      # the two-note "nuh-uh"
    t=T(d);p=2*np.pi*np.cumsum(f*(1-.12*t/d))/SR
    if robot:return fade(np.sign(np.sin(p*4))*np.exp(-t*7)*.35)
    x=sum(np.sin(p*k)*np.exp(-((k*f-620)/330)**2)+.4*np.sin(p*k)*np.exp(-((k*f-1150)/260)**2) for k in range(1,14))
    return fade(x/np.abs(x).max()*np.sin(np.pi*np.clip(t/d,0,1))**.5,.008,.02)
beats=[0,2,3.5,5,6.5,8,9,10,11,12]; REVEAL,CODA=14,17.5
quiet=lambda t:13.5<=t<15.0 or 17.0<=t<17.5       # drums drop out before / during the reveal
roots=[45,45,41,43]                               # A  A  F  G, one bar each
tune=[(0,76),(.5,72),(.75,74),(1.25,69),(1.5,72)]
for b in range(40):
    t=b*.5
    if not quiet(t):
        add(kick(),t,.85)
        if b%2:add(clap(),t,.34)
        r=roots[(b//4)%4]
        add(bass(r-0),t,.34);add(bass(r+12,.14),t+.25,.24)
        if b%4==3:add(bass(r+7,.12),t+.375,.2)
    for h in (0,.25):
        if not quiet(t+h):add(hat(),t+h,.10 if h else .06,.3)
for bar in range(10):
    for o,m in tune:
        t=bar*2+o
        if not quiet(t):
            sh={41:-3,43:-2}.get(roots[bar%4],0);add(marimba(m+sh),t,.17,-.25);add(marimba(m+sh+12,.2),t+.125,.05,.4)
scale=[57,60,62,64,67,69,72,74,76,79,81]          # every new layer of the tower lands one step higher
for i,b in enumerate(beats+[CODA]):
    if i:add(hop(i),b-.22,.22);add(thunk(),b,.6);add(marimba(scale[i],.7),b,.38);add(marimba(scale[i]+7,.7),b,.2)
    q=.75 if i==0 else .34
    if i<10:add(uh(190,.13),b+q,.3);add(uh(148,.2),b+q+.19,.3)
add(uh(190,.13,True),CODA+1.0,.3);add(uh(148,.2,True),CODA+1.19,.3)
# reveal: whoosh out, then one hit per word
t=T(.7);add(fade(noise(.7,300,5000)*np.sin(np.pi*t/.7)**2),REVEAL-.2,.22)
add(kick(),REVEAL,.9)
for j,ch in enumerate([(57,64,69),(57,65,72),(59,67,74)]):
    for m in ch:add(marimba(m,.9),REVEAL+.25+j*.25,.24);add(bass(m-12,.3),REVEAL+.25+j*.25,.12)
    add(thunk(),REVEAL+.25+j*.25,.5);add(clap(),REVEAL+.25+j*.25,.25)
for j in range(4):add(uh(170-6*j,.13),REVEAL+1.35+j*.24,.12)
mix=np.tanh(mix*1.15);mix*=.89/np.abs(mix).max()
with wave.open(sys.argv[1],'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
