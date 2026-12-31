import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,B_,E1,A2,R1,R2,G,Q,M,K1,N_,P_,Bk,Ct,Ld,Au,Pr,V=[62.*i for i in range(18)]
lun=W("a","lunch"); drw=W("a","drawing"); pen=W("b","pen"); onl=W("b","only"); hid=W("c","hiding"); isn=W("c","isn't"); idr=W("c","drew"); wor=W("d","worth"); dea=W("d","deal"); get=W("e","get"); los=W("e","lost")
yes=W("f","yes"); chg=W("f","change"); rea=W("f","real"); din=W("g","dinner"); ren=W("g","rent"); plo=W("h","plot"); nop=W("h","nope"); rch=W("i","rich"); wan=W("i","want"); no_=W("j","no"); wnt=W("j","won't"); spe=W("j","spend"); mak=W("k","make"); mon=W("k","money")
nsl=W("l","not"); tre=W("l","treasure"); rec=W("m","receipt"); ch2=W("m","change"); sel=W("m","sells"); whe=W("n","where"); run_=W("n","runs"); caf=W("n","cafe"); buy=W("o","buy"); lot=W("o","lot"); win=W("p","wins"); exc=W("p","except")
eng=W("q","england"); cou=W("q","court"); cop=W("q","copying"); ngu=W("r","not"); few=W("r","few"); rl=W("s","real"); ldn=W("s","london"); sld=W("t","sold"); fou=W("t","four"); sta=W("u","started"); cpr=W("u","copyright"); fnd=W("v","find"); loo=W("v","look"); bec=W("v","because")
CAM=autocam([(0,A-.5,18,5.6,1.2,1.4),(drw-.5,A-.3,19.5,5.9),(b("b")-.3,B_,20,6.4),(onl-.2,B_,18,6.4),(b("c")-.3,A,19,5.8),(isn-.3,A,17,5.6),(b("d")-.2,A,19.5,6.2),(dea-.2,A,17.5,5.8),
(b("e")-.3,E1,22,5.8),(get-.2,E1,19,5.6),(b("f")-.3,A2,20,5.8),(chg-.45,A2,18.5,6.0),(b("g")-.3,R1,19.5,5.8),(W("g","he",1)-.3,R2,20.5,6.0),(b("h")-.3,E1,20,5.8),(nop-.35,E1,17,5.4),
(b("i")-.3,G,21,6.4),(wan-.3,G,19,6.0),(b("j")-.1,G,17.5,6.0),(W("j","he'll")-.1,G,19.5,6.2),(b("k")-.3,Q,19,5.8),(mak-.2,Q,17,5.6),(b("l")-.3,M,21,6.4),(W("l","he's",1)-.1,M,18.5,6.4),(b("m")-.3,K1,19.5,6.0),(sel-.15,K1,20.5,6.2),
(b("n")-.3,K1,17,6.8),(whe+.2,N_,20,5.8),(caf-.36,A2,20,5.8),(b("o"),A2,18.5,5.8),(lot-.3,A2,20.5,6.4),(b("p")-.3,P_,21,5.8),(exc-.3,Bk,25,6.4),
(b("q")-.3,Ct,24,7.0),(cop-.3,Ct,21,6.8),(b("r")-.3,Ct,22,6.6),(few-.7,Ct,20,7.0),(b("s")-.3,Ld,24,7.0),(ldn-.2,Ld,21,6.4),(b("t")-.3,Au,21,6.6),(fou-.4,Au,19,7.0),(b("u")-.3,Pr,22,5.8),(cpr-.45,Pr,17.5,6.4),(b("v")-.3,V,21,6.4),(loo-.1,V,17,7.0),(W("v","they")-.2,V,19.5,6.2)],END)
BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8"); INK="1D4ED8"
def D(sc,m,kind="smirk",pose=None,tag="DAVE"): h=k.person(sc,m,"F07A1A",kind,0,pose,hat="cap",hair="5B2A12"); q=h@T(0,-.66,0); sc.panel(1.6,.6,q@T(0,-.75,.515),k.label((tag,),320,120,"FFFFFF","14161F"),.3); return h
def hs(sc,x,z,i,h=7):
    c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]; sc.bx(1.3,2.6,.15,T(x,1.3,z+2.55),"14532D",.04)
def dnote(sc,m,s=1.,q=1.,kind="smirk"):
    """hand drawn banknote, q = how much is drawn"""
    m=m@S(s); sc.bx(7.4,4.0,.12,m,"FFFDF0",.05); L=[]
    for y in(1.75,-1.75): L+=[(-3.3+.6*i,y+.06*sin(i*2.3+y),.62,.1,.1*sin(i*1.9)) for i in range(12)]
    for x in(-3.45,3.45): L+=[(x+.05*sin(i*2),-1.5+.6*i,.1,.62,.06*sin(i*2.7)) for i in range(6)]
    for i,(x,y,w_,h_,r) in enumerate(L[:int(len(L)*min(1,q*1.5))]): sc.bx(w_,h_,.05,m@T(x,y,.08)@RZ(r),INK,.0)
    q>.55 and [sc.panel(1.7,1.1,m@T(x,y,.085)@RZ(.08*x/2),k.label(("10",),170,110,"FFFDF0",INK),.4) for x,y in((-2.4,.95),(2.4,-.95))]
    if q>.7: f=m@T(0,.05,.1); sc.cy(1.2,.04,f@RX(pi/2),INK,n=28); sc.cy(1.1,.06,f@RX(pi/2),"FFFDF0",n=28); sc.panel(1.25,1.3,f@T(0,-.12,.06),k.face(kind,"FFFDF0"),.4); sc.bx(1.4,.36,.05,f@T(0,.62,.06)@RZ(.05),INK,.1); sc.bx(.9,.12,.05,f@T(.55,.45,.08),INK,.03)
    q>.9 and [sc.bx(1.3,.09,.04,m@T(x,y+.28*i,.09)@RZ(.05*(-1)**i),INK,0) for x,y in((-2.4,-1.1),(2.4,.7)) for i in range(3)]
