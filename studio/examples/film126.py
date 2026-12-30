import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Of,F,M_,E,Sh,Nw,Cc=0.,60.,120.,180.,240.,300.,360.,420.
sta=W("a","staircase"); prk=W("a","park"); np_=W("b","not"); wrk=W("b","work"); sev=W("b","seventy"); hom=W("c","homeless"); brk=W("c","breakfast"); csh=W("c","cash"); hrs=W("d","hours"); fin=W("d","finished"); eig=W("d","eight")
hap=W("e","not"); off=W("f","officer"); aga=W("f","against"); wra=W("g","wrap"); tap=W("g","tape"); cri=W("g","crime"); nop=W("h","nope"); fig=W("i","fighting"); cit=W("i","city"); ei2=W("i","eight"); ste=W("j","steep"); fal=W("j","falling")
wri=W("k","wrist"); hld=W("k","hold"); rop=W("k","rope"); pri=W("l","price"); six=W("m","sixty"); may=W("m","maybe"); hun=W("m","hundred"); fr_=W("n","for"); thk=W("n","thought"); esc=W("n","escalator"); shp=W("o","shop"); wod=W("o","wood"); cst=W("o","cost"); fiv=W("o","five")
nws=W("p","news"); myr=W("p","mayor"); crz=W("p","crazy"); mor=W("q","morning"); tur=W("q","turn"); rip=W("q","rip"); lst=W("r","lost"); no2=W("r","nope"); wk_=W("s","week"); bra=W("s","brand"); con=W("s","concrete"); hnd=W("s","handrail"); pr2=W("t","price"); nt6=W("t","not"); ten=W("t","ten")
tor=W("u","toronto"); t17=W("u","twenty"); fan_=W("v","fantastic"); min_=W("w","mine"); bet=W("w","better")
CAM=autocam([(0,A-1.6,19,5.7,1.6,1.0),(prk-.45,A,26,7.6,2.2),(b("b")-.1,A-1.2,19.5,6.0),(wrk-.3,A-1.2,17.5,5.7),(sev-.35,A-1.4,12.8,5.6),(b("c")-.1,A-3.2,19,5.8),(brk-.3,A-3.2,15.5,5.2),(b("d")-.1,A,22,6.8),(fin-.25,A,24,7.2),(eig-.1,A+.2,20,6.4),
(b("e")-.1,Of,19.5,6.0),(hap-.1,Of,16,5.6),(b("f")-.1,A-3.4,19,5.8),(W("f","these")-.1,A-2.6,20.5,6.2),(b("g")-.1,A-1.3,22.5,6.6),(cri-.3,A-1.5,20.5,6.4),(b("h")-.1,A,23,7.2),(nop-.2,A,21,7.0),(b("i")-.1,A,28,8.2),(ei2-.3,A,24.5,7.4),
(b("j")-.1,F,23,7.0),(W("j","and")-.1,F-.4,21,6.4),(b("k")-.1,F-3.2,15.5,5.3),(W("k","the")-.1,F,22,6.8),(rop-.45,F+.6,18,6.6),(b("l")-.1,M_,19,6.0),(b("m")-.1,M_,22,5.9),(may-.1,M_,24.5,6.5),(b("n")-.1,E,20,6.4),(thk-.1,E,23.5,7.4),
(b("o")-.1,Sh,19.5,6.0),(W("o","and",1)-.1,Sh,17.5,5.9),(b("p")-.1,Nw,21,6.8),(W("p","even")-.1,Nw+.2,18.5,6.2),(b("q")-.1,A-.6,25.5,7.4),(W("q","and")-.1,A,20.5,6.4),(b("r")-.1,A-3.0,18.5,5.7),(no2-.3,A-3.0,15.5,5.4),
(b("s")-.1,Cc,25.5,7.6),(con-.3,Cc,22,6.8),(W("s","with")-.1,Cc,22.5,7.0),(b("t")-.1,M_,20.5,5.6),(ten-.35,M_,19,5.4),(b("u")-.1,Cc,25,8.0),(b("v")-.1,Cc-2.8,20,6.0),(fan_-.4,Cc-2.8,17.5,5.0),(b("w")-.1,Cc-2.8,16.5,5.0)],END)
SL=math.atan(4.4/8); yh=lambda dx:4.4*cl((dx+4)/8)
def gl_(sc,h): [sc.cy(.29,.06,h@T(q*.3,.12,.7)@RX(pi/2),"14161F",n=18) or sc.cy(.22,.08,h@T(q*.3,.12,.7)@RX(pi/2),"DFF3FF",n=18) for q in(-1,1) if 0]
def old(sc,m,kind="smirk",pose=None,**q):
    h=k.person(sc,m,"F07A1A",kind,0,pose,hat="cap",hair="F3F4F6",**q); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("DAVE",),300,120,"FFFFFF","14161F"),.3); [sc.bx(.5,.16,.14,h@T(s*.24,-.2,.7)@RZ(-s*.28),"FFFFFF",.05) for s in(-1,1)]; return h
