import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Wl,Dk,Cl,Hm,Mt,Of,Lp,Fm,Gr,Sc,Ti,Cz,Nm,Mg,Us,St,Mn=[70.*i for i in range(18)]
cat_=W("a","cat"); hyp=W("a","hypnotist"); crt=W("b","certificates"); prv=W("b","prove"); nam=W("b","name"); bus=W("c","business"); let=W("c","letters"); doc=W("c","doctor"); les=W("d","lessons"); tes=W("d","test"); nop=W("e","nope"); ct2=W("e","cat"); slp=W("e","asleep"); mad=W("f","mad"); tlk=W("f","talk")
rea=W("g","real"); psy=W("g","psychologist"); stu=W("g","studied"); yrs=W("g","years"); ppl=W("h","people"); fan=W("h","fancy"); net=W("h","internet"); won=W("i","wonders"); eas=W("i","easy"); frm=W("j","form"); fca=W("j","cat"); pays=W("j","pays"); fee=W("j","fee"); tha=W("j","that's"); inn=W("j2","in")
ag1=W("k","again"); ag2=W("k","again",1); thr=W("k","three"); yes=W("k","yes"); big=W("l","bigger"); grp=W("l","group"); whe=W("l","where"); mak=W("m","makes"); sch=W("m","school"); tac=W("m","tacayllaermi"); rd=W("n","read"); bak=W("n","backwards"); ree=W("n2","really"); ct3=W("n2","cat"); nob=W("o","nobody"); snd=W("o","send"); cr4=W("o","certificate")
clu=W("p","clue"); zo1=W("p","zoe"); ger=W("p","german"); zo2=W("p","zoe",1); ct4=W("p","cat"); mag=W("q","magazine"); exp=W("q","expert"); tel=W("q2","tell"); dc2=W("q2","doctor"); ct5=W("q2","cat"); rl=W("r","real"); ame=W("r","america"); two=W("r","two"); sev=W("s","seven"); pre=W("s","presenter"); eng=W("s","england"); geo=W("s","george"); th2=W("s2","three"); ys2=W("s2","yes"); smb=W("t","somebody"); fn2=W("t","fancy"); chk=W("t2","check"); whi=W("t2","whiskers")
CAM=autocam([(0,A+.2,17.5,5.4,1.0,-1.0),(hyp-.35,A+.3,20.5,6.2,1.0),(b("b")-.3,Wl,21,6.4),(nam-.35,Wl,16.5,7.4,.6),(b("c")-.3,Dk,20,5.8),(doc-.45,Dk,16.5,5.2),(b("d")-.35,Cl,22,6.4),(tes-.45,Cl,18.5,5.8),(b("e")-.38,Hm,20,5.0),(slp-.45,Hm,16,3.9,1.6),
(b("f")-.35,Mt,20,5.8),(W("f","does")-.25,Mt,17.5,5.4),(b("g")-.3,Of,21.5,6.0),(stu-.3,Of,19.5,6.2),(b("h")-.3,Lp,23,6.6),(net-.4,Lp,25,7.0),(b("i")-.3,Hm,20,5.6),(eas-.3,Hm,17,5.0),(b("j")-.3,Fm,22,6.6),(pays-.3,Fm,20,6.3),(b("j2")-.25,Fm,17,5.4),
(b("k")-.3,Wl,21.5,6.6),(thr-.2,Wl,23.5,7.0),(b("l")-.3,Gr,24,7.0),(whe-.55,Gr,19,5.6),(b("m")-.3,Sc,25,7.0),(W("m","he",1)-.25,Sc,22,7.6),(b("n")-.3,Ti,21.5,6.4,.6),(b("n2")-.2,Ti,21,6.4,.6),(b("o")-.3,Cz,20.5,6.0),(snd-.3,Cz,22,6.4),
(b("p")-.3,Nm,20.5,6.0),(zo1-.3,Nm,22,6.6),(ger-.3,Nm,21,6.5),(b("q")-.3,Mg,22,6.4),(exp-.5,Mg,20,6.0),(b("q2")-.25,Mg+.2,21,6.0),(dc2-.25,Mg+2.2,16.5,5.0),(b("r")-.3,Us,26,7.4),(two-.3,Us,23,7.0),(b("s")-.3,St,22.5,6.4),(eng-.3,St,20,6.0),(b("s2")-.25,St,21.5,6.6),
(b("t")-.3,Mn,19,5.6),(b("t2")-.25,Mn,16.5,5.2)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
SIT=dict(ll=(1.45,1.4),rl=(1.45,1.4)); HIP=dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)); PUR="7C3AED"
@k.functools.lru_cache(None)
def spiral(c1="4C1D95",c2="F5D0FE"):
    s,cv=k.canvas(700,700,c1); import skia as sk
    for q in(0,pi):
        p=sk.Path()
        for i in range(168): a=i*.13; r=4+i*2.02; x,y=350+r*math.cos(a+q),350+r*math.sin(a+q); p.moveTo(x,y) if i==0 else p.lineTo(x,y)
        cv.drawPath(p,k.stroke(c2,25))
    return k.done(s)
