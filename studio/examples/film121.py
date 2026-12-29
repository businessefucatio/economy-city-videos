import sys
from auto import *
from items import hous
b=lambda key:st(key); END=stage.TOTAL
A,F_,G,O,L,C_,S_,Hs=0.,70.,125.,225.,275.,325.,375.,430.
evy=W("a","every"); wrk=W("a","work"); pas=W("b","past"); rol=W("b","roller"); bur=W("c","burger"); lea=W("c","leaves"); bk=W("d","back"); piz=W("d","pizza"); le2=W("d","leaves"); d2=W("e","next",1); d3=W("e","next",2); stf=W("f","staff"); hel=W("f","hello"); wth=W("g","work"); spy=W("g","is"); sca=W("g","is",1); scr=W("g","scared"); nop=W("h","nope"); eng=W("h","engineer"); fmi=W("h","five"); uni=W("i","uni"); dbt=W("i","debt"); lad=W("j","lady"); ftn=W("j","fifteen"); nk=W("k","nope"); yrl=W("l","yearly"); hun=W("l","hundred"); gi=W("m","in"); par=W("m","parking"); mea=W("m","two"); nt=W("n","not"); dy=W("n","two",1); sev=W("o","seven"); tth=W("p","two"); svh=W("p","seven"); bal=W("p","balls"); hea=W("q","healthy"); sal=W("q","salad"); paid=W("r","paid"); mar=W("r","married"); hse=W("r","house"); cal=W("s","california"); nws=W("s","news"); yep=W("t","yep"); rgt=W("t","right"); chg=W("u","changing"); hap=W("u","happy"); sct=W("v","scariest"); chk=W("v","chicken")
CAM=autocam([(0,A,19,5.7,1.2),(wrk-.35,A,15.5,5.3),(b("b")-.1,A,23,7.4,1.6),(rol-.2,A,20,6.4),(b("c")-.1,F_,18,5.8),(lea-.25,F_,20.5,6.3),(b("d")-.1,F_,18.5,5.9),(le2-.3,F_,20.5,6.3),(b("e")-.1,A,20,6.2),(b("f")-.1,A,20,6.0),(hel-.3,A,17.5,5.6),
(b("g")-.1,G,19.5,6.1),(spy-.15,G+22,19.5,6.0),(sca-.12,G+44,20,6.2),(b("h")-.1,O,19.5,6.0),(eng-.2,O,17.5,5.7),(fmi-.25,O,20,6.3),(b("i")-.1,O,18.5,6.0),(b("j")-.1,O,20,6.1),(ftn-.3,O,18,5.8),(b("k")-.1,O-1.6,15,5.2),
(b("l")-.1,L,22,6.9),(hun-.3,L,19,6.6),(b("m")-.1,L,20.5,6.9),(b("n")-.1,L,21,6.7),(dy-.1,L,18.5,6.4),(b("o")-.1,A,20,6.2),(b("p")-.1,C_,20.5,6.4),(svh-.3,C_,21.5,6.6),(b("q")-.1,S_,18,5.7),(W("q","later")-.15,S_,20,6.2),
(b("r")-.1,Hs-26,18.5,5.9),(mar-.4,Hs-26,17,5.6),(hse-.45,Hs,21.5,6.4),(b("s")-.1,A,27,8.8,2),(nws-.3,A,20,6.4),(b("t")-.1,Hs,20,6.2),(yep-.1,Hs,24,7.6),(rgt+.1,Hs,27,8.8),(b("u")-.1,F_,20.5,6.4),(hap-.35,F_,17.5,5.8),(b("v")-.1,A,24,7.4),(sct-.1,A,21,6.4)],END)
# ---- track
def _trk():
    p=[]
    for x in np.arange(-26,-4,.5): p.append((x,9.5+3.6*sin(x*.55)))
    x0,y0=p[-1]; R_=3.6; 
    for a in np.arange(0,2*pi+.01,.14): p.append((x0+1.2+R_*sin(a)+a*.35,y0+R_*(1-math.cos(a))))
    x1,y1=p[-1]
    for i,x in enumerate(np.arange(x1+.5,28,.5)): p.append((x,y1+3.0*sin(i*.27)*min(1,i/4)))
    return np.array(p)
TR=_trk(); TS=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(TR,axis=0).T))]); TL=TS[-1]
def tp(s): s=min(TL,max(0,s)); x=np.interp(s,TS,TR[:,0]); y=np.interp(s,TS,TR[:,1]); e=.35; x1,y1=np.interp(s+e,TS,TR[:,0]),np.interp(s+e,TS,TR[:,1]); x0,y0=np.interp(s-e,TS,TR[:,0]),np.interp(s-e,TS,TR[:,1]); return x,y,math.atan2(y1-y0,x1-x0)
def coaster(sc,X,t,z=-13,v=13.,c="DC2626"):
    n=int(TL/1.1)
    for i in range(n): x,y,a=tp(i*1.1+.55); m=T(X+x,y,z)@RZ(a); [sc.bx(1.25,.2,.2,m@T(0,0,q*.6),c,.03,spec=.8) for q in(-1,1)]; sc.bx(.2,.14,1.3,m@T(0,-.15,0),"FFFFFF",.02)
    for i in range(0,len(TR),6):
        x,y=TR[i]; (x<-5 or x>4) and sc.bx(.22,y,.22,T(X+x,y/2-.2,z),"E5E7EB",.03)
    s=(t*v)%(TL+10)
    for j in range(4):
        q=s-j*1.95
        if .5<q<TL-.5:
            x,y,a=tp(q); m=T(X+x,y,z)@RZ(a); sc.bx(1.75,.8,1.5,m@T(0,.55,0),CC[j%2*2+1] if j else "FFD23F",.15,spec=.9); k.person(sc,m@T(0,.1,0)@RY(pi/2-.7)@S(.52),COL[(j+1)%6],"shock" if j%2 else "happy",j,UP,hair=HAIR[j])