def helper(sc,m,kind="happy",pose=None): h=k.person(sc,m,"4D7C0F",kind,1,pose,hair="3A2418",legs="57534E"); sc.bx(1.44,.55,1.44,h@T(0,.6,0),"B45309",.16); sc.sp(.2,.2,.2,h@T(0,.98,0),"FDE68A"); sc.bx(1.1,.4,.3,h@T(0,-.55,.58),"3A2418",.1); return h
def suit(sc,i,m,kind="angry",pose=None): h=k.person(sc,m,("1E293B","1E3A8A","374151")[i%3],kind,(0,3,1)[i%3],pose,hair=("111111","8A8F99","5B2A12")[i%3],legs="1E293B"); t0=h@T(0,-.66,0); sc.bx(.6,1.1,.06,t0@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.2,.95,.08,t0@T(0,-.55,.55),"DC2626",.02); return h
def cop(sc,m,kind="angry",pose=None): return k.person(sc,m,"2563A8",kind,3,pose,hat="police",legs="16244F")
def ham(q): return None
HAM=lambda sc,t:(lambda q:(sc.cy(.12,1.7,q@T(0,-.2,.3)@RX(1.4),"8A5A33",n=8),sc.bx(.5,1.15,.5,q@T(0,-.1,1.15),"6B7280",.05,spec=1)))
def plank(sc,m,L=4.6): sc.bx(L,.18,.95,m,"D9A05B",.03); sc.bx(L-.2,.02,.06,m@T(0,.1,.15),"B07A45",0)
def hillp(sc,X,g="5DB846",g2="4FA33A",stones=False,aut=False):
    m=T(X,2.2,-4.9)@RZ(SL)@T(0,-3,0); sc.bx(9.13,6,18.4,m,g,.02,spec=0); sc.bx(40,8,18.4,T(X+24,.4,-4.9),g,.02,spec=0); sc.bx(9.3,6,.12,m@T(.1,-.45,9.24),"9A6B3F",0,spec=0); sc.bx(40,8,.12,T(X+24.02,-.05,4.36),"9A6B3F",0,spec=0); [sc.sp(.3,.22,.1,T(X+x,y,4.42),"7C5330") for x,y in((-1.5,.4),(.6,1.5),(2.4,1.2),(2.8,2.8),(5.4,3.0),(6.6,1.4),(1.6,.5),(4.6,1.0))]
    [sc.sp(rx,h_,8,T(X+x,-1,z),c,spec=0) for x,z,rx,h_,c in((-20,-34,18,12,"4E9E3B"),(2,-42,24,16,"5BAF45"),(28,-36,20,17,"4E9E3B"))]; [house2(sc,X+x,-24,i) for i,x in enumerate((-13,-4.5,4,12.5))]
    [stage.tree(sc,X-7.5-6*i,-7-2*(i%2),1.15,i) for i in range(4)]
    for i,x in enumerate((5.6,11,17,23)):
        z=-7.5-2*(i%2); s=1.0; c=("EA8A2F","D9541E","F2B632")[i%3] if aut else ("3FA34D","2F8F46","55B848")[i%3]; sc.cy(.35,3,T(X+x,5.9,z),"7C5330",n=10); [sc.sp(1.7-.35*j,1.35,1.7-.35*j,T(X+x,7.9+1.25*j,z),c,spec=0) for j in range(3)]
    if stones: [sc.sp(.22+.25*H(i),.18+.12*H(i+3),.22+.2*H(i+5),T(X-3.8+7.6*H(i+1),yh(-3.8+7.6*H(i+1))+.03,-1+5*H(i+7)),("9AA2B2","7B8290","B8BEC9")[i%3]) for i in range(46)]; sc.bx(9.1,.1,4.2,T(X,2.2,1.6)@RZ(SL),"A98B6A",.02,spec=0)
def house2(sc,x,z,i): c=("DC6B2F","2B7FC4","C0427A","D9A21B")[i%4]; sc.bx(6.4,9.6,5,T(x,4.8,z),c,.08); sc.bx(4.6,4.6,4.9,T(x,9.6,z)@RZ(pi/4),c,.02); [sc.bx(5.6,.45,5.8,T(x+q*2.0,11.4,z)@RZ(-q*.785),"6B2A1B",.04) for q in(-1,1)]; [sc.bx(1.5,1.7,.15,T(x+dx,y,z+2.55),"DFF3FF",.04,emis=.1) for dx,y in((1.4,3.4),(-1.5,7.0),(1.4,7.0),(-1.5,3.4))]
def wood(sc,X,n,t=0,boom_=0.,rail=1.):
    """n steps (float). boom_ >0 : seconds since torn out"""
    for i in range(int(min(8,n)+.999)):
        q=min(1,n-i); dy=(1-q)*3.5; o=T(0,0,0)
        if boom_>0:
            u=max(0,boom_-.05*(7-i)); o=T((-1)**i*3.2*u+1.5*u*sin(i*2),9*u-13*u*u,(2+3*H(i))*u)
        m=o@T(X-3.5+i,.55*(i+1)+dy,1.9)@RZ((3+4*H(i))*boom_*(-1)**i if boom_>0 else 0); sc.bx(1.12,.2,3.5,m,"D9A05B",.03); sc.bx(.16,.5,3.3,m@T(-.45,-.3,0),"B98246",.02)
    if n>=7.99 and rail>0:
        for z in(.2,3.6):
            o=T(0,0,0) if boom_<=0 else T(2*boom_*(-1 if z>1 else 1),8*boom_-13*boom_*boom_,3*boom_)@RZ(2.5*boom_)
            for x in(-3.6,-1.2,1.2,3.6): sc.bx(.26,2.5*rail,.26,o@T(X+x,yh(x)+.2+1.25*rail,z),"B07A45",.03)
            sc.bx(8.6,.26,.32,o@T(X,2.2+.2+2.5*rail,z)@RZ(SL),"C99556",.04)
def conc_(sc,X,n,rl):
    for i in range(12):
        q=cl(n-i)
        if q>.02: h=(4.4*(i+1)/12+.12)*q; sc.bx(8/12+.02,h,3.9,T(X-4+8*(i+.5)/12,h/2,1.9),("C9CED8","BFC5D0")[i%2],.03,spec=.3)
    if rl>.02:
        for z in(.2,3.6):
            for x in(-3.6,0,3.6): sc.cy(.1,2.4*rl,T(X+x,yh(x)+.3+1.2*rl,z),"8FA0B5",n=10,spec=2.)
            sc.cy(.14,8.9*rl,T(X-4.4*(1-rl),2.2+.3+2.4-2.4*(1-rl),z)@RZ(SL-pi/2),"DCE6F2",n=12,spec=2.5)
def egg(sc,m): sc.cy(1.15,.12,m,"FFFFFF",n=26,spec=.8); sc.sp(.72,.1,.6,m@T(-.1,.1,0),"FFFDF5"); sc.sp(.3,.24,.3,m@T(-.1,.14,0),"FFB703",spec=.9); [sc.bx(.95,.1,.24,m@T(.35,.12,.5*q)@RY(.3*q),"B3412B",.04) for q in(-1,1)]
def tapeb(sc,m,L,s=1.): sc.bx(L,.62,.05,m,"FFD400",.01,emis=.3); n=max(1,int(L/3.2)); [plate(sc,m@T(-L/2+L*(i+.5)/n,0,.04),2.9,.5,("DO NOT CROSS",),"FFD400","14161F",.6,110) for i in range(n)]
def tumb(sc,i,u,X,z,t):    # person rolling down the hill, u 0..1
    x=3.9-8.6*u; hop_=.9*abs(sin(u*11)); civ(sc,i,T(X+x,yh(x)+1.6+hop_,z)@RZ(7.5*u)@T(0,-2.5,0),"shock",dict(la=(2.6,.6,.2),ra=(2.6,.6,.2),ll=(.7,.5),rl=(-.4,.7)))