def spin(sc,m,r,t,c=("4C1D95","F5D0FE")): sc.cy(r,.3,m@RX(pi/2),c[0],n=48,emis=.35,spec=0); q=m@T(0,0,.17)@RZ(-t*2.6); sc.panel(r*1.405,r*1.405,q,spiral(*c),.35)
def kitty(sc,m,t,s=1.,mood="open",c="8B93A5",c2="E5E7EB",cap=False,specs=False,tie=None,paw=0.,tilt=0.,blink=True):
    """big cat sitting up, looking at the camera, about 4.6 tall. mood: open sleep smug shock hypno"""
    m=m@S(s); sc.bx(1.9,2.2,1.5,m@T(0,1.15,0),c,.5); sc.bx(1.1,1.5,.3,m@T(0,1.2,.68),c2,.14); [sc.bx(.62,.5,.9,m@T(q*.5,.25,.75),c2,.2) for q in(-1,1)]; [sc.sp(.24,.24,.24,m@T(1.0+.16*i+.25*sin(t*3+i*.5)*i/6,.3+.34*i,-.35),c) for i in range(7)]
    if paw>0: sc.bx(.5,1.5,.5,m@T(.85,1.9,.4)@RZ(.5+.25*sin(t*9))@RX(-.5)@T(0,.5,0),c,.18); sc.sp(.32,.3,.3,m@T(.85,1.9,.4)@RZ(.5+.25*sin(t*9))@RX(-.5)@T(0,1.3,0),c2)
    h=m@T(0,3.05+.04*sin(t*3),.15)@RZ(tilt+.03*sin(t*2.3)); sc.bx(2.3,1.8,1.7,h,c,.45)
    for q in(-1,1):
        sc.cy(.5,.95,h@T(q*.72,1.1,0)@RZ(-q*.18),c,.08,n=4); sc.cy(.28,.6,h@T(q*.72,1.05,.22)@RZ(-q*.18),"F9A8D4",.08,n=4); e=h@T(q*.52,.16,.84)
        if mood=="sleep" or (blink and mood in("open","smug") and (t*.55)%1<.045): sc.bx(.56,.1,.08,e@RZ(-q*.1),"1F2430",.03)
        elif mood=="hypno": spin(sc,e@T(0,0,-.08),.52,t*3,("166534","D9F99D"))
        else:
            r=.43 if mood=="shock" else .37; sc.sp(r,r*1.1,.14,e,"B7F05A",emis=.25); sc.sp(.12 if mood!="shock" else .2,.34 if mood!="shock" else .24,.1,e@T(.04*sin(t*1.7),0,.09),"0B0B10"); sc.sp(.07,.08,.05,e@T(.07,.15,.19),"FFFFFF",emis=.6)
            mood=="smug" and sc.bx(.95,.42,.34,e@T(0,.34,.02)@RZ(-q*.12),c,.1)
        [sc.bx(1.15,.045,.045,h@T(q*1.15,-.3+.17*j,.8)@RZ(q*(.16*(j-1)))@RY(-q*.3),"FFFFFF",0,emis=.5) for j in range(3)]
        specs and (sc.add(k.rprism(.98,.86,.08,.3),e@T(0,0,.14),"14161F"),sc.add(k.rprism(.78,.66,.1,.24),e@T(0,0,.15),"DFF3FF",spec=1.8),sc.sp(.11,.3,.06,e@T(0,0,.24),"0B0B10"))
    specs and sc.bx(.3,.1,.1,h@T(0,.2,1.0),"14161F",.02); sc.sp(.45,.3,.25,h@T(0,-.35,.82),c2); sc.cy(.15,.14,h@T(0,-.2,1.05)@RX(pi/2)@RY(pi/2),"F472B6",n=3)
    if mood=="shock": sc.sp(.17,.22,.1,h@T(0,-.6,.98),"4A1717")
    else: [sc.bx(.3,.06,.06,h@T(q*.13,-.48,1.05)@RZ(q*.4),"1F2430",.01) for q in(-1,1)]
    if cap: sc.bx(1.3,.45,1.2,h@T(0,1.05,0),"14161F",.06); sc.bx(2.3,.14,2.3,h@T(0,1.34,0)@RY(pi/4+.1)@RX(.0),"14161F",.03); sc.bx(.07,.07,1.1,h@T(.45,1.43,.45)@RY(.8),"FFC928",0); sc.bx(.16,.7,.16,h@T(.95,1.1,.95)@RZ(.2*sin(t*6)),"FFC928",.03)
    if tie: sc.bx(.34,.26,.16,m@T(0,1.98,.86),tie,.05); sc.bx(.44,1.0,.12,m@T(0,1.35,.87),tie,.06)
    return h
def cert(sc,m,s=1.,ls=("ZOE D KATZE",),top="CERTIFICATE",c="1D4ED8",fr=True,seal="DC2626"):
    m=m@S(max(.05,s)); fr and sc.bx(5.5,4.1,.25,m@T(0,0,-.1),"B8863A",.08,spec=.9); sc.bx(4.9,3.5,.14,m,"FFF8E4",.02); [sc.bx(4.5,.07,.04,m@T(0,y,.08),c,0) for y in(1.55,-1.55)]; [sc.bx(.07,3.1,.04,m@T(x,0,.08),c,0) for x in(-2.25,2.25)]
    plate(sc,m@T(0,1.0,.09),4.0,.75,(top,),"FFF8E4",c,.35,130); plate(sc,m@T(0,.05,.09),4.1,.95,ls,"FFF8E4","14161F",.35,130); [sc.bx(2.2-.5*i,.08,.03,m@T(-.7,-.75-.3*i,.09),"B8A98A",0) for i in range(2)]; sc.cy(.48,.12,m@T(1.5,-.95,.1)@RX(pi/2),seal,n=16,spec=.9); sc.cy(.3,.14,m@T(1.5,-.95,.1)@RX(pi/2),"FFD23F",n=16,spec=1.2); [sc.bx(.24,.6,.05,m@T(1.5+q*.18,-1.5,.07)@RZ(q*.25),seal,.01) for q in(-1,1)]
def psyd(sc,m,kind="smirk",pose=None,sp_=True,**q):
    h=dave(sc,m,kind,pose,**q)
    if sp_: [(sc.add(k.rprism(.54,.44,.06,.16),h@T(z*.31,.17,.69),"14161F"),sc.add(k.rprism(.42,.32,.08,.12),h@T(z*.31,.17,.69),"EAF6FF",spec=1.5),sc.sp(.08,.11,.05,h@T(z*.31,.17,.75),"0B0B10")) for z in(-1,1)]; sc.bx(.14,.06,.08,h@T(0,.2,.7),"14161F",.02)
    return h
_rm=room
def room(sc,X,c,f,W_=20,h=18): _rm(sc,X,c,f,W_,h); sc.bx(W_,.28,10,T(X,0,11.8),f,0)
def suit(sc,i,m,kind="flat",pose=None): h=k.person(sc,m,("1E293B","1E3A8A","4B5563")[i%3],kind,(0,3,1)[i%3],pose,hair=("111111","8A8F99","5B2A12")[i%3],legs="1E293B"); q=h@T(0,-.66,0); sc.bx(.6,1.1,.06,q@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.2,.95,.08,q@T(0,-.55,.55),"DC2626",.02); return h
def chair(sc,m,c="B91C1C"): sc.bx(3.8,1.3,3.0,m@T(0,.95,0),c,.25); sc.bx(3.8,3.8,.9,m@T(0,2.6,-1.5),c,.3); [sc.bx(.8,1.2,3.0,m@T(q*1.9,1.8,0),c,.25) for q in(-1,1)]
def plinth(sc,x,z,h,c="8A5A33"): sc.bx(3.4,h,2.6,T(x,h/2,z),c,.08); sc.bx(3.7,.25,2.9,T(x,h,z),"C08A4E",.05)
def wA(sc,t):
    X=A; room(sc,X,"5B21B6","3B1F6B",34,26); spin(sc,T(X+.3,10.0 if t>hyp-.4 else 9.6,-6.8),5.0,t)
    chair(sc,T(X-1.7,0,-.8)@RY(.25)); a=.75*sin(t*5.2); cm=T(X-1.6,1.55,.1)@RY(.3); kitty(sc,cm,t,.98,"hypno" if t>hyp else "smug",paw=1,tie="DC2626")
    p=np.array([X-.35,5.35,1.5]); L=2.6; w_=p+np.array([L*sin(a),-L*math.cos(a),0]); rl_=math.hypot(*(w_-p)[:2]); sc.bx(.08,rl_,.08,T(*((p+w_)/2))@RZ(a),"FFC928",0,emis=.3); sc.cy(.55,.16,T(*w_)@RZ(a)@RX(pi/2),"FFC928",n=26,spec=1.5,emis=.2); sc.cy(.42,.2,T(*w_)@RZ(a)@RX(pi/2),"FFFFFF",n=24); sc.bx(.06,.34,.05,T(*w_)@RZ(a)@T(0,.12,.12),"14161F",0)
    h=dave(sc,T(X+2.5,0,.9)@RY(-.45)@RZ(.1*a),"flat" if t<hyp else "happy",dict(la=(1.5,-.05,.1),ra=(1.5,-.05,.1)) if t>hyp-.1 else dict(la=(.2,.1,.2),ra=(.2,.1,.2)),yaw=.35*a); [spin(sc,h@T(q*.34,.14,.62),.4,t*2.6,("B91C1C","FFE4E6")) for q in(-1,1)]
    pb_(sc,t,hyp-.1,X+.3,11.0,-3.6,("YOU ARE SLEEPY...",),"14161F",8.4,1.8)
