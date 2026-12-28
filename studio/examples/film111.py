import sys
from kx import *
b=lambda key:st(key); END=stage.TOTAL
clm=W("a","climbs"); hh=W("a","hard"); dw=W("a","work"); h_=W("b","hat"); v_=W("b","vest"); sg=W("b","sign"); fk=W("b","fake"); cars=W("c","cars"); scr=W("c","screw"); tr=W("c","trouble"); wk=W("d","workers"); sm=W("u","hat"); sto=W("e","stop"); nop=W("e","nope"); ste=W("f","stealing"); pai=W("f","painting"); stu=W("f","stuck"); dn=W("g","climbs"); brk=W("g","breakfast"); m1=W("h","one"); m6=W("h","six"); m9=W("h","nine"); los=W("i","lost"); fgt=W("j","forgot"); ex=W("j","exit"); mis=W("j","missing"); fix=W("k","fixed"); bit=W("l","bit"); z1=W("l","size"); z2=W("l","letters"); z3=W("l","colours"); old=W("m","old"); mat=W("m","match"); scw=W("n","screwed"); mtw=W("v","motorway"); pap=W("o","papers"); uho=W("o","uh"); ins=W("p","inspectors"); chk=W("p","check"); prf=W("q","perfect"); pas=W("q","passes"); goo=W("w","good"); eig=W("r","eight"); la_=W("s","los"); two=W("s","two"); new=W("t","new"); cop=W("t","copied")
H_,L,F,R_,S_=0.,-38.,76.,38.,-76.
K_=[(0,)+C(-1.0,9.0,19.6,-1.0,8.6),(clm+.3,)+C(-1.0,9.6,17.6,-1.0,9.6),(hh+.1,)+C(-.4,11.4,14.0,-.4,11.4),(b("b")-.25,)+C(-.4,11.4,13.4,-.4,11.4),(h_+.0,)+C(-.8,13.6,8.4,-.9,12.9,1),(v_-.1,)+C(-.8,13.4,8.2,-.9,12.7,1),(v_+.25,)+C(-.8,13.4,9.2,-.9,12.9,1),(W("b","even")-.05,)+C(-.8,13.4,9.0,-.9,12.9,1),(sg+.05,)+C(L-.2,7.4,18.6,L-.2,4.8),(fk+.5,)+C(L-.2,7.2,16.4,L-.2,4.6),(b("c")-.2,)+C(L-.2,7.2,16.0,L-.2,4.6),(cars,)+C(0,15,20.5,0,8.2),(scr-.1,)+C(0,13.4,17.0,0,9.6),(tr+.3,)+C(.2,12.6,15.4,.2,9.6),(b("d")-.2,)+C(.2,12.6,15.0,.2,9.6),(b("d")+.5,)+C(R_,8,20.6,R_,6.8),(wk+.4,)+C(R_,8,19.0,R_,6.8),(sm-.1,)+C(R_-.2,7.6,15.0,R_-.2,6.8),(b("e")-.2,)+C(R_-.2,7.6,14.4,R_-.2,6.8),(nop,)+C(R_,8,17.6,R_,7.0),(b("f")-.25,)+C(R_,8,17.0,R_,7.0),(ste,)+C(0,11.4,20.6,0,11.4),(stu+.4,)+C(0,11.4,17.4,0,11.6),(b("g")-.2,)+C(0,11.4,17.0,0,11.6),(dn+.1,)+C(-1.0,9,20.4,-1.0,8.4),(W("g","and")-.05,)+C(-1.0,8.4,19.4,-1.0,7.4),(brk-.2,)+C(F,7.6,17.6,F,6.4),(b("h")-.2,)+C(F,7.6,15.8,F,6.4),(b("h")+.4,)+C(0,10.4,23.2,0,10.6),(m9+.5,)+C(0,10.4,21.0,0,11.0),(b("i")-.2,)+C(0,10.4,20.6,0,11.0),
(b("i")+.5,)+C(L,8,20.0,L,7.0),(los+.4,)+C(L,8,17.4,L,6.8),(b("j")-.25,)+C(L,8,17.0,L,6.8),(b("j")+.4,)+C(0,10.6,21.8,0,11.0),(ex,)+C(1.2,12.0,14.6,1.4,12.6),(mis,)+C(0,10.4,22,0,10.0),(b("k")-.2,)+C(0,10.4,21.4,0,10.0),(fix,)+C(.4,11.8,17.2,.6,12.0),(b("l")-.25,)+C(.4,11.8,16.8,.6,12.0),(b("l")+.6,)+C(S_,8,19.6,S_,7.2),(z3+.4,)+C(S_,8,16.8,S_,7.4),(old,)+C(S_-.2,7.8,14.8,S_-.2,7.2),(b("n")-.25,)+C(S_-.2,7.8,14.2,S_-.2,7.2),(scw-.25,)+C(1.0,12.4,15.6,1.0,12.4),(scw+.4,)+C(1.4,12.6,11.6,1.4,12.7),(b("v")-.2,)+C(1.4,12.6,11.2,1.4,12.7),(mtw,)+C(0,14.6,21.5,0,8.8),(b("o")-.25,)+C(0,14.6,20.9,0,8.8),(b("o")+.6,)+C(R_,8,19.8,R_,7.2),(uho+.3,)+C(R_,8,16.8,R_,7.4),(b("p")-.15,)+C(R_,8,16.4,R_,7.4),(ins,)+C(0,11,20.2,0,11),(chk,)+C(1.2,12.2,15.2,1.2,12.2),(b("q")-.2,)+C(1.2,12.2,14.6,1.2,12.2),(prf+.1,)+C(.2,11.6,18.8,.2,12.2),(goo+.4,)+C(.2,11.4,20.2,.2,12.0),(b("r")-.2,)+C(.2,11.4,20.0,.2,12.0),(b("r")+.6,)+C(0,10.4,22.4,0,10.8),(b("s")-.2,)+C(0,10.4,21.4,0,10.8),(two+.4,)+C(0,10.0,22.6,0,10.6),(b("t")-.2,)+C(0,10.0,22.2,0,10.6),(new+.3,)+C(0,9.4,21.4,0,10.4),(cop+.3,)+C(0,9.0,19.8,0,9.8),(END,)+C(0,9.0,18.6,0,9.8)]
CAM=path(K_)
SGN="0B7A3B"
def patch(sc,m,g=1.,dirty=0.,c2=None):  # the missing bit
    m=m@S(max(.02,g)); bg=c2 or SGN; sc.bx(3.3,2.3,.14,m,"FFFFFF",.12); plate(sc,m@T(.55,0,.09),1.8,1.7,("NORTH",),bg,"FFFFFF",.0,150); sc.bx(1.15,1.5,.12,m@T(-.9,-.02,.09),"1D4ED8",.22); sc.bx(1.15,.4,.14,m@T(-.9,.6,.09),"DC2626",.08); plate(sc,m@T(-.9,-.16,.17),.8,.95,("5",),"1D4ED8","FFFFFF",.5,150)
    if dirty: [sc.sp(.2+.2*H(i),.13,.04,m@T(-1.3+2.6*H(i+2),-.9+1.8*H(i+5),.17),"8A7A5A") for i in range(int(12*dirty))]