def wheel(sc,x,z,t,R_=6.5):
    y=R_+2.4; [sc.bx(.4,y+1,.4,T(x+q*2,y/2,z)@RZ(q*.22),"FFFFFF",.04) for q in(-1,1)]
    for i in range(20): a=i*pi/10+t*.35; sc.bx(2.08,.28,.28,T(x+R_*math.cos(a),y+R_*sin(a),z)@RZ(a+pi/2),"F472B6",.03)
    for i in range(10): a=i*pi/5+t*.35; sc.bx(R_,.14,.14,T(x+R_/2*math.cos(a),y+R_/2*sin(a),z)@RZ(a),"FFFFFF",.02); sc.bx(1.3,1.2,1.2,T(x+R_*math.cos(a),y+R_*sin(a)-.8,z+.3),CC[i%5],.2)
    sc.sp(.7,.7,.7,T(x,y,z+.2),"FFD23F")
# ---- Dave in his work shirt
def wd(sc,m,kind="smirk",pose=None,**q):
    h=k.person(sc,m,"F07A1A",kind,0,pose,hat="cap",hair="5B2A12",**q); u=h@T(0,-.66,0); [sc.bx(.6,.24,.1,u@T(s*.33,-.13,.52)@RZ(-s*.35),"FFFFFF",.03) for s in(-1,1)]; sc.bx(.32,.3,.12,u@T(0,-.28,.54),"1E3A8A",.05); sc.bx(.4,1.15,.08,u@T(0,-.98,.54),"1E3A8A",.06); sc.panel(.68,.34,u@T(.6,-.62,.53),k.label(("DAVE",),200,100,"FFFFFF","14161F"),.3); return h
def case(sc,q): sc.bx(.4,1.2,1.7,q@T(0,-.75,0),"6B3E1F",.1,spec=.6); sc.bx(.42,.16,1.72,q@T(0,-.6,0),"FFD23F",.03); sc.bx(.14,.3,.6,q@T(0,-.1,0),"3A2415",.04)
def stroll(t,sp_=9): p=walk(t*sp_,.65); p["iry"]=lambda q:case(sc_[0],q); return p
sc_=[None]
def burger(sc,m,s=1.): m=m@S(s); sc.cy(1.0,.4,m@T(0,.2,0),"D98E45",n=22); sc.cy(1.12,.16,m@T(0,.46,0),"4DB85B",n=16); sc.cy(1.02,.34,m@T(0,.68,0),"5B2A12",n=22); sc.bx(1.6,.1,1.6,m@T(0,.89,0)@RY(.6),"FFC928",.02); sc.sp(1.05,.75,1.05,m@T(0,.95,0),"E8A65C"); [sc.sp(.07,.05,.07,m@T(.6*math.cos(i*2.4)*(.4+.1*i),1.6-.05*i,.6*sin(i*2.4)*(.4+.1*i)),"FFF6D8") for i in range(6)]
def pz(sc,m,s=1.): m=m@S(s); sc.cy(1.5,.2,m@T(0,.1,0),"D9954A",n=24); sc.cy(1.3,.24,m@T(0,.12,0),"F2B632",n=24); [sc.cy(.26,.28,m@T(math.cos(a)*r,.13,sin(a)*r),"B3261E",n=12) for a,r in((0,.75),(1.3,.85),(2.5,.7),(3.7,.85),(5.0,.75),(.6,.15))]
def fries(sc,m,s=1.): m=m@S(s); [sc.bx(.16,1.3+.4*H(i),.16,m@T(-.45+.15*i,1.0,.1*(i%3-1))@RZ(.1*(3-i)*.6),"FFD23F",.02) for i in range(7)]; sc.bx(1.3,1.1,.8,m@T(0,.55,0),"DC2626",.06)
def ball(sc,m,s=1.,i=0): m=m@S(s); sc.sp(1,.94,1,m,("C8792F","B96A25","D48A3C")[i%3],spec=.3); 
def pball(sc,m,t,s): 
    ball(sc,m,s); m=m@S(s); [sc.sp(.13,.1,.13,m@T(math.cos(j*2.4)*math.sqrt(1-(1-2*(j+.5)/22)**2),1-2*(j+.5)/22,sin(j*2.4)*math.sqrt(1-(1-2*(j+.5)/22)**2)),"9C5519") for j in range(22)]
def plt_(sc,m,r=1.5): sc.cy(r,.14,m@T(0,.07,0),"FFFFFF",n=28,spec=.8)
def gate(sc,X,z=-4.6):
    for q in(-1,1): sc.bx(1.7,9.0,1.7,T(X+q*5.6,4.5,z),"8B45E0",.1); [sc.bx(1.74,.6,1.74,T(X+q*5.6,1+2*j,z),"FFD23F",.04) for j in range(4)]; sc.sp(1.0,1.0,1.0,T(X+q*5.6,9.9,z),"FFD23F",spec=1.)