def rnote(sc,m,s=1.,cp=0.):
    """ordinary printed banknote, cp = size of the copyright mark"""
    m=m@S(s); sc.bx(7.4,4.0,.12,m,"16A34A",.05); sc.bx(6.8,3.4,.14,m,"86EFAC",.05); sc.cy(1.1,.16,m@T(1.2,0,0)@RX(pi/2),"16A34A",n=28); sc.panel(1.4,1.4,m@T(1.2,0,.09),k.label(("£",),140,140,"16A34A","FFFFFF"),.4); sc.panel(2.0,1.0,m@T(-2.1,.95,.08),k.label(("£10",),200,100,"86EFAC","14532D"),.4); [sc.bx(1.6,.1,.03,m@T(-2.2,-.0-.3*i,.09),"16A34A",0) for i in range(2)]
    cp>.02 and (sc.cy(.62*cp,.1,m@T(-2.6,-1.15,.1)@RX(pi/2),"FFFFFF",n=26),sc.panel(1.0*cp,1.0*cp,m@T(-2.6,-1.15,.17),k.label(("©",),160,160,"FFFFFF","DC2626",None,190),.5))
def rich(sc,i,m,kind="happy",pose=None): h=k.person(sc,m,("4C1D95","7F1D1D","14532D")[i%3],kind,(0,3,1)[i%3],pose,hat="top",hair="E5E7EB",legs="17171C",extra="stache"); q=h@T(0,-.66,0); sc.bx(.9,.35,.15,q@T(0,-.25,.55),"FFD23F",.06); return h
def waiter(sc,m,kind="flat",pose=None,i=1): h=k.person(sc,m,"FFFFFF",kind,i,pose,hair="14161F",legs="17171C",hat="bun" if i==3 else None); q=h@T(0,-.66,0); sc.bx(1.5,1.3,.12,q@T(0,-1.25,.52),"DC2626",.05); return h
def rcpt(sc,m,s=1.,ls=("1 LUNCH","£10","THE CAFE")):
    m=m@S(s); sc.bx(3.6,5.6,.12,m,"FFFFFF",.02); [sc.bx(.42,.42,.12,m@T(-1.58+.45*i,-2.8,0)@RZ(pi/4),"FFFFFF",.01) for i in range(8)]; plate(sc,m@T(0,2.2,.08),3.2,.8,("RECEIPT",),"FFFFFF","14161F",.4,110)
    for i,x in enumerate(ls): plate(sc,m@T(0,1.0-1.15*i,.08),3.2,.85,(x,),"FFFFFF","DC2626" if i==2 else "374151",.4,110)
def cup(sc,m,t): sc.cy(.4,.7,m@T(0,.35,0),"FFFFFF",1.15); sc.cy(.4,.05,m@T(0,.71,0),"5B3A1E"); [sc.sp(.12,.2,.12,m@T(.1*sin(t*3+i),1.0+.35*((t*.8+i*.5)%1)+.1*i,0),"FFFFFF",emis=.2) for i in range(2)]
def sarnie(sc,m): sc.cy(1.2,.14,m@T(0,.07,0),"FFFFFF",n=26); sc.bx(1.4,.22,1.1,m@T(0,.3,0),"E8B06A",.08); sc.bx(1.5,.14,1.2,m@T(0,.46,0),"22C55E",.04); sc.bx(1.45,.14,1.15,m@T(0,.58,0),"DC2626",.04); sc.bx(1.4,.26,1.1,m@T(0,.76,0),"E8B06A",.1)
def shopn(sc,X,wall,cnt,t,sign_): 
    room(sc,X,wall,"6B4A2F",30,24); [sc.bx(5.2,.25,1.2,T(X-7.5*q*-1,y,-6.7),"8A5A33",.03) for q in(-1,1) for y in(5.6,8.2)]; [cup(sc,T(X+q*(6+1.3*j),y+.1,-6.6),0) for q in(-1,1) for j in range(3) for y in(5.6,8.2)]
    sc.bx(11,3.0,2.0,T(X,1.5,-1.4),cnt,.1); sc.bx(11.4,.3,2.4,T(X,3.1,-1.4),"FFFFFF",.05); sc.bx(9.4,1.7,.3,T(X,14.6,-6.8),"14161F",.1); plate(sc,T(X,14.6,-6.62),9.0,1.4,(sign_,),"14161F","FFD23F",.6)