def sign(sc,t,pat,new_=False,q=None):
    m=T(0,13.6,-1.2); sc.bx(9.4,5.4,.4,m,"FFFFFF",.2); sc.bx(9.05,5.05,.1,m@T(0,0,.18),SGN if not new_ else "12A150",.1); plate(sc,m@T(-1.9,1.2,.26),4.4,1.6,("110",),SGN if not new_ else "12A150","FFFFFF",.0); plate(sc,m@T(-.0,-1.45,.26),8.2,1.7,("PASADENA",),SGN if not new_ else "12A150","FFFFFF",.0); 
    pat and patch(sc,m@T(2.3,1.15,.3)); 
    for x in(-6.4,6.4): sc.bx(.7,17.4,.7,T(x,8.7,-1.9),"9AA2B2",.08)
    [sc.bx(13.4,.35,.35,T(0,y,-1.9),"9AA2B2",.05) for y in(10.2,12.0,15.2,17.2)]; [sc.bx(.2,1.9,.2,T(-6+2*i,16.2,-1.9)@RZ(.8*(-1)**i),"9AA2B2",.03) for i in range(7)]
    sc.bx(13.4,.25,1.8,T(0,10.0,-.2),"6B7280",.05); [sc.bx(.14,1.1,.14,T(-6.2+2.48*i,10.6,.6),"FFC928",.03) for i in range(6)]; sc.bx(12.6,.14,.14,T(0,11.1,.6),"FFC928",.03)