def ground_(sc,X,w_=60): sc.bx(w_,.08,18,T(X,.02,-1),"E9B97A",0); [sc.bx(1.4,.05,1.4,T(X-14+4*i,.05,-4+4*(j%3)),"DFA55F",.02) for i in range(8) for j in range(3)]
def kid(sc,i,x,z,t,ry=0.): civ(sc,i,T(x,.2*abs(sin(t*8+i)),z)@RY(ry)@S(.8),"happy",dict(la=(.3,.1,.3),ra=(2.6,.1,.1))); p=T(x+1.2,6.2+.15*sin(t*3+i),z); sc.sp(.75,.9,.75,p,CC[i%5],spec=1.); sc.bx(.05,2.2,.05,T(x+1.18,4.3,z),"FFFFFF",0)
def staff(sc,i,m,t): k.person(sc,m,"0EA5A4","happy",i,dict(la=(.3,.1,.3),ra=(2.7,.15+.35*sin(t*12+i),.2)),hat="cap",legs="F3F4F6",hair=HAIR[i%5])
def park(sc,t):
    X=A; ground_(sc,X); coaster(sc,X,t+2.6); wheel(sc,X+17,-24,t); wheel(sc,X-19,-28,t+2); [stage.tree(sc,X+x,-8.5,.9,i) for i,x in enumerate((-13,-9,9,13))]
    if t<b("b")-.1:
        gate(sc,X); board(sc,T(X,9.9,-4.4),("THEME PARK",),"DB2777",9.0,1.9); wd(sc,T(X-2.4+1.0*t,.05*abs(sin(t*9)),1.6)@RY(.45),"smirk",stroll(t)); kid(sc,3,X+3.4,-1.6,t,-.4); kid(sc,1,X-4.4,-2.0,t,.4)
        pb_(sc,t,evy-.1,X,7.6,-2.0,("EVERY DAY",),"DC2626",6.0,1.5,wrk-.3)
    elif t<b("c"):
        wd(sc,T(X-3+2.2*(t-b("b")),.05*abs(sin(t*9)),2.2)@RY(1.0),"flat",stroll(t,10)); pb_(sc,t,pas-.1,X,11.6 if t<rol-.1 else 10.3,-3,("STRAIGHT PAST",),"C2410C",8.6,1.9)
    elif b("e")-.4<t<b("f")-.1:
        t0,nm=(b("e"),"MONDAY") if t<d2-.15 else (d2-.12,"TUESDAY") if t<d3-.15 else (d3-.12,"WEDNESDAY"); u=max(0,t-t0); d=1 if nm!="TUESDAY" else 1; wd(sc,T(X-2.8+4.2*u,.05*abs(sin(t*9)),2.2)@RY(.9),"smirk",stroll(t,12)); gate(sc,X); pb_(sc,t,t0,X,10.2,-3,(nm,),{"M":"2B6BF3","T":"16A34A","W":"DC2626"}[nm[0]],8.2,2.1); kid(sc,2,X+3.8,-1.8,t,-.4)
    elif b("f")-.1<=t<b("g"):
        wd(sc,T(X-.1,.05*abs(sin(t*9)),2.6)@RY(.15),"happy" if t>hel-.2 else "smirk",stroll(t,8) if t<hel-.2 else dict(la=(.3,.1,.3),ra=(2.7,.2+.3*sin(t*12),.2))); [staff(sc,i,T(X+x,.15*abs(sin(t*9+i)),z)@RY(-.12*x),t) for i,(x,z) in enumerate(((-3.6,.6),(3.5,.6),(-1.9,-1.8),(2.0,-1.8)))]
        for i,(x,y) in enumerate(((-2.4,8.6),(2.3,9.7),(-1.2,11.3))): bub(sc,t,stf+.1+.22*i,X+x*.9,y-.6,-1.5+.4*i,("HELLO!",),("2B6BF3","DC2626","16A34A")[i],4.0,1.4)
    elif b("o")-.4<t<b("p"):
        n=min(7,1+int(max(0,t-b("o")-.05)/((sev+.25-b("o"))/6.4))); wd(sc,T(X-2.4+((t-b("o"))*7.)%4.8 if n<7 else X,.05*abs(sin(t*9)),2.2)@RY(.9 if n<7 else 0),"smirk" if n<7 else "happy",stroll(t,14) if n<7 else CHEER(t)); gate(sc,X); m=T(X,9.6,-3); sc.bx(6.4,3.6,.4,m,"FFFFFF",.1); plate(sc,m@T(0,1.0,.22),6.0,1.3,("YEAR",),"DC2626","FFFFFF",.6); plate(sc,m@T(0,-.65,.22),6.0,1.9,(str(n),),"FFFFFF","14161F",.5); conf(sc,t,sev,X,2)
    elif b("s")-.4<t<b("t"):
        [palm(sc,X+x,-3.5,6.5) for x in(-7.2,7.2)]; wd(sc,T(X,0,2.0),"happy",CHEER(t)); pb_(sc,t,cal-.15,X,14.0,-3,("CALIFORNIA",),"1E3A8A",11,2.7,nws-.2)
        if t>nws-.35: m=T(X,9.4,-.8)@RZ(.04*sin(t*4)-.03)@S(P(t,nws-.3)); sc.bx(6.8,4.8,.2,m,"F6F1E1",.04); plate(sc,m@T(0,1.75,.12),6.2,1.0,("DAILY NEWS 2021",),"F6F1E1","14161F",.4); plate(sc,m@T(0,.15,.12),6.2,1.8,("MAN LIVES ON","THEME PARK FOOD"),"DC2626","FFFFFF",.7); [sc.bx(5.6-1.2*(i%2),.2,.05,m@T(-.1,-1.3-.4*i,.12),"9AA2B2",.01) for i in range(2)]
    elif t>b("v")-.4:
        g=t>sct-.15; x=X+2.2+.25*sin(t*3); [wd(sc,T(x if g else X,.3*abs(sin(t*16)) if g else 0,2.0)@RY(.55 if g else 0),"shock" if g else "happy",run(t*20) if g else CHEER(t))]
        if g: q=E_(t,sct-.15,chk+.1); pball(sc,T(X-9+6.4*q,2.6+.25*abs(sin(t*9)),.2)@RZ(-t*5),t,2.6); pb_(sc,t,chk-.15,X,11.2,-3,("CHICKEN BALLS",),"C2410C",8.6,2.0)
        else: gate(sc,X); pb_(sc,t,b("v")+.05,X,11.4,-3,("7 YEARS",),"2B6BF3",8.0,2.4)