def wWl(sc,t):
    X=Wl
    if t<b("c")+.2:
        room(sc,X,"0F766E","6B4A2F",32,26); cs=((-2.5,10.4,"1D4ED8"),(2.5,10.9,"15803D"),(.1,7.0,"9D174D"))
        for i,(x,y,c) in enumerate(cs): t0=crt-.3+.28*i; q=cl((t-t0)/.16); t>t0 and cert(sc,T(X+x,y,-5.6+6*(1-q))@RZ((.05,-.06,.03)[i]+.5*(1-q)),.84,("ZOE D KATZE",),("HYPNOSIS","CERTIFIED","HYPNOTIST")[i],c); puff(sc,t,t0+.16,(X+x,y,-4.5),8,["FFD23F","FFFFFF"],6)
        plinth(sc,X+1.7,.2,1.3); kitty(sc,T(X+1.7,1.4,.3)@RY(-.15),t,.82,"smug",cap=True); dave(sc,T(X-2.3,0,1.2)@RY(.3),"happy",dict(la=(.4,.1,.5),ra=(2.5+.12*sin(t*9),.1,.2)))
        if t>nam-.25: g=P(t,nam-.15); m=T(X+.1,7.0,-5.1)@RZ(.03); [sc.bx(3.9*g,.14,.1,m@T(0,y,0),"DC2626",.03,emis=.5) for y in(-.42,.5)]; [sc.bx(.14,1.05*g,.1,m@T(q*1.95,.04,0),"DC2626",.03,emis=.5) for q in(-1,1)]
    else:
        room(sc,X,"1D4ED8","3B3F5A",32,26); n=(t>ag1-.1)*1+(t>ag2-.1)+(t>thr-.1)
        for i,(x,t0,c) in enumerate(((-3.0,ag1,"1D4ED8"),(0,ag2,"15803D"),(3.0,thr,"9D174D"))):
            if t>t0-.2: q=cl((t-t0+.2)/.16); cert(sc,T(X+x,8.3+.5*(i==1),-3+6*(1-q))@RZ((.05,0,-.05)[i]),.56,("ZOE D KATZE",),"HYPNOSIS",c); puff(sc,t,t0,(X+x,8.3,-2),8,["FFD23F","FFFFFF"],6)
            if t>yes-.25: g=P(t,yes-.2+.07*i); board(sc,T(X+x,10.9+.3*(i==1),-2.6)@S(g),("YES!",),"16A34A",2.7,1.3)
        [suit(sc,i,T(X-3.0+3.0*i,0,-.9),"happy" if t>yes-.2 else "flat",dict(la=(.5,.1,.5),ra=(1.4+1.1*abs(sin(t*9+i)),.0,.4))) for i in(0,2)]; plinth(sc,X,1.2,.9); kitty(sc,T(X,1.0,1.3),t,.82,"smug" if t<yes else "open",cap=True)