def till(sc,m,op=0.): sc.bx(2.0,1.0,1.4,m@T(0,.5,0),"374151",.1); sc.bx(1.7,.8,.5,m@T(0,1.3,-.3)@RX(-.3),"4B5563",.08); sc.bx(1.8,.4,1.2,m@T(0,.25,1.0*op),"FFD23F",.03)
def wA(sc,t):
    X=A; shopn(sc,X,"0E7490","F5B700",t,"CAFE"); c_=t>b("c")-.4; j=min(1,max(0,(t-.0)/.5)); cup(sc,T(X+3.9,3.25,-1.2),t); sarnie(sc,T(X+1.0,3.25,-.7)); w3="shock" if t<b("b") or idr-.1<t<b("d") else "flat"
    waiter(sc,T(X+2.6,.9,-3.4)@RY(-.25),w3 if t<dea else "smirk",UP if w3=="shock" else dict(la=(1.2,-.2,1.),ra=(2.3,-.3,1.6)),3)
    if not c_:
        D(sc,T(X-1.6,hop(t,.22,9),1.0)@RY(.35),"happy",dict(la=(2.75,.05,.1),ra=(2.75,.05,.1))); dnote(sc,T(X-.9,6.9+hop(t,.22,9),1.1)@RZ(.07*sin(t*7))@RY(.12*sin(t*5)),.84); pb_(sc,t,lun-.15,X-.2,11.1,-1,("LUNCH: £10",),"DC2626",6.6,1.7)
    else:
        d2=t>b("d")-.15; dnote(sc,T(X-1.9,4.6,-.1)@RX(-.15)@RZ(.04*sin(t*4)),.5); D(sc,T(X-3.3,0,1.0)@RY(.7),"flat" if t<isn-.1 else "happy",dict(la=(.5,.1,.5),ra=(1.7+.12*sin(t*9),.1,.2)) if t<dea-.1 else dict(la=(.5,.1,.5),ra=(1.5,-.3,.2)))
        bub(sc,t,isn-.15,X-1.0,9.0,-.4,("NOT MONEY!",),"DC2626",6.2,2.0,idr-.35); bub(sc,t,idr-.25,X-1.0,9.0,-.4,("I DREW IT!",),"16A34A",6.2,2.0,b("d")-.15); pb_(sc,t,wor-.1,X,10.2,-1,("WORTH £10?",),"1E3A8A",7.4,2.0,dea-.12); pb_(sc,t,dea-.1,X,10.2,-1,("DEAL?",),"16A34A",6.0,2.2)
def wB(sc,t):
    X=B_; room(sc,X,"7C3AED","4B3A66",30,24); fl=E_(t,onl-.15,onl+.55); q=.1+.95*E_(t,b("b")-.35,pen+.45); m=T(X+.4,8.1,-2.6)@RY(pi*fl); dnote(sc,m@T(0,0,.02),1.12,q); sc.bx(8.25,4.45,.1,m@T(0,0,-.1),"FFFDF0",.05)
    if fl<.05: a=t*11; sc.cy(.16,3.6,T(X+.4+2.6*sin(a*.6),8.1+1.3*math.cos(a),-1.2)@RZ(-.5)@RX(.3)@T(0,1.9,0),"14161F",n=12); sc.cy(.02,.5,T(X+.4+2.6*sin(a*.6),8.1+1.3*math.cos(a),-1.2)@RZ(-.5)@RX(.3)@T(0,-.1,0),INK,8,n=10)
    if fl>.5: pb_(sc,t,W("b","one")-.05,X+.4,8.1,-1.6,("NOTHING HERE",),"DC2626",6.6,1.7)
    D(sc,T(X-2.4,0,1.4)@RY(.3),"smirk" if fl<.5 else "happy",dict(la=(.5,.1,.6),ra=(2.3+.3*sin(t*13),.1,.3)))
def wE1(sc,t):
    X=E1; [hs(sc,X-15+7.5*i,-7,i,7.5) for i in range(5)]; sc.bx(60,.1,9,T(X,.05,2.0),"B9BEC9",0); h_=t>b("h")-.4
    if not h_:
        for i in(0,1,2): g=P(t,b("e")+.12+.32*i); waiter(sc,T(X-3.6+3.6*i,0,-1.6),"angry",dict(la=(.5,.1,1.9),ra=(1.7+.15*sin(t*14+i),.1,.2)),(1,3,4)[i]); board(sc,T(X-3.6+3.6*i,8.0,-1.6)@S(g),("NO!",),("DC2626","C2410C","8B45E0")[i],2.9,1.5)
        u=max(0,t-get+.05); D(sc,T(X-3.2+2.6*min(1.2,u)*2,(6*u-7*u*u if u<.86 else 0),2.4)@T(0,2,0)@RZ(-2*pi*min(u,.8)/.8)@T(0,-2,0)@RY(.3),"shock" if u>0 else "smirk",UP if u>0 else dict(la=(1.5,-.2,.6),ra=(1.5,-.2,.6))); pb_(sc,t,get-.1,X,10.9,-1,("GET LOST!",),"DC2626",7.4,1.9); dnote(sc,T(X-2.6+2.2*u,5.2+1.6*sin(u*3),3.2)@RZ(u*4),.3) if u>0 else dnote(sc,T(X-3.0,2.9,3.6),.3)
    else:
        n=t>nop-.12; [civ(sc,i,T(X+q*(3.6+.3*(i%2)),hop(t+i*.3,.3,11),-1.2-1.0*(i%2))@RY(-q*.6),"happy",dict(la=(.5,.1,.5),ra=(1.75+.1*sin(t*11+i),.1,.1))) for i,q in enumerate((-1,1,-1.6,1.6))]; D(sc,T(X,0,1.6),"flat" if not n else "smirk",dict(la=(.6,.9,1.6),ra=(.6,.9,1.6)) if not n else dict(la=(1.5,-.3,.4),ra=(1.5,-.3,.4))); n and dnote(sc,T(X,3.9,3.4)@RZ(.06*sin(t*8)),.34); pb_(sc,t,plo-.35,X,10.7,-1,("LOST THE PLOT?",),"8B45E0",8.0,1.8,nop-.12); pb_(sc,t,nop-.1,X,9.6,-1,("NOPE.",),"DC2626",6.0,2.0)