def stall(sc,t):
    X=F_; ground_(sc,X,40); wheel(sc,X+9,-22,t); [stage.tree(sc,X+x,-9.5,1.0,i) for i,x in enumerate((-10,10))]
    sc.bx(9.6,7.4,3.6,T(X,3.7,-6.6),"FBBF24",.08); sc.bx(8.0,3.4,.2,T(X,4.6,-4.75),"7C2D12",.05); [sc.bx(1.2,.2,2.6,T(X-4.2+1.2*i,7.2,-3.9)@RX(.3),"DC2626" if i%2 else "FFFFFF",.03) for i in range(8)]; staff(sc,1,T(X+2.7,.1,-4.3)@S(.95),t) 
    p=t>b("d")-.12; u=t>b("u")-.5; nm,c=(("PIZZA","16A34A") if p else ("BURGERS","DC2626")); 
    if u: L_=[("BURGERS","DC2626"),("PIZZA","16A34A"),("TACOS","C2410C"),("NOODLES","2B6BF3"),("SALAD","16A34A")]; j=int(max(0,t-b("u"))/.38)%5; nm,c=L_[j]; f=((t-b("u"))/.38)%1; mm=T(X,9.6,-3.6)@RX((1-min(1,f*2.5))*1.2)
    else: mm=T(X,9.5,-3.6)
    board(sc,mm,(nm,),c,8.4,2.1)
    out=lea-.1<t<b("d")-.12 or le2-.1<t<b("f"); sc.bx(6.6,.3,2.8,T(X,2.6,2.2),"FFFFFF",.06); [sc.bx(.4,2.5,.4,T(X+q*2.8,1.25,2.2),"9AA2B2",.04) for q in(-1,1)]
    if out: t0=lea-.1 if t<b("d")-.12 else le2-.1; wd(sc,T(X+.6+4.6*(t-t0),0,.0)@RY(1.2),"happy",stroll(t,13)); plt_(sc,T(X-.2,2.75,2.3)); [sc.sp(.08,.06,.08,T(X-.8+1.2*H(i),2.95,1.9+.8*H(i+3)),"D98E45") for i in range(9)]; return
    if u:
        wd(sc,T(X,.9,.2),"smirk" if t<hap-.2 else "happy",dict(la=(1.2,.1,.6),ra=(1.2+.3*sin(t*9),.1,.6)) if t<hap-.2 else CHEER(t)); plt_(sc,T(X,2.75,2.4)); (burger,pz,fries,fries,lambda s_,m,q:[s_.bx(.9,.12,.7,m@T(.6*sin(i*2.4),.15+.06*i,.5*math.cos(i*2.4))@RY(i)@RZ(.4*sin(i)),("4DB85B","86D96B","DC2626")[i%3],.05) for i in range(9)])[j](sc,T(X,2.9,2.4),.6); t>hap-.2 and conf(sc,t,hap-.1,X,1); return
    wd(sc,T(X,.9,.2),"happy",dict(la=(1.75+.35*sin(t*11),-.35,1.1),ra=(1.75+.35*sin(t*11),-.35,1.1))); y=5.05+.25*sin(t*11)
    if not p: burger(sc,T(X,y-.75,2.35)@RX(.2),.75); fries(sc,T(X+2.3,2.75,2.4),.8); soda(sc,T(X-2.4,2.75,2.4),.8)
    else: pz(sc,T(X,y-.75,2.4)@RX(.95),.85); fries(sc,T(X+2.3,2.75,2.4),.01+.79); soda(sc,T(X-2.4,2.75,2.4),.8)
    pb_(sc,t,bk-.2,X,12.3,-3,("HE'S BACK.",),"2B6BF3",7.6,1.8,piz-.2)