def ladder(sc,x): [sc.bx(.16,10.4,.16,T(x+q*.55,5.1,1.0),"FF8A1F",.03) for q in(-1,1)]; [sc.bx(1.1,.14,.14,T(x,.8+.8*i,1.0),"FF8A1F",.03) for i in range(12)]
def hiv(sc,h):  # hard hat + vest, h = head matrix
    sc.sp(.82,.62,.86,h@T(0,.52,0),"FFFFFF",spec=1); sc.cy(.98,.1,h@T(0,.5,.05),"FFFFFF",n=22); sc.bx(.25,.3,1.5,h@T(0,1.0,0),"E5E7EB",.08); t0=h@T(0,-.66,0); sc.bx(2.14,1.75,1.1,t0@T(0,-.95,0),"FF7A1A",.08); [sc.bx(.26,1.78,1.14,t0@T(q*.62,-.95,0),"E8FF3A",.03,emis=.35) for q in(-1,1)]; sc.bx(2.18,.26,1.14,t0@T(0,-1.3,0),"E8FF3A",.03,emis=.35)
def hdave(sc,m,kind="smirk",pose=None): h=dave(sc,m,kind,pose); hiv(sc,h); sc.panel(1.3,.5,h@T(0,-1.35,.6),k.label(("DAVE",),260,100,"FFFFFF","14161F"),.3); return h
def wkr(sc,i,m,kind="flat",pose=None): h=k.person(sc,m,COL[i%6],kind,i*2,pose,hair=HAIR[i%5]); hiv(sc,h); return h
def road(sc,t,n=5,jam=False):
    sc.bx(15,.1,220,T(0,.0,-40),"3B3F4A",0,spec=.05); [sc.bx(.25,.04,2.4,T(x,.08,z-((-t*8)%6 if 0 else 0)),"FFF3C4",0) for x in(-2.5,2.5) for z in range(-56,16,6)]
    for i in range(n*3):
        ln=i%3; z=-70+((t*(17+3*ln)+i*17.3)%92); car(sc,T(-5+5*ln,.0,z),CC[(i*2+1)%5] if i%4 else "FFFFFF")
