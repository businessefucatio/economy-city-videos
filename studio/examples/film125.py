import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
clm=W("a","climbs"); box=W("a","box"); pos=W("a","posts"); aus=W("a","australia"); fiv=W("b","five"); six=W("b","six"); tor=W("c","torch"); tns=W("c","tins"); sui=W("c","smart"); fog=W("d","foggy"); stu=W("d","stuck"); day=W("d","day"); sti=W("e","still"); tak=W("f","take"); wee=W("f","really"); clo=W("g","climbs"); goe=W("g","goes"); tin=W("g","tin"); lea=W("g","leaves"); top=W("g","top"); ind=W("h","india"); boi=W("h","boiling"); hou=W("h","hours"); off=W("i","off"); j1=W("j","is"); j2=W("j","is",1); j3=W("j","does"); par=W("j","parcel"); nop=W("k","nope"); jav=W("k","throws"); eng=W("l","england"); oly=W("l","olympics"); did=W("m","didn't"); mon=W("m","run"); bir=W("n","birthday"); oth=W("n","on"); cnt=W("o","can't"); tkt_=W("o","ticket"); prc=W("p","parcel"); pay=W("p","pay"); bld=W("q","builds"); bec=W("q","becomes"); two=W("r","two"); lnd=W("r","lands"); sut=W("r","suit"); snk=W("r","sneaks"); bil=W("s","bill"); nev=W("s","never"); nin=W("t","nineteen"); hom=W("u","home"); bd2=W("u","birthday"); fgt=W("v","forgot"); nv2=W("v","never"); alv=W("v","alive"); pan=W("w","panics"); nws=W("w","newspaper"); kno=W("w","world"); wor=W("x","worst"); wd=W("x","weed")
O,I,A,H_,Q,J_,Hm,D,Wk,P_,N_=0.,70.,130.,195.,250.,340.,400.,460.,520.,580.,660.
CAM=autocam([(0,O,17.5,6.2),(pos-.15,O,19.5,6.8),(b("b")-.1,O+24,20,6.4),(six-.35,O+24,20.5,6.7),(b("c")-.1,I,19,6.6),(sui-.2,I,17.5,6.2),(b("d")-.1,A,24,7.6),(day-.5,A,21,7.0),(b("e")-.1,I,17,5.8),(b("f")-.1,A,24,8.2),(wee-.2,I,16.5,5.6),(b("g")-.1,H_,20,6.4),(goe-.1,H_,17.5,6.4),(lea-.1,H_,19,6.6),(top-.1,H_,15.5,6.0),
(b("h")-.1,A+27,23,7.4),(hou-.4,A+27,20,6.6),(b("i")-.1,I,18.5,6.2),(off+.05,I,17,6.0),(j1-.38,Q,19,6.0),(j2-.08,Q+22,19.5,6.1),(j3-.12,Q+44,19,6.0),(b("k")-.35,J_,22,7.0),(jav-.05,J_,20,6.8),(b("l")-.1,J_,24,8.0),(oly-.4,J_,20.5,7.0),(b("m")-.1,J_,19.5,6.4),(mon-.3,J_,17.5,5.8),(b("n")-.1,Hm,21,6.6),(oth-.05,Hm+24,20,6.8),
(b("o")-.1,D,20,6.4),(b("p")-.1,D,21.5,6.8),(pay-.15,D,19,6.4),(b("q")-.1,Wk,20,6.2),(bec-.25,Wk,18,6.0),(b("r")-.1,P_,23,7.4),(W("r","he",1)-.1,P_,20,6.4),(snk-.3,P_,18.5,6.0),(b("s")-.1,P_+27,20,6.8),(nev-.2,P_+27,18.5,6.5),(b("t")-.1,A,25,8.4),(b("u")-.1,Hm,22,6.9),(bd2-.3,Hm,20,6.4),
(b("v")-.1,N_,20,6.4),(nv2-.1,N_,17.5,5.9),(b("w")-.1,N_,20,6.4),(kno-.45,N_+24,21,6.9),(b("x")-.1,O,20,6.6),(wd-.1,O,18,6.2)],END)
def suitd(sc,m,kind="smirk",pose=None,**q):
    h=k.person(sc,m,"1E293B",kind,0,pose,hat="cap",hair="5B2A12",legs="1E293B",**q); t0=h@T(0,-.66,0); sc.panel(.8,1.1,t0@T(0,-.58,.515),k.label((" ",),80,110,"FFFFFF"),.3); sc.bx(.22,1.0,.06,t0@T(0,-.6,.54),"DC2626",.02); return h
def mate(sc,m,kind="happy",pose=None): return k.person(sc,m,"16A34A",kind,3,pose,hair="D9A441",legs="334155")
def lid_(sc,m): sc.bx(5.4,.35,3.0,m,"B07A45",.05); [sc.bx(.4,.12,3.04,m@T(x,.2,0),"8A5A33",.02) for x in(-1.8,1.8)]
def pbox(sc,m,lab=("TO:","AUSTRALIA"),lid=True,h=3.2):
    sc.bx(5.2,h,2.8,m@T(0,h/2,0),"C99556",.05); [sc.bx(5.3,.3,2.9,m@T(0,y,0),"8A5A33",.03) for y in(.2,h-.2)]; [sc.bx(.3,h,2.9,m@T(x,h/2,0),"8A5A33",.03) for x in(-2.5,2.5)]
    if lab: plate(sc,m@T(-.35,h/2,1.47),3.2,h*.6,lab,"FFFFFF","14161F",.5); sc.bx(.95,.95,.06,m@T(1.8,h/2+.35,1.46),"DC2626",.02); plate(sc,m@T(1.8,h/2+.35,1.5),.75,.75,("£",),"DC2626","FFFFFF",.4)
    lid and lid_(sc,m@T(0,h+.15,0))