def quiz(sc,t):
    X=G; ground_(sc,X,18); wheel(sc,X+3,-20,t); staff(sc,2,T(X-3.0,0,.4)@RY(.3),t); h=k.person(sc,T(X+.6,0,1.6),"F07A1A","happy",0,dict(la=(.4,.1,.5),ra=(1.5,.1,.5),iry=lambda q:(sc.bx(.16,4.4,.16,q@T(0,-.2,.2)@RX(-1.5),"8A5A33",.03),sc.bx(1.2,.7,.4,q@T(0,-2.2 if 0 else -.2,.2)@RX(-1.5)@T(0,-2.2,0),"FFD23F",.06))),hat="cap"); sc.panel(1.5,.6,h@T(0,-1.41,.515),k.label(("DAVE",),300,120,"FFFFFF","14161F"),.3); pb_(sc,t,wth-.2,X,9.8,-2,("WORKS HERE?",),"2B6BF3",8.0,2.0)
    Y=X+22; sc.bx(17,.1,16,T(Y,.03,-1),"4DB85B",0); h=wd(sc,T(Y+.2,.5+.25*sin(t*5),-.6)@RY(.3*sin(t*4)),"flat",dict(la=(1.6,-.3,1.4),ra=(1.6,-.3,1.4))); [sc.bx(.56,.38,.12,h@T(q*.32,.1,.72),"0B0B10",.06,spec=1.6) for q in(-1,1)]; sc.bx(1.3,.1,.1,h@T(0,.2,.72),"0B0B10",.02); [sc.sp(1.3,1.1,1.0,T(Y-3.2+1.6*i,.9+.3*(i%2),1.4),("3FA34D","4DB85B")[i%2]) for i in range(5)]; [stage.tree(sc,Y+q*5.4,-5,1.1,q+1) for q in(-1,1)]; pb_(sc,t,spy,Y,9.6,-2,("A SPY?",),"14161F",6.6,2.1)
    Z=X+44; sc.bx(17,.1,16,T(Z,.03,-1),"E9B97A",0); sh=.09*sin(t*60); m=T(Z+sh,2.2,.4); [sc.bx(16,.3,.3,T(Z,1.7,z),"DC2626",.04) for z in(-.6,1.4)]; [sc.bx(.3,.2,2.4,T(Z-7+1.6*i,1.5,.4),"FFFFFF",.02) for i in range(10)]; [sc.bx(.4,1.7,.4,T(Z+x,.8,.4),"E5E7EB",.03) for x in(-5,0,5)]; wd(sc,m@T(0,.4,-.2),"shock",dict(la=(1.7,-.2,1.6),ra=(1.7,-.2,1.6))); sc.bx(3.6,1.6,.4,m@T(0,.9,1.2),"FFD23F",.15,spec=.9); sc.bx(3.6,2.4,.4,m@T(0,1.6,-1.2),"FFD23F",.15,spec=.9); [sc.sp(.14,.2,.14,T(Z+q*1.2,6.2-((t*2+q)%1.4),1.2),"7CC4F0") for q in(-1,1)]; pb_(sc,t,scr-.3,Z,9.8,-2,("SCARED?",),"DC2626",7.0,2.1)