def gantry(sc,t):
    if b("l")+.2<t<b("n")-.4 or t>b("i") and t<b("j")-.35: pass
    has=(t<b("i")) or t>=scw+.15; past=b("i")<=t<b("n")-.3; nw=t>new-.1
    first=t<b("g")-.2; road(sc,t); sign(sc,t,(has and (not first or t>b("f"))) and (t>b("g")-.0) or t>=scw+.15,nw)
    if t<b("b")-.05:   # climbing
        q=E_(t,.0,hh-.05); ladder(sc,-1.6); y=2.2+7.9*q; ph=t*9
        hdave(sc,T(-1.6,y,1.7 if q<1 else .4)@S(.8)@RY(.0),"smirk",dict(la=(2.6+.4*sin(ph),.1,.2),ra=(2.6-.4*sin(ph),.1,.2),ll=(.5+.5*sin(ph),.9),rl=(.5-.5*sin(ph),.9)) if q<1 else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); pb_(sc,t,W("a","doesn't")-.1,-.4,16.0,.8,("DOESN'T WORK HERE",),"DC2626",5.6,1.4,b("b")-.12)
    elif t<sg-.2:
        h=hdave(sc,T(-.9,10.1,.4)@S(.8),"smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); pb_(sc,t,h_,-.9,15.75,.8,("NOT HIS JOB",),"DC2626",3.9,1.0,v_-.05); pb_(sc,t,v_,-.9,15.75,.8,("ALSO NOT HIS JOB",),"8B45E0",4.2,1.0)
    elif b("c")-.4<t<b("d")+.1:
        hdave(sc,T(1.0,10.1,.4)@S(.8)@RY(-.2),"flat" if t<scr else "shock",dict(la=(1.5,.1,.4),ra=(1.9+.3*sin(t*12),.0,.5)))
        if t>scr-.1:
            q=(t-scr)/1.3; y=max(12.0-7*q*q if q<1 else 5,5); mm=T(-1.4,y if q<1 else 5,3.0)@RZ(t*7); y>5.05 and (sc.cy(.3,.25,mm@T(0,.5,0),"D7DCE3",n=8,spec=1.5),sc.cy(.14,1.1,mm,"D7DCE3",n=8,spec=1.5))
        pb_(sc,t,tr-.4,0,14.9,1.4,("BIG TROUBLE",),"DC2626",6.4,1.5)
    elif b("f")-.4<t<b("g")+.05:
        hdave(sc,T(1.9,10.1,.4)@S(.8),"smirk",dict(la=(2.0,.2,.4),ra=(2.0+.25*sin(t*14),.1,.4)))
        sc.bx(4.4,3.2,.2,T(1.9,15.2,.2),"FFB020",.05); [sc.bx(.5,3.4,.22,T(.3+1.05*i,15.2,.22)@RZ(-.5),"14161F",.02) for i in range(4)]
        for ls,t0,t1 in((("STEALING?",),ste,pai-.05),(("PAINTING?",),pai,stu-.05),(("STUCK?",),stu,1e9)): pb_(sc,t,t0,-1.6,17.6,1.2,ls,"8B45E0",5.6,2.0,t1)
    elif b("g")-.0<t<brk:
        q=E_(t,dn-.5,dn+.8); ladder(sc,-1.6); hdave(sc,T(-1.6,9.4-8.6*q,1.7)@S(.8),"happy",dict(la=(2.6,.1,.2),ra=(2.6,.1,.2),ll=(.5+.4*sin(t*9),.9),rl=(.5-.4*sin(t*9),.9)))
    elif b("h")-.2<t<b("i")+.2:
        n=1 if t<m6-.1 else 6 if t<m9-.1 else 9; t0=m1 if n==1 else m6 if n==6 else m9; board(sc,T(0,19.0,-.4)@S(P(t,t0-.1)),("%d MONTH%s"%(n,"" if n==1 else "S"),),"2B6BF3",8.0,2.0); 
    elif b("j")-.4<t<b("l")+.2:   # the old sign, years ago
        t<b("k")-.05 and pb_(sc,t,fgt,2.3,14.75,-.6,("?",),"F59E0B",2.6,1.9)
        t>=b("k")-.05 and (pb_(sc,t,b("k"),0,18.8,-.4,("YEARS LATER",),"8B45E0",7.6,1.9),pb_(sc,t,fix-.1,2.3,14.75,-.6,("STILL","WRONG"),"DC2626",3.2,2.1))
        if mis-.3<t<b("k"): [bub(sc,t,mis-.2+.15*i,-2.1+4.2*i,8.0,3,(("OH NO!",),("AGAIN?!",))[i],"DC2626",3.7,1.5) for i in range(2)]
    elif b("n")-.4<t<b("o")+.1:
        on=t>=scw+.15; q=1-E_(t,scw-.45,scw+.15); not on and patch(sc,T(2.3-1.2*q,14.75-1.6*q,-.8+2.0*q)); hdave(sc,T(-.7,10.1,.3)@S(.8)@RY(.45),"smirk" if t>scw else "flat",dict(la=(1.9,-.3,.3),ra=(2.1+.12*sin(t*24),-.35,.2))); 
        if t>scw: mm=T(.95,14.2,.3)@RY(1.2)@RX(t*20 if t<b("v") else 0); sc.cy(.16,1.0,mm@RX(pi/2),"DC2626",n=10); sc.cy(.07,1.8,mm@T(0,0,-.7)@RX(pi/2),"D7DCE3",n=8)
        pb_(sc,t,mtw-.2,0,8.6,1.5,("DON'T TRY THIS!",),"DC2626",6.8,1.6)
    elif b("p")-.3<t<b("r")+.1:
        for i,x in enumerate((-2.6,4.4)): wkr(sc,i+1,T(x,10.1,.4)@S(.78)@RY(.5 if i==0 else -.5),"flat" if t<prf else "happy",dict(la=(.6,.1,1.2),ra=(2.0,-.1,.6)) if t<prf else CHEER(t+i))
        if ins<t<prf: mm=T(2.3+.9*sin(t*4),14.7+.3*sin(t*6),.9); [sc.sp(.13,.13,.13,mm@T(.95*math.cos(a),.95*sin(a),0),"14161F") for a in np.arange(20)*pi/10]; sc.bx(.22,1.3,.2,mm@T(.95,-1.25,0)@RZ(.62),"8A5A33",.05)
        pb_(sc,t,pas-.15,0,18.9,.0,("PASSED!",),"22C55E",6.6,2.0); t>prf and star(sc,T(4.3,16.6,.0),1.0*P(t,prf)); t>pas and conf(sc,t,pas,0,0)
    elif b("r")-.1<t<b("s"):
        n=min(8,1+int((t-b("r"))/(max(.4,eig+.35-b("r")))*7)); board(sc,T(0,19.0,-.4),("%d YEAR%s"%(n,"" if n==1 else "S"),),"2B6BF3",7.6,2.0); a=(t-b("r"))*5.2; sc.sp(1.1,1.1,.5,T(-6*math.cos(a),21+2.6*sin(a),-14),"FFE45C",emis=1.5)
    elif t<b("t")-.1 and t>b("s")-.1: pb_(sc,t,la_-.1,0,19.0,-.4,("LOS ANGELES, 2001",),"1E3A8A",9.0,2.0); hdave(sc,T(-2.8,10.1,.4)@S(.8),"happy",CHEER(t))
    elif t>b("t")-.2:
        nw and puff(sc,t,new-.1,(0,13,1),14,"FFFFFF",7); hdave(sc,T(-3.0,10.1,.4)@S(.85),"smirk" if t<cop else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))) ; pb_(sc,t,cop-.1,1.9,16.9,.6,("COPIED!",),"F59E0B",5.4,1.8); [star(sc,T(.9+2.8*(i%2),13.6+2.2*(i//2)+.1*sin(t*6+i),.1),.35) for i in range(4) if t>new+.1]
def street(sc,t):
    X=L; sc.bx(26,.1,9,T(X,.0,1.0),"3B3F4A",0); [sc.bx(2,.05,.25,T(X-12+4*i,.08,1.0),"FFF3C4",0) for i in range(7)]
    if t<b("d"):
        m=T(X+.4,0,1.4)@RY(1.25); sc.bx(3.0,1.4,7.4,m@T(0,1.5,0),"4F8FCB",.15,spec=.8); sc.bx(2.8,1.9,2.6,m@T(0,3.0,1.0),"4F8FCB",.2,spec=.8); sc.bx(2.86,1.1,1.6,m@T(0,3.2,1.0),"BFE8FF",.05); [sc.cy(.8,.5,m@T(q*1.45,.8,z)@RZ(pi/2),"14161F",n=20) for q in(-1,1) for z in(-2.3,2.4)]; sc.bx(2.5,.5,3.2,m@T(0,2.2,-2.1),"2B5D8C",.05)
        a=.25+.12*sin(t*9) if t>fk-.1 else 0; mm=T(X+.3,1.9,3.5)@RZ(-a if t>fk-.1 else 0); board(sc,mm,("ROAD WORKS",),"F59E0B",5.6,1.5); pb_(sc,t,fk-.1,X+.4,10.0,-1,("FAKE!",),"DC2626",5.4,2.2); hdave(sc,T(X-2.0,2.4,.9)@S(.85)@RY(.2),"smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
    else:
        car(sc,T(X-.6,.06*abs(sin(t*16)),1.6)@RY(1.2),"4F8FCB"); dave(sc,T(X-.8,.9,1.2)@S(.8)@RY(.4),"shock" if t>los-.1 else "flat",dict(la=(1.4,.1,.4),ra=(1.4,.1,.4)))
        sc.cy(.2,8,T(X+3.4,4,-1.6),"9AA2B2",n=10); [ (board(sc,T(X+3.0-(.6*(i%2)),8.4-1.7*i,-1.3)@RZ(.12*(-1)**i)@S(P(t,b("i")+.5+.15*i)),("?",) if i else ("<  >",),("2B6BF3","16A34A","DC2626")[i],3.4,1.4)) for i in range(3)]; pb_(sc,t,los-.1,X-1.4,11.8,-1,("LOST!",),"DC2626",5.8,2.3)
def workers(sc,t):
    X=R_; 
    if t<b("i"):
        sc.bx(26,.1,9,T(X,.0,1.0),"3B3F4A",0); [ (sc.cy(.5,.12,T(X-5+2.4*i,.12,4.4),"FF7A1A",n=12),sc.cy(.36,1.4,T(X-5+2.4*i,.8,4.4),"FF7A1A",.2,n=12),sc.cy(.3,.3,T(X-5+2.4*i,.9,4.4),"FFFFFF",n=12)) for i in range(5)]
        same=t>sm-.4; e=t>b("e")-.1
        for i in range(3): wkr(sc,i,T(X-3+3*i,0,1.2)@RY(.2*(1-i)),"smirk" if t>nop-.1 else "flat",dict(la=(.4,.1,.5),ra=(2.75,.3,.2)) if t>nop-.1 else dict(la=(1.2+.4*sin(t*8+i),.1,.5),ra=(1.4+.4*sin(t*8+i),.1,.5)))
        pb_(sc,t,wk-.1,X,10.4,-1,("REAL WORKERS",),"2B6BF3",8.2,2.2,sm-.3); pb_(sc,t,sm-.2,X-.2,9.9,-1,("SAME HAT",),"16A34A",6.4,2.0,sto-.3); bub(sc,t,nop-.1,X+.6,9.8,1.0,("MORNING, MATE!",),"16A34A",7.0,2.0)
    else:
        room(sc,X,"B5533C","8A6B45",26); q=t>pap-.35; m=T(X,9.4,-3.2)@S(P(t,b("o")+.4)); sc.bx(8.8,8.0,.25,m,"F6F1E1",.04); plate(sc,m@T(0,3.0,.14),8.0,1.3,("DAILY NEWS",),"F6F1E1","14161F",.4)
        plate(sc,m@T(0,1.2,.14),8.0,2.0,("FAKE SIGN!",),"DC2626","FFFFFF",.8); sc.bx(3.6,3.4,.1,m@T(-2.0,-1.9,.12),SGN,.03); plate(sc,m@T(-2.0,-1.9,.2),3.0,2.4,("5",),SGN,"FFFFFF",.4); [sc.bx(3.2,.22,.06,m@T(2.1,-.5-.5*i,.14),"B7BCC8",.01) for i in range(6)]
        civ(sc,1,T(X+2.6,0,2.2)@RY(-.5),"happy",dict(la=(2.0+.2*sin(t*12),.1,.6),ra=(.6,.1,.5))); hdave(sc,T(X-2.4,0,2.2)@RY(.3),"flat" if t<uho-.2 else "shock",None if t<uho-.2 else UP); bub(sc,t,uho-.1,X-1.9,7.0,3.0,("UH OH",),"DC2626",3.4,1.5)
def cafe(sc,t):
    X=F; room(sc,X,"E07A5F","C08A4E",26); sc.bx(8,1.6,.3,T(X,11.8,-6.4),"14161F",.05); plate(sc,T(X,11.8,-6.2),7.6,1.3,("CAFE",),"14161F","FFD23F",.9); sc.bx(8.4,.35,3.4,T(X,3.2,2.0),"FFFFFF",.06); sc.bx(.5,3.2,.5,T(X,1.6,2),"9AA2B2",.05)
    hdave(sc,T(X,0,-.6),"happy",dict(la=(1.4,.1,.7),ra=(1.7+.5*sin(t*9),-.1,.9))); sc.cy(1.9,.14,T(X,3.46,2.2),"F3F4F6",n=28); sc.cy(.85,.12,T(X-.6,3.6,2.4),"FFFFFF",n=20); sc.sp(.38,.28,.38,T(X-.6,3.72,2.4),"FFC21A"); [sc.bx(1.4,.16,.4,T(X+.7,3.62,1.9+.5*i)@RY(.2),"B4534A",.05) for i in range(2)]; sc.cy(.5,1.0,T(X+2.8,3.9,2.2),"2B6BF3",n=18); [sc.sp(.18,.3,.1,T(X+2.8+.2*sin(t*3+i),5.0+.5*i,2.2),"FFFFFF") for i in range(3)]
def shop_(sc,t):
    X=S_; room(sc,X,"5B7FB5","8A6B45",26); sc.bx(9.4,.5,3.4,T(X,2.9,.0),"C08A4E",.05); [sc.bx(.5,2.9,.5,T(X+q*4.2,1.45,0),"8A5A33",.04) for q in(-1,1)]; [sc.bx(.24,2.0,.24,T(X-4+1.1*i,12.6,-6.8)@RZ(.2*(-1)**i),("DC2626","9AA2B2","F59E0B")[i%3],.05) for i in range(8)]
    d=max(0,min(1,(t-old+.5)/.8)); patch(sc,T(X+1.3,5.9,.5)@RX(-.12),1.65*P(t,b("l")+.5),d)
    hdave(sc,T(X-3.1,0,1.4)@RY(.5),"smirk",dict(la=(1.5,.1,.3),ra=(1.9+.35*sin(t*16),.0,.3)))
    if old-.5<t<b("n"): cm=T(X-1.4,6.7,2.6)@RZ(-1.1); sc.cy(.36,1.5,cm,"6B7280",n=16); sc.cy(.2,.3,cm@T(0,.9,0),"14161F",n=10); [sc.sp(.2+.2*q,.2+.2*q,.2,T(X-.6+1.9*q,6.9-.6*q+.4*sin(i*2),2.4-.8*q),"A89A7A") for i in range(6) for q in[(t*3+i/6)%1]]
    if t<b("m")-.05:
        for i,(ls,t0) in enumerate((("SAME SIZE",z1),("SAME LETTERS",z2),("SAME COLOURS",z3))): t>t0-.1 and (board(sc,T(X+.6,14.4-1.55*i,-3.6)@S(P(t,t0-.1)),(ls,),"16A34A",6.8,1.4))
    else: pb_(sc,t,old-.1,X+.4,12.8,-3.6,("NOW IT'S OLD",),"8A6B45",7.2,2.0)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,0,L=760,road=False); clouds(sc,t,cx); sk=((S_-15,S_+15),(-10,10),(F-15,F+15)); city(sc,t,cx,20,n=34,x0=-120,skip=sk); trees(sc,cx,20,n=36,x0=-110,skip=((S_-15,S_+15),(-10,10),(F-15,F+15),(R_-14,R_+14)))
    if vis(H_): gantry(sc,t)
    if vis(L): street(sc,t)
    if vis(R_): workers(sc,t)
    if vis(F): cafe(sc,t)
    if vis(S_): shop_(sc,t)
    return sc,add(e,add(shake(t,pas,.25,.3),shake(t,tr,.2,.25))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("steps",.1),("steps",.9),("steps",clm+.2),("ding",hh),("boom",dw),("pop",h_-.1),("pop",v_-.1),("whoosh",sg-.25),("crash",fk),("whoosh",b("c")),("horn",cars),("down",scr),("ding",scr+1.0),("horn",tr),("whoosh",b("d")),("machine",wk),("pop",sm-.3),("ding",sm),("pop",nop-.1),("whoosh",b("f")),("pop",ste),("pop",pai),("pop",stu),("steps",dn-.3),("steps",dn+.3),("whoosh",brk-.4),("ding",brk),("whoosh",b("h")),("pop",m1),("pop",m6),("boom",m9),("whoosh",b("i")),("sad",los),("horn",los+.3),("whoosh",b("j")),("boom",fgt),("horn",mis),("horn",mis+.5),("whoosh",b("k")),("sad",fix),("whoosh",b("l")),("machine",bit-.5),("ding",z1),("ding",z2),("ding",z3),("whoosh",old-.4),("whoosh",old+.1),("whoosh",b("n")),("machine",scw),("boom",scw+.15),("horn",mtw),("whoosh",b("o")),("pop",b("o")+.5),("boom",pap),("sad",uho),("whoosh",b("p")),("steps",ins),("squeak",chk),("ding",prf),("boom",pas),("cheer",pas+.05),("ding",goo),("whoosh",b("r")),("up",eig-.3),("ding",la_),("whoosh",b("t")),("ding",new),("boom",cop),("cheer",cop+.1)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