def wA2(sc,t):
    X=A2; shopn(sc,X,"BE185D","1E3A8A",t,"THE CAFE"); o_=t>caf-.8
    if not o_:
        y=t>yes-.12; op=E_(t,chg-.25,chg); till(sc,T(X+3.8,3.25,-1.2),op); waiter(sc,T(X+1.6,.9,-3.4),"flat" if not y else "happy",dict(la=(.6,.1,.6),ra=(2.3,-.3,1.6)) if not y else CHEER(t)); D(sc,T(X-3.0,0,1.0)@RY(.6),"smirk" if t<chg else "happy",dict(la=(1.4,.0,.4),ra=(1.4,.0,.4)) if t<chg else UP); dnote(sc,T(X-.6,4.5,-.2)@RZ(.05*sin(t*5)),.5); pb_(sc,t,yes-.1,X,10.6,-1,("YES!",),"16A34A",6.0,2.0,chg-.2); pb_(sc,t,chg-.18,X,10.6,-1,("REAL CHANGE",),"C2410C",8.0,1.9)
        if t>chg-.1: [coin(sc,T(X+3.6-6.2*p,4.4+4.0*sin(pi*p),1.0+.5*H(i))@RX(t*9+i),.38) for i in range(9) for p in [((t-chg)*1.1+i/9)%1]]
    else:
        l=t>lot-.12; rich(sc,0,T(X-2.8,0,1.0)@RY(.6),"shock" if not l else "happy",dict(la=(1.4,.0,.4),ra=(1.4,.0,.4),iry=lambda q:bundle(sc,q@T(0,-.4,.2)@S(.8)))); waiter(sc,T(X+2.0,.9+(hop(t,.5,10) if l else 0),-3.4),"flat" if t<buy else "shock" if not l else "happy",dict(la=(1.9,-.2,.6),ra=(1.9,-.2,.6)) if not l else CHEER(t)); dnote(sc,T(X+2.0,4.9 if not l else 4.6,-1.7)@RZ(.05*sin(t*6)),.42); l and (cash(sc,X-.8,-1.2,min(1,(t-lot)*1.2),3.2,.42)); bub(sc,t,buy-.2,X-.9,9.2,-.4,("SELL IT TO ME!",),"DC2626",7.0,1.9,lot-.12); pb_(sc,t,lot-.1,X,10.8,-1,("WAY OVER £10",),"16A34A",8.2,2.0)
def wR1(sc,t):
    X=R1; room(sc,X,"7F1D1D","3B1D1D",30,24); [sc.bx(.5,14,.3,T(X+q*6.5,8,-6.8),"FFD23F",.05) for q in(-1,1)]; sc.cy(2.6,.25,T(X+1.0,3.0,.2),"FFFFFF",n=30); sc.cy(2.5,2.6,T(X+1.0,1.6,.2),"FFFFFF",1.0,n=30); pizza_=T(X+1.2,3.2,.9); sc.cy(1.2,.14,pizza_,"D9954A",n=24); sc.cy(1.0,.18,pizza_,"F2B632",n=24); [sc.cy(.18,.2,pizza_@T(.6*math.cos(a),.02,.6*sin(a)),"B3261E",n=10) for a in(0,1.3,2.6,3.9,5.2)]
    sc.cy(.12,1.5,T(X+.0,3.9,-.4),"FFFFFF"); sc.sp(.16,.3,.16,T(X+.0,4.9+.04*sin(t*20),-.4),"FF9A1F",emis=2.); D(sc,T(X-2.2,0,.8)@RY(.5),"happy",dict(la=(.8,.1,1.2),ra=(1.7+.5*sin(t*11),-.1,1.2))); waiter(sc,T(X+3.8,0,-.6)@RY(-.4),"happy",dict(la=(.5,.1,.5),ra=(1.7,.0,.4))); dnote(sc,T(X+2.9,7.7,-1.4)@RZ(.1*sin(t*5))@S(P(t,din-.2)),.5); pb_(sc,t,din-.15,X-.6,10.9,-2,("DINNER",),"C2410C",5.6,1.7)
def wR2(sc,t):
    X=R2; [hs(sc,X-15+7.5*i,-6,i+3,8) for i in range(5)]; sc.bx(60,.1,9,T(X,.05,2.0),"B9BEC9",0); D(sc,T(X-2.6,0,1.4)@RY(.6),"smirk",dict(la=(.5,.1,.5),ra=(1.55,.0,.2))); k.person(sc,T(X+2.6,0,1.0)@RY(-.5),"0F766E","happy" if t>ren-.1 else "flat",1,dict(la=(1.6,-.1,.4),ra=(1.6,-.1,.4)),hair="E5E7EB",extra="stache"); dnote(sc,T(X-.1+.5*E_(t,ren-.3,ren+.2),4.6,2.2)@RZ(.05*sin(t*6)),.46); pb_(sc,t,ren-.2,X,10.8,-1,("RENT: PAID!",),"16A34A",7.4,1.9)