def upst(sc,i,u,X,z,t,**q):  # walk up stairs
    x=-7+14*u; civ(sc,i,T(X+x,yh(x)+.25*cl((x+4.5)*2)+.12*abs(sin(t*9+i)),z)@RY(1.15),"happy",walk(t*9+i,.7),**q)
def parkA(sc,t):
    X=A; hillp(sc,X); lk=t
    if t<b("b")-.12:
        n=5+1*E_(t,1.0,1.5); wood(sc,X,n,t,rail=0); x=.9+1.0*E_(t,1.5,1.9); old(sc,T(X-.4,yh(-.4)+.15,1.7)@RY(.95),"happy",dict(la=(1.3,.1,.4),ra=(1.75+.85*sin(t*17),.0,.3),iry=HAM(sc,t))); puff(sc,t,int(t/.37)*.37+.1,(X+1.4,4.2,2.4),7,"FFD23F",5,.35,.22)
        q=E_(t,.0,.5); helper(sc,T(X-7.4+3.2*q,.12*abs(sin(t*9)),2.6)@RY(1.1),"happy",dict(walk(t*8,.7),la=(2.9,.1,.1),ra=(2.9,.1,.1)) if t<.6 else dict(la=(2.9,.1,.1),ra=(2.9,.1,.1))); plank(sc,T(X-7.4+3.2*q,6.2+.1*sin(t*9),2.6)@RZ(.06*sin(t*8)),4.4)
        pb_(sc,t,prk-.3,X,14.0,-3,("JUST A PARK",),"16A34A",9.4,2.4)
    elif t<b("c")-.12:
        wood(sc,X,6,t,rail=0); old(sc,T(X-1.2,yh(-1.2)+.2,1.7)@RY(.15),"smirk" if t<sev-.2 else "happy",dict(la=(.4,.1,.5),ra=(1.7+.5*sin(t*13),.1,.4),iry=HAM(sc,t)) if t<sev-.2 else dict(la=(.5,.9,1.7),ra=(2.9,.1,.2),iry=HAM(sc,t)))
        pb_(sc,t,np_-.1,X-1.2,11.6,-2,("NOT HIS PARK",),"DC2626",8.2,2.0,wrk-.3); pb_(sc,t,wrk-.2,X-1.2,11.0,-2,("NOT HIS JOB",),"DC2626",7.8,2.0,sev-.25); pb_(sc,t,sev-.15,X-1.4,9.0,-.6,("73 YEARS OLD",),"8B45E0",5.6,1.4)
    elif t<b("d")-.12:
        wood(sc,X,7,t,rail=0); e=t>brk-.25; helper(sc,T(X-4.8,.0,2.6)@RY(.25),"happy",dict(la=(1.5,.1,.6),ra=(1.5+.7*abs(sin(t*9))*e,-.1,1.0),ily=(lambda q:egg(sc,T(X-4.9,3.15,4.2)@RX(.45))) if e else None) if e else dict(la=(2.9,.1,.1),ra=(2.9,.1,.1)))
        if not e: plank(sc,T(X-4.8,6.2+.08*sin(t*9),2.6)@RZ(.05*sin(t*7)),4.8)
        old(sc,T(X-1.6,yh(-1.6)+.1,2.2)@RY(-.5),"happy",dict(la=(.4,.1,.5),ra=(1.6,.0,.1),iry=(lambda q:bills(sc,q@T(0,-.2,.2)@S(1.3),3)) if t>csh-.2 else None)); pb_(sc,t,hom-.1,X-3.2,10.6,-2,("HIS HELPER",),"4D7C0F",7.0,1.9,brk-.25); pb_(sc,t,brk-.1,X-3.2,8.9,-1.4,("PAY: 1 BREAKFAST",),"C2410C",6.8,1.5,csh-.25); pb_(sc,t,csh-.15,X-3.2,8.9,-1.4,("AND SOME CASH",),"16A34A",6.6,1.5)
    elif t<b("e")+.3:
        n=7+1*E_(t,b("d"),b("d")+.4); f_=t>fin-.2; wood(sc,X,n,t,rail=P(t,fin-.3) if t>fin-.4 else 0)
        if not f_: clock(sc,T(X-.8,11.0,-2),t,(t*1.6)%1,2.0); old(sc,T(X+1.4,yh(1.4)+.2,1.7)@RY(.8),"flat",dict(la=(1.3,.1,.4),ra=(1.75+.85*sin(t*20),.0,.3),iry=HAM(sc,t))); helper(sc,T(X-4.9,0,2.6)@RY(.6),"flat",dict(la=(1.3,.1,.4),ra=(1.75+.8*sin(t*20+2),.0,.3)))
        else: old(sc,T(X-.4,yh(-.4)+.35,1.7),"happy",CHEER(t)); helper(sc,T(X-5.4,0,2.6)@RY(.3),"happy",CHEER(t,1)); conf(sc,t,fin,X,2)
        pb_(sc,t,hrs-.25,X-.6,14.4,-2.4,("14 HOURS LATER",),"2B6BF3",9.2,2.0,fin-.2); pb_(sc,t,fin-.1,X,14.6,-3,("FINISHED!",),"16A34A",8.6,2.4,eig-.1)
        if t>eig-.1: [plate(sc,T(X-3.5+i,.55*(i+1)+.75,3.2)@S(P(t,eig-.05+.07*i)),.75,.75,(str(i+1),),"DC2626","FFFFFF",.7,150) for i in range(8)]
    elif t<b("g")-.12:
        wood(sc,X,8); q=E_(t,b("f")-.1,off+.1); r=t>W("f","these")-.1; cop(sc,T(X-8.6+3.4*q,.1*abs(sin(t*9))*(q<1),2.8)@RY(.9 if q<1 else .25),"angry",walk(t*9,.7) if q<1 else dict(la=(.5,.1,1.9),ra=(2.0+.25*sin(t*14),-.1,.1) if r else (.5,.1,1.9))); old(sc,T(X-1.5,yh(-1.5)+.3,1.8)@RY(-.5),"flat" if not r else "shock",dict(la=(.4,.1,.5),ra=(.4,.1,.5)) if not r else dict(la=(.9,1.,1.),ra=(.9,1.,1.)))
        pb_(sc,t,aga-.2,X-2.6,12.0,-2,("AGAINST THE RULES",),"DC2626",9.0,2.0)
    elif t<b("h")-.12:
        wood(sc,X,8); ls=[(-3.9,3.6,-.5),(-.4,4.3,.55),(1.2,5.6,.1),(2.4,6.6,-.35)]
        for i,(x,y,r) in enumerate(ls): t0=wra-.15+.22*i; t>t0 and tapeb(sc,T(X+x*.55,y,3.95+.06*i)@RZ(r)@S(max(.05,E_(t,t0,t0+.25)),1,1),8.6)
        cop(sc,T(X-4.9,0,4.4)@RY(.5),"angry",dict(la=(1.5+.5*sin(t*14),.1,.3),ra=(1.5-.5*sin(t*14),.1,.3)) if t<cri-.2 else dict(la=(.5,.3,1.9),ra=(2.9,.1,.1))); old(sc,T(X+1.3,yh(1.3)+.3,1.6)@RY(-.3),"shock",dict(la=(2.3,-.2,1.6),ra=(2.3,-.2,1.6)))
        if t>cri-.3: u=(t*3)%1; [sc.sp(.5,.4,.5,T(X-4.9+q*.6,6.4,4.3),c,emis=2.5*(u<.5 if q<0 else u>=.5)) for q,c in((-1,"2B6BF3"),(1,"EF2B2B"))]
        pb_(sc,t,cri-.2,X-1.5,12.4,-2,("CRIME SCENE!",),"14161F",8.4,1.9)
    elif t<b("i")-.12:
        wood(sc,X,8); [tapeb(sc,T(X+x,y,4.0)@RZ(r+.1*sin(t*8+x)),L) for x,y,r,L in((-5.2,.9,-.15,3.2),(3.2,5.2,-.5,3.4))]
        for i in range(6): u=((t-b("h"))*.2+i/6+.03)%1; upst(sc,i,u,X,1.0+1.7*(i%2),t,hat="bun" if i%3==1 else None)
        u=((t-b("h"))*.2+.9)%1; x=-7+14*u; pup(sc,T(X+x,yh(x)+.35+.3*abs(sin(t*13)),3.0)@RY(1.2),t,.8)
        pb_(sc,t,W("h","stop")-.15,X,13.6,-3,("STOP USING THEM?",),"2B6BF3",9.8,2.0,nop-.12); pb_(sc,t,nop-.1,X,13.4,-3,("NOPE.",),"DC2626",8.0,2.8)
    elif t<b("j")+.3:
        wood(sc,X,8); old(sc,T(X-4.6,0,4.6)@RY(.8),"angry",dict(la=(1.6+.5*sin(t*15),.1,1.2),ra=(1.6-.5*sin(t*15),.1,1.2),ll=(.35,0),rl=(-.35,0))); [suit(sc,i,T(X+4.5+1.2*(i%2),4.4,2.6-2.1*i)@RY(-.7),"angry",dict(la=(.5,.1,1.9),ra=(1.9+.3*sin(t*13+i),-.1,.1))) for i in range(3)]
        pb_(sc,t,fig-.3,X-3.1,10.6,-1,("1 OLD MAN",),"C2410C",5.6,1.7,ei2-.2); pb_(sc,t,cit-.25,X+3.5,14.4,-1,("1 CITY",),"1E3A8A",5.2,1.9,ei2-.2)
        if t>ei2-.2: [plate(sc,T(X-3.5+i,.55*(i+1)+.75,3.2)@S(P(t,ei2-.15+.05*i)),.75,.75,(str(i+1),),"DC2626","FFFFFF",.7,150) for i in range(8)]
    elif t<b("r")-.12:
        r=max(0,t-rip-.05); r<1.4 and wood(sc,X,8,boom_=r); q=E_(t,b("q")-.1,tur+.1)
        for i in range(3):
            x=(-9.5+4.2*q,-10.5+7.2*q,9.5-5.0*q)[i]; y=yh(x); m=T(X+x,y+.1*abs(sin(t*9+i)),(3.0,1.2,1.2)[i])@RY((.9,.9,-.9)[i]); g=t>W("q","and")-.1
            k.person(sc,m,"F5D90A","flat" if not r else "happy",i*2+1,walk(t*9+i,.6) if not g else dict(la=(1.7+.4*sin(t*18),.1,.2),ra=(1.7+.4*sin(t*18),.1,.2),iry=lambda q_:sc.cy(.12,3.0,q_@RX(1.1),"4B5563",n=8)),hat="cap",legs="1E3A8A"); 
        sc.sp(2.2,2.2,.3,T(X-9,9.5+1.0*E_(t,b("q"),b("q")+1),-40)@S(2.2),"FFE08A",emis=1.6); puff(sc,t,rip,(X,3.6,2),26,"D9A05B",9,1.0,.4); puff(sc,t,rip+.2,(X,3,3),16,"C9B79A",7); pb_(sc,t,mor-.4,X-1,12.8,-3,("EARLY MORNING",),"C2410C",9.0,2.0,rip-.2); pb_(sc,t,rip-.1,X,12.4,-3,("RRRIP!",),"DC2626",7.4,2.4)
    elif t<b("s")+.3:
        sc.bx(9.1,.1,4.2,T(X,2.2,1.6)@RZ(SL),"A98B6A",.02,spec=0); [plank(sc,T(X-.5+1.0*i,.6+yh(-.5+i)+.1,2.4+.5*(i%2))@RY(.5*i)@RZ(SL+.15*i),2.2) for i in range(3)]
        v=t>no2-.1; old(sc,T(X-3.6,0,2.6)@RY(.05),"sad" if not v else "smirk",dict(la=(.1,.1,.1),ra=(.1,.1,.1),lean=.18) if not v else dict(la=(.9,1.,1.),ra=(.9,1.,1.)),nod=.25 if not v else 0.); pb_(sc,t,lst-.1,X-3,9.6,-1.5,("HE LOST?",),"4B5563",6.8,1.9,no2-.1); pb_(sc,t,no2-.08,X-3,9.0,-1.5,("NOPE.",),"DC2626",6.0,2.0)
