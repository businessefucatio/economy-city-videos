import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
br=W("a","paintbrush"); lds=W("a","loads"); eat=W("b","eats"); blu=W("c","blue"); tub_=W("c","tubes"); pai=W("d","starts"); flo=W("d","floor"); zk=W("d","zookeeper"); pic=W("e","pictures"); mes=W("f","mess"); did=W("f","chimp"); bin_=W("g","bin"); nop=W("g","nope"); fou=W("g","four"); gal=W("h","gallery"); hng=W("h","hangs"); rp=W("w","people"); mad=W("i","mad"); sca=W("i","scared"); too=W("i","paint"); exp_=W("j","experts"); star_=W("j","stare"); hmm=W("j","hmm"); lov=W("k","love"); bal=W("l","ballet"); ate=W("m","ate"); npr=W("n","newspaper"); que=W("n","question"); mod=W("o","modern"); chp=W("o","chimp"); fak=W("p","fake"); mys=W("p","mystery"); fra=W("p","france"); hat=W("q","hates"); ape=W("q","ape"); jok=W("r","insult"); rig=W("r","right"); buy=W("s","buys"); nin=W("s","ninety"); tru=W("t","truth"); zoo=W("t","zoo"); swe=W("u","sweden"); sor=W("v","sorry"); np2=W("v","nope"); bes=W("v","best"); sho=W("v","show")
Z,G,B_,N,M,F,Q=0.,48.,96.,144.,192.,240.,288.
CAM=autocam([(0,Z+.2,16.4,5.0),(br-.2,Z+1.0,12.6,4.9),(lds-.1,Z+.2,17,5.0),(b("b")-.1,Z+.9,9.6,4.4,.6),(b("c")-.1,Z+.6,14,4.6),(tub_-.3,Z+.6,17.5,5.4),(b("d")-.1,Z,18,5.2),(flo-.5,Z+.2,15.5,4.2,3.4),(zk-.4,Z-3.2,13,4.8),(b("e")-.1,Z+.6,18.5,6.0),(b("f")-.1,Z+.6,20.5,7.2),(did-.4,Z+.4,16.5,6.4),
(b("g")-.1,Z,18,5.6),(fou-.2,Z,20,7.0),(b("h")-.1,G,24,7.4),(hng-.1,G,19,6.4),(b("w")-.1,G+10.5,18,6.6),(b("i")-.1,Q,17,5.6),(sca-.2,Q,14.5,5.4),(W("i","did")-.1,Q,16.5,5.6),(b("j")-.1,G,21,6.6),(star_-.1,G-1.0,15,5.4),(b("k")-.1,G,21,6.6),(b("l")-.1,G+1,15.5,5.6),(bal-.45,B_,17,5.6),(b("m")-.1,Z+.9,10.5,4.5,.6),
(b("n")-.1,N,19,6.0),(npr-.2,N,16.5,5.8),(que-.35,N,18.5,6.4),(b("o")-.1,M,22,7.2),(chp-.4,M,18.5,6.8),(b("p")-.1,F,20,6.6),(mys-.1,F,17.5,6.4),(fra-.1,F,20.5,7.0),(b("q")-.1,G-1,17.5,6.2),(ape-.4,G-1,14.5,5.8),(b("r")-.1,G-1,17.5,6.4),(rig-.4,G-1,15.5,6.2),(b("s")-.1,G,19,6.4),(nin-.1,G,16.5,6.2),(b("t")-.1,G,20.5,6.6),(W("t","your")-.1,G+.6,16,5.4),(zoo-.35,G,19.5,6.4),(b("u")-.1,G,23.5,7.4),(b("v")-.1,G+1,16.5,5.8),(np2-.1,G+1,14.5,5.5),(bes-.4,G,20,6.4),(sho+.1,G+.6,19.5,6.2)],END)
POT=lambda sc,m,c,s=1.:(sc.cy(.5*s,.8*s,m@T(0,.4*s,0),"D7DCE3",n=18,spec=1.),sc.cy(.44*s,.1*s,m@T(0,.8*s,0),c,n=18))
def keeper(sc,m,kind="flat",pose=None): h=k.person(sc,m,"4D7C3A",kind,3,pose,hat="cowboy",legs="6B5B3A",hair="D9A441"); sc.panel(1.5,.6,h@T(0,-1.41,.515),k.label(("ZOO",),300,120,"FFFFFF","14161F"),.3); return h
TT=[0]
def cage(sc,X):
    sc.bx(30,.1,24,T(X,.02,-1),"D8B26A",0); sc.bx(24,13,.5,T(X,6.5,-8.6),"2F8F83",.05); [sc.cy(.13,13,T(X-11.4+1.52*i,6.5,-7.6),"3B3F4A",n=8,spec=1.) for i in range(16)]; sc.bx(24.4,.6,1.4,T(X,13.1,-8.2),"3B3F4A",.05); TT[0]>tub_-.4 and board(sc,T(X,15.0,-8)@S(P(TT[0],tub_-.4)),("ZOO",),"16A34A",8,2.6)
    sc.cy(.35,9,T(X-8.8,4.5,-4.4),"7A4A26",n=12); sc.bx(5,.35,.35,T(X-8.0,7.6,-4.4)@RZ(.2),"7A4A26",.05); [sc.sp(1.5,1.0,1.4,T(X-9.4+1.5*i,9.4+.5*(i%2),-4.6),"3FA34D") for i in range(3)]; sc.sp(1.8,.9,1.3,T(X+9,.4,-5),"8A8F99")
