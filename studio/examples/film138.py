import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Dr,Nm,Gv,Pz,Old,Ct,Lw,Nw,Sm,Th,Gl,Pr,Au,Bn,En=[70.*i for i in range(16)]
inv=W("a","invented"); wh=W("a","wheel"); yes_=W("b","yes"); rnd=W("b","round"); pic=W("c","picture"); crt=W("c","cart"); wls=W("c","wheels"); wrt=W("d","writes"); bea=W("d","beats"); wlk=W("d","walking")
cal=W("e","call"); cir=W("e","circular"); tra=W("e","transportation"); fac=W("e","facilitation"); dev=W("e","device"); snd=W("f","sends"); gov=W("f","government"); pat=W("f","patent"); off=W("f2","officially"); ide=W("f2","idea")
car_=W("g","car"); piz=W("g","pizza"); cut=W("g","cutter"); ppl=W("h","people"); fiv=W("h","five"); yrs=W("h","years"); lau=W("i","laugh"); bck=W("i","back"); rgt=W("i","right"); nop=W("j","nope"); ysj=W("j","yes")
cer=W("k","certificate"); onp=W("k","on"); in2=W("k","invented"); mad=W("l","mad"); law=W("l","lawyer"); newk=W("m","new"); qui=W("m2","quick"); che=W("m2","cheap"); eas=W("m2","easy"); nob=W("n","nobody"); sta=W("n","stamp")
ter=W("o","terrible"); loo=W("o","looking"); sil=W("o","silliest"); sen=W("o","send"); st2=W("p","stamp"); wor=W("q","world"); ofc=W("q","office"); hap=W("q","happy"); win=W("r","wins"); jok=W("r","joke"); sly=W("r","silly"); sha=W("s","share"); of2=W("s","office")
rl=W("t","real"); aus=W("t","australia"); two=W("t","two"); qt=W("u","quietly"); can=W("u","cancelled"); whs=W("v","wheels"); bk2=W("v","back"); nb2=W("w","nobody"); spo=W("w","spoon")
CAM=autocam([(0,A+.0,20.5,5.9,1.0,-1.0),(wh-.3,A+.1,21.5,6.2,1.0),(b("b")-.25,A+.1,19.5,6.4,.8),(b("c")-.3,Dr,21,6.4),(crt-.5,Dr,18.5,6.8),(b("d")-.3,Dr+.0,22,6.2),
(b("e")-.3,Nm,20.5,6.4),(cir-.3,Nm,23.5,7.6),(b("f")-.3,Gv,21.5,6.2),(pat-.5,Gv,18.5,6.0),(b("f2")-.2,Gv,21,6.6),(b("g")-.35,Pz,21,5.8),(W("g","has",1)-.3,Pz+21,21.5,6.4),(b("h")-.3,Old,23,6.2),(fiv-.2,Old,21,6.6),
(b("i")-.3,Gv,21,6.2),(bck-.5,Gv,19,6.0),(b("j")-.35,Gv,18.5,6.4),(b("k")-.3,Ct,22.5,7.0),(onp-.2,Ct,20.5,6.6),(b("l")-.3,Lw,21,6.0),(W("l","he's",1)-.25,Lw,18,6.0),(b("m")-.3,Nw,23,6.8),(b("m2")-.2,Nw,20.5,6.8),
(b("n")-.3,Sm,21.5,6.2),(W("n","they")-.2,Sm,19.5,5.8),(b("o")-.3,Th,20.5,6.0),(W("o","so")-.2,Th,22.5,6.2),(sen-.45,Th,18,5.8),(b("p")-.3,Sm,19.5,5.8),(b("q")-.3,Gl,23.5,7.0),(W("q","the",1)-.25,Gl+21,20,6.0),
(b("r")-.3,Pr,22.5,6.6),(jok-.35,Pr,19.5,6.6),(b("s")-.3,Pr,20.5,6.2),(b("t")-.3,Au,25,7.0),(two-.3,Au,22,6.8),(b("u")-.3,Bn,20.5,5.8),(b("v")-.3,En,22.5,6.0),(b("w")-.3,En,19.5,6.0),(spo-.4,En,17.5,6.0)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
WOOD="B8763A"; RED="DC2626"; BLU="1D4ED8"; GRN="16A34A"; ORG="C2410C"
def wheel(sc,m,r,c=WOOD,c2="7A4A26",n=8,d=.5):
    sc.cy(r,d,m@RX(pi/2),c2,n=40); sc.cy(r*.84,d*1.06,m@RX(pi/2),"E9CFA0",n=36)
    for i in range(n//2): sc.bx(r*1.8,r*.14,d*1.25,m@RZ(i*2*pi/n),c,.03)
    sc.cy(r*.24,d*1.6,m@RX(pi/2),c2,n=20); sc.cy(r*.1,d*1.75,m@RX(pi/2),"FFC928",n=14,spec=1.2)
def cart(sc,m,ph=0.,c=WOOD):
    sc.bx(5.0,1.5,2.4,m@T(0,2.2,0),c,.06); sc.bx(4.4,.1,1.9,m@T(0,2.96,0),"6B4526",.02); [sc.bx(5.05,.1,2.45,m@T(0,y,0),"8A5A33",.02) for y in(1.9,2.4)]
    [wheel(sc,m@T(x,1.1,z)@RZ(-ph),1.1,d=.3) for x in(-1.6,1.6) for z in(-1.35,1.35)]; sc.bx(2.6,.18,.18,m@T(3.6,1.9,0)@RZ(.2),"8A5A33",.03)
_rm=room
def room(sc,X,c,f,W_=32,h=26): _rm(sc,X,c,f,W_,h); sc.bx(W_,.28,10,T(X,0,11.8),f,0)
def suit(sc,i,m,kind="flat",pose=None): h=k.person(sc,m,("1E293B","1E3A8A","4B5563")[i%3],kind,(0,3,1)[i%3],pose,hair=("111111","8A8F99","5B2A12")[i%3],legs="1E293B"); q=h@T(0,-.66,0); sc.bx(.6,1.1,.06,q@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.2,.95,.08,q@T(0,-.55,.55),RED,.02); return h
def table(sc,X,w_=8.4,z=1.2,c="6B3E1F"): sc.bx(w_,2.4,1.9,T(X,1.2,z),c,.08); sc.bx(w_+.4,.28,2.2,T(X,2.5,z),"8A5A33",.05)
def plinth(sc,x,z,h,c="8A5A33",w_=3.4): sc.bx(w_,h,2.6,T(x,h/2,z),c,.08); sc.bx(w_+.3,.25,2.9,T(x,h,z),"C08A4E",.05)
def ring(sc,m,r,q,c=BLU,n=40,th=.16): [sc.bx(2*pi*r/n*1.15,th,.06,m@RZ(2*pi*i/n)@T(0,r,0),c,.01) for i in range(int(n*cl(q)+.01))]
def ln(sc,m,x0,y0,x1,y1,q=1.,c=BLU,th=.16):
    q=cl(q); x1=x0+(x1-x0)*q; y1=y0+(y1-y0)*q; L=math.hypot(x1-x0,y1-y0); L>.05 and sc.bx(L+.1,th,.06,m@T((x0+x1)/2,(y0+y1)/2,0)@RZ(math.atan2(y1-y0,x1-x0)),c,.01)
def dwheel(sc,m,r,q,c=BLU):
    ring(sc,m,r,q*1.6,c); ring(sc,m,r*.22,(q-.5)*3,c,14)
    for i in range(8): a=i*pi/4; ln(sc,m,r*.22*math.cos(a),r*.22*sin(a),r*.95*math.cos(a),r*.95*sin(a),(q-.45-.05*i)*6,c)
def dcart(sc,m,q,c=BLU):
    P4=[(-2.4,.2),(2.4,.2),(2.4,1.7),(-2.4,1.7)]; [ln(sc,m,*P4[i],*P4[(i+1)%4],(q*4-i)*1.,c) for i in range(4)]; [dwheel(sc,m@T(x,-.5,.02),.75,(q-.45)*1.9,c) for x in(-1.5,1.5)]; ln(sc,m,2.4,.5,3.5,1.2,(q-.8)*5,c)
def cert(sc,m,s=1.,l2=("THE WHEEL",),top="PATENT"):
    m=m@S(max(.05,s)); sc.bx(7.2,5.2,.25,m@T(0,0,-.1),"B8863A",.08,spec=.9); sc.bx(6.6,4.6,.14,m,"FFF8E4",.02); [sc.bx(6.2,.08,.04,m@T(0,y,.08),BLU,0) for y in(2.1,-2.1)]; [sc.bx(.08,4.2,.04,m@T(x,0,.08),BLU,0) for x in(-3.05,3.05)]
    plate(sc,m@T(0,1.25,.09),5.4,1.1,(top,),"FFF8E4",BLU,.35,110); plate(sc,m@T(0,0,.09),5.8,1.2,l2,"FFF8E4","14161F",.35,110); [sc.bx(2.8-.5*i,.1,.03,m@T(-1.1,-1.05-.4*i,.09),"B8A98A",0) for i in range(2)]; sc.cy(.62,.12,m@T(2.0,-1.25,.1)@RX(pi/2),RED,n=18,spec=.9); sc.cy(.4,.14,m@T(2.0,-1.25,.1)@RX(pi/2),"FFD23F",n=16,spec=1.2)
def scroll(sc,m,s=1.): m=m@S(s); sc.cy(.28,2.2,m@RZ(pi/2),"FFF8E4",n=14); sc.cy(.31,.3,m@RZ(pi/2),RED,n=14)
def hsreet(sc,X,z=-11,n=7):
    for i in range(n): hs(sc,X+(i-(n-1)/2)*6.6,z,i+int(X),7.5)
def wA(sc,t):
    X=A; sc.bx(46,.16,9,T(X,.0,-6.0),"3B3F4A",0,spec=.05); [sc.bx(2.2,.03,.28,T(X-20+i*5,.1,-6.0),"FFF3C4",0) for i in range(9)]; sc.bx(46,.24,12,T(X,-.02,4.6),"B9BEC9",.05); hsreet(sc,X,-15)
    for i in range(4): u=(t*.42+i/4)%1; car(sc,T(X-17+34*u,0,-5.0 if 1 else 0)@RY(pi/2),(RED,"2563EB","F5B700","8B45E0")[i])
    r=2.8; m=T(X+1.9,r+.55+.12*abs(sin(t*6)),.4); sc.bx(1.0,.6,2.2,T(X+.7,.35,.4),"8A5A33",.05); sc.bx(1.0,.6,2.2,T(X+3.1,.35,.4),"8A5A33",.05); wheel(sc,m@RZ(-t*3.2),r)
    dave(sc,T(X-2.5,.1+hop(t,.35,8),1.4)@RY(.3),"happy" if t<b("b") else "smirk",CHEER(t) if t<b("b") else dict(la=(.5,.1,.9),ra=(1.9+.12*sin(t*9),.15,.1)))
    pb_(sc,t,wh-.25,X+.3,10.6,-2,("BRAND NEW!",),RED,8.2,2.0,b("b")-.1); pb_(sc,t,yes_,X+.2,10.9,-2,("THE WHEEL",),BLU,7.6,1.9,rnd-.1); pb_(sc,t,rnd-.05,X+.2,10.9,-2,("IT'S ROUND!",),ORG,7.6,1.9)
    [star(sc,T(X+1.6+3.7*math.cos(t*2+i*2.1),3.6+3.5*sin(t*2+i*2.1),1.4)@RZ(t*3),.45) for i in range(3)]
def wDr(sc,t):
    X=Dr; room(sc,X,"0F766E","6B4A2F"); d=t>b("d")-.12
    if not d:
        m=T(X+.4,8.2,-2.6); sc.bx(9.2,7.6,.4,m,"8A5A33",.1); sc.bx(8.6,7.0,.1,m@T(0,0,.2),"FFFDF5",.02); [sc.bx(.3,8,.3,T(X+.4+q*3.4,2.2,-3.1)@RZ(q*.08),"8A5A33",.03) for q in(-1,1)]; p=m@T(0,0,.28); c2=t>crt-.35
        if not c2: dwheel(sc,p@T(.2,.2,0),2.5,cl((t-b("c")-.1)/1.35))
        else: dcart(sc,p@T(-.2,0,0)@S(1.15),cl((t-crt+.3)/.75),ORG)
        q=t*9; dave(sc,T(X-2.7,0,1.2)@RY(2.5 if 0 else .5),"smirk",dict(la=(.5,.1,.5),ra=(2.5+.25*sin(q),-.1,.2),iry=lambda q_:(sc.cy(.13,1.7,q_@T(0,-.3,.2)@RX(.5),"FFC928",n=8),sc.cy(.13,.3,q_@T(0,-1.2,-.3)@RX(.5),"14161F",n=8)))); c2 and pb_(sc,t,wls-.1,X+.5,12.8,-2,("WHEELS: 4",),ORG,5.6,1.4)
    else:
        b_=t>bea-.3; sc.bx(20,.1,3.4,T(X,.2,1.6),"94A3B8",0); u=E_(t,b("d")-.2,wlk+.5)
        for i in range(3): x=X-3.7+1.5*i+1.0*u; civ(sc,i+1,T(x,.15,-1.6)@RY(pi/2),"sad",dict(walk(t*7+i,.5),lean=.35)); [sc.sp(.1,.16,.1,T(x+.5-.3*j,5.2+.5*((t*2+j*.4+i*.3)%1),-1.2),"38BDF8",emis=.3) for j in range(2)]
        xc=X-7+12.5*E_(t,bea-.5,wlk+.55); cart(sc,T(xc,.2,2.0),xc*.9); dave(sc,T(xc-.2,2.4,2.0)@RY(.6),"happy",CHEER(t)); [sc.bx(1.3,.1,.1,T(xc-4-.5*i,2+.9*i,2.0),"FFFFFF",.02,emis=.5) for i in range(3)]
        pb_(sc,t,wrt-.1,X,10.9,-2,("WHY IT'S GOOD:",),"8B45E0",8.0,1.7,bea-.15); pb_(sc,t,bea-.1,X,10.9,-2,("BEATS WALKING",),GRN,8.4,1.9)
def wNm(sc,t):
    X=Nm; room(sc,X,"6D28D9","3B1F6B"); c=t>cir-.25
    if not c:
        pb_(sc,t,b("e")+.05,X,10.0,-2,("WHEEL",),BLU,7.4,2.4); t>cal-.05 and [sc.bx(8.0*P(t,cal),.5,.2,T(X,10.0,-1.6)@RZ(q*.3),RED,.05,emis=.4) for q in(-1,1)]
        wheel(sc,T(X+2.3,1.9,.4)@RZ(-t*2),1.8); dave(sc,T(X-2.0,0,1.2)@RY(.25),"flat",dict(la=(1.4,-.1,1.4),ra=(1.6+.4*sin(t*13),.35,.5)))
    else:
        for s_,t0,y,c_,w_ in(("CIRCULAR",cir,14.2,RED,6.6),("TRANSPORTATION",tra,12.1,BLU,9.2),("FACILITATION",fac,10.0,GRN,8.2),("DEVICE",dev,7.9,ORG,5.6)):
            t>t0-.2 and board(sc,T(X,y+5*(1-slam(t,t0-.05)),-2.2)@RZ(.015*sin(t*6+y)),(s_,),c_,w_,1.9)
        dave(sc,T(X-.0,0,1.4),"smirk",dict(la=(1.9,-.1,1.9),ra=(1.9,-.1,1.9)) if t<dev else CHEER(t)); [civ(sc,i+1,T(X+x,0,.4)@RY(-.3*x/3),"shock",dict(la=(.2,.1,.2),ra=(1.9,-.2,2.2))) for i,x in enumerate((-3.3,3.3))]
def wGv(sc,t):
    X=Gv; room(sc,X,"1E40AF","3B3F5A"); i_=t>b("i")-.5; j=t>b("j")-.2; f2=t>b("f2")-.12 and not i_
    [sc.cy(.6,15,T(X+q*6.6,7.5,-5.2),"E5E7EB",n=20) for q in(-1,1)]
    if f2:
        on=t>ide-.3; dave(sc,T(X,0,1.4),"smirk" if not on else "happy",CHEER(t) if on else dict(la=(1.4,-.2,1.6),ra=(.4,.1,.5))); bulb(sc,T(X,6.9+.15*sin(t*5),.6),1. if on else .1,1.15); [sc.bx(.16,1.1,.16,T(X+2.7*sin(a),9.6+2.7*math.cos(a),0)@RZ(-a),"FFD23F",.03,emis=1.) for a in np.arange(0,2*pi,pi/5) if on]; pb_(sc,t,off-.1,X,14.9,-2,("OFFICIALLY HIS",),GRN,8.2,1.7); return
    table(sc,X+1.2,7.0,.2); sc.bx(9.2,1.9,.3,T(X,13.6,-6.6),"1E3A8A",.06); plate(sc,T(X,13.6,-6.4),8.8,1.5,("PATENT OFFICE",),"FFC928","14161F",.5)
    if not i_:
        u=E_(t,snd-.1,gov); suit(sc,1,T(X+1.9,1.0,-1.6)@RY(-.2),"flat",dict(la=(1.0,.1,.9),ra=(1.0+.2*sin(t*7),.1,.9))); dave(sc,T(X-3.0,0,1.5)@RY(.9),"smirk",dict(la=(.4,.1,.5),ra=(1.7,.0,.2))); scroll(sc,T(X-1.6+2.6*u,3.6+1.6*sin(pi*u)-.6*u,2.0-1.8*u)@RZ(4*pi*u),1.1); pb_(sc,t,pat-.15,X-.2,9.2,-1,("1 PATENT, PLEASE",),RED,8.0,1.6)
    elif not j:
        sh_=abs(sin(t*13)); L=t>bck-.35
        for i,x in enumerate((-.8,1.6,4.0)): suit(sc,i,T(X+x,.9+.25*abs(sin(t*12+i)),-1.6)@RY(-.2)@RZ(.1*sin(t*12+i)),"happy",dict(la=(1.0,-.2,1.8),ra=(1.8+.3*sin(t*15+i),.1,.4),lean=-.1*sh_))
        dave(sc,T(X-3.0,0,1.6)@RY(.5),"flat"); [board(sc,T(X+(-2.9,0,2.9)[i],9.3+.9*(i==1)+.25*sin(t*9+i),-1)@S(P(t,lau-.1+.12*i))@RZ((.12,0,-.12)[i]),("HA!",),(RED,ORG,"8B45E0")[i],2.7,1.7) for i in range(3) if t>lau-.15+.12*i and not L]
        L and pb_(sc,t,bck-.25,X,9.8,-1,("SENT BACK?",),RED,7.6,2.0)
    else:
        y=t>ysj-.2; suit(sc,1,T(X+1.6,1.0,-1.6)@RY(-.2),"flat" if not y else "happy",dict(la=(.6,.1,.6),ra=(2.5-1.9*cl((t-ysj+.15)/.14),.0,.4),iry=lambda q:(sc.cy(.2,.9,q@T(0,-.3,0),"6B3E1F",n=10),sc.bx(1.1,.45,1.1,q@T(0,-.85,0),GRN,.06)))); dave(sc,T(X-3.0,hop(t,.4,10)*y,1.6)@RY(.5),"shock" if not y else "happy",None if not y else CHEER(t))
        pb_(sc,t,nop-.02,X,9.9,-1,("NOPE.",),RED,7.0,2.2,ysj-.12); pb_(sc,t,ysj-.1,X,9.9,-1,("YES!",),GRN,7.0,2.6); y and conf(sc,t,ysj,X,1)
def pcut(sc,m,ph,s=1.): m=m@S(s); sc.cy(1.9,.16,m@RZ(-ph)@RX(pi/2),"D7DCE3",n=36,spec=1.8); sc.cy(.35,.5,m@RX(pi/2),"4B5563",n=14); [sc.bx(.25,.5,.2,m@RZ(-ph+a)@T(0,1.3,.03),"9AA6B8",.02) for a in(0,2.1,4.2)]; n=m@RZ(-.7); sc.bx(.4,2.4,.55,n@T(0,1.3,0),"9AA6B8",.05); sc.cy(.45,3.0,n@T(0,3.6,0),RED,n=16,spec=1.)
def wPz(sc,t):
    X=Pz; sc.bx(23,.16,9,T(X,.0,-1.0),"3B3F4A",0,spec=.05); [sc.bx(2.2,.03,.28,T(X-10+i*5,.1,-1.0),"FFF3C4",0) for i in range(5)]; hsreet(sc,X,-10,3); sc.bx(23,.24,5,T(X,.02,5.8),"B9BEC9",.05)
    u=(t-b("g")+.3)/1.3
    for i in range(3):
        cx_=-8+20*u-7.5*i; abs(cx_)<8.5 and car(sc,T(X+cx_,.05,-1.0)@RY(pi/2)@S(1.35),("2563EB",RED,"F5B700")[i])
    dave(sc,T(X+.0,.1,4.0),"flat" if t<car_ else "shock",dict(la=(.3,.1,.3),ra=(1.9,-.2,2.2)),yaw=.8*sin(t*5)); pb_(sc,t,car_-.35,X,10.2,0,("WHAT'S THAT?",),ORG,8.0,1.9)
def wPq(sc,t):
    X=Pz+21; room(sc,X,"B91C1C","5B3A1E",18); sc.cy(4.4,.5,T(X,1.9,0),"8A5A33",n=36); sc.cy(.8,1.9,T(X,.95,0),"6B3E1F",n=18); m=T(X,2.35,0)@RX(0); sc.cy(3.9,.35,m,"D9954A",n=36); sc.cy(3.5,.4,m,"F2B632",n=36); [sc.cy(.5,.46,m@T(r*math.cos(a),0,r*sin(a)),"B3261E",n=14) for a,r in((0,1.5),(1.3,2.4),(2.3,1.6),(3.4,2.5),(4.4,1.5),(5.3,2.5))]
    u=E_(t,piz-.45,cut+.45); x=X-3.6+6.6*u; sc.bx(max(.1,x-X+3.6),.05,.22,T((x+X-3.6)/2,2.57,.9),"7A2E0E",0); pcut(sc,T(x,4.4,.9),x*1.1); dave(sc,T(X-3.1,1.0,-3.4)@RY(.4),"shock",UP); pb_(sc,t,piz-.15,X,12.0,-3,("ALSO A WHEEL",),ORG,8.0,1.8)
def wOld(sc,t):
    X=Old; sc.bx(50,.2,30,T(X,-.02,0),"E3B566",0); [(sc.cy(s_,s_*1.1,T(X+x,s_*.55,z)@RY(pi/4),c,.02,n=4)) for x,z,s_,c in((-8,-17,9,"D9A04A"),(7,-20,12,"C98F3C"))]; palm(sc,X+7.0,-3,7); palm(sc,X-7.2,-4,6)
    u=(t-b("h")); xc=X-3.4+2.2*u; cart(sc,T(xc,.05,.8),xc*.9); pig(sc,T(xc+5.4,.05,.8)@S(1),1.15); vill(sc,1,T(xc-.3,2.5,.8)@RY(.5),"happy",dict(la=(1.2,.1,.6),ra=(2.5+.3*sin(t*11),.1,.2))); [vill(sc,i*2,T(X+x,.05,-3.0)@RY(-.3*i),"happy",CHEER(t,i)) for i,x in enumerate((-4.0,3.8))]
    pb_(sc,t,fiv-.15,X,11.2,-2,("5,000 YEARS",),RED,8.4,2.1)
def wCt(sc,t):
    X=Ct; room(sc,X,"15803D","2F4A35"); d=E_(t,b("k")-.25,cer); o=t>onp-.15
    cert(sc,T(X,9.2+6*(1-d),-2.4)@RZ(.02*sin(t*4)),1.15); [sc.bx(.14,14-(0),.12,T(X+q*3.2,18.5+6*(1-d),-2.5),"D1D5DB",0) for q in(-1,1)]
    plinth(sc,X,1.0,1.0 if o else .3,"1E3A8A",3.6); dave(sc,T(X,1.1 if o else .4,1.0),"happy",CHEER(t) if o else dict(la=(1.4,-.3,1.),ra=(1.4,-.3,1.))); [wheel(sc,T(X+q*3.5,1.5,.9)@RZ(-q*t*4),1.4) for q in(-1,1)]
    o and pb_(sc,t,in2-.2,X,13.9,-1.6,("INVENTOR: DAVE",),ORG,8.2,1.6); o and conf(sc,t,in2,X,1)
def wLw(sc,t):
    X=Lw; room(sc,X,"7C2D12","3B2418"); [sc.bx(3.4,.2,1.2,T(X+x,y,-6.4),"5B3A1E",.03) for x in(-4.2,4.2) for y in(5.6,8.2,10.8)]; [sc.bx(.44,1.3+.5*H(i),.9,T(X+x-1.3+.5*(i%6),(5.7,8.3,10.9)[i//6]+.75,-6.4),CC[i%5],.03) for x in(-4.2,4.2) for i in range(18)]
    l=t>law-.55; table(sc,X,8.0,2.0); h=dave(sc,T(X,1.0,-.2),"smirk",dict(la=(1.0,.05,1.0),ra=(1.0,.05,1.0)) if not l else dict(la=(1.0,.05,1.0),ra=(2.2,.0,.5)))
    if l: [(sc.add(k.rprism(.54,.44,.06,.16),h@T(z*.31,.17,.69),"14161F"),sc.add(k.rprism(.42,.32,.08,.12),h@T(z*.31,.17,.69),"EAF6FF",spec=1.5),sc.sp(.08,.11,.05,h@T(z*.31,.17,.75),"0B0B10")) for z in(-1,1)]; sc.bx(.14,.06,.08,h@T(0,.2,.7),"14161F",.02)
    pb_(sc,t,mad-.3,X,9.6,-2,("MAD? NO.",),RED,6.8,1.9,law-.5); pb_(sc,t,law-.4,X,9.6,-2,("PATENT LAWYER",),BLU,8.4,1.9); [sc.bx(2.2,.12,1.6,T(X+2.7,2.7+.13*i,2.0)@RY(.2*sin(i*2)),"FFFDF5",.01) for i in range(9)]
def wNw(sc,t):
    X=Nw; room(sc,X,"0369A1","1E3A5F",34); q=t>b("m2")-.15; m=T(X+1.1,0,-1.8); sc.bx(5.6,9.2,2.6,m@T(0,4.6,0),RED,.15,spec=.8); plate(sc,m@T(0,7.9,1.34),5.2,1.5,("PATENTS",),"FFC928","14161F",.6); sc.bx(4.8,3.9,.1,m@T(0,4.9,1.3),"14161F",.05)
    for i,(s_,t0,c) in enumerate((("QUICK",qui,GRN),("CHEAP",che,BLU),("EASY",eas,ORG))): plate(sc,m@T(0,6.1-1.25*i,1.38)@S(P(t,t0-.1) if t>t0-.15 else .05),4.3,1.1,(s_,),c,"FFFFFF",.7)
    if not q: plate(sc,m@T(0,4.9,1.38),4.0,3.0,("NEW!",),"14161F","5BE37D",.8+.3*sin(t*12))
    sc.bx(4.2,.9,.3,m@T(0,1.9,1.3),"14161F",.05); u=(t*1.6)%1; q and [scroll(sc,m@T((i-1)*1.3+.4*sin(i*5),2.0-1.4*min(1,v*1.6),1.4+2.6*v)@RY(i*.5+v*2),.75) for i in range(3) for v in [((t*1.5+i/3)%1)]]
    suit(sc,1,T(X-3.4,0,1.2)@RY(.5),"happy",dict(la=(.4,.1,.5),ra=(2.2+.2*sin(t*9),-.05,.2))); q and [civ(sc,i,T(X+4.4-.2*i,0,2.0+1.2*i)@RY(-.9),"happy",CHEER(t,i)) for i in range(1)]; pb_(sc,t,newk-.15,X,11.6,-1,("NEW KIND!",),"8B45E0",7.4,1.8,b("m2")-.05)
def wSm(sc,t):
    X=Sm; room(sc,X,"B45309","4B2E1E"); p2=t>b("o"); sc.bx(18,1.6,2.8,T(X,1.5,.4),"374151",.08); sc.bx(18,.12,2.6,T(X,2.36,.4),"1F2430",.02); [sc.cy(.5,2.9,T(X-8+1.6*i,1.5,.45)@RX(pi/2),"9AA2B2",n=14) for i in range(11)]
    ph=(t-(st2 if p2 else sta))*(1.0 if p2 else 2.6); hit=max(0,1-abs(((ph+.5)%1)-.5)*4); my=6.6-2.9*hit; sc.bx(1.0,9,1.0,T(X+.8,my+6.2,.4),"9AA6B8",.05,spec=1.2); sc.bx(3.3,1.3,2.6,T(X+.8,my,.4),GRN,.1); sc.cy(.9,.9,T(X+.8,my+1.0,.4),"FFC928",n=18)
    for i in range(-3,4):
        x=i*3.6+((ph%1)*3.6); xx=X+.8+x; wl=p2 and i==0
        if abs(x)>8.4: continue
        sc.bx(2.9,.12,2.2,T(xx,2.5,.4),"FFFDF5",.02); (wl and wheel(sc,T(xx,2.75,.4)@RX(-pi/2),.9,d=.25)); [sc.bx(1.8-.3*j,.05,.14,T(xx-.2,2.6,-.2+.4*j),"B7BCC8",0) for j in range(3) if not wl]; x>.1 and plate(sc,T(xx,2.68 if not wl else 2.95,.5)@RX(-pi/2)@RZ(.2),2.2,1.0,("YES",),GRN,"FFFFFF",.5)
    hit>.5 and puff(sc,t,t-.05,(X+.8,2.9,1.4),8,["FFFFFF","FFD23F"],6)
    if not p2: h=suit(sc,2,T(X-2.9,1.2,-1.8)@RY(.2)@RZ(.13),"flat",dict(la=(.3,.1,.3),ra=(1.9,-.3,2.3))); [board(sc,T(X-3.2+.8*u,7.0+2.2*u,-.6)@S(.25+.45*u),("Z",),BLU,1.5,1.5) for i in range(3) for u in [((t*.6+i/3)%1)]]; pb_(sc,t,nob-.1,X,10.9,2.4,("CHECKS: 0",),RED,7.0,1.8)
    else: dave(sc,T(X-2.9,1.2,-1.8)@RY(.3),"shock" if t<st2 else "happy",UP if t<st2 else CHEER(t)); pb_(sc,t,st2,X,10.9,2.4,("STAMPED!",),GRN,7.4,2.0)
def spoon(sc,m,s=1.,c="C9D1DC"): m=m@S(s); sc.sp(.95,1.25,.28,m@T(0,2.2,0),c,spec=2); sc.sp(.72,1.0,.2,m@T(0,2.2,.16),"8E99A8",spec=1.6); sc.bx(.3,3.6,.2,m@T(0,-.6,0),c,.08,spec=1.8); sc.bx(.5,.9,.2,m@T(0,-2.2,0),c,.1,spec=1.8)
def sock(sc,m,s=1.): m=m@S(s); sc.bx(1.0,2.2,.6,m@T(0,.6,0),"F25BA6",.2); sc.bx(1.9,.9,.6,m@T(.45,-.7,0),"F25BA6",.25); [sc.bx(1.03,.2,.63,m@T(0,y,0),"FFFFFF",.05) for y in(.4,1.0,1.5)]
def duck(sc,m,s=1.): m=m@S(s); sc.sp(1.2,.85,.9,m,"FFD23F",spec=.9); sc.sp(.65,.62,.6,m@T(.75,1.05,0),"FFD23F",spec=.9); sc.bx(.55,.2,.5,m@T(1.4,.95,0),"F97316",.06); [sc.sp(.1,.13,.08,m@T(.95,1.2,z),"0B0B10") for z in(-.5,.5)]
def wTh(sc,t):
    X=Th; room(sc,X,"0E7490","3B4A5A"); s_=t>W("o","so")-.15; f=t>sen-.35
    if not s_: dave(sc,T(X-.0,0,1.2),"angry",dict(la=(1.6,-.2,2.0),ra=(1.6,-.2,2.0)),yaw=.35*sin(t*9)); pb_(sc,t,ter-.2,X,9.6,-2,("TERRIBLE IDEA",),RED,8.2,2.0); return
    sc.bx(9.4,3.0,3.0,T(X,1.5,-2.0),"8A5A33",.1); sc.bx(9.7,.4,3.3,T(X,3.0,-2.0),"B07A45",.05)
    it=[(-3.3,lambda m:sock(sc,m,.95),"SOCK"),(0,lambda m:duck(sc,m,1.0),"DUCK"),(3.2,lambda m:rock(sc,m@T(0,-1,0),.85,True,False),"ROCK")]
    if not f:
        for i,(x,g,n_) in enumerate(it): t0=loo-.1+.28*i; t>t0 and g(T(X+x,5.0+3.0*abs(sin(1.5*min(1,(t-t0)/.35)))+.2*sin(t*7+i),-.9)@RZ(.15*sin(t*8+i))@S(P(t,t0)))
        dave(sc,T(X+1.6*sin(t*4),0,1.6)@RY(1.2*math.cos(t*4)),"flat",dict(la=(1.5+.5*sin(t*13),.2,.8),ra=(1.5-.5*sin(t*13),.2,.8))); pb_(sc,t,sil-.1,X,11.4,-1,("SILLIER!",),ORG,6.8,1.8)
    else: wheel(sc,T(X+1.9,3.3,1.0)@RZ(-t*2.5)@S(P(t,sen-.3)),2.0); dave(sc,T(X-2.0,0,1.5)@RY(.4),"happy",dict(la=(.5,.1,.6),ra=(1.9,.1,.1))); [star(sc,T(X+1.9+2.9*math.cos(a+t*2),3.4+2.9*sin(a+t*2),1.2),.4) for a in(0,2.1,4.2)]; pb_(sc,t,sen-.1,X,9.4,-1,("PERFECT.",),GRN,6.6,1.9)
def npaper(sc,m,s=1.): m=m@S(s); sc.bx(4.6,5.6,.12,m,"FFFDF5",.02); plate(sc,m@T(0,2.1,.08),4.2,1.0,("NEWS",),"14161F","FFFFFF",.4); plate(sc,m@T(0,.9,.08),4.2,1.3,("MAN INVENTS","THE WHEEL"),"FFFDF5","14161F",.4); wheel(sc,m@T(0,-1.1,.08),1.05,d=.12)
def wGl(sc,t):
    X=Gl; room(sc,X,"1E1B4B","312E81",23.6); m=T(X,6.4,-1.8)@RZ(.2)@RY(t*1.3); sc.sp(3.6,3.6,3.6,m,"2B8FE0",spec=.9); [sc.sp(a,b_,.5,m@RY(r)@RX(p)@T(0,0,3.3),"4DB85B") for r,p,a,b_ in((0,0,1.3,1.5),(1.2,.4,1.2,.9),(2.2,-.4,1.1,1.5),(3.3,.1,1.6,1.1),(4.4,-.5,.9,.8),(5.2,.3,1.1,1.4))]
    for i in range(6): a=t*1.7+i*pi/3; z=3.2*math.cos(a); npaper(sc,T(X+5.0*sin(a),6.4+1.4*sin(a+i),-1.8+5.0*math.cos(a))@RY(.3*sin(a))@RZ(.1*sin(t*5+i)),.42)
    pb_(sc,t,wor-.35,X,12.6,-1,("WORLD NEWS!",),RED,8.4,1.9)
def boss(sc,m,kind="angry",pose=None): return suit(sc,1,m,kind,pose)
def wGo(sc,t):
    X=Gl+21; room(sc,X,"9F1239","4A2230",18); h=t>hap-.35; table(sc,X,7.4,2.0); [boss(sc,T(X+x,1.0+.12*abs(sin(t*14+i)),-.3)@RY(-.12*x),"angry",dict(la=(1.1+.5*abs(sin(t*11+i)),.05,1.0),ra=(1.1+.5*abs(sin(t*11+i+1.5)),.05,1.0))) for i,x in enumerate((-2.0,2.0))]
    sc.bx(8.0,1.5,.3,T(X,13.4,-6.8),"1E3A8A",.05); plate(sc,T(X,13.4,-6.6),7.6,1.2,("PATENT OFFICE",),"FFC928","14161F",.5); pb_(sc,t,hap-.25,X,9.7,-1,("NOT HAPPY.",),RED,7.8,1.9)
def cup(sc,m,s=1.):
    m=m@S(s); sc.bx(1.8,.6,1.8,m@T(0,.3,0),"14161F",.06); sc.cy(.25,1.0,m@T(0,1.0,0),"FFC928",n=14,spec=1.3); sc.cy(.6,1.7,m@T(0,2.3,0),"FFC928",1.9,n=26,spec=1.4); wheel(sc,m@T(0,4.4,0),1.0,d=.3); [sc.bx(.25,1.1,.25,m@T(q*1.45,2.5,0),"FFC928",.08,spec=1.3) for q in(-1,1)]; [sc.bx(.6,.25,.25,m@T(q*1.2,y,0),"FFC928",.08,spec=1.3) for q in(-1,1) for y in(2.0,3.0)]
def wPr(sc,t):
    X=Pr; s_=t>b("s")-.1; sc.bx(34,26,.5,T(X,13,-7.4),"4C1D95",0); sc.bx(34,.3,15,T(X,0,-.6),"7A4A26",0); sc.bx(34,.28,10,T(X,0,11.8),"7A4A26",0); [sc.cy(.9,26,T(X+q*(7.0+1.3*i),13,-5.6+.5*i),RED,n=14) for q in(-1,1) for i in range(4)]; [sc.sp(.24,.24,.24,T(X-8+1.0*i,14.4,-5),"FFE08A",emis=2.0*((i+int(t*6))%2)+.3) for i in range(17)]
    if not s_:
        plinth(sc,X+1.9,.2,1.2,"1E3A8A"); d=E_(t,b("r")-.1,win+.1); cup(sc,T(X+1.9,1.3+5*(1-d),.3)@RY(t*1.4),.95); dave(sc,T(X-2.0,hop(t,.4,9),1.2)@RY(.3),"happy",CHEER(t)); pb_(sc,t,jok-.15,X,11.6,-2,("JOKE PRIZE",),ORG,7.8,1.9); conf(sc,t,win,X,1)
    else:
        g=t>of2-.5; u=E_(t,of2-.6,of2-.2); dx=.35*sin(t*9)*g; cup(sc,T(X+dx,1.9,1.0)@RZ(.1*sin(t*9)*g),.85); plinth(sc,X,1.0,1.8 if 1 else 0,"1E3A8A",3.0)
        dave(sc,T(X-2.9+dx*.5,1.0*0,1.2)@RY(1.0),"smirk" if g else "flat",dict(la=(1.9,-.2,.2),ra=(1.9,.1,.2))); boss(sc,T(X+2.9+dx*.5+5*(1-u),0,1.2)@RY(-1.0),"angry",dict(la=(1.9,.1,.2),ra=(1.9,-.2,.2)))
        pb_(sc,t,sha-.15,X,11.0,-2,("SHARED!",),GRN,7.0,1.9,of2-.5); pb_(sc,t,of2-.45,X,11.0,-2,("WITH THEM.",),RED,7.8,1.9)
def roo(sc,m,t,s=1.):
    m=m@S(s)@T(0,hop(t,.7,6),0); c="B8692E"; c2="E9C9A0"; sc.sp(1.05,1.5,1.0,m@T(0,1.9,0)@RZ(-.25),c); sc.sp(.65,1.0,.6,m@T(.45,1.9,0),c2); [sc.sp(.3,.3,.3,m@T(-.9-.45*i,1.0-.13*i,0),c) for i in range(6)]; [(sc.sp(.45,.75,.35,m@T(.1,.9,z),c),sc.bx(1.5,.25,.35,m@T(.5,.14,z),c,.1)) for z in(-.6,.6)]; [sc.bx(.9,.22,.22,m@T(.9,2.5,z)@RZ(-.5),c,.08) for z in(-.5,.5)]; h=m@T(.75,3.9,0); sc.cy(.38,1.2,m@T(.5,3.2,0)@RZ(-.3),c,n=12); sc.sp(.62,.5,.48,h,c); sc.sp(.4,.28,.3,h@T(.55,-.12,0),c2); sc.sp(.13,.12,.16,h@T(.92,-.03,0),"14161F"); [(sc.sp(.14,.55,.2,h@T(-.2,.75,z)@RX(z*.5),c),sc.sp(.09,.12,.06,h@T(.25,.12,z*1.45),"0B0B10")) for z in(-.3,.3)]
def wAu(sc,t):
    X=Au; sc.bx(64,.16,26,T(X,.0,2),"D2691E",0); [sc.sp(rx,h_,9,T(X+x,-1,-48),c,spec=0) for x,rx,h_,c in((-24,20,9,"B5532A"),(18,26,12,"A84A22"))]; [(sc.cy(.35,4.5,T(X+x,2.2,z),"E5D6BE",n=10),[sc.sp(1.9,1.1,1.5,T(X+x+a,4.9+b_,z),"5E8C4A") for a,b_ in((-1.1,0),(1.1,.3),(0,1.1))]) for x,z in((-7.5,-5),(8.0,-6),(-13,-9),(14,-8))]
    u=t-b("t"); xc=X-1.9+.35*u; cart(sc,T(xc,.1,.6),xc*1.3+t*2); dave(sc,T(xc,2.5,.6)@RY(.3),"happy",CHEER(t)); roo(sc,T(X+3.3,.1,1.4)@RY(-.5),t,.92); [sc.sp(.25,.18,.2,T(xc-3.2-.6*i,.4+.2*i,1),"E0A070") for i in range(3)]
    pb_(sc,t,rl-.1,X,11.4,-1.5,("TRUE STORY",),GRN,8.4,1.8,aus-.1); pb_(sc,t,aus-.06,X,11.4,-1.5,("AUSTRALIA",),BLU,8.4,1.9,two-.08); pb_(sc,t,two-.04,X,11.4,-1.5,("2001",),RED,7.0,2.1)
def wBn(sc,t):
    X=Bn; room(sc,X,"1E293B","0F172A"); sc.sp(1.3,1.3,.2,T(X+4.2,12.4,-7),"FFF6D8",emis=1.5); u=cl((t-b("u"))/.9); d=E_(t,can-.25,can+.25); xs=X-4.8+2.6*ez(u); k.person(sc,T(xs,.15*abs(sin(t*9)),1.0)@RY(.9),"1E3A8A","flat",3,dict(la=(1.5,.0,.3),ra=(1.5,.0,.3),ll=(.3*sin(t*9),.2),rl=(-.3*sin(t*9),.2),lean=.15),hair="8A8F99",legs="1E293B",yaw=-.5*sin(t*6))
    sc.cy(1.5,3.0,T(X+2.2,1.5,.8),"6B7280",1.15,n=24); [sc.cy(1.56+.07*i,.14,T(X+2.2,.4+.9*i,.8),"4B5563",1.03,n=24) for i in range(3)]; sc.cy(1.6,.05,T(X+2.2,2.98,.8),"14161F",n=24)
    px=xs+1.7+(X+2.2-xs-1.7)*d; cert(sc,T(px,3.7+2.6*sin(pi*d)-1.9*d,1.2-.3*d)@RZ(-1.2*d),.42-.12*d) if d<.97 else None; pb_(sc,t,qt-.12,X,9.2,-2,("SHHHH...",),"4338CA",6.8,1.8,can-.05); pb_(sc,t,can+.05,X,9.2,-2,("CANCELLED",),RED,7.8,1.9)
def bike_(sc,m,ph,c): [wheel(sc,m@T(x,1.0,0)@RZ(-ph),1.0,"9AA2B2","14161F",d=.16) for x in(-1.4,1.4)]; [sc.bx(L,.18,.18,m@T(x,y,0)@RZ(a),c,.04) for L,x,y,a in((2.0,-.2,1.9,.0),(1.6,-.75,1.5,-.95),(1.7,.6,1.45,.85),(1.5,1.2,1.7,-1.1))]; sc.bx(.8,.2,.4,m@T(-1.1,2.5,0),"14161F",.06); sc.bx(.2,.9,.2,m@T(.95,2.4,0),c,.04); sc.bx(.2,.2,1.3,m@T(.95,2.8,0),"14161F",.04)
def wEn(sc,t):
    X=En; sc.bx(44,.16,10,T(X,.0,-2.0),"3B3F4A",0,spec=.05); [sc.bx(2.2,.03,.28,T(X-20+i*5,.1,-2.6),"FFF3C4",0) for i in range(9)]; hsreet(sc,X,-12); sc.bx(44,.24,7,T(X,.02,6.2),"B9BEC9",.05); w_=t>b("w")-.15
    if not w_:
        q=t>whs-.15; y=.0 if not q else .0; u=cl((t-whs+.15)/.3); dy=-.55*(1-u); m=T(X+1.9,dy,-1.2)@RY(pi/2)@S(1.25); sc.bx(2.7,1.0,5.4,m@T(0,1.05,0),RED,.2,spec=.9); sc.bx(2.5,1.1,2.8,m@T(0,1.9,-.3),RED,.25,spec=.9); [sc.bx(.1,.7,1.0,m@T(1.27,2.0,z),"BFE8FF",.03) for z in(-.9,.35)]; [sc.bx(.5,.35,.1,m@T(s*.95,1.25,2.72),"FFF6C9",.03,emis=1.) for s in(-1,1)]
        for i,(x,z) in enumerate(((-2.1,.55),(2.1,.55))): v=cl((t-whs+.15-.08*i)/.3); wheel(sc,T(X+1.9+x,.8+7*(1-v),z)@RZ(t*6),.85,"D7DCE3","14161F",d=.5) if t>whs-.2 else None
        v=cl((t-whs)/.3); bike_(sc,T(X-3.0,.15+6*(1-v),2.2),t*3,BLU) if t>whs-.05 else None; civ(sc,1,T(X-3.1,.1,-.4)@RY(.2),"sad" if not q else "happy",None if not q else CHEER(t)); civ(sc,3,T(X+.1,.1,3.2),"sad" if not q else "happy",None if not q else CHEER(t,2)); pb_(sc,t,bk2-.2,X,9.6,-1,("WHEELS ARE BACK!",),GRN,8.6,1.8); q and conf(sc,t,whs,X,1)
    else:
        sp_=t>spo-.25; dave(sc,T(X-(1.0 if sp_ else 0),.1,2.0)@RY(.15),"smirk",dict(la=(1.3,-.2,1.7),ra=(1.9,.05,.1)) if sp_ else dict(la=(1.3,-.2,1.9),ra=(.4,.1,.5)),yaw=0 if sp_ else .7*sin(t*6)); [civ(sc,i+1,T(X+x,.1,-.6)@RY(-.2*x),"flat" if not sp_ else "shock",None) for i,x in enumerate((-3.6,3.9))]
        if sp_: g=P(t,spo-.2); spoon(sc,T(X+1.5,4.9,2.2)@RZ(-.12+.05*sin(t*7)),1.15*g); [sc.bx(.14,.8,.14,T(X+1.3+2.3*sin(a),7.5+2.3*math.cos(a),1.6)@RZ(-a),"FFD23F",.03,emis=1.) for a in np.arange(0,2*pi,pi/5)]
        pb_(sc,t,nb2-.1,X,10.4,-1,("HMMM...",),"8B45E0",6.4,1.8,spo-.3)
BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
def hs(sc,x,z,i,h=7): c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
WL=[(A,wA,23),(Dr,wDr,16),(Nm,wNm,16),(Gv,wGv,16),(Pz,wPz,19),(Pz+21,wPq,9),(Old,wOld,25),(Ct,wCt,16),(Lw,wLw,16),(Nw,wNw,17),(Sm,wSm,16),(Th,wTh,16),(Gl,wGl,12),(Gl+21,wGo,9),(Pr,wPr,17),(Au,wAu,32),(Bn,wBn,16),(En,wEn,22)]
def fill(sc,cx,t):
    for (a,_,wa),(c,_,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<4 or cx<lo-16 or cx>hi+16: continue
        L=hi-lo; n=max(1,round(L/7)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,520,L=1500,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in WL:
        if abs(x-cx)<11+r: f(sc,t)
    sh=(0,0,0)
    for q in(wh,cal,cir,tra,fac,dev,nop,ysj,in2,sta,st2,hap,of2,can,whs,spo): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 32)
ONETAKE=1; SND=dict(fx=[("up",.05),("whoosh",.4),("boom",inv),("ding",wh),("cheer",wh),("pop",yes_),("squeak",rnd),("machine",b("c")+.1),("click",pic),("pop",crt-.2),("machine",crt-.1),("ding",wls),("flip",wrt),("whoosh",bea-.3),("cheer",bea),("ding",wlk),("pop",b("e")+.1),("boom",cal),("boom",cir),("boom",tra),("boom",fac),("boom",dev),("cheer",dev+.1),("whoosh",snd),("pop",gov),("ding",pat),("pop",off),("ding",ide),("up",ide-.1),("horn",car_-.1),("squeak",piz),("whoosh",cut-.1),("steps",b("h")),("boom",fiv),("ding",yrs),("crowd",lau-.1),("cheer",lau),("sad",bck),("pop",rgt),("boom",nop),("boom",ysj),("cheer",ysj+.1),("whoosh",cer-.2),("ding",cer),("pop",onp),("boom",in2),("cheer",in2+.1),("sad",mad),("click",law-.4),("ding",law),("pop",newk),("ding",newk+.1),("pop",qui),("pop",che),("pop",eas),("coins",che),("sad",nob),("boom",sta),("click",sta+.38),("boom",sta+.38),("boom",ter),("pops",loo),("squeak",sil),("ding",sen),("up",sen-.2),("boom",st2),("ding",st2+.1),("whoosh",b("q")),("flip",wor),("boom",hap),("crash",ofc),("ding",win),("cheer",win+.1),("pop",jok),("squeak",sly),("pop",sha),("boom",of2),("sad",of2+.2),("ding",rl),("pop",aus),("ding",two),("steps",b("u")),("squeak",qt),("crash",can+.1),("boom",whs+.1),("cheer",whs+.2),("bell",bk2),("pop",nb2),("up",spo-.25),("ding",spo)]+[("whoosh",b(x)-.2) for x in("c","d","e","f","g","h","i","k","l","m","n","o","p","q","r","t","u","v")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