def office(sc,t):
    X=Of; room(sc,X,"475AA8","6B4A2F",24); [sc.bx(2.6,4.4,.2,T(X+x,9.2,-7.0),"8FD3F7",.04,emis=.25) for x in(-4.2,4.2)]; [sc.cy(.55,13,T(X+x,6.5,-6.4),"E9E3D3",n=18) for x in(-7,7)]
    sc.bx(9.0,2.6,2.2,T(X,1.3,1.6),"6B3E1F",.08); sc.bx(9.4,.3,2.6,T(X,2.75,1.6),"8A5A33",.05); g=t>hap-.05; hit=abs(sin((t-hap)*11)) if g else 0
    suit(sc,1,T(X,1.1,-.8),"flat" if not g else "angry",dict(la=(1.0,.1,.6),ra=(1.0,.1,.6)) if not g else dict(la=(1.1+1.4*hit,.2,.4),ra=(1.1+1.4*hit,.2,.4))); [suit(sc,i*2,T(X+q*3.2,1.1,-1.0)@RY(-q*.3),"angry",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))) for i,q in enumerate((-1,1))]
    m=T(X-2.9,3.0+.5*(hit>.9),1.7); sc.cy(.42,.8,m@T(0,.4,0),"FFFFFF",n=16); [sc.bx(1.6,.05,1.1,T(X+2.7+.2*i,3.0+.1*i+.7*hit*(i+1)*.4,1.8)@RY(.3*i),"FFFFFF",.01) for i in range(3)]
    pb_(sc,t,b("e")+.0,X,10.9,-3,("CITY HALL",),"1E3A8A",8.2,2.0,hap-.05); pb_(sc,t,hap-.02,X,10.2,-3,("NOT HAPPY",),"DC2626",7.4,2.0)