def zooo(sc,t):
    X=Z; TT[0]=t; cage(sc,X); [banana(sc,T(X+4.4+.55*i,.35,3.4-.3*i)@RY(.5*i),.6) for i in range(3)]
    if t<b("b")-.05 or b("m")-.6<t<b("n")+.4:
        late=t>b("b"); 
        if not late:
            g=E_(t,.1,br); [POT(sc,T(X+3.4+1.15*(i%3),0,2.9-1.2*(i//3)),CC[(i+1)%5],1.1*P(t,lds-.15+.07*i)) for i in range(6) if t>lds-.2+.07*i]
            hd=dave(sc,T(X-2.2,0,1.5)@RY(.75),"happy",dict(la=(.4,.1,.4),ra=(1.7,-.1,.0),iry=(lambda q:brush(sc,q@T(0,-.1,0)@RX(1.7)@T(0,.7,.3),"1D4ED8",1.25)) if t<br+.15 else None)); chimp(sc,T(X+1.9,.16*abs(sin(t*9)),1.5)@RY(-.55),t,"shock" if t<br else "happy",dict(la=(.6+.3*sin(t*9),.3,.9),ra=(.5,.2,.9)) if t<br+.15 else dict(la=(2.3,.0,.2),ra=(.5,.2,.9),ily=lambda q:brush(sc,q@T(0,-.1,.2)@RX(2.6),"1D4ED8",1.05)),tilt=.12*sin(t*5))
        else: eater(sc,t,X)
        return
    if t<b("d")-.05: eater(sc,t,X); return
    if t<b("e")-.05:
        q=E_(t,flo-.6,flo+.4); [sc.cy(.5+.5*H(i),.05+.004*i,T(X-4+9*H(i+3),.08,1.4+3.2*H(i+6)),["1D4ED8","2563EB","DC2626","F59E0B"][i%4],n=16) for i in range(int(20*q))]; sp=E_(t,zk-.1,zk+.35)
        kp=T(X-4.0,0,.9)@RY(.45); keeper(sc,kp,"flat" if t<zk-.1 else "shock",None if t<zk-.1 else UP); [sc.sp(.2+.2*H(i),.2+.16*H(i+1),.08,kp@T(-.85+1.7*H(i+5),2.1+3.0*H(i+8),.55 if i%2 else .62),"1D4ED8" if i%3 else "DC2626") for i in range(int(16*sp))]
        chx=X+1.2-2.4*E_(t,zk-.7,zk-.1); sw=2.2*sin(t*8); chimp(sc,T(chx,.2*abs(sin(t*10)),1.8)@RY(-.7 if t>zk-.6 else 0),t,"happy",dict(la=(.5,.4,.8),ra=(1.3+.5*sin(t*13),.3*sin(t*9),.2),iry=lambda q:brush(sc,q@T(0,-.1,.3)@RX(2.2),"1D4ED8",1.1)),.8); puff(sc,t,zk,(X-3.4,4.4,1.6),12,"1D4ED8",6); puff(sc,t,flo-.3,(X+1,1,3),12,"1D4ED8",6)
        [POT(sc,T(X+4.4+1.1*(i%2),0,2.6-1.2*(i//2)),CC[(i+1)%5],1.1) for i in range(4)]; return
    # paintings on easels
    n4=t>b("g")-.05; done_=lambda i:1. if t>b("f")-.2 else E_(t,b("e")+.12*i,pic+.3+.12*i)
    for i,x in enumerate((-4.3,0,4.3)): easel(sc,T(X+x,0,-3.6)); daub(sc,T(X+x,5.1,-3.2)@RX(-.06),3.5,4.0,i+1,done_(i))
    if n4:
        for i in range(4):
            if t>fou-.25+.12*i: x=X-3.6+2.4*i; q=E_(t,fou-.25+.12*i,fou+.1+.12*i); daub(sc,T(x,9.4+.12*sin(t*5+i),-1.6)@S(.02+.98*q),1.5,2.1,i+1,1.,"FFC928")
        bx=T(X+3.0,0,1.8); sc.cy(1.0,2.2,bx@T(0,1.1,0),"6B7280",1.2,n=20); gone=t>nop-.05; [sc.bx(3.2,.5,.3,bx@T(0,1.6,1.5)@S(P(t,nop-.05))@RZ(a),"DC2626",.05) for a in(-.7,.7)] if gone else None
        pb_(sc,t,bin_-.1,X+1.9,8.6,1.0,("BIN?",),"DC2626",3.6,1.6,nop-.05)
        dave(sc,T(X-1.6,0,1.9)@RY(.3),"flat" if t<nop else "smirk",dict(la=(.4,.1,.5),ra=(1.75,-.1,.3),iry=lambda q:daub(sc,q@T(.4,-.5,.3)@RX(1.5),2.4,1.9,3,1.)) if t<nop else dict(la=(2.6,.2,.2),ra=(2.6,.2,.2))); chimp(sc,T(X-4.0,.0,.6)@RY(.4),t,"happy",dict(la=(1.8+.6*sin(t*13),-.3,.6),ra=(1.8+.6*sin(t*13),-.3,.6)),.6)
    else:
        chimp(sc,T(X+2.2,.3*abs(sin(t*10)),1.2)@RY(2.6 if t<b("f") else -.3),t,"happy",dict(la=(.5,.3,.7),ra=(1.9+.5*sin(t*15),.1,.2),iry=lambda q:brush(sc,q@T(0,-.1,.3)@RX(2.3),"1D4ED8",1.1)),.7); dave(sc,T(X-2.4,0,1.8)@RY(.5),"flat" if t<b("f") else "shock",None if t<b("f") else dict(la=(.5,.1,1.9),ra=(2.2,0,1.9)))
        pb_(sc,t,mes-.15,X,10.6,-2.4,("WHAT A MESS",),"DC2626",7.6,2.0,did-.35); pb_(sc,t,did-.3,X,10.0,-2.0,("BY A CHIMP",),"8B45E0",6.6,1.9)
def suck(sc,h,bite=0.): tube(sc,h@T(1.15+.1*bite,-.42+.06*bite,1.42)@RY(-.25)@RZ(1.35),"1D4ED8",.78)
def eater(sc,t,X):
    c=t>b("c")-.05 and t<b("d"); mm=t>b("m")-.7; bite=.5+.5*sin(t*(12 if not c else 15)); h=chimp(sc,T(X+1.0,0,1.5),t,"happy",dict(la=(.5,.3,1.2),ra=(1.5+.12*bite,-.1,.75)),.55 if not c else .75+.25*E_(t,blu,tub_),tilt=.08*sin(t*9))
    suck(sc,h,bite)
    [sc.sp(.12,.12,.12,T(X+1.0+1.6*(H(i)-.5)*2*u,4.2+1.2*u-3.4*u*u,2.8+.6*u),"1D4ED8") for i in range(7) for u in[(t*1.4+i/7)%1]]
    if mm: pb_(sc,t,ate-.35,X+.9,7.1,.4,("ARTIST",),"16A34A",4.0,1.2); return
    if not c: dave(sc,T(X-2.9,0,.4)@RY(.6),"shock",UP); pb_(sc,t,eat+.2,X+.9,7.0,.2,("NOT FOOD!",),"DC2626",4.2,1.2)
    else:
        dave(sc,T(X-3.4,0,1.0)@RY(.6),"shock",dict(la=(2.6,0,1.7),ra=(2.6,0,1.7))); n_=int(1+9*E_(t,blu,tub_+.5)); [tube(sc,T(X+3.4+1.05*(i%3)-.2*(i//3),.5+.75*(i//3),2.6-.3*(i%2))@RZ(1.4+.3*sin(i*3)),"1D4ED8",.7) for i in range(n_)]
        pb_(sc,t,tub_-.1,X+.6,8.6,.0,("DON'T EAT PAINT!",),"DC2626",6.6,1.6)
def critic(sc,i,m,kind="flat",pose=None):
    h=k.person(sc,m,["14161F","7C2D5B","1E3A8A","4B5563"][i%4],kind,[0,3,1,4][i%4],pose,hair=["8A8F99","E5E7EB","3A2418","111111"][i%4],hat="bun" if i==1 else None,extra="stache" if i in(0,2) else "",legs="17171C"); i!=1 and (sc.cy(.86,.2,h@T(-.1,.82,0)@RZ(.12),["DC2626","","0EA5A4","8B45E0"][i%4],n=22),sc.sp(.12,.14,.12,h@T(-.12,1.0,0),"14161F")); [sc.cy(.27,.06,h@T(q*.29,.12,.7)@RX(pi/2),"14161F",n=16) for q in(-1,1)] if i==3 else None; return h
HMM=lambda t,i:dict(la=(1.2,-.5,1.4),ra=(2.05+.08*sin(t*6+i),-.35,1.45))
GP=(-4.05,-1.35,1.35,4.05)
def gallery(sc,t):
    X=G; sc.bx(44,.3,20,T(X+3,-.02,-1),"C08A4E",.02,spec=.6); sc.bx(44,17,.5,T(X+3,8.5,-7.4),"B4304A",.05); sc.bx(44,.7,.7,T(X+3,.6,-7.0),"FFFFFF",.05); sc.bx(44,.6,.7,T(X+3,16.4,-7.0),"FFC928",.05)
    [ (sc.cy(.35,.6,T(X+x*1.05,14.6,-4.6)@RX(-.5),"14161F",n=14),sc.sp(.24,.24,.2,T(X+x*1.05,14.3,-4.7),"FFF6D8",emis=2)) for x in GP]
    for i,x in enumerate(GP):
        q=1. if t>b("w") else E_(t,hng-.15+.14*i,hng+.2+.14*i); big=1+.12*(bes-.4<t and i==2)*(1+.0*t); t>hng-.2+.14*i and daub(sc,T(X+x,8.3+7*(1-q),-6.9)@S(big),1.75,2.6,i+1,1.,"FFC928"); t>hng+.4 and sc.bx(.9,.3,.06,T(X+x,6.0,-7.1),"FFFFFF",.02)
    # real paintings further right
    for j,x in enumerate((9.0,13.4)):
        m=T(X+x,8.4,-6.95); sc.bx(4.0,3.4,.25,m@T(0,0,-.05),"FFC928",.08,spec=.7); sc.bx(3.5,2.9,.2,m,("BFE3FF","FFE2B8")[j],.02)
        if j==0: sc.bx(3.5,1.0,.06,m@T(0,-.95,.12),"3FA34D",0); sc.sp(.42,.42,.06,m@T(1.0,.8,.14),"FFD23F"); sc.bx(.9,.8,.08,m@T(-.7,-.2,.14),"DC2626",.02); sc.bx(.65,.65,.07,m@T(-.7,.25,.13)@RZ(pi/4),"6B3E1F",.01)
        else: sc.cy(.6,.08,m@T(0,-.3,.12)@RX(pi/2),"2B6BF3",n=20); [sc.sp(.3,.3,.07,m@T(.55*math.cos(a),.55+.35*sin(a),.15),c) for a,c in((0,"DC2626"),(1.6,"F25BA6"),(3.1,"F59E0B"))]
    if t<b("w")-.1:
        q=E_(t,b("h"),gal+.1); pb_(sc,t,gal-.2,X,12.5,-6.2,("ART GALLERY",),"1E3A8A",9.0,2.0); dave(sc,T(X-5.0+4.6*q,.25*abs(sin(t*10))*(q<1),1.8)@RY(.9*(1-q)),"smirk",dict(la=(1.5,.0,.3),ra=(1.5,.0,.3)) if t<hng-.1 else dict(la=(2.7,.2,.1),ra=(2.7,.2,.1))); t<hng-.1 and daub(sc,T(X-5.0+4.6*q+.3,3.6,3.6)@RY(.6*(1-q)),2.1,2.4,2,1.,"FFC928"); return
    if t<b("j")-.2: 
        critic(sc,1,T(X+13.2,0,-1)@RY(2.6),"happy"); dave(sc,T(X+7.6,0,1.2)@RY(.3),"smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); pb_(sc,t,rp-.7,X+10.9,11.9,-5.8,("PROPER ART",),"16A34A",7.4,1.8); return
    if t>b("u")-.1 and t<b("v")-.1: pb_(sc,t,swe-.15,X,13.0,-5.6,("SWEDEN, 1964",),"1E3A8A",9.4,2.2); ms=T(X,15.6,-4.0)@S(P(t,swe-.1)*.95); sc.bx(3.4,2.2,.1,ms,"2563A8",.02); sc.bx(3.4,.45,.16,ms,"FFD23F",.0); sc.bx(.45,2.2,.16,ms@T(-.6,0,0),"FFD23F",.0)
    hate=b("q")-.4<t<b("s")-.15; love=b("k")-.1<t<b("l")+.0; tr=t>b("t")-.3; fin=t>b("v")-.3
    if hate:
        critic(sc,3,T(X-1.4,0,2.0),"angry" if t<b("r") else "smirk" if t<rig-.3 else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<ape-.3 else dict(la=(.4,.2,.8),ra=(1.7+.1*sin(t*12),.5,.2)) if t<rig-.3 else CHEER(t)); pb_(sc,t,hat-.15,X-1,10.8,-5.4,("RUBBISH!",),"DC2626",6.4,1.8,ape-.5); bub(sc,t,ape-.35,X-1.0,8.4,.6,("ONLY AN APE","COULD DO THIS"),"DC2626",6.2,2.3,b("r")-.1,1); [critic(sc,i,T(X-5.0+7.4*j,0,.2)@RY(.5-1.0*j),"shock",None) for j,i in enumerate((0,2))]
        pb_(sc,t,jok-.2,X-1,9.0,-.4,("HOW RUDE!",),"8B45E0",4.6,1.6,rig-.45); pb_(sc,t,rig-.3,X-1,9.0,-.4,("CORRECT!",),"16A34A",6.0,1.9); conf(sc,t,rig,X-1,0,30); return
    if b("s")-.2<t<b("t")-.2:
        sold=t>buy+.1; critic(sc,1,T(X+1.9,.35*abs(sin(t*9)),1.8)@RY(-.3),"happy",dict(la=(1.6,.1,.4),ra=(1.6,.1,.4))); daub(sc,T(X+1.5,3.6,3.4)@RY(-.2)@S(.9),2.4,2.2,3,1.,"FFC928") if sold else None; dave(sc,T(X-2.6,0,1.8)@RY(.4),"shock" if t<nin else "happy",UP if t<nin else dict(la=(.4,.1,.5),ra=(1.7,.1,.5),iry=lambda q:bills(sc,q@T(0,-.2,.2)@RX(.6),4)))
        pb_(sc,t,buy,X+1.35,8.3,-6.2,("SOLD",),"DC2626",3.0,1.2); pb_(sc,t,nin-.1,X,10.9,-5.2,("$90",),"16A34A",5.4,2.3); return
    if tr and not fin:
        c=E_(t,tru-.1,tru+.5); [critic(sc,i,T(X+x,.0,z)@RY(r),"happy" if t<tru else "shock",HMM(t,i) if t<tru else UP) for i,x,z,r in((0,-5.2,1.0,.6),(1,-2.9,-1.0,.4),(2,4.9,1.0,-.6))]; dave(sc,T(X-1.3,0,2.2)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(1.75,.6,.1)))
        t>tru-.15 and chimp(sc,T(X+1.9+5.5*(1-c),.45*abs(sin(t*9))*(1 if t<b("u") else .5),2.0)@RY(-.3*c-1.2*(1-c)),t,"happy",dict(la=(.3,2.3+.3*sin(t*10),.2),ra=(.3,2.3+.3*sin(t*10+1),.2)) if c>.98 else dict(la=(.8,.3,.6),ra=(.8,.3,.6)),.7); pb_(sc,t,W("t","your"),X+.5,10.7,-5.2,("THE ARTIST",),"8B45E0",6.4,1.8,zoo-.3); pb_(sc,t,zoo-.2,X,10.9,-5.2,("LIVES IN A ZOO",),"16A34A",8.4,1.9,b("u")-.05); return
    if fin:
        kd="shock" if t<np2 else "smirk"; critic(sc,0,T(X+1.0,0,2.2),kd if t<bes else "happy",dict(la=(.4,.1,.6),ra=(.4,.1,.6)) if t<np2-.05 else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<bes-.2 else dict(la=(.4,.1,.5),ra=(2.95,.12,.1+.1*sin(t*9)))); pb_(sc,t,sor-.15,X+1,8.4,.4,("SORRY?",),"8B45E0",4.2,1.4,np2-.1); bub(sc,t,np2-.05,X+1.2,8.2,.8,("NOPE.",),"DC2626",3.8,1.5,bes-.45)
        pb_(sc,t,bes-.3,X,11.3,-5.2,("BEST IN SHOW",),"16A34A",8.0,1.9); conf(sc,t,bes,X,0,44); suck(sc,chimp(sc,T(X+3.9,.4*abs(sin(t*9))*(t>bes),1.6)@RY(-.4),t,"happy",dict(la=(.6,.3,1.),ra=(1.5+.1*sin(t*15),-.1,.75)),.8),.5+.5*sin(t*15)); dave(sc,T(X-3.0,0,1.6)@RY(.4),"happy" if t>bes else "smirk",CHEER(t) if t>bes else None)
        if t>bes: r=T(X+1.35,6.5,-6.3)@S(P(t,bes)); sc.cy(.75,.2,r@RX(pi/2),"DC2626",n=20); sc.cy(.5,.26,r@RX(pi/2),"FFD23F",n=20); [sc.bx(.4,1.2,.1,r@T(q*.3,-.95,0)@RZ(q*.2),"DC2626",.02) for q in(-1,1)]
        return
    for j,(i,x,z) in enumerate(((0,1.0,2.0),(1,-3.6,1.0),(2,4.6,.8),(3,-1.4,.0))):
        c=E_(t,b("j")-.2+.1*j,exp_+.3+.1*j) if t<b("k") else 1.; critic(sc,i,T(X+x+9*(1-c)*(1 if x>0 else -1),.2*abs(sin(t*10+j))*(c<1)+.45*abs(sin(t*9+j))*love,z)@RY((-.25 if x>0 else .25)+(-1.2 if x>0 else 1.2)*(1-c)),"flat" if t<b("k")-.05 else "happy",None if c<1 else HMM(t,i) if t<b("k")-.05 else CHEER(t,j) if love or i!=0 else dict(la=(1.2,.6,.4),ra=(2.3+.2*sin(t*8),.4,.3)))
    pb_(sc,t,hmm-.2,X-.4,8.6,.6,("HMM...",),"8B45E0",4.4,1.5,b("k")-.1); pb_(sc,t,lov-.15,X,11.0,-5.0,("THEY LOVE IT!",),"16A34A",8.4,2.0,b("l")); love and conf(sc,t,lov,X,0,34)
def ballet(sc,t):
    X=B_; sc.bx(26,1.0,14,T(X,.5,-1),"8A5A33",.05,spec=.8); sc.bx(26,20,.5,T(X,10,-8),"3B1D5E",.05); [sc.bx(1.3,17,.8,T(X+q*(5.6+1.25*i),8.5,-3.4-.2*(i%2)),"DC2626" if i%2 else "B91C1C",.3) for q in(-1,1) for i in range(5)]; sc.bx(24,2.4,.9,T(X,15.2,-3),"DC2626",.3); sc.cy(3.6,.08,T(X,1.04,.6),"FFF0B8",n=36,emis=.5)
    a=t*7; y=1.05+.7*abs(sin(t*5)); m=T(X,y,.6)@RY(a if t>bal-.1 else .4*sin(t*4)); h=chimp(sc,m,t,"happy",dict(la=(2.9,.45,.5),ra=(2.9,.45,.5),ll=(0,0),rl=(.9,1.5)),.6); sc.cy(2.1,.18,m@T(0,2.1,0),"F9A8D4",.9,n=30); sc.cy(1.75,.18,m@T(0,2.3,0),"FBCFE8",.85,n=30); sc.bx(2.08,1.3,1.08,m@T(0,3.1,0),"F472B6",.1); sc.sp(.24,.18,.2,h@T(.3,.95,.2),"F472B6"); [sc.sp(.34,.2,.14,h@T(q*.3,1.0,.2),"EC4899") for q in(-1,1)]
    [star(sc,T(X-4+8*H(i),6+5*H(i+3)+.3*sin(t*4+i),-2),.35*(.6+.4*sin(t*8+i*2))) for i in range(9)]; pb_(sc,t,bal-.1,X,10.2,-1.8,("BALLET DANCER",),"C026D3",7.8,1.9)
def paper_(sc,t):
    X=N; room(sc,X,"0F766E","8A6B45",26); sc.bx(9.4,.4,3.0,T(X,2.9,1.0),"8A5A33",.05); [sc.bx(.5,2.9,2.4,T(X+q*4.2,1.45,1.0),"6B3E1F",.04) for q in(-1,1)]
    q_=t>que-.3; m=T(X+1.8,8.1,-4.6)@RZ(.03)@S(P(t,b("n")+.1)); sc.bx(6.4,7.4,.25,m,"F6F1E1",.04); plate(sc,m@T(0,2.8,.14),5.8,1.3,("DAILY NEWS",),"F6F1E1","14161F",.4); sc.bx(5.6,2.6,.08,m@T(0,.6,.12),"B7BCC8",.02); [sc.bx(5.4-.8*(i%3),.24,.05,m@T(-.2,-1.3-.55*i,.14),"9AA2B2",.01) for i in range(4)]; civ(sc,1,m@T(0,-1.6,.1)@S(.55,.55,.12),"smirk") if 0 else None
    dave(sc,T(X-2.0,1.0,-.6)@RY(.2),"smirk",dict(la=(1.35+.35*sin(t*24),.1,.6),ra=(1.35-.35*sin(t*24),-.1,.6)) if not q_ else dict(la=(1.2,-.4,1.3),ra=(2.05,-.35,1.45))); sc.bx(2.2,.9,1.4,T(X-1.9,3.5,1.1),"14161F",.12); sc.bx(1.7,1.0,.08,T(X-1.9,4.05,.6)@RX(-.2),"FFFFFF",.02); [sc.bx(.24,.1,.2,T(X-2.7+.32*i,3.98,1.5),"FFFFFF",.02) for i in range(6)]
    pb_(sc,t,npr-.25,X-.2,13.1,-3.8,("NEWSPAPER MAN",),"1E3A8A",7.6,1.7,que-.35); q_ and board(sc,T(X-3.0,8.3+.15*sin(t*5),.0)@S(P(t,que-.25)),("?",),"C2410C",2.6,2.6)
def quiz(sc,t):
    X=M; sc.bx(26,.3,16,T(X,.0,-1),"4C1D95",.02,spec=.6); sc.bx(26,20,.5,T(X,10,-7.6),"5B21B6",.05); [sc.bx(.5,18,.3,T(X-11+3.1*i,9,-7.2),"7C3AED",.05) for i in range(8)]
    for q,ls,t0,c in((-1,("MODERN ART",),mod,"2B6BF3"),(1,("CHIMP",),chp,"C2410C")): easel(sc,T(X+q*2.65,2.2,-3.6)); daub(sc,T(X+q*2.65,8.2,-3.0)@RX(-.05),3.9,4.2,6 if q<0 else 3,1.,"FFC928"); pb_(sc,t,t0-.15,X+q*2.65,11.9,-2.6,ls,c,4.9,1.5)
    critic(sc,0,T(X,0,2.0)@RY(.7*sin(t*3.2)),"flat" if t<chp else "shock",HMM(t,0) if t<chp else UP); [board(sc,T(X-1.3+2.6*i,6.2+.25*sin(t*6+i),1.6)@S(.02+.8*P(t,W("o","tell")+.12*i)),("?",),"DC2626",1.5,1.5) for i in range(2)]
def france(sc,t):
    X=F; room(sc,X,"1D4ED8","B98A5A",26,18); g=t>fra-.2; eiffel(sc,T(X+4.2,0,-4.0),.95*P(t,fra-.15)) if g else None; m=T(X-.4,7.4,-3.6)
    sc.bx(6.0,7.4,.35,m,"FFC928",.1); sc.bx(5.4,6.8,.3,m@T(0,0,.08),"F3E8D2",.04); sc.sp(1.15,1.3,.2,m@T(0,.3,.25),"14161F"); sc.bx(3.2,2.0,.2,m@T(0,-2.0,.2),"14161F",.4); sc.cy(1.5,.45,m@T(-.1,1.55,.3)@RZ(.1),"DC2626",n=26); sc.sp(.18,.2,.18,m@T(-.15,1.9,.3),"DC2626"); plate(sc,m@T(0,.2,.5),1.2,1.5,("?",),"14161F","FFFFFF",.9)
    pb_(sc,t,fak-.1,X-.2,12.0,-2.6,("FAKE NAME",),"DC2626",6.6,1.8,mys-.1); pb_(sc,t,mys-.1,X-.2,12.0,-2.6,("MYSTERY ARTIST",),"8B45E0",8.0,1.8); dave(sc,T(X-3.2,0,2.0)@RY(.5),"smirk",dict(la=(.4,.1,.5),ra=(2.2+.1*sin(t*9),.1,.2))); hh=chimp(sc,T(X+2.9,0,1.8)@RY(-.4),t,"happy" if g else "flat",CHEER(t) if g else None,.5); g and (sc.cy(1.0,.22,hh@T(-.1,.92,0)@RZ(.15),"DC2626",n=22),sc.sp(.12,.14,.12,hh@T(-.12,1.1,0),"DC2626"))
def guess(sc,t):
    X=Q; room(sc,X,"C2410C","6B4A2F",26,18); two=sca-.25<t<W("i","did")-.15; th=t>=W("i","did")-.15
    if two: dave(sc,T(X-2.2,0,1.6)@RY(.5)@RZ(.03*sin(t*50)),"shock",dict(la=(1.9,-.3,1.5),ra=(1.9,-.3,1.5))); chimp(sc,T(X+2.0,.4*abs(sin(t*9)),1.4)@RY(-.6),t,"happy",CHEER(t),.6)
    elif th: h=dave(sc,T(X-.2,0,1.8),"happy",dict(la=(.5,.3,1.2),ra=(1.5+.1*sin(t*15),-.1,.75))); suck(sc,h@T(0,.12,-.35),.5+.5*sin(t*15)); sc.sp(.44,.24,.1,h@T(0,-.36,.68),"1D4ED8",spec=.8)
    else: dave(sc,T(X-.2,0,1.8)@RY(.5*sin(t*9)),"happy",dict(la=(2.6+.4*sin(t*15),.4,.6),ra=(2.6-.4*sin(t*15),.4,.6)))
    for ls,t0,t1 in((("MAD?",),mad,sca-.3),(("SCARED?",),sca,W("i","did")-.2),(("ATE IT TOO?",),too-.4,1e9)): pb_(sc,t,t0-.15,X-.1,9.4,-1.5,ls,"8B45E0",6.4,2.0,t1)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; L_=((Z,zooo,14),(G,gallery,24),(B_,ballet,10),(N,paper_,10),(M,quiz,10),(F,france,10),(Q,guess,10)); sk=[(x-19,x+19+8*(x==G)) for x,_,_ in L_]
    land(sc,140,L=900,road=False); clouds(sc,t,cx); city(sc,t,cx,20,n=56,x0=-90,skip=sk); trees(sc,cx,20,n=60,x0=-90,skip=sk)
    for x,f,r in L_:
        if abs(x-cx)<12+r: f(sc,t)
    return sc,add(e,add(shake(t,rig,.2,.3),add(shake(t,ate,.2,.25),shake(t,bes,.25,.35)))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("steps",.1),("squeak",.45),("pop",br),("pops",lds-.1),("squeak",b("b")-.1),("pop",eat),("pop",eat+.25),("boom",eat+.45),("squeak",blu),("pops",tub_-.1),("horn",tub_+.35),("whoosh",b("d")),("crash",flo-.2),("squeak",zk-.4),("crash",zk),("whoosh",b("e")),("pops",pic-.2),("ding",pic+.3),("sad",mes),("boom",did),("whoosh",b("g")),("pop",bin_),("ding",nop),("pops",fou-.1),("whoosh",b("h")),("steps",b("h")+.2),("ding",gal),("click",hng),("click",hng+.2),("click",hng+.4),("whoosh",b("w")),("ding",rp-.5),("whoosh",b("i")),("pop",mad-.1),("squeak",sca-.1),("pop",sca),("pop",too-.4),("whoosh",b("j")),("steps",b("j")+.1),("steps",exp_),("pop",hmm-.1),("boom",lov),("cheer",lov),("whoosh",bal-.6),("ding",bal),("up",bal+.1),("squeak",ate-.2),("boom",ate),("whoosh",b("n")),("machine",b("n")+.4),("pop",npr-.2),("ding",que-.2),("whoosh",b("o")),("pop",mod-.1),("boom",chp-.1),("whoosh",b("p")),("pop",fak),("ding",mys),("up",fra-.1),("whoosh",b("q")),("horn",hat),("pop",ape-.3),("pop",jok-.1),("ding",rig-.2),("cheer",rig),("whoosh",b("s")),("ding",buy),("coins",nin),("whoosh",b("t")),("boom",tru),("squeak",tru+.2),("crowd",tru+.3),("pop",zoo-.2),("ding",swe),("whoosh",b("v")),("pop",sor-.1),("boom",np2),("cheer",bes),("ding",bes),("squeak",sho+.3)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