def desk_(sc,X,z,w_=5.2): sc.bx(w_,.3,2.6,T(X,2.7,z),"F3F4F6",.06); [sc.bx(.3,2.6,2.2,T(X+q*(w_/2-.3),1.3,z),"9AA2B2",.04) for q in(-1,1)]
def office(sc,t):
    X=O; room(sc,X,"2563A8","6B7280",24); sc.bx(8.6,5.6,.2,T(X,8.6,-7.1),"9BD8F5",.05,emis=.35); 
    pts=[(-4+.5*i,7.3+1.1*sin(i*.75+.4)) for i in range(17)]; [sc.bx(.62,.14,.1,T(X+(p[0]+q[0])/2,(p[1]+q[1])/2,-6.95)@RZ(math.atan2(q[1]-p[1],q[0]-p[0])),"DC2626",.01) for p,q in zip(pts,pts[1:])]; u=((t*5)%16); i_=int(u); x=pts[i_][0]+(u-i_)*.5; y=pts[i_][1]+(u-i_)*(pts[min(16,i_+1)][1]-pts[i_][1]); sc.bx(.6,.35,.15,T(X+x,y+.25,-6.9),"FFD23F",.04)
    [sc.bx(.2,5.8,.3,T(X+q*4.4,8.6,-7.0),"FFFFFF",.02) for q in(-1,1)]; sc.bx(9.0,.2,.3,T(X,5.7,-7.0),"FFFFFF",.02); sc.bx(9.0,.2,.3,T(X,11.5,-7.0),"FFFFFF",.02)
    j=t>b("j")-.4; dx=X-1.7 if j else X-.2; desk_(sc,dx+.2,1.6,5.4 if not j else 4.4)
    if not j:
        d=t>b("i")-.2; pose=dict(la=(1.2,.1,.6),ra=(1.2+.2*sin(t*14),.1,.6)) if t<dbt-.3 else dict(la=(2.6,-.4,1.8),ra=(2.6,-.4,1.8)); wd(sc,T(dx-.4,.9,-.4),"smirk" if not d else "flat" if t<dbt-.3 else "shock",pose)
        if not d: 
            sc.bx(2.4,1.5,.15,T(dx+2.0,3.8,1.4)@RY(-.5),"14161F",.05); sc.bx(2.6,.08,1.6,T(X-2.2,2.9,1.9)@RY(.2),"DFF3FF",.02); [sc.bx(.08,.1,1.2,T(X-3.0+.5*i,2.93,1.9)@RY(.2),"2B6BF3",0) for i in range(4)]; pb_(sc,t,nop,X,10.6,-3.4,("NOPE.",),"DC2626",6.4,2.0,eng-.2); pb_(sc,t,eng-.15,X,10.6,-3.4,("ENGINEER",),"16A34A",7.6,2.0,fmi-.2); pb_(sc,t,fmi-.15,X,11.2,-3.4,("5 MINUTES AWAY",),"DB2777",8.6,1.9)
        else:
            n=int(26*E_(t,b("i")+.5,dbt+.2)); [sc.bx(1.9,.13,1.3,T(dx+1.6+.15*sin(i*3),2.95+.135*i,1.6)@RY(.2*sin(i*5)),"FFFFFF" if i%3 else "FEE2E2",.01) for i in range(n)]; pb_(sc,t,uni-.2,X,10.6,-3.4,("JUST LEFT UNI",),"2B6BF3",8.2,1.9,dbt-.45); pb_(sc,t,dbt-.3,X,10.6,-3.4,("STUDENT DEBT",),"DC2626",8.4,2.0)
    else:
        kk=t>b("k")-.1; wd(sc,T(X-1.7,.9,-.4)@RY(.3 if not kk else 0),"flat" if t<ftn else "shock" if not kk else "smirk",dict(la=(1.2,.1,.6),ra=(1.2,.1,.6)) if t<ftn else UP if not kk else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)),yaw=.45*sin(t*14) if kk and t<nk+.8 else 0.)
        k.person(sc,T(X+2.4,0,1.8)@RY(-.35),"DB2777","happy",3,dict(la=(.9,.3,1.0),ra=(1.5+.3*sin(t*8),.1,.8)),hat="bun",hair="5B2A12",legs="4C1D95")
        for i in range(3): m=T(X+1.0+1.5*i,0,3.4-.3*(i%2)); sc.bx(1.1,1.4,.8,m@T(0,.7,0),("F59E0B","22A45D","DC2626")[i],.05); sc.bx(.5,.35,.1,m@T(0,1.55,0),"FFFFFF",.02)
        pb_(sc,t,ftn-.25,X,10.4,-3.4,("$1,500 A MONTH",),"DC2626",8.8,2.1,b("k")-.15); pb_(sc,t,nk-.15,X-1.6,8.6,-2.4,("NOPE.",),"DC2626",5.6,1.9)
def passw(sc,t):
    X=L; sc.bx(28,.1,24,T(X,.02,-1),"4C1D95",0); sc.bx(28,24,.5,T(X,12,-7.6),"6D28D9",.05); [sc.bx(.5,20,.1,T(X-.0,9,-7.2)@RZ(a+t*.12)@T(0,8,0),"7C3AED",0) for a in np.arange(0,2*pi,pi/6)]
    if t<b("n")-.15:
        m=T(X,8.8,-1.6)@RY(.14*sin(t*2))@S(P(t,b("l")+.1)); sc.bx(8.4,6.6,.35,m,"DB2777",.3,spec=.8); plate(sc,m@T(0,2.3,.19),7.4,1.3,("YEARLY PASS",),"DB2777","FFFFFF",.5)
        if t<b("m")-.15:
            k.person(sc,m@T(-2.3,-2.5,.2)@S(.72,.72,.2),"F07A1A","happy",0,None,hat="cap"); t>hun-.35 and plate(sc,m@T(1.4,.1,.3)@S(P(t,hun-.25)),4.2,2.0,("$150",),"FFD23F","14161F",.5); t>hun-.35 and plate(sc,m@T(1.4,-1.7,.3)@S(P(t,hun-.1)),4.2,1.0,("A YEAR",),"FFFFFF","14161F",.5)
        else:
            for i,(w0,tx) in enumerate(((gi,"GET IN"),(par,"PARKING"),(mea,"2 MEALS"))):
                if t>w0-.2: g=P(t,w0-.15); y=.75-1.45*i; plate(sc,m@T(.7,y,.3)@S(g),4.8,1.15,(tx,),"FFFFFF","14161F",.5); c=m@T(-2.8,y,.35)@S(g); sc.cy(.6,.2,c@RX(pi/2),"16A34A",n=22); sc.bx(.22,.45,.12,c@T(-.2,-.08,.16)@RZ(.75),"FFFFFF",.02); sc.bx(.22,.8,.12,c@T(.13,.04,.16)@RZ(-.65),"FFFFFF",.02)
        wd(sc,T(X-2.6,0,2.6)@RY(.3),"smirk" if t<mea-.2 else "happy",dict(la=(.4,.1,.5),ra=(2.5+.1*sin(t*9),.1,.2)) if t<mea-.2 else CHEER(t))
    else:
        v=t>dy-.12; wd(sc,T(X,0,1.8),"flat" if not v else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not v else CHEER(t)); y=10.4
        pb_(sc,t,nt-.05,X,y,-2,("2 MEALS A YEAR",),"6B7280",8.6,2.1,dy-.12); not v and t>W("n","year")-.25 and [sc.bx(9,.5,.3,T(X,y,-1.5)@S(P(t,W("n","year")-.15))@RZ(a),"DC2626",.05) for a in(-.2,.2)]; pb_(sc,t,dy-.1,X,y,-2,("2 MEALS A DAY!",),"16A34A",8.6,2.3)
        if v: conf(sc,t,dy,X,1); burger(sc,T(X-3.3,2.2+.3*abs(sin(t*8)),2)@RX(.2),1.0); pz(sc,T(X+3.3,2.6+.3*abs(sin(t*8+1)),2)@RX(1.0),.95)