def fallw(sc,t):
    X=F; hillp(sc,X,"C8A94A","A98B3A",True,True); r=t>W("k","the")-.12
    if t<b("k")-.12:
        if t<W("j","and")-.1: civ(sc,2,T(X+5.2,4.4,1.8)@RY(-.9),"shock",dict(la=(1.2,.9,.3),ra=(1.2,.9,.3),lean=.15*sin(t*8))); civ(sc,4,T(X-5.2,0,2.0)@RY(.7),"shock",dict(la=(.4,.1,.5),ra=(2.3,.1,.3))); pb_(sc,t,ste-.3,X,13.4,-3,("REALLY STEEP",),"DC2626",9.4,2.2)
        else:
            t0=W("j","and")-.25
            for i in range(4): u=(t-t0)*.85-.27*i; 0<u<1 and tumb(sc,i+1,u,X,1.0+.8*(i%3),t); u>=1 and civ(sc,i+1,T(X-4.9-1.3*(i%2)+.5*i,.45,2.6+.6*i)@RX(-1.45)@RY(.5*i),"shock",UP); 0<u<1 and puff(sc,t,t0+(.27*i+.5)/.85,(X-.4,2.6,2.4),7,"C9B79A",5)
            pb_(sc,t,fal-.15,X-.4,12.4,-3,("WHEEEE... OW!",),"C2410C",8.8,2.0)
    elif not r:
        h=k.person(sc,T(X-3.2,0,2.4)@RY(.1),"DB2777","sad" if t>wri-.1 else "flat",3,dict(la=(.2,.1,.1),ra=(1.35,-.45,1.35),iry=(lambda q:sc.bx(1.0,1.35,1.0,q@T(0,.3,0),"FFFFFF",.2)) if t>wri-.15 else None),hat="bun",hair="E5E7EB",legs="7A6A8A"); pb_(sc,t,wri-.12,X-3.2,8.8,-1,("OW.",),"DC2626",4.6,1.8); puff(sc,t,wri,(X-2.2,3.4,3.6),8,"FFFFFF",5)
    else:
        a=np.array([X+5.4,8.0,2.0]); c=np.array([X-4.6,2.4,2.0]); sc.bx(.4,4.2,.4,T(X+5.4,6.3,2.0),"7C5330",.04); d=c-a; L=np.linalg.norm(d); ang=math.atan2(a[1]-c[1],a[0]-c[0]); sg=.1*sin(t*10)
        sc.cy(.13,L,T(*((a+c)/2))@RZ(ang-pi/2),"FFD400",n=10,emis=.25)
        for i,x in enumerate((-2.4,.4,3.1)): s=.35*abs(sin(t*5+i*2)); civ(sc,(3,1,4)[i],T(X+x-s*.5,yh(x-s*.5)+.0,1.2)@RZ(-.28+.12*sin(t*9+i*2)),"shock",dict(la=(2.0,-.3,.4),ra=(2.0,-.1,.4),ll=(.5*sin(t*13+i),.2),rl=(-.5*sin(t*13+i),.2)))
        pb_(sc,t,rop-.12,X+.6,13.2,-3,("A ROPE",),"C2410C",7.0,2.2)