def wDk(sc,t):
    X=Dk; room(sc,X,"9F1239","4A2230",32,26); [sc.bx(3.0,.2,1.2,T(X+x,y,-6.4),"5B3A1E",.03) for x in(-3.6,3.6) for y in(6.6,9.2)]; [sc.bx(.42,1.3+.5*H(i),.9,T(X+x-1.1+.46*(i%6),(6.7,9.3)[i//6]+.75,-6.4),CC[i%5],.03) for x in(-3.6,3.6) for i in range(12)]
    sc.bx(8.2,2.4,2.0,T(X,1.2,1.0),"6B3E1F",.08); sc.bx(8.6,.28,2.3,T(X,2.5,1.0),"8A5A33",.05); sc.bx(3.0,4.6,.7,T(X,4.4,-2.0),"7F1D1D",.25); kitty(sc,T(X,1.9,-.7),t,1.05,"smug" if t<doc else "open",specs=True,tie="1D4ED8")
    d=t>doc-.25; m=T(X,3.15,2.1); sc.bx(6.2,1.05,.3,m,"FFC928",.06,spec=1.); plate(sc,m@T(0,0,.17),5.8,.82,("DR ZOE, PhD, CHt" if 0 else "ZOE D KATZE",) if not d else ("DR ZOE D KATZE",),"1F2430","FFD23F",.5,130)
    [pb_(sc,t,let-.45+.17*i,X-2.9+1.95*i,10.4,-2,(s_,),CC[i],1.8,1.9,doc-.3) for i,s_ in enumerate(("P","H","D","!"))]; pb_(sc,t,doc-.2,X,9.5,-2,("\"DOCTOR\"",),"DC2626",6.6,1.9)
def wCl(sc,t):
    X=Cl; room(sc,X,"CA8A04","6B4A2F",32,26); sc.bx(9.4,5.0,.3,T(X,9.6,-6.9),"8A5A33",.05); q=t>tes-.35; plate(sc,T(X,9.6,-6.7),8.8,4.4,("LESSON 1",) if not q else ("TEST!",),"14532D","FFFFFF",.35,90)
    k.person(sc,T(X+3.4,0,-4.2)@RY(-.3),"1E3A8A","flat",3,dict(la=(.3,.1,.3),ra=(2.4,.2,.2)),hat="bun",hair="6B7280")
    for i,x in enumerate((-3.3,0,3.3)):
        sc.bx(2.6,.2,1.7,T(X+x,2.3,1.6),"E0B070",.04); [sc.bx(.18,2.2,.18,T(X+x+a,1.1,1.6+c),"6B7280",.02) for a in(-1.1,1.1) for c in(-.6,.6)]
        if i!=1: civ(sc,(1,5)[i//2],T(X+x,-.1,.0),"happy" if not q else "shock",dict(la=(1.0,.1,.9),ra=(1.0+.3*sin(t*14+i),.0,.9)))
        else: sc.bx(1.7,2.9,.25,T(X+x,2.9,-.8),"B8763A",.05); q or [sc.sp(.09,.09,.09,T(X+2.0*sin(t*3+j*2),5.5+.5*sin(t*4+j),-.2),"14161F") for j in range(2)]
        q and sc.bx(1.4,.04,1.2,T(X+x,2.43,1.7)@RY(.1*x),"FFFFFF",.01)
    g=P(t,b("d")-.05); board(sc,T(X,4.9+.1*sin(t*6),.3)@S(g),("ZOE?",),"DC2626",2.6,1.3)
def basket(sc,m): sc.cy(2.5,1.1,m@T(0,.55,0),"B8763A",1.08,n=28); sc.cy(2.25,.3,m@T(0,1.0,0),"F9A8D4",n=28); [sc.cy(2.62+.06*j,.12,m@T(0,.3+.36*j,0),"8A5A33",n=28) for j in range(3)]
def loafcat(sc,m,t,s=1.,eye=False,c="8B93A5",c2="E5E7EB"):
    m=m@S(s); u=1+.035*sin(t*2.6); sc.sp(2.0,1.15*u,1.35,m@T(.2,1.0,0),c); [sc.sp(.26,.26,.26,m@T(2.0-.42*i,.55+.05*i,1.0+.25*sin(i*.6)),c) for i in range(7)]; h=m@T(-1.5,1.25,.75)@RZ(.16); sc.bx(1.9,1.5,1.4,h,c,.4)
    for q in(-1,1): sc.cy(.42,.8,h@T(q*.6,.92,0)@RZ(-q*.18),c,.08,n=4); sc.cy(.22,.5,h@T(q*.6,.88,.2)@RZ(-q*.18),"F9A8D4",.08,n=4); sc.bx(.5,.1,.08,h@T(q*.43,.08,.71)@RZ(-q*.12),"1F2430",.03) if not eye or q<0 else (sc.sp(.3,.33,.12,h@T(q*.43,.1,.68),"B7F05A",emis=.25),sc.sp(.1,.28,.09,h@T(q*.43,.1,.76),"0B0B10")); [sc.bx(.95,.04,.04,h@T(q*.95,-.28+.14*j,.68)@RZ(q*.16*(j-1)),"FFFFFF",0,emis=.5) for j in range(3)]
    sc.sp(.36,.24,.2,h@T(0,-.3,.68),c2); sc.cy(.12,.12,h@T(0,-.17,.87)@RX(pi/2)@RY(pi/2),"F472B6",n=3)
def wHm(sc,t):
    X=Hm; l=t>b("h"); room(sc,X,"1D4ED8" if not l else "4338CA","7A4B2A",32,26); sc.bx(12,.06,7,T(X,.2,1.5),"E8B04A",.02); sc.bx(.25,6,.25,T(X+5.0,3,-4),"8A5A33",.03); sc.cy(1.3,1.5,T(X+5.0,6.6,-4),"FFE9A8",.6,n=20,emis=.6)
    if not l:
        basket(sc,T(X,0,.6)@S(1.25)); loafcat(sc,T(X,1.1,.7),t,1.25); pb_(sc,t,nop-.15,X,9.6,-2,("NOPE.",),"DC2626",7.0,2.3,slp-.5); [sc.panel(1,1,T(X,0,0),k.label(("Z",),100,100,"1D4ED8"),.5) for _ in()]
        for i in range(4): u=(t*.55+i/4)%1; t>slp-.5 and board(sc,T(X-1.6+2.6*u+.3*sin(u*9),4.4+5*u,1.4)@S(.25+.65*u)@RZ(.2*sin(t*3+i)),("Z",),"2563EB",1.5,1.5)
    else:
        sc.bx(4.2,1.0,3.0,T(X+2.0,.5,.4),"8A5A33",.08); loafcat(sc,T(X+2.1,1.0,.5),t,1.05,t>eas); h=psyd(sc,T(X-2.2,0,1.0)@RY(.5),"flat" if t<eas else "smirk",dict(la=(1.3,-.45,.6),ra=(1.6,-.35,2.1))); pb_(sc,t,eas-.2,X,9.8,-2,("HOW EASY?",),"DC2626",7.2,2.0); t<eas-.2 and bub(sc,t,won-.1,X-1.0,9.3,-.5,("HMMM...",),"4338CA",5.4,1.8)
def wMt(sc,t):
    X=Mt; room(sc,X,"DB2777","5B2A4A",32,26); f=t>tlk-.45; plinth(sc,X+2.0,.2,1.5); kitty(sc,T(X+2.0,1.6,.3)@RY(-.3),t,.86,"open" if not f else "smug",tilt=.18*sin(t*3)*(not f)); dave(sc,T(X-2.1,hop(t,.3,10)*(not f),1.1)@RY(.55),"shock" if not f else "happy",dict(la=(2.6,.3+.3*sin(t*17),.3),ra=(2.6,.3-.3*sin(t*17),.3)) if not f else dict(la=(1.3,.3,.8),ra=(1.5+.3*sin(t*8),.1,.8))); 
    pb_(sc,t,mad-.3,X,10.4,-2,("GONE MAD?",),"C2410C",7.4,2.0,W("f","does")-.1); bub(sc,t,W("f","think")-.15,X-1.9,8.3,0,("HELLO?",),"DC2626",3.8,1.6); bub(sc,t,tlk-.05,X+2.1,8.5,0,("MEOW.",),"1F2430",3.8,1.6,tail=.2)
def wOf(sc,t):
    X=Of; room(sc,X,"15803D","5B4636",32,26); r=t>stu-.25
    if not r: sofa(sc,T(X+2.5,0,-.3)@S(1.45,1.3,1.3),"B45309"); civ(sc,2,T(X+4.5,2.6,.5)@RZ(pi/2*.95),"sad",dict(la=(.3,.1,.2),ra=(1.2+.2*sin(t*5),.0,.5))); psyd(sc,T(X-3.0,0,1.2)@RY(.55),"flat",dict(la=(1.3,-.2,1.2),ra=(1.4+.15*sin(t*15),-.15,1.1),iry=lambda q:sc.bx(.1,.9,.1,q@T(0,-.2,.2),"FFD23F",.02))); paper(sc,T(X-2.1,3.1,2.3)@RY(.5)@RX(-.6),1.3,1.6,5,2); pb_(sc,t,rea-.15,X,10.8,-2,("A REAL ONE",),"1D4ED8",8.0,2.0)
    else:
        n=int(3+13*cl((t-stu+.2)/.9)); [sc.bx(2.9-.3*H(i+2),.55,2.0,T(X+(2.3 if i%2 else -2.9 if 0 else 2.3)+.25*sin(i*2.4),.3+.57*i,-.2)@RY(.25*sin(i*3)),CC[i%5],.04) for i in range(n)]; [sc.bx(2.5,.3,.05,T(X+2.3+.25*sin(i*2.4),.3+.57*i,.83)@RY(.0),"FFF8E4",.01) for i in range(n)]; psyd(sc,T(X-2.0,0,1.2)@RY(.2),"flat",dict(la=(1.35,-.3,1.0),ra=(1.35,-.3,1.0))); m=T(X-1.85,3.25,2.4)@RX(-.7); [sc.bx(1.1,1.5,.14,m@T(q*.52,0,0)@RY(-q*.25),"FFFFFF",.02) for q in(-1,1)]; sc.bx(2.3,1.6,.1,m@T(0,0,-.16),"DC2626",.03); pb_(sc,t,yrs-.25,X-1.0,10.6,-1,("YEARS!",),"C2410C",6.0,2.0)
def wLp(sc,t):
    X=Lp; room(sc,X,"0369A1","1E3A5F",34,28); g=t>net-.45; m=T(X,8.2,-3.4); sc.bx(10.2,7.0,.5,m,"14161F",.2); sc.bx(9.5,6.3,.1,m@T(0,0,.26),"E0F2FE",.03,emis=.15); sc.bx(9.5,.9,.14,m@T(0,2.7,.26),PUR,.03); plate(sc,m@T(0,2.7,.36),8.6,.7,("GET A CERTIFICATE!",),PUR,"FFFFFF",.5); pl=P(t,b("h")); sc.bx(5.0,1.3,.3,m@T(0,1.1,.3),"16A34A",.2); plate(sc,m@T(0,1.1,.47),4.6,1.0,("BUY NOW",),"16A34A","FFFFFF",.6); sc.bx(12.0,.4,5.0,T(X,4.5,-1.6)@RX(.12),"374151",.1)
    for i in range(7): u=(t*.8+i/7)%1; x=(-1)**i*(1.5+2.8*H(i)); cert(sc,T(X+x*u,6.6-1.6*u+2.4*sin(pi*u),-3+4.8*u)@RZ(.5*sin(t*4+i)),.12+.3*u,("SOMEBODY",),"EXPERT",CC[i%5],False)
    for i in range(3): x=X-3.3+3.3*i; h=civ(sc,(1,2,4)[i],T(x,.15*abs(sin(t*9+i)),1.6),"happy",dict(la=(1.35,-.3,.9),ra=(1.35,-.3,.9))); t>ppl-.1+.12*i and cert(sc,h@T(0,-1.45,1.35),.42*P(t,ppl+.12*i),(("KEN","SUE","BOB")[i],),"EXPERT",CC[i],False)
def wFm(sc,t):
    X=Fm
    if t<b("j2")-.12:
        room(sc,X,"B45309","4B2E1E",32,26); m=T(X+1.4,8.0,-2.6)@RZ(.02); sc.bx(6.2,8.6,.3,m,"FFFFFF",.06); plate(sc,m@T(0,3.5,.17),5.7,1.1,("JOIN US!",),"1D4ED8","FFFFFF",.5)
        for i,(l_,v,t0) in enumerate((("NAME:","ZOE",frm),("LEGS:","4",fca-.05),("FEE:","PAID",fee))): y=1.9-1.75*i; plate(sc,m@T(-1.6,y,.17),2.3,.9,(l_,),"FFFFFF","4B5563",.4); sc.bx(3.0,.07,.05,m@T(1.2,y-.5,.17),"14161F",0); t>t0-.1 and plate(sc,m@T(1.2,y,.2)@S(P(t,t0-.05)),2.7,1.0,(v,),"FFFFFF","16A34A" if i==2 else "DC2626",.4)
        t>tha-.15 and (lambda g:(sc.bx(5.4*g,1.6*g,.2,m@T(0,-3.3,.5)@RZ(.14),"16A34A",.08),sc.panel(5.0*g,1.3*g,m@T(0,-3.3,.5)@RZ(.14)@T(0,0,.12),k.label(("THAT'S IT!",),620,160,"16A34A"),.5)))(P(t,tha-.1))
        for i in range(8): u=(t-pays-.06*i)*2.2; 0<u<1 and sc.cy(.38,.12,T(X-2.2+3.6*u,3.6+2.0*u+2.6*sin(pi*u),2.4-3.0*u)@RZ(t*9+i)@RX(1.2),"FFC928",emis=.3,spec=1.3,n=18)
        dave(sc,T(X-2.6,0,1.5)@RY(.5),"smirk",dict(la=(.5,.1,.5),ra=(2.1+.25*sin(t*17),-.05,.3),iry=(lambda q:sc.cy(.1,1.6,q@T(0,-.2,.3)@RX(1.1),"1D4ED8",n=8)) if t<pays else None))
    else:
        room(sc,X,"7C3AED","3B1F6B",32,26); spin(sc,T(X,9.0,-6.8),4.2,t,("6D28D9","8B5CF6")); plinth(sc,X,.6,2.0); kitty(sc,T(X,2.1,.7),t,1.0,"open",cap=True,tie="DC2626",paw=1); conf(sc,t,b("j2"),X,1.5); pb_(sc,t,inn-.25,X,10.4,-2,("SHE'S IN!",),"16A34A",7.4,2.1); [dave(sc,T(X-3.5,0,1.0)@RY(.3),"shock",UP)]
def wGr(sc,t):
    X=Gr; sc.bx(46,.2,26,T(X,-.05,2),"B9BEC9",0); f=t>whe-.5; m=T(X,0,-9); sc.bx(17,12.5,6,m@T(0,6.2,0),"DCCBA6",.1); [sc.cy(.7,9.0,m@T(x,4.8,4.0),"FFFFFF",.92) for x in(-6.3,-3.2,3.2,6.3)]; sc.bx(18,1.0,8.5,m@T(0,9.7,1.5),"FFFFFF",.06); sc.bx(18,2.8,.6,m@T(0,11.5,5.2),"1E3A8A",.06); plate(sc,m@T(0,11.5,5.55),14,2.2,("THE BIG GROUP",),"1E3A8A","FFD23F",.5); sc.bx(4,6.6,.3,m@T(0,3.4,3.1),"5B3A1E",.05); [sc.bx(20-1.5*i,.35,7-1.2*i,m@T(0,.17+.35*i,5),"D1D5DB",.03) for i in range(3)]; [stage.tree(sc,X+q*13,-6,1.6,q) for q in(-1,1)]
    if not f: dave(sc,T(X-1.6,0,2.4)@RY(.2),"smirk",walk(t*8,.5)); plinth(sc,X+1.9,2.2,1.5); kitty(sc,T(X+1.9,1.6+.1*abs(sin(t*8)),2.4),t,.72,"smug",tie="DC2626"); [suit(sc,i,T(X+(-4.6,4.9)[i],1.0,-2.6),"flat",HIP) for i in(0,1)]; pb_(sc,t,big-.2,X,15.2,-2,("BIGGER!",),"DC2626",9.0,2.3)
    else:
        sc.bx(8.6,2.6,1.6,T(X,1.3,2.0),"6B3E1F",.08); sc.bx(9.0,.28,1.9,T(X,2.7,2.0),"8A5A33",.05); [suit(sc,i,T(X-2.8+2.8*i,1.0,.4),"flat",dict(la=(.9,-.1,1.1),ra=(1.9 if i==1 else .9,-.1,.5 if i==1 else 1.1))) for i in range(3)]; bub(sc,t,whe-.25,X,9.6,.5,("WHERE HAS","SHE WORKED?"),"DC2626",6.6,2.8)
def wSc(sc,t):
    X=Sc; sc.bx(46,.2,16,T(X,-.05,3),"6CBF52",0); sc.bx(4,.1,14,T(X,.08,4),"D6C49A",.02); g=ez(cl((t-mak+.25)/.5)); m=T(X,0,-8)@S(1,max(.05,g),1); sc.bx(15,8.6,6,m@T(0,4.3,0),"B5533A",.06); sc.bx(5.4,11.5,6.6,m@T(0,5.7,.2),"C2603F",.06); sc.cy(4.4,3.6,m@T(0,13.2,.2)@RY(pi/4),"5B2F22",.05,n=4); [sc.bx(1.7,2.0,.2,m@T(x,y,3.1),"DFF3FF",.03,emis=.15) for x in(-6.0,-3.9,3.9,6.0) for y in(2.6,6.0)]; sc.bx(2.4,3.8,.3,m@T(0,1.9,3.6),"14532D",.05); puff(sc,t,mak+.05,(X,1,-3),20,"FFFFFF",9,.8,.8)
    clock(sc,m@T(0,10.2,3.7),t,(t*.2)%1,1.1)
    if t>tac-.4: q=P(t,tac-.35); sc.bx(.3,6,.3,T(X-3.4,3,-1.9),"6B3E1F",.03); sc.bx(.3,6,.3,T(X+3.4,3,-1.9),"6B3E1F",.03); board(sc,T(X,7.5,-1.6)@S(q),("TACAYLLAERMI","FRIENDS SCHOOL"),"1D4ED8",8.8,3.6)
    dave(sc,T(X-2.6,0,2.6)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(2.4,.15,.2))); plinth(sc,X+2.4,2.2,1.9); kitty(sc,T(X+2.4,2.0,2.4)@RY(-.15),t,.74,"smug",specs=True)
def wTi(sc,t):
    X=Ti; room(sc,X,"1E1B4B","312E81",32,26); S0="TACAYLLAERMI"; n=12; q0=bak+.1; fl=t>b("n2")-.2
    if not fl:
        for i,ch in enumerate(S0):
            u=ez((t-q0-.025*abs(i-5.5))/.75); x0=-4.07+.74*i; x1=-4.07+.74*(n-1-i); x=x0+(x1-x0)*u; up_=(1 if i<6 else -1)*(.5+.3*abs(i-5.5))*sin(pi*u); m=T(X+x,8.3+up_*.9,-2+1.4*sin(pi*u)*(1 if i<6 else .3)); c="1D4ED8" if u<.5 else "16A34A"; sc.bx(.72,1.35,.35,m,"FFFFFF",.06); sc.panel(.62,1.2,m@T(0,0,.19),k.label((ch,),90,170,c,"FFFFFF",None,92),.5)
        u=cl((t-rd)/1.0); x=3.9-7.8*ez(u); t>rd-.2 and t<q0+.2 and (sc.bx(1.6,.3,.2,T(X+x+.3,6.6,-1.4),"DC2626",.03,emis=.4),sc.cy(.42,.6,T(X+x-.75,6.6,-1.4)@RZ(pi/2),"DC2626",.02,n=3,emis=.4)); pb_(sc,t,rd-.1,X,11.0,-2.5,("BACKWARDS...",),"C2410C",7.6,1.8)
    else:
        for s_,t0,y,w_,c in(("I'M",b("n2")-.15,12.0,3.4,"2563EB"),("REALLY",ree-.1,10.0,6.4,"8B45E0"),("A CAT!",ct3-.12,7.7,7.4,"DC2626")): t>t0-.1 and board(sc,T(X,y,-2.2+.2*(c=="DC2626"))@S(P(t,t0))@RZ(.02*sin(t*5+y)),(s_,),c,w_,1.9 if c!="DC2626" else 2.5)
    plinth(sc,X+2.0,.8,1.2); kitty(sc,T(X+2.0,1.3,1.0)@RY(-.2),t,.88,"open" if not fl else "shock" if t>ct3-.1 else "smug"); dave(sc,T(X-2.1,0,1.2)@RY(.25),"smirk" if not fl else "happy",dict(la=(.4,.1,.5),ra=(2.3,.1,.3)) if not fl else CHEER(t)); fl and conf(sc,t,ct3,X,1)
def wCz(sc,t):
    X=Cz; room(sc,X,"475569","374151",32,26); [sc.bx(3.3,7.5,1.2,T(X+x,3.75,-6.4),"64748B",.05) for x in(-5.0,5.0)]; [sc.bx(2.9,1.5,.1,T(X+x,1.1+1.8*i,-5.75),"94A3B8",.04) for x in(-5.0,5.0) for i in range(4)]; a=abs(sin(t*6.5)); s_=t>snd-.2
    sc.bx(8.8,2.5,2.0,T(X,1.25,1.0),"6B3E1F",.08); sc.bx(9.2,.28,2.3,T(X,2.6,1.0),"8A5A33",.05); [sc.bx(1.7,.09,2.0,T(X-3.0,2.8+.1*i,1.0)@RY(.2*sin(i*2)),"FFFFFF",.01) for i in range(16)]
    suit(sc,1,T(X+.1,1.0,-1.0),"flat",dict(la=(.5,.1,1.0),ra=(.9+1.3*a,-.1,.3),iry=lambda q:(sc.cy(.18,.9,q@T(0,-.3,0),"6B3E1F",n=10),sc.bx(.9,.4,.9,q@T(0,-.85,0),"DC2626",.06)))); m=T(X+1.2,2.85,1.5)@RX(-pi/2); plate(sc,m,2.0,1.6,("CAT?",),"FFFFFF","14161F",.3)
    if not s_: pb_(sc,t,W("o","notices")-.3,X,10.6,-2,("LOOKS FINE!",),"16A34A",8.0,2.0)
    else: u=E_(t,snd-.1,cr4+.1); cert(sc,T(X+.3,4.5+5.4*u,1.8-2.8*u)@RZ(.35*(1-u)),.35+.95*u,("ZOE D KATZE",),"THERAPIST","C2410C"); conf(sc,t,cr4,X,1); pb_(sc,t,cr4-.1,X,13.6,-2,("NUMBER 4!",),"DC2626",6.6,1.6)
def wNm(sc,t):
    X=Nm; room(sc,X,"0E7490","3B4A5A",32,26); g=t>ger-.2; e=t>zo2-.15; y=9.0
    if t<zo1-.2: pb_(sc,t,clu-.3,X,10.0,-2,("A CLUE...",),"8B45E0",7.0,2.0)
    else:
        sc.bx(8.9,4.4,.3,T(X,y,-2.6),"FFFFFF",.08); u=ez((t-zo2+.2)/.3); m=T(X,y+.9,-2.3)
        plate(sc,T(X,y+1.0,-2.42),8.2,1.7,("ZOE D KATZE",),"FFFFFF","14161F",.4)
        if g and not e: [sc.bx(8.3,.42,.1,T(X,y-.7-.42*i,-2.4),c,0) for i,c in enumerate(("14161F","DC2626","FFC928"))]
        if e: s_=("ZOE",) if t<ct4-.25 else ("ZOE THE CAT",); plate(sc,T(X,y-1.05,-2.4)@S(P(t,(zo2 if len(s_[0])<5 else ct4)-.15)),8.2,1.7,s_,"DC2626","FFFFFF",.5)
    plinth(sc,X+1.9,.4,1.0); kitty(sc,T(X+1.9,1.1,.5)@RY(-.15),t,.8,"open" if not e else "shock" if t>ct4-.1 else "open"); dave(sc,T(X-2.1,0,1.2)@RY(.3),"smirk" if t<ct4 else "happy",dict(la=(.4,.1,.5),ra=(1.5,-.35,2.2)) if t<zo1 else dict(la=(.4,.1,.5),ra=(2.5,.1,.2))); t>ct4-.1 and conf(sc,t,ct4,X,1)
HP=lambda sc:(lambda q:sc.bx(.5,1.5,.35,q@T(0,-.1,.2),"14161F",.1))
def wMg(sc,t):
    X=Mg; room(sc,X,"6D28D9","3B2F4A",34,26)
    if t<b("q2")-.12:
        d=E_(t,mag-.35,mag); m=T(X+.9,8.2+7*(1-d),-2.4)@RZ(-.04+.02*sin(t*4)); sc.bx(7.0,6.6,.25,m,"FFFDF5",.05); plate(sc,m@T(0,2.5,.14),6.5,1.2,("BIG MAGAZINE",),"DC2626","FFFFFF",.5); plate(sc,m@T(-.6,1.1,.14),5.0,.9,("DEAR DR KATZE,",),"FFFDF5","14161F",.4); t>exp-.6 and plate(sc,m@T(0,-.6,.16)@S(P(t,exp-.3)),6.2,1.9,("WE NEED YOUR","EXPERT ADVICE"),"FFFDF5","1D4ED8",.4); [sc.bx(5.2-.8*i,.12,.04,m@T(-.4*i,-2.1-.4*i,.14),"B7BCC8",0) for i in range(2)]
        dave(sc,T(X-2.5,0,1.4)@RY(.35),"shock",UP if t>exp-.3 else dict(la=(1.3,-.2,1.),ra=(1.3,-.2,1.))); plinth(sc,X+2.6,1.0,.9); kitty(sc,T(X+2.6,1.0,1.1)@RY(-.2),t,.74,"smug",specs=True,tie="1D4ED8")
    else:
        sc.bx(.4,22,9,T(X-.4,11,-3.5),"FFFFFF",.05); sc.bx(8,22,.3,T(X-4.45,11,-7.0),"C2410C",.03); c_=t>dc2-.3; h=k.person(sc,T(X-2.9,0,1.0)@RY(.3),"14B8A6","happy" if t<ct5-.1 else "shock",1,dict(la=(1.9,-.2,1.9),ra=(1.3,.1,.9),ily=HP(sc)) if t<ct5-.1 else UP,hair="7C2D12",hat="bun")
        sofa(sc,T(X+2.9,0,-.4)@S(1.3),"2563EB"); dave(sc,T(X+1.1,0,1.5)@RY(.15),"flat" if not c_ else "sad",dict(la=(1.9,-.2,1.9),ra=(.3,.1,.5),ily=HP(sc))); kitty(sc,T(X+3.5,1.3,.4)@RY(-.15),t,.82,"smug" if t<ct5 else "open",specs=True,tie="1D4ED8")
        bub(sc,t,tel-.1,X+2.4,9.4,0,("ER... WELL...",),"6D28D9",4.8,1.6,dc2-.2); pb_(sc,t,ct5-.15,X+2.8,9.5,-1,("IS A CAT.",),"DC2626",5.5,2.0)
def wUs(sc,t):
    X=Us; sc.bx(60,.15,24,T(X,.0,2),"6CBF52",0); [sc.sp(rx,h_,9,T(X+x,-1,-50),c,spec=0) for x,rx,h_,c in((-22,20,13,"5DA64C"),(18,24,15,"6CB556"))]; sc.cy(.22,15,T(X-4.4,7.5,-3),"E5E7EB",n=12,spec=1.); sc.sp(.4,.4,.4,T(X-4.4,15.1,-3),"FFC928")
    for i in range(9): [sc.bx(.66,.5,.1,T(X-4.1+.63*j,14.2-.5*i,-3+.35*sin(t*5-j*.55)),"DC2626" if i%2==0 else "FFFFFF",0) for j in range(13) if not(i<5 and j<5)]
    [sc.bx(.66,2.5,.1,T(X-4.1+.63*j,13.2,-3+.35*sin(t*5-j*.55)),"1E3A8A",0) for j in range(5)]; [sc.sp(.13,.13,.05,T(X-4.0+.7*(i%4),14.1-.6*(i//4),-2.85+.35*sin(t*5-(i%4)*.6)),"FFFFFF",emis=.5) for i in range(16)]
    c=("FFC928","C3CAD6","C08A4E"); [(sc.bx(2.8,h_,2.4,T(X+x,h_/2,.6),"1E3A8A",.06)) for x,h_ in((0,2.2),(-2.9,1.3),(2.9,1.3))]; kitty(sc,T(X,2.2,.7),t,.86,"open",cap=True,paw=1); dave(sc,T(X-2.9,1.3,.8),"happy",CHEER(t)); cert(sc,T(X+2.9,3.2,1.0)@RY(-.1),.5,("ZOE D KATZE",),"REAL STORY",c="DC2626")
    pb_(sc,t,rl-.1,X,8.2,-1.5,("TRUE STORY",),"16A34A",8.0,1.7,ame-.1); pb_(sc,t,ame-.06,X,8.2,-1.5,("AMERICA",),"1E3A8A",8.0,1.8,two-.08); pb_(sc,t,two-.04,X,8.2,-1.5,("2002",),"DC2626",7.0,2.0)
def tcam(sc,m,t): sc.cy(.13,3.2,m@T(0,1.6,0),"14161F",n=8); [sc.bx(.14,2.4,.14,m@RY(a)@T(0,1.0,.6)@RX(.5),"14161F",.02) for a in(.5,2.6,4.7)]; sc.bx(1.2,1.3,2.0,m@T(0,3.9,0),"33404F",.12); sc.cy(.48,.8,m@T(0,3.9,1.2)@RX(pi/2),"14161F",n=18); sc.sp(.2,.2,.2,m@T(0,4.8,.5),"FF2D2D",emis=2.5*(int(t*4)%2)+.2)
def wSt(sc,t):
    X=St; room(sc,X,"1E3A8A","0F1B3D",34,28); [sc.bx(.3,14,.2,T(X+x,9,-7.05)@RZ(.35),("2563EB","38BDF8","DC2626")[i%3],.02,emis=.35) for i,x in enumerate((-7,-5.5,5.5,7))]; f=t>b("s2")-.15
    sc.bx(8.0,2.2,2.0,T(X,1.1,.4),"DC2626",.2); sc.bx(8.4,.3,2.3,T(X,2.3,.4),"FFFFFF",.06); h=k.person(sc,T(X-2.0,1.0,-1.2)@RY(.1),"0F766E","happy",3,dict(la=(.9,.1,1.),ra=(1.7+.2*sin(t*8),-.1,.6)) if not f else CHEER(t),hair="8A8F99",legs="14161F"); sc.bx(.24,.95,.08,h@T(0,-1.3,.55),"FFC928",.02); kitty(sc,T(X+2.0,2.4,.2)@RY(-.1),t,.84,"open" if not f else "smug",c="E8862E",c2="FFE8CC",paw=f*1.)
    tcam(sc,T(X-5.2,0,4.0)@RY(2.6),t)
    pb_(sc,t,sev-.1,X,11.2,-3,("7 YEARS LATER",),"8B45E0",8.6,1.9,eng-.45); pb_(sc,t,eng-.35,X,11.0,-3,("ENGLAND",),"C2410C",7.4,1.9,geo-.3); pb_(sc,t,geo-.2,X+1.9,9.0,-1,("GEORGE",),"16A34A",4.6,1.5,b("s2")-.1)
    if f:
        for i in range(3): t0=th2-.1+.24*i; q=cl((t-t0)/.16); t>t0 and cert(sc,T(X-3.1+3.1*i,11.2+.4*(i==1),-3+6*(1-q))@RZ((.06,0,-.06)[i]),.58,("GEORGE",),"HYPNOSIS",("1D4ED8","15803D","9D174D")[i])
def wMn(sc,t):
    X=Mn; room(sc,X,"BE123C","4A1F2B",32,26); r=t>b("t2")-.2; d=E_(t,chk-.15,whi-.05)
    if t<whi-.35: m=T(X,0,.6); k.body(sc,m,"1E293B","1E293B","14161F","8B93A5",-1,dict(la=(1.9,-.28,1.0),ra=(1.9,-.28,1.0)))
    else: k.body(sc,T(X,hop(t,.25,9),.6),"1E293B","1E293B","14161F","8B93A5",-1,CHEER(t))
    y0=hop(t,.25,9)*(t>=whi-.35); n=T(X,3.95+y0,.6); sc.bx(.6,1.1,.06,n@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.2,.95,.08,n@T(0,-.55,.55),"DC2626",.02)
    q=T(X,1.75+y0,.5); hh=catface(sc,n@T(0,.85,.1),t,"open" if t>whi-.1 else "smug"); cert(sc,T(X,5.0-6.5*d,2.3)@RZ(.04*sin(t*6)+1.2*d),.95,("BOB SMITH",) if 0 else ("TOTAL EXPERT",),"CERTIFICATE","1D4ED8"); 
    for i in(0,1): (dave(sc,T(X-3.7,0,1.0)@RY(.5),"flat" if not r else "shock",None if not r else UP) if i==0 else civ(sc,2,T(X+3.7,0,1.0)@RY(-.5),"happy" if not r else "shock",None if not r else UP))
    pb_(sc,t,fn2-.15,X,10.2,-2,("OOH, FANCY!",),"8B45E0",7.6,1.9,b("t2")-.15); pb_(sc,t,whi-.15,X,10.0,-2,("WHISKERS!",),"16A34A",7.6,2.0); conf(sc,t,whi,X,1)
def catface(sc,h,t,mood):
    c="8B93A5"; c2="E5E7EB"; sc.bx(2.2,1.75,1.6,h,c,.45)
    for q in(-1,1):
        sc.cy(.48,.9,h@T(q*.68,1.05,0)@RZ(-q*.18),c,.08,n=4); sc.cy(.27,.56,h@T(q*.68,1.0,.22)@RZ(-q*.18),"F9A8D4",.08,n=4); e=h@T(q*.5,.16,.79); sc.sp(.37,.41,.14,e,"B7F05A",emis=.25); sc.sp(.12,.33,.1,e@T(0,0,.09),"0B0B10"); sc.sp(.07,.08,.05,e@T(.07,.15,.18),"FFFFFF",emis=.6); [sc.bx(1.5,.07,.07,h@T(q*1.3,-.3+.19*j+.04*sin(t*14+j),.78)@RZ(q*.17*(j-1)),"FFFFFF",0,emis=.6) for j in range(3)]
    sc.sp(.45,.3,.25,h@T(0,-.35,.78),c2); sc.cy(.15,.14,h@T(0,-.2,1.0)@RX(pi/2)@RY(pi/2),"F472B6",n=3); [sc.bx(.3,.06,.06,h@T(q*.13,-.48,1.0)@RZ(q*.4),"1F2430",.01) for q in(-1,1)]; return h
BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
def hs(sc,x,z,i,h=7): c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
WL=[(A,wA,17),(Wl,wWl,16),(Dk,wDk,16),(Cl,wCl,16),(Hm,wHm,16),(Mt,wMt,16),(Of,wOf,16),(Lp,wLp,17),(Fm,wFm,16),(Gr,wGr,23),(Sc,wSc,23),(Ti,wTi,16),(Cz,wCz,16),(Nm,wNm,16),(Mg,wMg,17),(Us,wUs,30),(St,wSt,17),(Mn,wMn,16)]
def fill(sc,cx,t):
    for (a,_,wa),(c,_,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<4 or cx<lo-16 or cx>hi+16: continue
        L=hi-lo; n=max(1,round(L/7)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,590,L=1700,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in WL:
        if abs(x-cx)<11+r: f(sc,t)
    sh=(0,0,0)
    for q in(crt-.1,crt+.15,nop,mad,tha,inn,big,ct3,cr4,ct4,ct5,whi): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 32)
ONETAKE=1; SND=dict(fx=[("up",.05),("whoosh",.35),("pop",cat_),("up",hyp-.2),("ding",hyp),("boom",crt-.14),("boom",crt+.14),("boom",crt+.42),("pop",nam-.1),("pops",let-.45),("pop",bus),("ding",doc),("bell",les-.2),("boom",tes-.2),("boom",nop),("pop",ct2),("sad",slp),("squeak",mad-.2),("boom",mad),("pop",W("f","think")),("squeak",tlk),("ding",rea),("click",psy),("flip",stu),("flip",stu+.3),("boom",yrs),("pops",ppl-.1),("ding",fan),("machine",net-.2),("pops",net),("pop",won),("ding",eas),("squeak",frm),("squeak",fca),("coins",pays),("ding",fee),("boom",tha),("cheer",inn),("ding",inn),("boom",ag1),("boom",ag2),("boom",thr),("ding",yes),("ding",yes+.1),("cheer",yes+.15),("steps",b("l")),("boom",big),("pop",grp),("pop",whe-.2),("crash",mak),("bell",sch),("pop",tac-.3),("whoosh",rd),("pops",bak+.1),("up",bak+.3),("pop",b("n2")),("pop",ree),("boom",ct3),("cheer",ct3+.1),("boom",b("o")+.15),("boom",b("o")+.63),("pop",W("o","notices")),("whoosh",snd),("ding",cr4),("cheer",cr4+.1),("pop",clu-.2),("ding",zo1),("flip",ger),("pop",zo2),("boom",ct4),("cheer",ct4+.1),("whoosh",mag-.3),("flip",mag),("pop",exp-.3),("bell",b("q2")),("sad",tel),("boom",ct5),("squeak",ct5+.2),("ding",rl),("pop",ame),("ding",two),("pop",sev),("click",pre),("bell",eng-.3),("squeak",geo),("boom",th2),("boom",th2+.24),("boom",th2+.48),("cheer",ys2),("ding",ys2),("pop",smb),("ding",fn2),("down",chk),("boom",whi),("cheer",whi+.1)]+[("whoosh",b(x)-.2) for x in("b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