def wG(sc,t):
    X=G; room(sc,X,"1E3A8A","5B3A1E",32,24); [ (sc.bx(4.1,2.5,.2,T(X+q*2.5,12.6,-7.0),GOLD,.06,spec=1.2),dnote(sc,T(X+q*2.5,12.6,-6.8),.48,1,("happy","smirk")[i])) for i,q in enumerate((-1,1))]; n=t>no_-.15; s_=t>W("j","he'll")-.1
    [rich(sc,i,T(X+x,hop(t+i*.4,.45,10) if not n else 0,z)@RY(-x*.16),"happy" if not n else "sad",dict(la=(2.4+.3*sin(t*10+i),.1,.2),ra=(2.4+.3*sin(t*11+i),.1,.2),iry=lambda q:bundle(sc,q@T(0,-.3,0)@S(.75))) if t>rch-.1 and not n else None) for i,(x,z) in enumerate(((-3.7,.4),(3.7,.4),(2.0,-2.2)))]
    D(sc,T(X-.2,0,1.6),"smirk" if not n else "angry" if not s_ else "happy",dict(la=(1.9,-.55,1.5),ra=(1.9,-.55,1.5)) if n and not s_ else dict(la=(.5,.1,.5),ra=(2.5+.2*sin(t*9),.1,.1))); dnote(sc,T(X-.2,2.7,2.9)@RZ(.05*sin(t*9)),.34) if not s_ else dnote(sc,T(X+.9,6.6,1.6)@RZ(.12*sin(t*9)),.42)
    pb_(sc,t,wan-.2,X,9.6,-3,("£££ PLEASE!",),"16A34A",7.4,1.9,no_-.15); pb_(sc,t,no_-.13,X,9.8,-3,("NOT FOR SALE",),"DC2626",8.0,1.9,W("j","he'll")-.12); pb_(sc,t,W("j","he'll")-.1,X,9.9,-3,("ONLY FOR SPENDING",),"C2410C",8.4,1.8)
def wQ(sc,t):
    X=Q; room(sc,X,"C2410C","4B3A2A",30,24); D(sc,T(X,0,1.4),"flat" if t<mak-.1 else "sad",dict(la=(.4,1.1,.3),ra=(.4,1.1,.3))); [sc.bx(.5,.7,.3,T(X+q*1.25,1.9,1.6)@RZ(q*.6),"FFFFFF",.12) for q in(-1,1)]; [sc.sp(.09,.07,.09,T(X+1.6+.7*sin(t*4+i*2),2.2+.5*math.cos(t*5+i*3),2.4),"14161F") for i in range(3)]; pb_(sc,t,b("k")-.1,X,9.8,-2,("HANG ON...",),"1E3A8A",7.0,1.9,mak-.2); pb_(sc,t,mak-.15,X,9.9,-2,("MONEY = £0?",),"DC2626",7.8,2.0)
def wM(sc,t):
    X=M; sc.bx(50,.2,24,T(X,.02,0),"F2D79A",0,spec=0); sc.bx(50,26,.4,T(X,12,-13),"0891B2",0); palm(sc,X-6.6,-5,8); palm(sc,X+6.4,-5,8.5); h=t>W("l","he's",1)-.15
    if not h: m=T(X+.4,8.4,-2)@RZ(.03*sin(t*4)); dnote(sc,m,.95); g=P(t,nsl); t>nsl-.08 and [sc.bx(8.2*g,.5,.2,m@T(0,0,.5)@RZ(a),"DC2626",.05) for a in(.5,-.5)]
    else:
        m=T(X+.4,9.0,-2.4)@S(P(t,W("l","he's",1)-.1)); sc.bx(8.6,5.6,.2,m,"E9C98A",.1); [sc.bx(9.0,.45,.4,m@T(0,y,0),"A9713F",.1) for y in(2.8,-2.8)]; [sc.bx(.5,.2,.08,m@T(-3.2+.72*i,-1.5+1.3*sin(i*.75)*.8+.22*i,.16)@RZ(.5*math.cos(i*.75)),"7C2D12",.03) for i in range(int(9*E_(t,W("l","selling",1)-.2,tre+.5)))]; g=P(t,tre); t>tre-.05 and [sc.bx(1.8*g,.4,.12,m@T(3.0,1.2,.2)@RZ(a),"DC2626",.05) for a in(.78,-.78)]; [sc.sp(.9,.6,.06,m@T(x,y,.1),"84CC16") for x,y in((-2.0,1.3),(1.2,-1.5))]
        op=E_(t,tre,tre+.35); c=T(X+2.6,0,1.6)@RY(-.3); sc.bx(2.8,1.5,1.8,c@T(0,.75,0),"8A5A33",.08); sc.bx(2.9,.7,1.9,c@T(0,1.5,-.95)@RX(-1.3*op)@T(0,.35,.95),"A9713F",.2); sc.bx(.5,.5,.1,c@T(0,1.2,.95),GOLD,.05); op>.3 and dnote(sc,c@T(0,1.5+1.5*op,0),.36)
    D(sc,T(X-2.3,0,1.6)@RY(.2),"smirk" if not h else "happy",dict(la=(.5,.1,.5),ra=(1.9,.2,.2)) if not h else CHEER(t)); pb_(sc,t,tre-.1,X+.2,12.9,-2.2,("TREASURE HUNT!",),"16A34A",8.0,1.5)