def price(sc,t):
    X=M_; sc.bx(34,.1,26,T(X,.02,-1),"7C5A3A",0); sc.bx(34,30,.5,T(X,15,-8),"0F766E" if t<b("t")-1 else "4338CA",.05)
    if t<b("n")+.3:
        d=t<b("m")-.1; v=0 if d else 65000*E_(t,six-.15,W("m","thousand"))+85000*E_(t,hun-.2,W("m","thousand",1))
        if d:
            m=T(X+1.6,6.4,-1.6)@RZ(-.05); sc.bx(5.6,7.8,.7,m,"14161F",.25); plate(sc,m@T(0,2.6,.38),4.8,1.7,("${:,}".format(int(9999*((t*7)%1)+1000*int(t*9%9))),),"BFE8B0","14161F",.7); [sc.bx(.95,.85,.3,m@T(-1.7+1.13*i,.9-1.15*j,.4+(-.1 if (int(t*9)*7)%16==i+4*j else 0)),"F97316" if i==3 else "E5E7EB",.08) for i in range(4) for j in range(4)]
            suit(sc,1,T(X-2.8,0,1.4)@RY(.5),"flat",dict(la=(.4,.1,.5),ra=(1.9+.5*sin(t*18),-.1,.1))); pb_(sc,t,pri-.2,X,12.2,-2.2,("SOME STAIRS",),"1E3A8A",8.0,1.8)
        else:
            f=cl(v/65000); cash(sc,X-2.4,-3.2,f,0,1.0); v>66000 and cash(sc,X+2.6,-3.6,cl((v-65000)/60000),0,1.0); v>100000 and cash(sc,X,-5.4,cl((v-100000)/50000),3.2,1.0)
            suit(sc,1,T(X+2.9,0,2.0)@RY(-.35),"flat",dict(la=(.4,.1,.5),ra=(2.9,.1,.1))); old(sc,T(X-2.9,0,2.2)@RY(.3),"flat" if t<six+.3 else "shock",UP if t>may else dict(la=(.4,.1,.5),ra=(.4,.1,.5)))
            m=T(X,12.6 if t<may-.1 else 14.0,-2.6)@RZ(.02*sin(t*9)); sc.bx(9.0,3.0,.5,m,"14161F",.2); plate(sc,m@T(0,0,.28),8.4,2.4,("${:,}".format(int(round(v,-2 if v%5000 else 0))),),"14161F","FF5A5A" if v>66000 else "FFD23F",.9)
    else:
        z=t>ten-.15; m=T(X,11.0,-2.6); sc.bx(9.0,3.0,.5,m,"14161F",.2); plate(sc,m@T(0,0,.28),8.4,2.4,("$65,000",) if not z else ("$10,000",),"14161F","FF5A5A" if not z else "5BE37D",.9)
        if nt6-.05<t<ten-.15: [sc.bx(9.2*P(t,nt6),.5,.2,m@T(0,0,.5)@RZ(a),"DC2626",.04) for a in(-.28,.28)]
        cash(sc,X-.0,-3.4,1-.8*E_(t,nt6,ten),0,1.0); suit(sc,1,T(X+2.9,0,1.8)@RY(-.35),"smirk" if t<ten-.1 else "sad",dict(la=(.4,.1,.5),ra=(2.3,.1,.3)) if t<ten-.1 else dict(la=(.9,1.,1.),ra=(.9,1.,1.))); old(sc,T(X-2.9,0,2.0)@RY(.3),"flat" if t<ten-.1 else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<ten-.1 else CHEER(t)); z and conf(sc,t,ten,X,2)
def escw(sc,t):
    X=E; hillp(sc,X); u=(t*.9)%1
    for i in range(10):
        x=-4.4+(i+u)*.95; x<4.4 and sc.bx(.95,.7,3.2,T(X+x,yh(x)+.1,1.8),"6B7280",.03,spec=1.2) 
        x<4.4 and sc.bx(.12,.72,3.22,T(X+x-.44,yh(x)+.1,1.8),"FFD23F",.02)
    for z in(.0,3.7): sc.bx(9.6,1.7,.2,T(X,3.55,z)@RZ(SL),"BFE8FF" if z<1 else "FFC928",.05,emis=.15,spec=1.5) if z<1 else 0; sc.bx(10.2,.45,.5,T(X,4.6 if z<1 else 2.35,z)@RZ(SL),"14161F" if z<1 else "FFC928",.15,spec=1.4)
    x=-2.8+2.6*E_(t,b("n")-.2,b("o")+.2); old(sc,T(X+x,yh(x)+.5,1.8)@RY(.25),"shock" if t<thk-.05 else "smirk",UP if t<thk-.05 else dict(la=(.4,.1,.5),ra=(.6,1.0,.2)))
    for q in(-1,1): sc.cy(.12,2.4,T(X+q*4.6+.3,(0 if q<0 else 4.4)+1.2,4.0),"FFC928",n=10); sc.sp(.4,.4,.4,T(X+q*4.6+.3,(0 if q<0 else 4.4)+2.6,4.0),"FFC928",spec=2)
    [star(sc,T(X-4+8*H(i),7+4*H(i+4),-1)@RZ(t+i),.35+.15*sin(t*6+i)) for i in range(9) if t>thk]; pb_(sc,t,fr_-.05,X,11.6,-3,("FOR STAIRS?!",),"DC2626",8.6,2.0,thk-.1); pb_(sc,t,esc-.45,X,14.2,-3,("AN ESCALATOR?",),"8B45E0",9.4,2.1)
def shopw(sc,t):
    X=Sh; room(sc,X,"EA580C","9AA2B2",26,20); 
    for j in range(3): [sc.bx(2.4,.2+.55*0,.9,T(X-6+3*i,5.0+2.6*j+.22*r_,-6.4),("D9A05B","C99556","E8B878")[(i+r_)%3],.02) for i in range(5) for r_ in range(4)]; sc.bx(17,.2,1.6,T(X,4.8+2.6*j,-6.4),"1E3A8A",.03)
    v=t>W("o","and",1)-.12; q=E_(t,b("o")-.2,shp+.2)
    if not v:
        x=X-3.6+2.4*q; sc.bx(3.4,.25,2.2,T(x+3.2,1.1,1.8),"9AA2B2",.04); [sc.cy(.35,.3,T(x+3.2+s*1.3,.4,2.8)@RX(pi/2),"14161F",n=14) for s in(-1,1)]; sc.bx(.2,2.6,2.0,T(x+1.5,2.3,1.8),"9AA2B2",.04); n=int(1+7*E_(t,shp+.1,wod+.1)); [plank(sc,T(x+3.4,1.35+.22*i,1.8)@RY(.05*sin(i*4)),3.6) for i in range(n)]
        old(sc,T(x,.1*abs(sin(t*9))*(q<1),1.8)@RY(.8),"happy",dict(walk(t*8,.6 if q<1 else 0),la=(1.5,.0,.2),ra=(1.5,.0,.2))); pb_(sc,t,wod-.25,X,10.6,-3,("SOME WOOD",),"8A5A33",7.6,1.9)
    else:
        m=T(X+1.5,6.6,-1)@RZ(-.05+.02*sin(t*5))@S(P(t,cst-.25)); sc.bx(4.8,7.2,.15,m,"FFFDF5",.03); plate(sc,m@T(0,2.6,.1),4.2,1.2,("RECEIPT",),"FFFDF5","14161F",.4); [sc.bx(3.6-.7*(i%2),.18,.05,m@T(-.2,1.5-.55*i,.1),"B7BCC8",.01) for i in range(4)]; plate(sc,m@T(0,-1.9,.1),4.4,2.0,("$550",) if t>fiv-.15 else ("...",),"16A34A" if t>fiv-.15 else "FFFDF5","FFFFFF" if t>fiv-.15 else "14161F",.6); old(sc,T(X-2.7,0,1.8)@RY(.3),"smirk" if t<fiv else "happy",dict(la=(.4,.1,.5),ra=(1.9,.35,.1)) if t<fiv else CHEER(t)); conf(sc,t,fiv,X,2,26)