def tinn(sc,m,s=1.,c="3FA9E8"): m=m@S(s); sc.cy(.5,1.2,m@T(0,.6,0),"D7DCE3",n=18,spec=1.); sc.cy(.52,.7,m@T(0,.6,0),c,n=18); sc.cy(.42,.06,m@T(0,1.2,0),"9AA2B2",n=18)
def torch(sc,m): sc.cy(.2,1.2,m,"DC2626",n=12); sc.cy(.38,.5,m@T(0,.8,0),"DC2626",1.0,n=14); sc.cy(.34,.1,m@T(0,1.07,0),"FFF6D8",n=14,emis=2)
def aero(sc,m,s=1.):
    m=m@S(s); sc.cy(1.5,10,m@RZ(pi/2),"FFFFFF",n=26,spec=.8); sc.sp(1.6,1.5,1.5,m@T(5,0,0),"FFFFFF"); sc.sp(2.2,1.3,1.3,m@T(-5,.2,0),"FFFFFF"); sc.bx(.9,.5,1.8,m@T(5.5,.5,0),"14161F",.15); sc.bx(10,.35,.1,m@T(0,-.35,1.46),"2563EB",.02); [sc.bx(.42,.5,.1,m@T(-3.6+.95*i,.3,1.45),"7DD3FC",.1) for i in range(9)]; sc.bx(2.2,.3,9,m@T(-.4,-.4,1.0)@RY(-.25),"D1D5DB",.05); sc.bx(1.7,3.0,.35,m@T(-5.6,2.0,0)@RZ(.35),"2563EB",.08); sc.cy(.62,1.5,m@T(.2,-1.2,3.0)@RZ(pi/2),"9AA2B2",n=16)
SIT=dict(la=(.8,.0,.4),ra=(.8,.0,.4),ll=(1.45,.9),rl=(1.45,.9))
def yard(sc,t):
    X=O
    if abs(CAM(t)[3]-X)<14:
        sc.bx(40,.12,24,T(X,.0,-1),"9AA2B2",0); sc.bx(17,12.4,5,T(X,6.2,-8),"DC2626",.06); sc.bx(17.4,.8,5.4,T(X,12.6,-8),"FFFFFF",.08); [sc.bx(5.4,6.4,.3,T(X+x,3.4,-5.4),"FBBF24",.04) for x in(-4.6,4.6)]; [sc.bx(5.4,.12,.1,T(X+x,1.2+1.1*i,-5.2),"D97706",0) for x in(-4.6,4.6) for i in range(5)]; e=t>b("x")-.5
        plate(sc,T(X,9.5,-5.45),8.0,2.0,("PARCELS",),"1E3A8A","FFFFFF",.6)
        if not e:
            q=E_(t,box-.1,pos+.1); m=T(X,0,1.0); pbox(sc,m,lid=False); sink=3.4*q; jig=.1*abs(sin(t*14))
            if q<.97: dave(sc,T(X+.2,1.55-sink*.95+jig+.35*sin(t*7)*(t<box),.9),"happy" if t<box else "smirk",dict(la=(2.7,.3+.2*sin(t*12),.2),ra=(2.7,.3+.2*sin(t*12+1),.2)) if t<box else dict(la=(2.9,.05,.1),ra=(2.9,.05,.1)))
            l=E_(t,box+.15,pos+.15); lid_(sc,T(X+4.6*(1-l),3.35+4.2*(1-l)*l*2+.0*t+(1-l)*-1.6,1.0)@RZ(-1.2*(1-l))); hp=t>pos+.15; 
            hp and [sc.bx(.14,.9,.1,T(X+q_*3.4,3.4+.6*i,1.0)@RZ(-q_*(.9-.5*i)),"FFFFFF",.02,emis=.6) for q_ in(-1,1) for i in range(2) if int(t*9+i)%2]
            pb_(sc,t,-.5,X,12.2,-3.6,("DON'T TRY THIS",),"14161F",7.8,1.6); pb_(sc,t,aus-.25,X,6.9,.4,("TO AUSTRALIA",),"16A34A",7.2,1.7)
        else:
            up=E_(t,wor-.1,wor+.3); pbox(sc,T(X,0,1.0),lid=False); dave(sc,T(X+.2,-1.9+3.0*up,.9),"happy",CHEER(t)); lid_(sc,T(X-4.4,1.6,1.4)@RZ(1.3)); tinn(sc,T(X+3.2,0,2.4),1.0); conf(sc,t,wor+.1,X,1)
            pb_(sc,t,wor-.1,X,13.4,-3.4,("WORST PARCEL EVER",),"DC2626",9.0,1.8); t>wd-.4 and [star(sc,T(X-3.2+1.6*i,11.1,-3.2)@S(P(t,wd-.35+.06*i)),.62,"FFD23F" if i==0 else "6B7280") for i in range(5)]; wd-.1<t and [sc.sp(.12,.16,.12,T(X+3.2+.5*sin(i*2+t*3),1.6+1.0*((t*1.8+i/4)%1),2.2),"FDE047") for i in range(4)]
    X=O+24
    if abs(CAM(t)[3]-X)<13:
        room(sc,X,"7C3AED","8A5A33",22); pbox(sc,T(X-2.0,0,.0)@S(.92),("THIS WAY UP",)); 
        def rul(m,L,n): sc.bx(L,.5,.1,m,"FFD23F",.03,emis=.15); [sc.bx(.08,.28,.04,m@T(-L/2+L*i/n,.08,.06),"14161F",0) for i in range(1,n)]
        rul(T(X-2.0,4.25,1.0)@S(P(t,fiv-.25)),4.9,15); pb_(sc,t,fiv-.15,X-2.0,5.9,.6,("5 FOOT",),"2B6BF3",4.0,1.4); dave(sc,T(X+2.5,0,.9)@RY(-.2)@S(1.0,1.22,1.0),"smirk" if t<six else "shock",dict(la=(.4,.1,.5),ra=(.4,.1,.5)) if t<six-.1 else UP); rul(T(X+4.35,3.4,.9)@RZ(pi/2)@S(P(t,six-.3)),6.6,20); pb_(sc,t,six-.2,X+1.6,10.4,-.2,("OVER 6 FOOT!",),"DC2626",6.6,1.7)