def wK(sc,t):
    X=K1; room(sc,X,"15803D","5B4A2F",30,24); s_=t>sel-.1; n=t>b("n")-.35; sc.bx(7.0,2.0,2.2,T(X,1.0,-1.0),"8A5A33",.08); sc.bx(7.4,.3,2.5,T(X,2.1,-1.0),"A9713F",.05)
    rcpt(sc,T(X-1.6 if not s_ else X,8.8 if not s_ else 8.4,-1.8)@RZ(.04*sin(t*4))@S(P(t,rec-.25)),.95 if not s_ else 1.05); 
    if not s_: t>rec+.05 and [coin(sc,T(X+2.4+.9*math.cos(a+t*2),8.2+.9*sin(a+t*2),-1.4)@RX(pi/2)@S(P(t,rec+.1)),.75) for a in(0,2.1,4.2)]
    D(sc,T(X-3.0,0,1.4)@RY(.5),"smirk" if not s_ else "happy",dict(la=(.5,.1,.5),ra=(2.3,.0,.2)) if not s_ else dict(la=(1.5,-.1,.4),ra=(1.5,-.1,.4)))
    if s_: rich(sc,0,T(X+3.0,0,1.4)@RY(-.5),"happy",dict(la=(1.6+.2*sin(t*8),-.1,.3),ra=(1.6,-.1,.3))); cash(sc,X+.0,.2,min(1,(t-sel+.3)*1.6),2.2,.5) 
    pb_(sc,t,sel-.15,X,13.2,-2,("SOLD!",),"DC2626",5.6,1.5,b("n")-.3); 
    if t>whe-.15: g=P(t,whe-.1); [sc.bx(4.0*g,.18,.1,T(X,6.6+y,-1.4),"FFD23F",.03,emis=.6) for y in(0,1.35)]; [sc.bx(.18,1.5*g,.1,T(X+q*2.0,7.27,-1.4),"FFD23F",.03,emis=.6) for q in(-1,1)]
def wN(sc,t):
    X=N_; u=(t*17)%7.5; [hs(sc,X-26.25+7.5*i-u+7.5,-6,(i+int(t*17/7.5))%6,7.5) for i in range(8)]; sc.bx(60,.1,9,T(X,.05,2.0),"B9BEC9",0); [sc.bx(2.2,.05,.3,T(X-20+5*i-(t*17)%5,.12,4.4),"FFFFFF",0) for i in range(10)]
    rich(sc,0,T(X-.4,hop(t,.4,16),1.4)@RY(1.15),"happy",run(t*17)); rcpt(sc,T(X+1.2,6.6+.3*sin(t*15),2.2)@RZ(.2*sin(t*12)),.55); [puff(sc,t,run_-.3+.25*i,(X-2.4,.5,1.4),7,"FFFFFF",5,.5,.3) for i in range(4)]; [sc.bx(1.6,.08,.08,T(X-3.4-.6*H(i)-((t*9+i)%2),1.5+i*.8,1.6),"FFFFFF",0,emis=.5) for i in range(5)]
def wP(sc,t):
    X=P_; room(sc,X,"6D28D9","3B2F4A",32,24); D(sc,T(X,hop(t,.7,9),1.6),"happy",CHEER(t)); waiter(sc,T(X-3.2,hop(t+.2,.7,9),.6),"happy",CHEER(t,1)); rich(sc,0,T(X+3.2,hop(t+.4,.7,9),.6),"happy",CHEER(t,2)); conf(sc,t,win-.6,X,0,50); pb_(sc,t,win-.35,X,10.6,-2,("EVERYBODY WINS!",),"16A34A",8.4,1.9)
def wBk(sc,t):
    X=Bk; sc.bx(50,.1,14,T(X,.05,3),"B9BEC9",0); bank(sc,X,-5,t); [ (sc.sp(1.0,1.15,.3,T(X+q*2.0,7.4,-1.2),"FFFFFF",emis=.2),sc.sp(.42,.55,.2,T(X+q*2.0+.2*sin(t*2),7.1,-.95),"14161F")) for q in(-1,1)]; [sc.sp(.22,.22,.2,T(X+1.9*math.cos(a),3.4+1.3*sin(a),-1.0),"14161F") for a in np.linspace(.25,pi-.25,17)]; [sc.bx(1.9,.4,.3,T(X+q*2.1,9.0,-1.0)@RZ(-q*.35),"14161F",.08) for q in(-1,1)]; [sc.sp(.3,.42,.3,T(X+q*2.9,6.2-((t*3.5+q*.3)%1)*4.5,-.6),"38BDF8",emis=.3) for q in(-1,1)]
def judge(sc,m,kind,q):
    h=k.person(sc,m,"14161F",kind,1,dict(la=(1.3,.1,.5),ra=(2.7-1.5*q,.1,.3),iry=lambda n:(sc.bx(.16,1.6,.16,n@T(0,-.8,.1),"8A5A33",.02),sc.cy(.32,1.0,n@T(0,-1.6,.1)@RZ(pi/2),"6B3E1F",n=14))),hair="F3F4F6",legs="14161F"); [sc.sp(.36,.42,.36,h@T(z*.72,-.1-.42*i,0),"F3F4F6") for z in(-1,1) for i in range(3)]; sc.bx(1.5,.5,1.4,h@T(0,.62,0),"F3F4F6",.2)
