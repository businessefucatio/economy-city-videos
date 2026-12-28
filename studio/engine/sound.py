import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
import sys,importlib
F=importlib.import_module('film'+sys.argv[1])
SR=48000; TOTAL=F.TOTAL; N=int(TOTAL*SR); v,_=sf.read("voice.wav"); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3); rng=np.random.default_rng(2)
def add(b,s,at,g=1.):
    i=int(at*SR)
    if i<0: s=s[-i:]; i=0
    n=min(len(s),len(b)-i)
    if n>0: b[i:i+n]+=s[:n]*g
x=lambda d:np.arange(int(d*SR))/SR
def bp(s,lo,hi): return sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),s)
def lpf(s,f): return sosfilt(butter(2,f,fs=SR,output="sos"),s)
nz=lambda d:rng.normal(0,1,int(d*SR))
mid=lambda m:440*2**((m-69)/12)
def pluck(m,d=.45): t=x(d);f=mid(m); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-9*t)+.22*np.sin(8*np.pi*f*t)*np.exp(-22*t))*np.exp(-8*t)*np.minimum(1,t*600)
def bass(m,d=.3): t=x(d);f=mid(m); return np.tanh(1.6*np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-5*t)*np.minimum(1,t*300)*np.minimum(1,(d-t)*60)
def kick(): t=x(.22); return np.sin(2*np.pi*(48*t+9*(1-np.exp(-28*t))))*np.exp(-13*t)
def clap(): return bp(nz(.14),900,5200)*np.exp(-28*x(.14))
def hat(): return bp(nz(.05),7000,15000)*np.exp(-75*x(.05))
def cow(m,d=.26): t=x(d); f=mid(m); z=np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.4983*t)); return np.tanh(1.4*bp(z,500,5200))*np.exp(-11*t)*np.minimum(1,t*900)*.8
def pk(): t=x(.30); return np.tanh(4.2*np.sin(2*np.pi*(46*t+11*(1-np.exp(-26*t))))*np.exp(-8*t))*np.minimum(1,(.30-t)*60)
def sub8(m,d): t=x(d); return np.tanh(2.2*np.sin(2*np.pi*mid(m)*t))*np.exp(-2.2*t)*np.minimum(1,(d-t)*20)
def groove(t0,t1,bpm,chords,style):
    b=60/bpm;n=0;t=t0
    while t<t1-.02:
        c=chords[(n//16)%len(chords)]; s=n%16
        if style=="fun":
            if s in(0,3,6,8,11,14): add(mus,pluck(c[1+(n*5)%3]+12*((n//3)%2)),t,.30)
            if s in(0,6,8,14): add(mus,bass(c[0]-12),t,.42)
            if s%4==0: add(mus,kick(),t,.7)
            if s%8==4: add(mus,clap(),t,.32)
            if s%2==0: add(mus,hat(),t,.16)
        elif style in("phonk","plo","pdead"):
            R_=[0,0,3,0,7,0,5,3,0,0,3,0,10,7,5,3]; m_=69+R_[s]
            if style=="phonk":
                if s in(0,3,6,8,11,14): add(mus,pk(),t,1.05)
                if s in(4,12): add(mus,clap(),t,.55)
                add(mus,hat(),t,.20 if s%2==0 else .10)
                if s in(0,2,4,6,7,8,10,12,13,14): add(mus,cow(m_),t,.36)
                if s==0: add(mus,sub8(33 if (n//16)%2==0 else 29,.9),t,.55)
            elif style=="plo":
                if s in(0,8): add(mus,pk(),t,.55)
                if s in(4,12): add(mus,click(),t,.35)
                if s%4==2: add(mus,hat(),t,.16)
                if s in(0,4,7,12): add(mus,lpf(cow(m_-12),900),t,.42)
            else:
                if s in(0,): add(mus,sub8(33,1.1),t,.6)
                if s in(0,8): add(mus,lpf(cow(m_-12),500),t,.35)
        elif style=="sneak":
            if s in(0,4,8,12): add(mus,bass(c[0]-12+[0,3,5,6][s//4],.35),t,.5)
            if s in(2,6,10,14): add(mus,pluck(c[1]+12,.18),t,.16)
            if s in(4,12): add(mus,hat(),t,.35)
        else:
            if s%2==0: add(mus,bass(c[0]-12,.13),t,.45)
            add(mus,pluck(c[1+n%3]+12,.2),t,.22)
            if s%4==0: add(mus,kick(),t,.8)
            if s%8==4: add(mus,clap(),t,.4)
            add(mus,hat(),t,.14)
        n+=1;t+=b/4
C=[(48,60,64,67),(41,57,60,65),(45,57,60,64),(43,55,59,62)]; Cm=[(45,57,60,64),(44,56,59,63)]; OLD=[(50,62,65,69),(46,62,65,70)]
def ding(f=1320): t=x(.5); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t))*np.exp(-9*t)
def click(): return bp(nz(.05),1500,6000)*np.exp(-90*x(.05))
def boom(): t=x(.6); return np.sin(2*np.pi*(42*t+5*(1-np.exp(-20*t))))*np.exp(-7*t)+.5*lpf(nz(.6),900)*np.exp(-16*t)
def whoosh(d=.35): s=bp(nz(d),400,3000); return s*np.sin(np.linspace(0,np.pi,len(s)))**2
def pop(f=600): t=x(.1); return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-30*t)
def slide(a,b,d): t=x(d);f=np.linspace(a,b,len(t)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.linspace(0,np.pi,len(t)))**.5
def step(): return lpf(nz(.07),700)*np.exp(-50*x(.07))
def coin(): return ding(2100)*.6+np.roll(ding(2800),900)*.4
for f,s,e in ([] if getattr(F,"ONETAKE",0) else F.SHOTS[1:]): add(fx,whoosh(.3),s/30-.16,.16)
def cheer(d): t=x(d); return bp(nz(d),500,1900)*(.6+.4*np.sin(2*np.pi*7*t))*np.minimum(1,t*5)*np.minimum(1,(d-t)*4)
def splash(d=.6): return bp(nz(d),300,4200)*np.exp(-6*x(d))
K=lambda key,word,g=.8,n=0:add(fx,boom(),w(key,word,n),g)
P=lambda key,word,f=600,n=0:add(fx,pop(f),w(key,word,n),.25)
def flip(t0,g=.9): add(fx,whoosh(.3),t0-.1,.3); add(fx,boom(),t0+.15,g); add(fx,ding(1760),t0+.15,.18)
def moo(t0): add(fx,np.tanh(3*slide(150,105,.9)),t0,.10)
st,w=F.st,F.w
EV=F.SND if hasattr(F,"SND") else {}
GATES=EV.get("gates",[])
SH=(EV["sections"]+[TOTAL-.5]) if "sections" in EV else [s/30 for _,s,e in F.SHOTS]+[TOTAL-.5]; sty=EV.get("music",[]); PAL=dict(fun=(132,C),chill=(112,C),sneak=(96,Cm),race=(142,C),dark=(146,Cm),old=(112,OLD),phonk=(140,Cm),plo=(140,Cm),pdead=(140,Cm))
for i in range(len(SH)-1): n_=(sty[i] if i<len(sty) else ["fun","chill","sneak","race"][i%4]); b_,c_=PAL[n_]; groove(SH[i],SH[i+1]-.05,b_,c_,{"chill":"fun","old":"fun","dark":"race"}.get(n_,n_))

add(fx,boom(),.03,.6)
FXS=dict(boom=lambda t:add(fx,boom(),t,.95),pop=lambda t:add(fx,pop(560),t,.28),flip=lambda t:flip(t),cheer=lambda t:add(fx,cheer(1.3),t,.2),coins=lambda t:[add(fx,coin(),t+i*.09,.13) for i in range(8)],steps=lambda t:[add(fx,step(),t+i*.08,1.) for i in range(10)],ding=lambda t:add(fx,ding(1320),t,.24),sad=lambda t:add(fx,slide(420,140,.6),t,.13),up=lambda t:add(fx,slide(300,1100,.4),t,.12),crash=lambda t:[add(fx,bp(nz(.35),400,3500)*np.exp(-9*x(.35)),t+i*.13,.3) for i in range(4)],machine=lambda t:[add(fx,click()+step()[:len(click())],t+i*.14,.6) for i in range(12)],horn=lambda t:[add(fx,np.tanh(3*(np.sin(2*np.pi*392*x(.16))+np.sin(2*np.pi*494*x(.16))))*np.minimum(1,(.16-x(.16))*80),t+d,.07) for d in(0,.24)],pops=lambda t:[add(fx,pop(480+40*i),t+i*.05,.2) for i in range(12)],click=lambda t:add(fx,click(),t,.8),splash=lambda t:add(fx,splash(),t,.4),whoosh=lambda t:add(fx,whoosh(.45),t-.2,.4))
FXS.update(bell=lambda t:add(fx,(np.sin(2*np.pi*1180*x(.42))+np.sin(2*np.pi*1480*x(.42)))*(.6+.4*np.sign(np.sin(2*np.pi*22*x(.42))))*np.minimum(1,(.42-x(.42))*30),t,.07),squeak=lambda t:add(fx,slide(700,1250,.16),t,.12),crowd=lambda t:add(fx,cheer(1.6)[::-1],t,.16),down=lambda t:add(fx,slide(900,160,.5),t,.12))
for nm,tt in EV.get("fx",[]): FXS[nm](tt)
for l in F.TM["lines"]:
    for word,p,q in l["words"]:
        if "fuck" in word.lower(): add(fx,boom(),p,.9)
mus=mus[:N];fx=fx[:N];v=np.pad(v,(0,max(0,N-len(v))))[:N]
env=lpf(np.abs(v),6); duck=1-.45*np.clip(env/np.percentile(env,80),0,1)
gate=np.ones(N)
for a_,b_ in GATES: gate[int(a_*SR):int(b_*SR)]=0
gate=np.convolve(gate[::48],np.ones(20)/20,'same').repeat(48)[:N] # gate[int((no-.05)*SR):int((so-.05)*SR)]=0; gate[int((im-.08)*SR):int((bi-.05)*SR)]=0; gate[int((un-.05)*SR):int((to-.03)*SR)]=0; gate=np.convolve(gate[::48],np.ones(20)/20,'same').repeat(48)[:N]
mus=mus*0  # NO MUSIC: user adds it in TikTok (25 Dec)
clean=v.copy(); n=0
for l in F.TM["lines"]:
    for word,p,q in l["words"]:
        if "fuck" in word.lower():
            i0,i1=int((p+.02)*SR),int((q+.02)*SR); L=i1-i0; e=np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/240); clean[i0:i1]=clean[i0:i1]*(1-e)+.22*np.sin(2*np.pi*1000*np.arange(L)/SR)*e; n+=1; print(word,round(p,2),round(q,2))
for nm,vv in(("mix",v),("mix_clean",clean)): sf.write(nm+".wav",np.stack([np.tanh(vv*.95+mus+fx*.5)]*2,1),SR)
print("ok",n,"bleeps")