def inside(sc,t):
    X=I; ho=b("h")<t<b("j"); sc.bx(30,22,.5,T(X,11,-7),"1E3A8A" if not ho else "EA580C",0); sc.bx(30,.2,16,T(X,0,-1),"14235A" if not ho else "B45309",0)
    y0=2.2; sc.bx(8.6,6.4,.3,T(X,y0+3.0,-1.6),"B98246",.03); [sc.bx(.08,6.2,.05,T(X-3.2+1.28*i,y0+3.0,-1.42),"8A5A33",0) for i in range(6)]; [sc.bx(9.2,.5,3.4,T(X,y0+y,.0),"C99556",.05) for y in(-.2,6.2)]; [sc.bx(.5,6.8,3.4,T(X+q*4.4,y0+3.0,.0),"C99556",.05) for q in(-1,1)]; sc.lights+=[(X+1.5,y0+4.5,1.8,1.0,.85,.5,9)]
    wob=.04*sin(t*13); m=T(X-1.2,y0-1.45,.2)@RY(.45); 
    if t<b("d"):
        dave(sc,m,"happy" if t>tns else "smirk",dict(SIT,ra=(1.7+.1*sin(t*9),.2,.4),iry=(lambda q:torch(sc,q@T(0,-.2,.2)@RX(2.4))) if t>tor-.2 else None)); t>tns-.15 and [tinn(sc,T(X+1.9+1.1*(i%2),y0+.05+1.25*(i//2),.6)@S(P(t,tns-.1+.09*i)),.95,CC[i%5]) for i in range(4)]
        if t>sui-.2: g=P(t,sui-.15); h=T(X+2.6,y0+4.6,-.9)@S(g); sc.bx(2.2,2.3,.4,h@T(0,-.6,0),"1E293B",.1); [sc.bx(.6,2.0,.4,h@T(q*1.3,-.6,0)@RZ(q*.12),"1E293B",.08) for q in(-1,1)]; sc.bx(.7,1.1,.05,h@T(0,-.1,.22),"FFFFFF",.0); sc.bx(.2,.95,.05,h@T(0,-.15,.26),"DC2626",.0)
        pb_(sc,t,b("c")+.05,X,11.0,.2,("PACKED:",) if t<tor-.15 else ("TORCH",) if t<tns-.15 else ("TINS",) if t<sui-.15 else ("SMART SUIT",),"C2410C",7.0,1.7)
    elif t<b("f"):
        dave(sc,m,"flat",dict(SIT,la=(1.9,-.3,1.5))); [tinn(sc,T(X+1.9+1.1*(i%2),y0+.05,.6),.95,CC[i%5]) for i in range(2)]; m2=T(X+2.4,y0+4.3,-.8); clock(sc,m2,t,(t*1.6)%1,1.2); pb_(sc,t,sti-.15,X,11.0,.2,("STILL HERE",),"DC2626",7.0,1.8)
    elif t<b("h"):
        dave(sc,m@T(.08*sin(t*40),0,0),"shock",dict(la=(.75,-.45,.6),ra=(.75,-.45,.6),ll=(1.3+.2*sin(t*22),.9),rl=(1.3-.2*sin(t*22),.9))); pb_(sc,t,wee-.05,X,11.0,.2,("NEEDS A WEE!",),"C2410C",7.6,1.8); [sc.sp(.12,.2,.12,T(X-1.2+q*(1.0+.7*((t*2)%1)),y0+4.6+.6*((t*2)%1),1.2),"7DD3FC") for q in(-1,1)]; [tinn(sc,T(X+1.9+1.1*(i%2),y0+.05,.6),.95,CC[i%5]) for i in range(2)]
    else:
        n=t>off-.35
        if not n: dave(sc,m,"sad",dict(SIT,la=(2.4+.4*sin(t*18),.1,.8),ra=(2.4-.4*sin(t*18),.1,.8)))
        else: h=k.person(sc,m,"F1C39B","happy",0,dict(SIT,la=(2.6,.5,.3),ra=(2.6,.5,.3)),hair="5B2A12",legs="F1C39B"); board(sc,T(X-.5,y0+1.35,2.2)@S(P(t,off-.35))@RZ(.03*sin(t*6)),("CENSORED",),"14161F",5.4,2.9)
        n and [sc.bx(1.5,1.4,.2,T(X+2.6-.3*i,y0+3.6+.6*i+.2*sin(t*3+i),.6)@RZ(t*3+i*2),("F07A1A","2C3550")[i],.1) for i in range(2)]; [sc.sp(.12,.2,.12,T(X-1.2+q*(1.0+.7*((t*1.6)%1)),y0+4.6-.8*((t*1.6)%1),1.3),"7DD3FC") for q in(-1,1)]
        pb_(sc,t,b("i")+.05,X,11.0,.2,("TOO HOT!",) if not n else ("MUCH BETTER",),"DC2626" if not n else "16A34A",7.4,1.8)
def airport(sc,t):
    X=A
    if abs(CAM(t)[3]-X)<14:
        fly=b("f")-.4<t<b("g") or t>b("t")-.4; sc.bx(50,.12,30,T(X,.0,-4),"6B7280",0); [sc.bx(3,.04,.4,T(X-16+5*i-(t*14%5 if fly else 0),.09,3),"FFFFFF",0) for i in range(8)]; sc.bx(4,9,4,T(X-7.5,4.5,-15),"E5E7EB",.08); sc.bx(5.6,2.6,5.2,T(X-7.5,10,-15),"38BDF8",.15); sc.bx(6,.5,5.6,T(X-7.5,11.6,-15),"DC2626",.1)
        if not fly:
            aero(sc,T(X+.3,3.4,-3)@S(.95)); g=E_(t,b("d")-.2,fog+.4); [sc.sp(3.2+1.6*H(i),1.3+.6*H(i+2),1.8,T(X-13+26*H(i+4)+1.2*sin(t*.8+i)+9*(1-g)*(1 if H(i+4)>.5 else -1),(1.0+7.5*H(i+6)),(-6 if i%3 else 1.0)-2*H(i)),"DDE3EA") for i in range(17) if not(i%3==0 and H(i+6)>.35)]
            pb_(sc,t,fog-.1,X,13.2,-1,("FOG!",),"4B5563",5.6,1.9,stu-.1); pb_(sc,t,stu-.1,X,13.2,-1,("DELAYED",) if t<day-.2 else ("1 DAY LATE",),"DC2626",8.4,2.1); clock(sc,T(X+3.4,9.7,1.0),t,(t*1.4)%1,1.35) if t>stu else None
        else:
            late=t>b("t")-.4; u=(t-tak+.25) if not late else (t-b("t")); y=3.2+7.0*E_(t,tak-.35,tak+.9) if not late else 9.4+.3*sin(t*3); aero(sc,T(X-3+4.5*u if not late else X-1+.9*u,y,-3)@RZ(.3*E_(t,tak-.4,tak+.2) if not late else .06*sin(t*2)))
            late and pb_(sc,t,nin-.15,X,14.8,0,("1964",),"DC2626",6.0,2.2); late and pb_(sc,t,b("t")+.05,X,5.0,1,("LONDON TO AUSTRALIA",),"1E3A8A",10.0,2.0)
    X=A+27
    if abs(CAM(t)[3]-X)<14:
        sc.bx(26,20,.4,T(X,10,-14),"F97316",0); sc.bx(26,.14,26,T(X,.0,-2),"E0A458",0); sc.sp(2.7,2.7,1.0,T(X+2.6,13.2,-10),"FFE34A",emis=1.6); [sc.bx(.35,1.5,.2,T(X+2.6,13.2,-9.8)@RZ(a+t*.7)@T(0,3.9,0),"FFE34A",.04,emis=1.2) for a in np.arange(0,2*pi,pi/6)]; [palm(sc,X+x,-7,h_) for x,h_ in((-6.4,7.),(6.6,6.))]
        s=E_(t,b("h")+.1,ind+.35); m=T(X,.0,1.2); pbox(sc,m@T(.05*sin(t*30)*(t>boi),0,0)@S(1.15)); r=hou-.6; [sc.bx(.16,1.2,.1,T(X-2+2*i+.25*sin(t*5+i),4.7+((t*1.1+i*.33)%1)*1.6,1.2)@RZ(.3*sin(t*6+i)),"DC2626",.03) for i in range(3)]
        for i in range(2): u=max(0,t-b("h")-.15); civ(sc,(2,4)[i],T(X+(-3.6-3.8*u if i==0 else 3.6+3.8*u),.2*abs(sin(t*10+i)),2.0)@RY(-1.3 if i==0 else 1.3),"happy",walk(t*10+i))
        t>hou-.5 and clock(sc,T(X-2.7,8.9,-.4),t,(t*1.6)%1,1.3); pb_(sc,t,ind-.1,X-.0,10.6,-3,("INDIA",),"16A34A",6.0,1.9,hou-.55); pb_(sc,t,hou-.35,X+1.8,8.9,-.4,("HOURS!",),"DC2626",5.0,1.9)
def hold(sc,t):
    X=H_; sc.bx(24,18,.4,T(X,9,-7),"94A3B8",0); [sc.bx(.6,18,.5,T(X-9+4.5*i,9,-6.7),"64748B",.05) for i in range(5)]; sc.bx(24,.2,16,T(X,0,-1),"475569",0); wob=.05*sin(t*8); [pbox(sc,T(X+x,y,-4.2)@S(.8),None) for x,y in((-5.0,0),(5.0,0),(-4.9,2.9),(5.0,2.9))]; [sc.cy(1.0,.3,T(X+x,11.6,-6.6)@RX(pi/2),"BFE8FF",n=24,emis=.5) for x in(-4.5,0,4.5)]
    pbox(sc,T(X,wob*.4,1.2),lid=False); up=E_(t,b("g")-.05,clo+.3); dn=E_(t,top-.15,top+.35); lid_(sc,T(X+4.4,1.5,1.6)@RZ(-1.25)) if dn<.05 else lid_(sc,T(X+4.4*(1-dn),3.35+2.5*dn*(1-dn),1.2)@RZ(-1.25*(1-dn)))
    wt=goe-.1<t<lea-.15; dn<.9 and dave(sc,T(X-.4,-2.2+3.4*up-3.3*dn,.9),"happy" if t>tin else "smirk",UP if t<goe-.1 else dict(la=(.9,-.3,.8),ra=(.9,-.3,.8)) if wt else dict(la=(.4,.1,.5),ra=(1.9,.2,.3)),nod=.0)
    ty=3.4 if t<lea or dn<.02 else 3.5; t>goe-.2 and tinn(sc,T(X+(.0 if wt else 1.6),(3.5 if not wt else 3.25)+(.0),2.0 if not dn>.9 else 1.2)@S(P(t,goe-.15)),1.0,"3FA9E8")
    pb_(sc,t,clo-.1,X,9.6,-1,("MID-FLIGHT!",),"2B6BF3",7.4,1.8,goe-.15); t>tin-.1 and bub(sc,t,tin-.1,X+1.3,9.1,.2,("AHHH...",),"2B6BF3",5.0,1.9,lea-.05); pb_(sc,t,lea-.02,X,9.6,-1,("FORGOT IT!",),"DC2626",6.2,1.8); top<t and [sc.bx(.14,.7,.1,T(X+1.6,4.3,2.0)@RZ(a)@T(0,1.4,0),"FFD23F",.02,emis=.9) for a in(-1.1,-.5,.1,.7)]
def quiz(sc,t):
    X=Q; room(sc,X,"1F2937","374151",20); h=k.person(sc,T(X,.1*abs(sin(t*6)),1.2)@RY(.4*sin(t*5)),"A98B5B","smirk",0,dict(la=(1.4,-.3,1.5),ra=(1.4,-.3,1.5)),legs="3A2E1C"); sc.bx(2.5,.6,1.3,h@T(0,-.85,0),"8F7445",.1); sc.cy(1.3,.12,h@T(0,.6,0),"3A2E1C",n=22); sc.cy(.75,.7,h@T(0,.95,0),"3A2E1C",.85,n=22); [sc.bx(.5,.32,.1,h@T(q*.3,.12,.7),"0B0B10",.06) for q in(-1,1)]; sc.cy(3.4,.05,T(X,.2,1.2),"FFF6C9",n=30,emis=.5); pb_(sc,t,j1-.1,X,9.9,-1.6,("SPY?",),"8B45E0",6.0,2.0)
    Y=Q+22; room(sc,Y,"2563EB","4B5563",20); [sc.bx(1.4,5,.3,T(Y-9+((3*i-t*16)%18),2.5,-6.6),"1E3A8A",.03) for i in range(6)]; h=k.person(sc,T(Y+1.8,.35*abs(sin(t*15)),1.6)@RY(1.0),"F3F4F6","shock",0,run(t*15),hair="5B2A12",legs="14161F"); [sc.bx(2.04,.26,1.04,h@T(0,-.95-.52*i,0),"14161F",.04) for i in range(4)]; k.person(sc,T(Y-2.3,.35*abs(sin(t*15+1)),.6)@RY(1.0),"1E3A8A","angry",1,run(t*15+1.5),hat="police",legs="111827"); pb_(sc,t,j2-.05,Y,9.9,-1.6,("ON THE RUN?",),"DC2626",7.8,2.0)
    Z=Q+44; room(sc,Z,"DB2777","6B4A2F",20); parcel(sc,T(Z,.25*abs(sin(t*9)),1.2)@RY(.2*sin(t*5)),"happy"); pb_(sc,t,par-.35,Z,9.9,-1.6,("A PARCEL?!",),"C2410C",7.4,2.0)
def parcel(sc,m,kind="happy",pose=None):
    h=dave(sc,m,kind,pose or dict(la=(1.6,1.0,.2),ra=(1.6,1.0,.2))); sc.bx(2.9,2.5,1.9,h@T(0,-1.75,0),"C99556",.06); sc.bx(.4,2.54,1.94,h@T(0,-1.75,0),"DC2626",.02); sc.bx(2.94,.4,1.94,h@T(0,-1.75,0),"DC2626",.02); sc.bx(1.1,.75,.05,h@T(.75,-1.05,.98),"FFFFFF",.01); plate(sc,h@T(.75,-1.05,1.02),1.0,.65,("POST",),"FFFFFF","14161F",.4,160);
    return h
def field_(sc,t):
    X=J_; sc.bx(50,.14,34,T(X,.0,-6),"3FA34D",0); sc.bx(50,.16,4.4,T(X,.02,2.2),"C2410C",0); [sc.bx(50,.18,.12,T(X,.03,z),"FFFFFF",0) for z in(.1,1.5,2.9,4.3)]
    for r in range(4): sc.bx(30,1.5,1.6,T(X,1.0+1.5*r,-11-1.6*r),("CBD5E1","94A3B8")[r%2],.03); [sc.bx(.9,1.1,.8,T(X-12+1.6*i+.5*(r%2),2.2+1.5*r+.25*abs(sin(t*7+i+r))*(t<did),-11-1.6*r),CC[(i*2+r)%5],.12) for i in range(16)]
    jv=lambda m:(sc.cy(.09,6.4,m@RZ(-pi/2),"FFD23F",n=8,emis=.2),sc.cy(.1,.8,m@T(3.5,0,0)@RZ(-pi/2),"9AA2B2",.05,n=8),sc.cy(.13,.9,m@RZ(-pi/2),"DC2626",n=8))
    if t<b("m")-.15:
        c=jav+.25; u=t-c; u2=t-(oly-.55); wi=t<c or b("l")-.2<t<oly-.55
        dave(sc,T(X-2.3+.5*sin(t*4)*wi,.15*abs(sin(t*11))*wi,1.8)@RY(.7),"smirk" if wi else "happy",dict(la=(1.6,.3,.1),ra=(2.75,.2,.7)) if wi else dict(la=(.4,.1,.5),ra=(1.5,.0,.1)))
        if wi: jv(T(X-2.6+.5*sin(t*4),6.3,2.1)@RZ(.35))
        else: v=u if t<b("l")-.2 else u2; jv(T(X-1+15*v,6.4+6*v-9*v*v,1.0)@RZ(.4-1.0*v))
        pb_(sc,t,nop,X,11.6,-2,("NOPE.",),"DC2626",6.0,2.0,jav-.05); pb_(sc,t,jav,X,11.6,-2,("JAVELIN MAN",),"2B6BF3",8.4,2.0,b("l")-.1); pb_(sc,t,eng-.2,X,13.6,-3,("ENGLAND",),"1E3A8A",7.4,2.1,oly-.35); pb_(sc,t,oly-.3,X,12.8,-3,("OLYMPICS?",),"16A34A",8.2,2.1)
    else:
        z=t>mon-.25; dave(sc,T(X-.3,0,1.8),"sad",dict(la=(.4,.1,.4),ra=(.4,.1,.4)) if not z else dict(la=(1.5,.35,.4),ra=(1.5,.35,.4))); pb_(sc,t,did-.05,X,10.6,-1.6,("NOT PICKED",),"DC2626",7.8,2.0,mon-.2); pb_(sc,t,mon-.15,X,9.8,-1.6,("NO MONEY",),"DC2626",7.2,2.0)
        if z: m=T(X-.3,2.7,3.2)@S(P(t,mon-.2)); [sc.bx(1.3,1.5,.2,m@T(q*.7,0,0)@RY(-q*.5),"7C4A21",.06) for q in(-1,1)]; [sc.sp(.1,.08,.1,T(X-.3+1.3*sin(t*4+i*2),4.0+.8*((t*.8+i/3)%1)+.2*sin(t*5),3.4),"FDE68A") for i in range(3)]
def cake(sc,m,t,s=1.): m=m@S(s); sc.cy(1.5,1.1,m@T(0,.55,0),"F9A8D4",n=26); sc.cy(1.55,.3,m@T(0,1.15,0),"FFFFFF",n=26); [ (sc.cy(.09,.8,m@T(.75*math.cos(a),1.7,.75*sin(a)),CC[i],n=8),sc.sp(.13,.22+.05*sin(t*14+i),.13,m@T(.75*math.cos(a),2.3,.75*sin(a)),"FFB020",emis=2)) for i,a in enumerate((0.4,2.0,3.7))]
def girl(sc,m,kind="happy",pose=None): m=m@S(.66); h=k.person(sc,m,"F472B6",kind,0,pose,hair="5B2A12",legs="7C3AED"); [sc.sp(.42,.42,.42,h@T(q*.95,.45,-.1),"5B2A12") for q in(-1,1)]; [sc.sp(.2,.2,.2,h@T(q*.75,.45,.1),"FFD23F") for q in(-1,1)]; sc.cy(.5,1.1,h@T(0,1.2,0),"2B6BF3",.05,n=16); return h
def home(sc,t):
    X=Hm
    if abs(CAM(t)[3]-X)<13:
        room(sc,X,"0EA5A4","B9824A",24); [sc.bx(.95,1.1,.08,T(X-5.2+1.3*i,12.0+.05*(i-4)**2+.08*sin(t*4+i),-6.6)@RZ(pi/4),CC[i%5],.02) for i in range(9)]; [ (sc.sp(.8,.95,.8,T(X+x,9.3+.25*sin(t*2+i),-5),CC[i]),sc.bx(.05,3,.05,T(X+x,7.2,-5),"FFFFFF",0)) for i,x in enumerate((-4.0,4.0))]; late=t>b("u")-.5
        sc.bx(4.4,2.2,2.4,T(X+(0 if not late else 0),1.1,-.8),"FFFFFF",.08); cake(sc,T(X,2.2,-.8),t,1.1); k.person(sc,T(X+3.0,0,-.6)@RY(-.4),"F59E0B","happy" if late else "sad",0,CHEER(t) if late else None,hat="bun",hair="7A3E1D")
        if not late: girl(sc,T(X-2.4,.25*abs(sin(t*8)),1.4)@RY(.3),"happy",CHEER(t)); pb_(sc,t,bir-.35,X,10.0,-3,("BIRTHDAY SOON!",),"DB2777",8.0,1.9)
        else: q=E_(t,b("u")-.1,hom+.3); suitd(sc,T(X-8+4.8*q,.3*abs(sin(t*12)),1.4)@RY(1.1-.5*q),"happy",run(t*13) if q<.98 else dict(la=(1.5,.4,.3),ra=(1.5,.4,.3))); girl(sc,T(X+.3,.45*abs(sin(t*9)),2.0)@RY(-.5),"happy",CHEER(t)); pb_(sc,t,hom-.05,X,10.0,-3,("JUST IN TIME!",),"16A34A",8.0,1.9); conf(sc,t,bd2-.1,X,0)
    X=Hm+24
    if abs(CAM(t)[3]-X)<13:
        sc.bx(24,22,.5,T(X,11,-8),"1E1B4B",0); sc.bx(24,.2,16,T(X,0,-1),"312E81",0); [sc.sp(.13,.13,.1,T(X-9+18*H(i),5+13*H(i+3),-7.6),"FFFFFF",emis=2) for i in range(30)]
        g=T(X,8.2,-3.6)@RZ(.2); sc.sp(3.4,3.4,3.0,g,"2563EB",hi=True); [sc.sp(r_,h_,.5,g@RY(a)@RX(-p_)@T(0,0,2.75),"3FA34D") for a,p_,r_,h_ in((-.6,.7,.9,.7),(.0,.5,1.0,.8),(.35,.0,.8,1.0),(.8,-.55,.9,.6),(-.7,-.3,.6,.9))]
        for q_,ls,c in((-1,"DAD","C2410C"),(1,"BIRTHDAY","DB2777")): board(sc,T(X+q_*2.5,11.9 if q_<0 else 4.95,.2)@S(P(t,oth+.05+.2*(q_>0))),(ls,),c,3.0 if q_<0 else 4.4,1.3)
        u=np.linspace(0,1,14); [sc.sp(.13,.13,.13,T(X-2.4+(4.9+1.6*sin(pi*v))*v+.0,10.9-5.0*v+.0,.3+1.2*sin(pi*v)),"FFFFFF",emis=1.) for v in u if v<(t-oth)*1.3]
def desk(sc,t):
    X=D; room(sc,X,"0284C7","64748B",24); pr=t>b("p")-.12; sc.bx(9.0,3.0,2.0,T(X,1.5,.0),"FFFFFF" if not pr else "FBBF24",.08); sc.bx(9.4,.3,2.4,T(X,3.1,.0),"1E3A8A",.05); k.person(sc,T(X+2.2,.9,-2.0),"DC2626" if not pr else "92400E","flat" if t<pay else "happy",2,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not pr else dict(la=(1.3,.1,.4),ra=(1.3,.1,.4)),hat="cap")
    dave(sc,T(X-2.6,0,2.2)@RY(.5+.0),"sad" if not pr else "smirk",dict(la=(1.5,.3,.3),ra=(1.5,.3,.3)) if not pr else dict(la=(1.2,-.4,1.3),ra=(2.05,-.35,1.45)))
    if not pr: aero(sc,T(X,12.9,-4)@S(.55)); pb_(sc,t,cnt-.1,X,9.7,-3,("PLANE TICKET",),"14161F",7.6,1.8); t>tkt_-.2 and [sc.bx(7.4,.55,.3,T(X,9.7,-2.4)@S(P(t,tkt_-.15))@RZ(a),"DC2626",.04) for a in(-.22,.22)]
    else: pbox(sc,T(X+1.0,3.25,.0)@S(.5),None); pb_(sc,t,prc-.3,X,12.6,-3,("PARCELS",),"C2410C",6.6,1.8); pb_(sc,t,pay-.1,X,10.3,-3,("PAY WHEN IT","ARRIVES"),"16A34A",7.4,2.6)
def work(sc,t):
    X=Wk; room(sc,X,"B45309","5B3A1E",22); sc.bx(9,5,.2,T(X,9.6,-7.0),"8A5A33",.03); [(sc.bx(.25,2.2,.2,T(X-3.4+2.2*i,9.4,-6.8),"D7DCE3",.03),sc.bx(1.1,.5,.3,T(X-3.4+2.2*i,10.5,-6.8),"4B5563",.05)) for i in range(4)]; v=t>bec-.2
    if not v:
        q=E_(t,b("q")-.1,bec-.5); n=int(1+5*q); m=T(X+1.2,0,.4); [sc.bx(5.0,.52,2.6,m@T(0,.3+.58*i,0),("C99556","B98246")[i%2],.04) for i in range(n)]; [sc.bx(.35,3.6*q+.3,2.7,m@T(x,(3.6*q+.3)/2,0),"8A5A33",.03) for x in(-2.4,2.4)]
        mate(sc,T(X-2.8,0,1.4)@RY(.8),"happy",dict(la=(1.2,.1,.4),ra=(1.7+.8*sin(t*18),.0,.3),iry=lambda q_:(sc.cy(.13,1.5,q_@T(0,-.2,.2)@RX(1.4),"8A5A33",n=8),sc.bx(.5,1.1,.5,q_@T(0,-.1,.95),"6B7280",.05)))); puff(sc,t,bld+int(max(0,t-bld)/.35)*.35,(X-1.0,3.2,1.4),7,"FFD23F",5,.35,.25); pb_(sc,t,bld-.1,X,12.9,-3,("BUILD A BOX",),"2B6BF3",7.6,1.8)
    else: parcel(sc,T(X-.9,.25*abs(sin(t*9)),1.4),"happy"); mate(sc,T(X+3.0,0,.4)@RY(-.4),"happy",dict(la=(.4,.1,.5),ra=(2.9,.1,.1))); pb_(sc,t,bec-.1,X,9.6,-2,("ONE PARCEL",),"C2410C",7.4,1.9)
def perth(sc,t):
    X=P_
    if abs(CAM(t)[3]-X)<14:
        sc.bx(40,.14,26,T(X,.0,-3),"E0A050",0); sc.bx(20,11,5,T(X,5.5,-9),"C2562B",.05); [sc.bx(.12,10.8,.1,T(X-9.6+1.2*i,5.5,-6.45),"A8451F",0) for i in range(17)]; sc.bx(20.6,.7,5.8,T(X,11.2,-9),"F3F4F6",.06); sc.bx(7,7.4,.2,T(X+.4,3.7,-6.4),"3B1D10",.03); sa=W("r","he",1)-.15; o=E_(t,sa,sa+.35)
        [pbox(sc,T(X+x,0,-4.6)@S(.75),None) for x in(-5.6,5.6)]; pbox(sc,T(X+1.4,8*(1-min(1,E_(t,lnd-.5,lnd+.05)))*(t<lnd+.1),-.2)@RZ(.0),lid=o<.1); puff(sc,t,lnd+.05,(X+1.4,.5,1.4),16,"E8C98A",7); o>.1 and lid_(sc,T(X+5.2,1.5,.6)@RZ(-1.25))
        if t>sa+.05: 
            s=t>sut-.15; g=t>snk-.35; u=max(0,t-snk+.3); xx=X-1.4-1.3*u if g else X-1.4; (suitd if s else dave)(sc,T(xx,.12*abs(sin(t*7))*g,2.2)@RY(-.7 if g else .1),"smirk",dict(walk(t*8,.8),la=(1.5,-.2,1.6),ra=(1.5,-.2,1.6)) if g else dict(la=(1.2,.3,1.4),ra=(1.2,.3,1.4))); puff(sc,t,sut-.15,(xx,3,2.6),14,"FFFFFF",7)
        pb_(sc,t,two-.25,X,13.0,-3,("2 DAYS LATER...",),"14161F",8.6,1.9,lnd-.15); pb_(sc,t,lnd-.1,X,13.0,-3,("AUSTRALIA!",),"16A34A",8.4,2.1,sut-.25); pb_(sc,t,sut-.2,X,11.2,-2.4,("NOTHING TO SEE",),"8B45E0",8.0,1.8) 
    X=P_+27
    if abs(CAM(t)[3]-X)<13:
        room(sc,X,"9F1239","5B3A1E",22); m=T(X,8.2,-2.4)@RZ(.03*sin(t*4))@S(P(t,b("s")+.02)); sc.bx(6.4,6.4,.16,m,"FFFDF5",.04); plate(sc,m@T(0,2.3,.1),5.4,1.3,("THE BILL",),"FFFDF5","14161F",.4); plate(sc,m@T(0,.7,.1),5.4,1.0,("1 x MAN",),"FFFDF5","4B5563",.4); [sc.bx(5.0,.1,.04,m@T(0,1.45-1.5*i,.1),"9AA2B2",0) for i in range(2)]; plate(sc,m@T(0,-.75,.1),5.4,1.0,("LONDON - PERTH",),"FFFDF5","4B5563",.4)
        if t>nev-.15: s=m@T(0,-1.9,.3)@RZ(.12)@S(P(t,nev-.1)); sc.bx(5.8,1.7,.12,s,"DC2626",.05); plate(sc,s@T(0,0,.08),5.4,1.4,("NEVER PAID",),"DC2626","FFFFFF",.6)
        k.person(sc,T(X+2.9,0,1.4)@RY(-.4),"1E3A8A","flat" if t<nev-.1 else "angry",1,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<nev else UP,hat="police",legs="111827"); suitd(sc,T(X-2.8,0,1.6)@RY(.3),"smirk" if t<nev else "happy",dict(la=(.9,1.0,1.1),ra=(.9,1.0,1.1)))
def friend(sc,t):
    X=N_
    if abs(CAM(t)[3]-X)<13:
        room(sc,X,"4338CA","8A5A33",22); w_=t>b("w")-.12; sc.bx(4.0,.3,2.2,T(X+2.4,2.6,.8),"8A5A33",.06); [sc.bx(.3,2.5,.3,T(X+2.4+q*1.7,1.25,.8),"6B3E1F",.03) for q in(-1,1)]; ph=T(X+2.4,2.8,.9); sc.bx(1.7,.9,1.2,ph@T(0,.45,0),"DC2626",.2,spec=.8); sc.cy(.4,.12,ph@T(0,.6,.62)@RX(pi/2),"FFFFFF",n=16); w_ or sc.bx(2.1,.4,.5,ph@T(0,1.15,0),"DC2626",.15)
        if not w_:
            clock(sc,T(X+2.6,8.8,-6.6),t,(t*.9)%1,1.7); mate(sc,T(X-1.7,0,1.2)@RY(.4),"flat" if t<nv2 else "sad",HMP(t)); pb_(sc,t,fgt-.1,X-1.9,8.9,-1.0,("OOPS",),"DC2626",4.4,1.7,nv2-.1)
            if t>nv2-.1: bub(sc,t,nv2-.05,X-.9,9.2,-.6,("IS HE...","ALIVE?"),"DC2626",5.6,2.8)
        else: mate(sc,T(X-1.4+.08*sin(t*45),.2*abs(sin(t*13)),1.4)@RY(.4),"shock",dict(la=(2.6,.1,1.6),ra=(2.3,-.1,1.7),iry=lambda q:sc.bx(.45,1.8,.45,q@T(0,-.2,.2),"DC2626",.15))); bub(sc,t,pan-.15,X-.6,9.2,-.6,("HELP!!!",),"DC2626",6.0,2.2,nws-.15); pb_(sc,t,nws-.15,X,9.6,-1,("HELLO, NEWSPAPER?",),"14161F",8.8,1.8)
    X=N_+24
    if abs(CAM(t)[3]-X)<13:
        sc.bx(24,22,.5,T(X,11,-8),"0EA5E9",0); sc.bx(24,.2,16,T(X,0,-1),"475569",0); g=P(t,kno-.4); m=T(X,9.8,-2.6)@RZ(-6*(1-min(1,g))+.03*sin(t*4))@S(g); sc.bx(8.2,6.8,.2,m,"F6F1E1",.04); plate(sc,m@T(0,2.6,.12),7.4,1.2,("THE NEWS",),"F6F1E1","14161F",.4); plate(sc,m@T(0,1.0,.12),7.6,1.7,("MAN POSTS HIMSELF!",),"DC2626","FFFFFF",.7); pbox(sc,m@T(-1.7,-2.6,.1)@S(.62,.75,.1),None); [sc.bx(3.0-.5*(i%2),.22,.05,m@T(2.2,-.6-.5*i,.12),"9AA2B2",.01) for i in range(5)]
        [civ(sc,i,T(X-3.6+2.4*i,.35*abs(sin(t*9+i)),1.6-.8*(i%2)),"happy" if i%2 else "shock",CHEER(t,i)) for i in range(4)]; conf(sc,t,kno,X,0,30)
HMP=lambda t:dict(la=(1.2,-.5,1.4),ra=(2.05+.08*sin(t*6),-.35,1.45))
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,330,L=1500,road=False); clouds(sc,t,cx,40) if cx<300 else [stage.cloud(sc,cx-40+18*i+t*.7,34+6*H(i),-74,1.8) for i in range(5)]
    for x,f,r in((O+12,yard,26),(I,inside,13),(A+13,airport,30),(H_,hold,12),(Q+22,quiz,34),(J_,field_,20),(Hm+12,home,24),(D,desk,12),(Wk,work,11),(P_+13,perth,28),(N_+12,friend,24)):
        if abs(x-cx)<10+r: f(sc,t)
    sh=(0,0,0)
    for q in(pos+.15,nop,lnd+.05,nev,six): sh=add(sh,shake(t,q,.2,.3))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("squeak",.15),("steps",.5),("pop",box),("boom",pos+.15),("ding",aus-.1),("whoosh",b("b")),("pop",fiv-.1),("squeak",six-.3),("boom",six),("whoosh",b("c")),("click",tor),("pops",tns-.05),("ding",sui),("whoosh",b("d")),("whoosh",fog-.2),("horn",fog+.2),("sad",stu),("bell",day-.2),("whoosh",b("e")),("sad",sti),("whoosh",b("f")),("machine",b("f")+.1),("up",tak-.1),("whoosh",wee-.25),("squeak",wee),("squeak",wee+.3),("whoosh",b("g")),("pop",clo),("ding",tin),("squeak",tin+.2),("whoosh",lea-.1),("click",top),("boom",top+.3),("whoosh",b("h")),("ding",ind),("steps",ind),("down",boi),("bell",hou-.2),("whoosh",b("i")),("squeak",b("i")+.4),("pop",off-.3),("cheer",off),("whoosh",j1-.35),("pop",j1),("whoosh",j2-.1),("steps",j2),("horn",j2+.1),("whoosh",j3-.1),("squeak",par-.2),("whoosh",b("k")-.3),("boom",nop),("whoosh",jav+.2),("cheer",jav+.3),("whoosh",b("l")),("ding",eng),("whoosh",oly-.5),("crowd",oly-.2),("whoosh",b("m")),("sad",did),("down",mon),("whoosh",b("n")),("cheer",bir-.2),("whoosh",oth-.1),("ding",oth+.4),("whoosh",b("o")),("pop",cnt),("horn",tkt_),("whoosh",b("p")),("pop",prc),("coins",pay),("ding",pay+.3),("whoosh",b("q")),("click",bld),("click",bld+.35),("click",bld+.7),("pop",bec),("ding",bec+.1),("whoosh",b("r")),("boom",lnd+.05),("ding",lnd+.2),("pop",sut-.1),("steps",snk-.2),("squeak",snk),("whoosh",b("s")),("pop",bil),("boom",nev),("whoosh",b("t")),("machine",b("t")),("ding",nin),("whoosh",b("u")),("steps",b("u")),("cheer",hom+.3),("ding",bd2),("whoosh",b("v")),("sad",fgt),("bell",nv2),("pop",nv2),("whoosh",b("w")),("squeak",pan-.1),("ding",nws),("whoosh",kno-.45),("crowd",kno),("cheer",kno+.1),("whoosh",b("x")),("boom",wor),("pops",wd-.3),("squeak",wd)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