def count(sc,t):
    X=C_; sc.bx(28,.1,24,T(X,.02,-1),"0EA5A4",0); sc.bx(28,24,.5,T(X,12,-7.6),"0F5E8C",.05); v=t>svh-.35
    if not v:
        n=int(2000*E_(t,b("p")+.2,tth+.45)); hh=int(1+34*E_(t,b("p"),tth+.5)); [burger(sc,T(X-3.9+2.6*(i%4),0+1.3*(i//4),-2.6-.3*(i%2))@RY(i),.82) for i in range(hh)]; wd(sc,T(X,0,2.0),"happy",UP); pb_(sc,t,b("p")+.15,X,11.6,-1.5,("{:,} MEALS".format(n),),"DC2626",9.0,2.2)
    else:
        n=int(750*E_(t,svh-.2,bal-.2)); q=E_(t,svh-.3,bal+.1); N_=130
        for i in range(int(N_*q)):
            r=5.2*math.sqrt(H(i+.3)); a=i*2.4; x,z=r*math.cos(a),-.2+.5*r*sin(a); y=.4+3.0*max(0,1-r/5.4)*H(i+7); dr=max(0,1-(q*N_-i)/12)*7; abs(x)<.9 and y>2.4 and z>.3 or ball(sc,T(X+x,y+dr,z),.55,i)
        [ball(sc,T(X+(1.7+2.8*H(i))*(1 if i%2 else -1),1.0+10*((H(i+4)-t*1.3)%1),-2+1.5*H(i+6)),.5,i) for i in range(16)]; wd(sc,T(X,1.1+.8*q,.4),"shock",UP); pb_(sc,t,svh-.25,X,12.2,.6,("{} CHICKEN BALLS".format(n),),"C2410C",9.0,2.0)
def salad(sc,t):
    X=S_; room(sc,X,"15803D","8A6B45",24); v=t>sal-.35
    if not v:
        desk_(sc,X,2.0,6.4); s=.06*sin(t*7); wd(sc,T(X,.9,-.2)@S(1+.28*E_(t,b("q"),hea),1,1+.2*E_(t,b("q"),hea)),"flat" if t<hea-.2 else "sad",dict(la=(.9,.1,1.6),ra=(.9+s,.1,1.6))); [plt_(sc,T(X+2.2,2.85+.17*i,2.1),1.0) for i in range(9)]; burger(sc,T(X-2.2,2.85,2.2),.7); pb_(sc,t,hea-.3,X,9.6,-3,("NOT HEALTHY",),"DC2626",8.0,2.0)
    else:
        g=P(t,sal-.3); m=T(X,.1,1.6)@S(g); sc.cy(2.6,2.2,m@T(0,1.1,0),"FFFFFF",1.5,n=30,spec=.8); 
        for i in range(34): r=3.3*math.sqrt(H(i)); a=i*2.4; c=("4DB85B","62CC6E","3FA34D","86D96B","DC2626")[i%5]; mm=m@T(r*math.cos(a),2.4+.7*(1-r/3.5)+.15*H(i+3),r*sin(a)); sc.sp(.42,.4,.42,mm,c,spec=.6) if c=="DC2626" else sc.bx(1.3,.14,1.0,mm@RY(i)@RX(.5*sin(i))@RZ(.4*sin(i*3)),c,.06)
        wd(sc,T(X,1.9,-2.6),"happy",UP); [sc.bx(.24,1.6,.1,T(X,8.4,-6.6)@RZ(a+t*.6)@T(0,4.4,0),"FFD23F",.03,emis=.7) for a in np.arange(0,2*pi,pi/7)]; pb_(sc,t,sal-.2,X,10.6,-2.8,("SALAD!",),"15803D",6.6,2.1)
def wife(sc,m,t,kind="happy",pose=None): h=k.person(sc,m,"FFFFFF",kind,3,pose,hat="bun",hair="5B2A12",legs="FFFFFF"); sc.cy(1.5,2.2,m@T(0,1.15,0),"FFFFFF",.6,n=24); sc.bx(1.7,2.4,.12,h@T(0,-.5,-.85),"F8FAFC",.05); [sc.sp(.16,.16,.16,h@T(-.5+.25*i,.85,.35),("F472B6","FFFFFF")[i%2]) for i in range(5)]; return h
def heart(sc,m,s=1.,c="EF2B5B"): m=m@S(s); sc.bx(1.0,1.0,.4,m@RZ(pi/4),c,.08,emis=.3); [sc.cy(.5,.4,m@T(q*.355,.355,0)@RX(pi/2),c,n=20,emis=.3) for q in(-1,1)]
def life(sc,t):
    X=Hs-26; room(sc,X,"0F766E","8A6B45",20)
    if t<mar-.4:
        wd(sc,T(X-2.2,0,1.8)@RY(.4),"happy",CHEER(t)); m=T(X+1.7,5.6,.2)@RZ(-.05); paper(sc,m,4.6,6.0,7,3); plate(sc,m@T(0,2.45,.17),3.9,.95,("STUDENT DEBT",),"FFFDF5","14161F",.4); t>paid-.15 and plate(sc,m@T(0,-.4,.2)@RZ(.25)@S(max(1,2.2-6*(t-paid+.15))),4.0,1.7,("PAID!",),"16A34A","FFFFFF",.6)
    else: dave(sc,T(X-1.3,0,1.6)@RY(.25),"happy",dict(la=(.3,.1,.3),ra=(2.6,.1,.2))); wife(sc,T(X+1.5,0,1.6)@RY(-.25),t,"happy",dict(la=(2.6,.1,.2),ra=(.3,.1,.3))); [heart(sc,T(X-3.8+7.6*H(i),6.2+((t*2+4*H(i+2))%4.2),-1.5),.5+.4*H(i+1)) for i in range(11)]
    X=Hs; sc.bx(30,.1,24,T(X,.02,-1),"62BE46",0); hous(sc,T(X-.4,0,-2.4),1.25); sc.bx(1.6,.08,7,T(X-.4,.06,3.5),"D1D5DB",.02); [stage.tree(sc,X+x,-5,.9,i) for i,x in enumerate((-7.5,7.0))]
    c=t>b("t")-.3
    dave(sc,T(X-2.9,0,2.6)@RY(.3),"happy" if not c or t>yep else "smirk",UP if not c else dict(la=(.4,.1,.5),ra=(2.5+.1*sin(t*9),.1,.2))); wife(sc,T(X+2.5,0,2.4)@RY(-.3),t,"happy",CHEER(t))
    if not c: pb_(sc,t,hse-.15,X,11.4,-1,("BOUGHT A HOUSE",),"16A34A",8.8,2.0)
    else:
        g=E_(t,yep-.1,yep+.4); g>.02 and coaster2(sc,X,t,g); pb_(sc,t,W("t","where"),X,10.8,.5,("WHERE?",),"8B45E0",6.4,2.0,yep-.2); pb_(sc,t,rgt+.05,X,16.0,-3,("NEXT DOOR!" if 0 else "RIGHT THERE!",),"DB2777",10.5,2.6)
def coaster2(sc,X,t,g):
    n0=len(sc.items); coaster(sc,X,t*1.0,-11,14.); d=-20*(1-g)
    for i in range(n0,len(sc.items)): q=list(sc.items[i]); mm=q[2].copy(); mm[7]+=d; q[2]=mm; sc.items[i]=tuple(q)
    wheel(sc,X+11,-20-0*g,t) if g>.95 else None
def s_all(t,u):
    sc=k.Scene(); sc_[0]=sc; c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,215,L=1300,road=False); clouds(sc,t,cx)
    for x,f,r in((A,park,14),(F_,stall,10),(G,quiz,52),(O,office,8),(L,passw,8),(C_,count,8),(S_,salad,8),(Hs,life,34)):
        if abs(x-cx)<12+r and (f is not count or b("o")<t<b("q")+.6): f(sc,t)
    sh=(0,0,0)
    for q in(nop,ftn,dy,svh,paid): sh=add(sh,shake(t,q,.2,.3))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 28)
ONETAKE=1; SND=dict(fx=[("machine",.05),("crowd",.2),("steps",.4),("pop",evy-.1),("steps",wrk-.2),("whoosh",b("b")),("machine",b("b")+.2),("pop",pas),("steps",rol),("whoosh",b("c")),("pop",bur),("squeak",bur+.3),("whoosh",lea),("steps",lea+.2),("whoosh",b("d")),("ding",bk),("pop",piz),("steps",le2),("whoosh",b("e")),("ding",b("e")+.1),("flip",d2-.15),("flip",d3-.15),("whoosh",b("f")),("pops",stf+.1),("cheer",hel),("whoosh",b("g")),("pop",wth),("whoosh",spy-.2),("pop",spy+.1),("whoosh",sca-.2),("squeak",scr),("squeak",scr+.3),("boom",nop),("ding",eng),("pop",fmi),("whoosh",b("i")),("pop",uni),("flip",dbt-.3),("sad",dbt),("whoosh",b("j")),("steps",lad),("coins",ftn),("boom",ftn),("whoosh",b("k")),("boom",nk),("whoosh",b("l")),("ding",yrl),("coins",hun),("whoosh",b("m")),("ding",gi),("ding",par),("ding",mea),("whoosh",b("n")),("crash",W("n","year")),("cheer",dy),("boom",dy),("whoosh",b("o")),("up",b("o")+.2),("bell",sev),("whoosh",b("p")),("pops",tth),("whoosh",svh-.3),("pops",svh),("pops",svh+.6),("boom",bal),("whoosh",b("q")),("sad",hea),("whoosh",sal-.4),("ding",sal),("whoosh",b("r")),("boom",paid),("bell",mar),("cheer",mar+.1),("whoosh",hse-.4),("ding",hse),("whoosh",b("s")),("ding",cal),("flip",nws-.2),("whoosh",b("t")),("pop",W("t","where")),("machine",yep),("up",yep),("crowd",rgt),("whoosh",b("u")),("flip",W("u","long")),("flip",W("u","keep")),("flip",chg+.1),("cheer",hap),("whoosh",b("v")),("ding",b("v")+.1),("machine",sct),("boom",chk),("squeak",chk+.3),("boom",chk+.8)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print(round(END,1)); stage.main()