def wCt(sc,t):
    X=Ct; sc.bx(32,22,.5,T(X,11,-7.6),"8A5A33",.05); sc.bx(32,.3,18,T(X,0,-.6),"6B3E1F",.03); [sc.bx(4.2,13,.3,T(X-12.8+5.1*i,8,-7.2),"A9713F",.1) for i in range(6)]; r=t>b("r")-.3
    if not r:
        sc.bx(8.0,4.8,3,T(X,2.4,-5.0),"6B3E1F",.12); sc.bx(8.6,.5,3.4,T(X,5.0,-5.0),"4A2A14",.08); hit=E_(t,cou-.3,cou)-E_(t,cou+.2,cou+.5); judge(sc,T(X,3.1,-6.0),"angry",hit); [sc.bx(3.4,1.4,2.4,T(X+q*3.2,.7,-.2),"4A2A14",.08) for q in(-1,1)]; D(sc,T(X-3.2,1.4,-.2)@RY(.4),"flat" if t<cop-.1 else "shock"); h=k.person(sc,T(X+3.2,1.4,-.2)@RY(-.4),"14532D","angry",0,dict(la=(.5,.1,.5),ra=(1.75+.15*sin(t*12),.1,.1)),hat="top",hair="8A8F99",legs="17171C"); pb_(sc,t,eng-.3,X+.2,13.0,-3,("THE BANK v DAVE",),"1E3A8A",8.6,1.7,cop-.15); 
        if t>cop-.15: g=P(t,cop-.1); rnote(sc,T(X-2.5,12.9,-3)@S(g),.58); dnote(sc,T(X+2.5,12.9,-3)@S(g),.58)
    else:
        w_=t>ngu-.12; f=t>few-.35; [sc.bx(11.5,1.5+1.7*j,1.6,T(X,(1.5+1.7*j)/2,-2.2-1.9*j),"6B3E1F",.06) for j in(0,1)]; [civ(sc,i,T(X-4.4+2.2*(i%5)+.0,(1.5+1.7*(i//5))-1.1+hop(t+i*.23,.3,10)*w_,-2.6-1.9*(i//5)),"happy" if w_ else "flat",CHEER(t,i) if w_ else None) for i in range(10)]; D(sc,T(X-.2,0,2.4),"shock" if not w_ else "happy",dict(la=(2.0,-.4,1.8),ra=(2.0,-.4,1.8)) if not w_ else CHEER(t)); pb_(sc,t,ngu-.1,X,12.4,-2,("NOT GUILTY!",),"16A34A",8.4,2.1,few-.4); pb_(sc,t,few-.35,X+1.6,12.4,-2,("MINUTES!",),"C2410C",5.6,1.9); f and clock(sc,T(X-3.0,12.4,-2),t,(t-few)*.35,1.6)
def wLd(sc,t):
    X=Ld; [hs(sc,X-15+7.5*i,-11,i,7) for i in range(5)]; sc.bx(60,.1,10,T(X,.05,2.4),"3B3F4A",0); m=T(X+4.0,0,-5); sc.bx(3.0,13,3.0,m@T(0,6.5,0),"D9B36A",.05); sc.bx(3.5,3.4,3.5,m@T(0,14,0),"C99B4E",.06); clock(sc,m@T(0,14,1.8),t,.1+t*.05,1.35); sc.cy(2.3,3.6,m@T(0,17.4,0),"33564A",.02,n=4)
    bxx=X-9+7.5*E_(t,b("s")-.4,ldn+.3); [sc.bx(6.6,y1,2.6,T(bxx,y0,-1.0),c,.12) for y0,y1,c in((3.1,4.6,"DC2626"),)]; [sc.bx(1.0,1.0,.1,T(bxx-2.5+1.25*i,y,.34),"DFF3FF",.03,emis=.2) for i in range(5) for y in(2.6,4.5)]; [sc.cy(.65,.3,T(bxx+q*2.0,.75,.3)@RX(pi/2),"14161F",n=18) for q in(-1,1)]; sc.bx(4.6,.6,.08,T(bxx,3.5,.34),"FFFFFF",.02)
    D(sc,T(X+1.6,0,2.4),"happy",dict(la=(.5,.1,.5),ra=(2.75,.3,.3+.4*sin(t*12)))); pb_(sc,t,rl-.15,X-.6,11.0,-1,("REAL STORY",),"16A34A",7.4,1.8,ldn-.1); pb_(sc,t,ldn-.08,X-.6,11.0,-1,("LONDON, 1987",),"1E3A8A",7.8,1.8)
def wAu(sc,t):
    X=Au; room(sc,X,"312E81","3B2F4A",32,24); m=T(X-1.2,8.6,-4.6); sc.bx(7.4,4.6,.4,m,GOLD,.1,spec=1.3); dnote(sc,m@T(0,0,.3),.86); hit=E_(t,sld-.25,sld)-E_(t,sld+.2,sld+.5); auct(sc,T(X+3.7,1.6,-2.2)@RY(-.2),t,hit,"happy"); sc.bx(2.8,3.6,1.6,T(X+3.7,1.8,-.8),"6B3E1F",.08); [k.person(sc,T(X-4.6+2.3*i,-1.2,3.0)@RY(pi),("7F1D1D","14532D","1E3A8A","4C1D95")[i],"happy",i,dict(la=(.2,.1,.2),ra=(2.8 if int(t*4)%4==i else .4,.1,.1)),hair=HAIR[i]) for i in range(4)]
    pb_(sc,t,W("t","say")-.2,X-.4,12.9,-3,("SO THEY SAY...",),"8B45E0",7.0,1.6,fou-.15); pb_(sc,t,fou-.12,X-.2,12.9,-3,("$420,000",),"16A34A",8.2,2.2); conf(sc,t,fou,X,-2,40)
def wPr(sc,t):
    X=Pr; room(sc,X,"475569","334155",36,24); sc.bx(24,1.2,3.0,T(X,2.6,-1.6),"1F2937",.1); [sc.cy(.5,3.1,T(X-10+2.0*i,2.6,-1.6)@RX(pi/2)@RY(t*4),"9AA2B2",n=10) for i in range(11)]; pz=abs(sin((t-cpr)*pi*1.25)); sc.bx(4.6,5.0,3.6,T(X,9.6+1.7*pz,-2.6),"DC2626",.15); sc.cy(.5,2.4,T(X,6.2+1.7*pz,-2.6),"9AA2B2"); plate(sc,T(X,9.6+1.7*pz,-.78),4.0,2.6,("©",),"DC2626","FFFFFF",.5)
    for i in range(6): x=((t-cpr)*1.25*5.4+i*5.4)%32.4-16.2; rnote(sc,T(X+x,4.1,-1.3)@RX(-.45),.55,1.2 if x>0 else 0.)
    sc.bx(36,.2,12,T(X,-.02,11),"334155",0); D(sc,T(X-2.5,0,2.0)@RY(.2),"flat" if t<cpr else "shock",dict(la=(.5,.9,1.6),ra=(.5,.9,1.6)) if t<cpr else UP); k.person(sc,T(X+2.8,0,1.6)@RY(-.3),"14532D","smirk",0,dict(la=(.5,.9,1.6),ra=(.5,.9,1.6)),hat="top",hair="8A8F99",legs="17171C")
def wV(sc,t):
    X=V; room(sc,X,"0F766E","3B4A3A",32,24); l=E_(t,loo-.2,loo+.4); z_=.95+.1*l; c0=X+.3; m=T(c0,8.8,-3.0)@S(z_); rnote(sc,m,1.,.55); g=T(c0+1.6-(1.6+2.5*z_)*l,9.8-(1.0+1.1*z_)*l,-1.4)
    [sc.sp(.17,.17,.17,g@T(1.75*math.cos(a),1.75*sin(a),0),"14161F") for a in np.arange(0,2*pi,pi/26)]; sc.bx(.5,2.6,.5,g@RZ(.6)@T(0,-3.0,0),"8A5A33",.1)
    if l>.7: sc.cy(1.65,.1,g@RX(pi/2),"FFFFFF",n=34); sc.panel(2.3,2.3,g@T(0,0,.08),k.label(("©",),260,260,"FFFFFF","DC2626",None,300),.6)
    b_=t>bec-.15; D(sc,T(X-2.4,hop(t,.3,9)*b_,1.6)@RY(.25),"smirk" if not b_ else "happy",dict(la=(.5,.1,.5),ra=(2.2,.1,.3)) if not b_ else dict(la=(1.6,-.5,1.5),ra=(1.6,-.5,1.5))); pb_(sc,t,bec-.12,X+.2,12.6,-2,("THANKS, DAVE",),"C2410C",7.6,1.8)
WS=[(A,wA,18,-15,15),(B_,wB,18,-15,15),(E1,wE1,26,-19,19),(A2,wA2,18,-15,15),(R1,wR1,18,-15,15),(R2,wR2,26,-19,19),(G,wG,18,-16,16),(Q,wQ,18,-15,15),(M,wM,27,-25,25),(K1,wK,18,-15,15),(N_,wN,32,-28,28),(P_,wP,18,-16,16),(Bk,wBk,26,-25,25),(Ct,wCt,18,-16,16),(Ld,wLd,28,-19,19),(Au,wAu,18,-16,16),(Pr,wPr,20,-18,18),(V,wV,18,-16,16)]
def fill(sc,cx,t):
    for (a,_,_,_,wa),(c,_,_,wc,_) in zip(WS[:-1],WS[1:]):
        lo,hi=a+wa,c+wc
        if hi-lo<3 or cx<lo-18 or cx>hi+18: continue
        L=hi-lo; n=max(1,round(L/7.5)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]; [stage.tree(sc,lo+L*i/n,-4,1.0,i) for i in range(1,n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,520,L=1500,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r,_,_ in WS:
        if abs(x-cx)<12+r: f(sc,t)
    sh=(0,0,0)
    for q in(get,nop,no_,nsl,exc,cou,ngu,fou,cpr): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("squeak",.1),("flip",.35),("ding",lun),("pop",drw),("squeak",b("b")+.1),("squeak",b("b")+.45),("squeak",pen-.1),("whoosh",onl),("pop",W("b","one")),("pop",isn),("ding",idr-.2),("pop",wor),("bell",dea),("pop",b("e")+.12),("pop",b("e")+.44),("pop",b("e")+.76),("boom",get),("down",los),("ding",yes),("cheer",yes+.1),("coins",chg),("coins",rea),("ding",din),("pop",ren-.15),("ding",ren+.1),("crowd",b("h")),("boom",nop),("cheer",rch),("pop",wan),("boom",no_),("squeak",wnt),("ding",spe),("pop",b("k")),("sad",mon-.2),("boom",nsl),("up",W("l","selling",1)),("ding",tre+.1),("cheer",tre+.3),("flip",rec-.1),("coins",ch2),("boom",sel),("coins",sel+.2),("pop",whe),("steps",run_-.2),("steps",run_+.3),("bell",caf),("pop",buy),("coins",lot),("cheer",lot+.2),("cheer",win-.2),("boom",exc),("sad",exc+.2),("pop",eng),("boom",cou),("flip",cop-.1),("ding",ngu),("cheer",ngu+.1),("click",few),("click",few+.25),("click",few+.5),("ding",rl),("horn",ldn),("pop",W("t","say")),("boom",sld),("coins",fou),("cheer",fou+.1),("machine",b("u")),("machine",sta),("boom",cpr),("boom",cpr+.8),("whoosh",loo),("ding",loo+.5),("cheer",bec),("pop",bec)]+[("whoosh",b(x)-.2) for x in("b","c","e","f","g","h","i","k","l","m","n","p","q","r","s","t","u","v")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