def newsw(sc,t):
    X=Nw; room(sc,X,"1E3A8A","334155",26,22); y=t>W("p","even")-.12; [sc.bx(.3,20,.3,T(X-9+3*i,10,-7.0),"3B82F6",.03,emis=.5) for i in range(7)]
    m=T(X,9.6,-3.4); sc.bx(9.4,6.2,.5,m,"14161F",.15); sc.bx(8.8,5.6,.1,m@T(0,0,.25),"DBEAFE",.02,emis=.3)
    if not y:
        g=m@T(0,-1.6,.4)@S(.42); [sc.bx(1.12,.3,1.2,g@T(-3.5+i,.55*(i+1),0),"D9A05B",.03) for i in range(8)]; plate(sc,m@T(-1.9,1.3,.42),4.0,1.5,("$550",),"16A34A","FFFFFF",.7); sc.bx(8.8,1.2,.12,m@T(0,-2.2,.4),"DC2626",.02); plate(sc,m@T(0,-2.2,.5),8.4,1.0,("BREAKING NEWS",),"DC2626","FFFFFF",.7)
        sc.bx(8.0,2.4,1.8,T(X,1.2,1.4),"2B6BF3",.12); [civ(sc,(1,3)[i],T(X+q*2.2,1.0,-.6)@RY(-q*.2),"happy",dict(la=(1.0,.1,1.0),ra=(1.3+.5*abs(sin(t*8+i)),.2,.7))) for i,q in enumerate((-1,1))]
    else:
        plate(sc,m@T(0,1.0,.42),8.2,2.2,("$65,000?",),"DBEAFE","DC2626",.6); plate(sc,m@T(0,-1.5,.42),8.2,1.8,("FOR STAIRS",),"DBEAFE","14161F",.6)
        sc.bx(3.4,2.6,1.4,T(X+.2,1.3,2.0),"8A5A33",.08); [sc.cy(.07,1.0,T(X+.2+q*.5,3.0,2.5)@RX(.4),"14161F",n=8) or sc.sp(.2,.25,.2,T(X+.2+q*.5,3.5,2.7),"14161F") for q in(-1,1)]
        h=suit(sc,1,T(X+.2,1.0,.2),"flat" if t<crz-.2 else "shock",dict(la=(.9,.5,1.),ra=(1.9+.5*sin(t*13),.2,.3)) if t<crz-.2 else UP); q_=h@T(0,-.66,0); [sc.sp(.17,.17,.12,q_@T(.75*math.cos(a),-.25+.95*sin(a),.62),"FFD23F",spec=1.5) for a in np.linspace(pi,2*pi,11)]; sc.cy(.32,.12,q_@T(0,-1.3,.68)@RX(pi/2),"FFD23F",n=16,spec=1.5)
        for q in(-1,1): snapc(sc,q,T(X+.2+q*3.5,0,2.6)@RY(pi-q*.6),t)
        pb_(sc,t,crz-.15,X+.2,13.4,-2.2,("CRAZY!",),"DC2626",7.4,2.2)
def snapc(sc,i,m,t): u=(t*2+i*.3)%1; h=civ(sc,2+i,m,"happy",dict(la=(1.75,-.25,.55),ra=(1.75,-.25,.55))); cam3(sc,h@T(0,.0,1.05)@S(.9),t,(1-u/.2)*.9 if u<.2 else 0)
def leaf(sc,m,s=1.): m=m@S(s); [sc.bx(.5,1.5-.25*abs(i),.2,m@RZ(-i*.72)@T(0,.7,0),"DC2626",.05) for i in range(-2,3)]; sc.bx(.16,1.2,.18,m@T(0,-.6,0),"DC2626",.02)
def concw(sc,t):
    X=Cc; hillp(sc,X); n=12*E_(t,b("s")+.1,bra+.45); rl=E_(t,W("s","with")-.1,hnd+.25); conc_(sc,X,n,rl)
    if t<b("t")+.3:
        for i in range(2): k.person(sc,T(X-4.7 if i==0 else X+4.6,0 if i==0 else 4.4,4.8 if i==0 else 1.0)@RY(.8 if i==0 else -.8),"F5D90A","happy",i*2+1,CHEER(t,i) if t>con-.1 else dict(la=(1.7+.4*sin(t*15),.1,.2),ra=(1.7+.4*sin(t*15),.1,.2)),hat="cap",legs="1E3A8A")
        puff(sc,t,bra,(X,2.5,3.6),16,"D1D5DB",7); [star(sc,T(X-3.5+7*H(i),3+7*H(i+4),4.2)@RZ(t+i),(.32+.2*sin(t*8+i*2))) for i in range(7) if t>con]
        pb_(sc,t,wk_-.15,X,14.4,-3,("1 WEEK LATER",),"2B6BF3",9.4,2.2,con-.3); pb_(sc,t,con-.12,X,12.0,-3,("CONCRETE",),"4B5563",8.0,1.9,W("s","with")-.1); pb_(sc,t,hnd-.2,X+.4,13.0,-3,("AND A HANDRAIL",),"16A34A",8.6,1.9)
    elif t<b("v")-.12:
        for i in range(6): u=((t-b("u"))*.16+i/6+.05)%1; upst(sc,i,u,X,1.0+1.7*(i%2),t,hat="bun" if i%3==1 else None)
        pb_(sc,t,tor-.25,X,15.6,-3,("TORONTO, CANADA",),"DC2626",11.0,2.6,t17-.1); pb_(sc,t,t17-.05,X,15.6,-3,("2017",),"1E3A8A",7.6,2.8); [leaf(sc,T(X+q*8.2,14.6,-3)@RZ(.2*sin(t*3)),1.3) for q in(-1,1)] if 0 else [leaf(sc,T(X-6+12*H(i),15-((t*2.2+13*H(i+2))%13),-2+5*H(i+3))@RZ(t*2+i)@RY(t*2+i),.36) for i in range(12)]
    else:
        g=t>b("w")-.12; old(sc,T(X-3.4,0,5.0)@RY(.75 if not g else .05),"happy" if not g else "smirk",dict(la=(.4,.1,.5),ra=(1.8,.0,.1) if t<fan_-.3 else (2.7+.2*sin(t*12),.2,.1)) if not g else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
        if not g: bub(sc,t,fan_-.3,X-2.8,9.6,-.5,("FANTASTIC!",),"166534",6.6,2.0)
        else:
            q=P(t,min_-.2); m=T(X-2.8,9.9+.06*sin(t*4),-.4)@S(q); [sc.sp(r1*1.0,r2,.5,m@T(x,y,0),"FFFFFF",emis=.35) for x,y,r1,r2 in((0,0,2.5,1.9),(-1.9,.1,1.4,1.3),(1.9,.1,1.4,1.3),(-1,.9,1.5,1.2),(1,.9,1.5,1.2))]; [sc.sp(r_,r_,.2,T(X-3.1+dx,dy,1.0)@S(q),"FFFFFF",emis=.35) for dx,dy,r_ in((.3,7.35,.32),(.1,6.75,.2))]
            w_=m@T(0,-1.05,.75)@S(.36); [(sc.bx(1.12,.3,1.6,w_@T(-3.5+i,.55*(i+1),0),"D9A05B",.03),sc.bx(.16,.5,1.5,w_@T(-3.95+i,.55*(i+1)-.3,0),"B98246",.02)) for i in range(8)]; [sc.bx(.26,2.3,.26,w_@T(x,yh(x)+1.3,.8),"B07A45",.03) for x in(-3.5,0,3.5)]; sc.bx(8.4,.3,.35,w_@T(0,4.7,.8)@RZ(SL),"C99556",.04)
            t>bet-.1 and [star(sc,m@T(2.6*math.cos(a+t),.3+1.9*sin(a+t),.9),.3) for a in np.arange(0,2*pi,pi/3)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,200,L=1200,road=False); clouds(sc,t,cx) if cx<300 else [stage.cloud(sc,cx-40+18*i+t*.7,34+6*H(i),-74,1.8) for i in range(5)]
    for x,f,r in((A,parkA,30),(Of,office,8),(F,fallw,30),(M_,price,10),(E,escw,26),(Sh,shopw,8),(Nw,newsw,8),(Cc,concw,30)):
        if abs(x-cx)<8+min(r,18): f(sc,t)
    sh=(0,0,0)
    for q in(nop,hap,may,rip,no2): sh=add(sh,shake(t,q,.2,.3))
    dawn=b("q")-.3<t<b("r")-.12 and abs(cx-A)<20; env=dict(k.DAY,fog=.002,sun=(.25,.5,.83)); 
    if dawn: env.update(sunc=(1.35,.95,.7),amb=(.52,.48,.62),top=(.30,.36,.72),hor=(1.0,.70,.48))
    return sc,add(e,sh),g,51,env,dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("boom",.12),("click",.3),("boom",.5),("boom",.87),("whoosh",prk-.4),("pop",prk-.3),("whoosh",b("b")),("pop",np_),("pop",wrk-.1),("ding",sev-.1),("whoosh",b("c")),("pop",hom),("squeak",brk),("coins",csh),("whoosh",b("d")),("machine",hrs-.3),("cheer",fin),("pops",eig),("whoosh",b("e")),("boom",hap),("boom",hap+.3),("whoosh",b("f")),("steps",b("f")+.1),("boom",aga-.1),("whoosh",b("g")),("squeak",wra),("squeak",wra+.25),("squeak",wra+.5),("bell",cri-.1),("whoosh",b("h")),("steps",b("h")+.2),("steps",W("h","using")),("boom",nop),("whoosh",b("i")),("pop",fig-.2),("boom",cit),("pops",ei2),("whoosh",b("j")),("up",ste),("down",W("j","kept")-.1),("boom",fal),("down",fal+.1),("boom",W("j","it")),("whoosh",b("k")),("crash",wri),("sad",wri+.1),("whoosh",hld-.4),("squeak",hld),("pop",rop),("whoosh",b("l")),("click",pri-.3),("click",pri-.1),("click",pri+.1),("click",pri+.3),("whoosh",b("m")),("coins",six),("coins",hun),("boom",may),("whoosh",b("n")),("pop",fr_),("machine",thk),("ding",esc),("whoosh",b("o")),("steps",b("o")+.1),("pops",wod-.2),("pop",cst),("ding",fiv),("coins",fiv+.1),("whoosh",b("p")),("bell",nws-.2),("click",myr),("click",myr+.4),("boom",crz),("whoosh",b("q")),("steps",tur-.2),("crash",rip),("boom",rip+.1),("crash",rip+.35),("whoosh",b("r")),("sad",lst),("boom",no2),("whoosh",b("s")),("pops",bra-.1),("boom",con),("ding",hnd),("whoosh",b("t")),("boom",nt6),("ding",ten),("cheer",ten),("whoosh",b("u")),("pop",tor),("ding",t17),("whoosh",b("v")),("pop",fan_-.2),("whoosh",b("w")),("pop",min_),("ding",bet)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
