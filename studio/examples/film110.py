import sys
from kx import *
b=lambda key:st(key); END=stage.TOTAL
dig=W("a","digging"); hc=W("a","car"); wo=W("b","half"); tl=W("c","telly"); trs=W("c","treasure"); bur=W("d","bury"); gdn=W("d","garden"); kng=W("u","king"); whe=W("u","wheel"); drv=W("e","drive"); ded=W("e","dead"); f1=W("f","sell"); f2=W("f","give"); f3=W("f","give",1); nws=W("g","news"); hat=W("g","hated"); nop=W("h","nope"); big=W("h","bigger"); cam_=W("i","cameras"); fun=W("i","funeral"); flo=W("j","flowers"); wre=W("j","wreath"); fcar=W("j","car"); edg=W("k","edge"); stp=W("l","stop"); m2=W("m","people"); wor=W("m","worth"); h1=W("n","heart"); h2=W("n","eyes"); h3=W("n","kidneys"); sav=W("o","save"); grd=W("o","ground"); mad=W("v","mad"); nev=W("p","never"); don=W("p","donors"); up_=W("q","up"); pct=W("q","thirty"); hol=W("w","hole"); bra=W("r","brazil"); her=W("s","hero"); fin=W("t","fine")
G,V,Q,O=0.,-38.,40.,84.
K_=[(0,)+C(-1.6,7.0,13.4,-1.8,5.0,1),(hc-.2,)+C(-1.0,7.4,15.4,-1.0,5.6,1),(hc+.25,)+C(.4,8.6,22.4,.4,6.8),(b("b")-.2,)+C(.4,8.6,21.8,.4,6.8),(wo,)+C(2.0,8.4,17.8,2.0,7.6),(b("c")-.25,)+C(2.0,8.4,17.0,2.0,7.6),(b("c")+.45,)+C(V,8,19.8,V,7.8),(tl+.2,)+C(V+.4,8,17.8,V+.4,8.2),(trs+.3,)+C(V+.8,8.4,14.8,V+.8,9.4),(b("d")-.25,)+C(V+.8,8.4,14.4,V+.8,9.4),(b("d")+.4,)+C(.4,8.6,21.8,.4,7.2),(gdn+.2,)+C(.4,8.6,20.4,.4,7.2),(b("u")-.2,)+C(.4,8.6,20.2,.4,7.2),(kng,)+C(-2.0,7.6,14.6,-2.2,7.2),(whe+.3,)+C(-2.0,7.6,13.6,-2.2,7.2),(b("e")-.2,)+C(-2.0,7.6,13.4,-2.2,7.2),(drv-.1,)+C(.2,12,20.8,.2,13.0),(b("f")-.25,)+C(.2,12,19.6,.2,13.0),(b("f")+.4,)+C(Q,8,21.,Q,7.8),(f3+.4,)+C(Q,8,18.8,Q,8.0),(b("g")-.2,)+C(Q,8,18.4,Q,8.0),(nws,)+C(Q,12.8,20.6,Q,13.4),(hat,)+C(Q,13.2,18.0,Q,14.2),(b("h")-.25,)+C(Q,13.2,17.4,Q,14.2),(nop,)+C(-1.6,7.4,14.6,-1.8,6.4,1),(big+.3,)+C(.2,10.4,22.4,0,5.8),(b("i")-.2,)+C(.2,10.4,21.8,0,5.8),(cam_+.3,)+C(0,8.4,22.4,0,7.6),(fun+.4,)+C(0,8.4,20.4,0,7.8),(b("j")-.2,)+C(0,8.4,20.,0,7.8),(flo,)+C(-2.0,7.4,15.8,-2.0,6.8),(wre,)+C(1.0,7.8,15.2,1.0,7.4),(b("k")-.2,)+C(1.0,7.8,14.6,1.0,7.4),(b("k")+.5,)+C(0,9.4,23.0,0,7.4),(edg,)+C(1.4,8.0,16.6,1.2,6.0),(b("l")-.25,)+C(1.2,8.0,15.0,1.2,5.8),
(stp-.06,)+C(-2.0,7.4,13.6,-2.2,7.0),(b("m")-.2,)+C(-2.0,7.4,12.8,-2.2,7.0),(m2,)+C(0,8.4,19.6,0,7.8),(b("n")-.25,)+C(0,8.4,17.8,0,8.0),(h1-.02,)+C(O,8.4,19.6,O,8.4),(h3+.4,)+C(O,8.4,18.2,O,8.6),(b("o")-.2,)+C(O,8.4,18.0,O,8.6),(sav+.2,)+C(O,8.2,19.8,O,8.0),(grd+.3,)+C(O,8.0,18.8,O,7.2),(b("v")-.2,)+C(O,8.0,18.4,O,7.2),(b("v")+.45,)+C(0,8.2,18.4,0,7.8),(b("p")-.25,)+C(0,8.2,17.4,0,7.8),(nev+.1,)+C(.6,8.6,20.2,.6,7.6),(b("p")+1.9,)+C(.6,8.6,19.6,.6,7.6),(don-.1,)+C(-2.0,7.8,15.0,-1.8,7.8),(b("q")-.25,)+C(-2.0,7.8,14.6,-1.8,7.8),(b("q")+.45,)+C(O,8.6,20.8,O,8.6),(pct+.5,)+C(O,8.8,18.6,O,9.4),(b("w")-.2,)+C(O,8.8,18.2,O,9.4),(hol,)+C(-.4,9.6,19.6,-.8,5.2),(b("r")-.2,)+C(-.4,9.6,18.8,-.8,5.2),(bra+.2,)+C(0,9,22.4,0,9.4),(b("s")-.2,)+C(0,9,21.8,0,9.4),(b("s")+1.0,)+C(-1.0,8.6,20.0,-1.0,8.4),(her+.3,)+C(-1.0,8.6,18.2,-1.0,8.4),(b("t")-.2,)+C(-1.0,8.6,17.8,-1.0,8.4),(b("t")+.6,)+C(1.6,8.0,19.6,1.6,6.8),(END,)+C(1.8,7.8,15.8,1.8,6.4)]
K_=[(q[0],q[1],q[2],q[3],q[4],q[5]-(1.7 if abs(q[4])<5 and q[5]<12 else .9 if abs(q[4]-V)<5 else 0),q[6]) for q in K_]
CAM=path(K_)
def posh(sc,m,t,shine=0.): # shiny posh car
    car(sc,m,"6D28D9"); sc.bx(2.3,1.1,2.4,m@T(0,2.2,-.2),"C4B5FD",.25,spec=1.5); sc.bx(2.35,.2,2.5,m@T(0,2.8,-.2),"6D28D9",.1); sc.bx(1.5,.8,.2,m@T(0,1.2,2.78),"E5E7EB",.05,spec=2); sc.sp(.18,.3,.18,m@T(0,1.95,2.6),GOLD,spec=2)
    if shine: 
        for i in range(5): q=(t*1.2+H(i))%1; r=.5*sin(pi*q); mm=m@T(-1.6+3.2*H(i+2),1.2+2*H(i+4),2.9-3*H(i+5)); [sc.bx(r,.09,.09,mm@RZ(a),"FFFFFF",.02,emis=2.) for a in(0,pi/2)]
def hole(sc,s,x=-1.4,z=2.6): sc.cy(2.6*s,.06,T(x,.05,z),"5B3A1E",n=30); sc.cy(2.3*s,.08,T(x,.06,z),"2A1A0E",n=30); sc.sp(1.9*s,1.5*s,1.4*s,T(x-3.4*s-.6,.1,z-2.4),"8A5A33"); sc.sp(1.2*s,.9*s,1.0*s,T(x-2.2*s-.6,.1,z-2.0),"7A4B28")
def spade(sc): return lambda q:(sc.bx(.16,3.2,.16,q@T(0,-.3,0),"C99556",.04),sc.bx(.9,1.1,.12,q@T(0,-2.3,0),"9AA2B2",.08,spec=1),sc.bx(.7,.16,.16,q@T(0,1.3,0),"C99556",.04))
def heart(sc,m,s=1.,c="E5383B"): m=m@S(s); sc.sp(.62,.62,.45,m@T(-.42,.36,0),c,spec=.8); sc.sp(.62,.62,.45,m@T(.42,.36,0),c,spec=.8); sc.bx(.98,.98,.6,m@T(0,-.12,0)@RZ(pi/4),c,.22,spec=.8)
def flower(sc,x,z,c,s=1.,t=0): sc.cy(.07*s,1.4*s,T(x,.7*s,z),"3FA34D",n=6); [sc.sp(.26*s,.26*s,.12*s,T(x+.28*s*math.cos(a),1.5*s+.28*s*sin(a),z+.02),c) for a in np.arange(5)*2*pi/5]; sc.sp(.2*s,.2*s,.16*s,T(x,1.5*s,z+.08),"FFD23F")
def wreath(sc,m,s=1.): m=m@S(s); [sc.sp(.34,.34,.3,m@T(1.25*math.cos(a),1.25*sin(a),0),("3FA34D","F472B6","FFFFFF")[i%3]) for i,a in enumerate(np.arange(15)*2*pi/15)]
def newsc(sc,m): sc.bx(1.5,1.1,1.3,m,"14161F",.12); sc.cy(.4,.8,m@T(0,0,.9)@RX(pi/2),"3B3F4A",n=16); sc.cy(.3,.84,m@T(0,0,.92)@RX(pi/2),"7AB8E8",n=16,spec=2); sc.sp(.13,.13,.13,m@T(.5,.4,.68),"FF3B30",emis=2)
def mansion(sc,x,z): sc.bx(17,8,5,T(x,4,z),"F0DFC0",.08); sc.bx(18,.8,6,T(x,8.3,z),"B5533C",.08); [sc.bx(1.6,2.2,.2,T(x-6.5+3.25*i,5.2,z+2.55),"7FC4E8",.03) for i in range(5)]; [sc.cy(.4,7.6,T(x-7.6+3.8*i,3.9,z+3.0),"FFFFFF",n=14) for i in range(5)]
def garden(sc,t):
    X=G; mansion(sc,X,-10); palm(sc,X-8,-4,7); palm(sc,X+8.4,-4.5,8); s_=.75 if t<b("h") else .75+.5*E_(t,nop,big+.2); hole(sc,s_)
    aft=t>b("l")-.05; hug=t>b("r")-.1; last=t>b("t")-.1; crowd=b("i")-.1<t; edge=b("k")-.1<t<b("p")
    # car
    if last: posh(sc,T(X+2.6,.05*abs(sin(t*18)),-.6)@RY(-.55+.12*sin(t*3)),t,1)
    else:
        q=E_(t,b("k"),edg+.1) if t<nev-.2 else 1-E_(t,nev-.2,nev+.5); hx,hz,hr=(X+3.6-1.35*q,-1.0+1.0*q,-.75-.35*q); posh(sc,T(hx,.0,hz)@RY(hr)@RX(.05*q*(1+sin(t*7))),t,0)
        if edg-.1<t<b("l"): puff(sc,t,edg-.05,(X+.6,.5,2.0),10,"C9A56B",4)
    if t<b("c") and t>wo-.4: pb_(sc,t,wo-.1,X+2.4,10.6,-1.0,("$500,000",),"16A34A",7.4,2.6)
    dp=(t<b("b")+.3 or b("h")-.3<t<b("i")-.1); ph=t*9
    if dp:
        dave(sc,T(X-1.6,-.9 if t<nop else -.9-.6*E_(t,nop,big),2.2)@RY(.25*sin(ph*.5)),"angry" if t<b("b") else "smirk",dict(la=(.9+.5*sin(ph),.1,.7),ra=(1.1+.5*sin(ph),.1,.4),lean=.2+.15*sin(ph),iry=spade(sc)))
        [sc.bx(.42,.36,.4,T(X-1.6-2.6*u,2.6+3.4*sin(pi*u),2.4-1.6*u)@RZ(t*6+i),"7A4B28",.08) for i in range(7) for u in[(t*1.35+i/7)%1]]
    elif b("d")-.3<t<b("u")-.05 or t<b("c"): dave(sc,T(X-1.8,0,2.4+.0)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(1.5,.7,.1)))
    if t<b("c") : pass
    if b("d")-.1<t<b("u")-.05: 
        g=(t*1.6)%1; [sc.bx(.5,.5,.3,T(X+2.4-1.1*i-.5*g,7.2-.95*i-.3*g,1.0)@RZ(.7),"DC2626",.05,emis=.2) for i in range(4)] if t>bur-.1 else None; pb_(sc,t,bur,X,10.8,-1,("CAR GOES IN HOLE",),"DC2626",8.8,2.2)
    if b("u")-.05<t<b("f")-.2:
        cl=t>drv-.3; h=dave(sc,T(X-2.2,0,2.4),"smirk",dict(la=(1.5,-.2,.5),ra=(1.5,-.2,.5))); g=P(t,kng-.2); sc.cy(.8*g,.5*g,h@T(0,.95,0),GOLD,n=20,spec=1.4); [sc.bx(.26*g,.5*g,.2*g,h@T(.72*math.cos(a),1.3,.72*sin(a)),GOLD,.03,spec=1.4) for a in np.arange(6)*pi/3+.3]
        if t>whe-.3: mm=T(X-2.2,3.5,4.1)@S(P(t,whe-.3))@RZ(.5*sin(t*6)); [sc.sp(.17,.17,.17,mm@T(.95*math.cos(a),.95*sin(a),0),"14161F") for a in np.arange(22)*2*pi/22]; [sc.bx(1.8,.18,.14,mm@RZ(a),"3B3F4A",.05) for a in(0,1.2)]
        if cl:
            by=11.6; g=P(t,drv-.25); u=2.0*sin(t*1.6); [sc.sp(2.0*g,1.2*g,1.0*g,T(X-3.4+2.2*i,by-.6+.3*sin(i*2),-1.0),"FFFFFF",emis=.25) for i in range(4)]; mm=T(X+.4+.6*u,by+.6+.3*sin(t*4),1.0)@S(.95*g)@RY(.75+.1*sin(t*2)); posh(sc,mm,t,1); [sc.sp(1.5,.35,.75,mm@T(q*2.3,2.3,-.4)@RZ(q*(.55+.35*sin(t*10))),"FFFFFF",emis=.4) for q in(-1,1)]; h2_=dave(sc,mm@T(0,1.0,-.2)@S(.72),"happy",dict(la=(1.4,-.1,.4),ra=(1.4,-.1,.4)),tag=" "); [sc.sp(.13,.13,.13,h2_@T(.8*math.cos(a),1.25,.8*sin(a)),"FFE45C",emis=1.6) for a in np.arange(14)*2*pi/14]
    if crowd:
        ap=t>don-.2 ; cry=hug or t>b("p")
        for i in range(7):
            if (last and i>3): continue
            x=X-6.6+2.2*i; civ(sc,i,T(x,hop(t+i,.4,10)*(hug and not last),-3.6-(i%2)*.9),"happy" if cry else "shock" if aft and t<b("m")+1 else "flat" if t<b("l") else "flat",CHEER(t+i) if cry else None)
        for q in(-1,1):
            if not last: x=X+q*(4.9 if t>b("j") else 3.6); civ(sc,4+q,T(x,0,5.4 if t<b("j") else 4.6)@RY(-q*2.4),"flat",dict(la=(1.7,.1,.6),ra=(2.0,.1,.6))) if t<b("j") else None; newsc(sc,T(x-q*.4,4.9,4.6 if t<b("j") else 2.2)@RY(pi-q*.6 if t<b("j") else -q*.7)@S(.9)) if t<b("j") else None
        bub(sc,t,fun-.4,X-1.2,10.4,0,("COME TO THE","FUNERAL!"),"14161F",7.4,3.2,b("j")-.05)
        if t>flo-.2 and not last: [flower(sc,X-5.2+1.05*i,.6+.5*(i%2),("F472B6","FFFFFF","FF8A1F","B07CFF")[i%4],max(.02,min(1.1,B(t,flo-.15+.06*i)))) for i in range(4)]
        if wre-.2<t<b("p")-.1: wreath(sc,T(X+.5,4.4,2.6)@RY(-.1),P(t,wre-.15)*.8) if t<b("k") else 0; t<b("k")-.05 and pb_(sc,t,fcar-.2,X+1.0,10.4,0,("R.I.P. CAR",),"14161F",6.6,2.2)
        if t<b("k"): dave(sc,T(X-2.4,0,1.4)@RY(.25),"smirk",dict(la=(.4,.1,.5),ra=(1.9+.3*sin(t*8),.4,.4)))
        elif t<stp-.12: dave(sc,T(X-2.6,0,1.4)@RY(.5),"flat",dict(la=(.6,.1,1.9),ra=(.6,.1,1.9)))
        elif t<nev-.1:
            dave(sc,T(X-2.2,0,2.4)@RY(.1),"angry" if t<b("m") else "flat",dict(la=(1.7,.1,.0),ra=(1.7,.1,.0)) if t<b("m") else dict(la=(.6+.3*sin(t*6),.4,1.0),ra=(1.2+.4*sin(t*7),.3,.7)))
            pb_(sc,t,stp-.1,X-2.2,8.9,0,("STOP!",),"DC2626",5.2,2.2,b("m")); pb_(sc,t,wor-.1,X,11.6,-1,("WORTH WAY MORE?",),"8B45E0",8.6,2.3,b("n")); pb_(sc,t,mad-.4,X,11.6,-1,('"THAT\'S MAD"',),"14161F",8.0,2.4,b("p")-.1); 
            if mad-.2<t<b("p")-.12: [sc.bx(6.4,.45,.4,T(X,11.6,-.4)@S(P(t,mad+.05))@RZ(a),"DC2626",.05) for a in(-.3,.3)]
        elif not last:
            hs=hug and t>b("s")+.6; 
            if hs: up=1.2+.7*abs(sin(t*7)); [civ(sc,i+2,T(X-3.4+2.4*i,0,1.6),"happy",UP) for i in range(3) if i!=1]; dave(sc,T(X-1.0,up,2.0),"happy",CHEER(t)); pb_(sc,t,her-.1,X-1.0,13.4,-1,("HERO!",),"F59E0B",6.4,2.6); conf(sc,t,her,X-1,1)
            elif t<b("w")-.1 or hug: dave(sc,T(X-2.2,0,2.4)@RY(.15),"happy",dict(la=(.4,.1,.5),ra=(1.9,.1,.7)) if not hug else CHEER(t)); 
            else: dave(sc,T(X+1.6,0,3.4)@RY(-.6),"smirk",dict(la=(1.3,.2,.2),ra=(.4,.1,.5)))
            pb_(sc,t,nev,X+1.4,11.0,-1,("NEVER BURYING IT",),"16A34A",8.4,2.2,don-.6)
            if don-.3<t<b("q"): mm=T(X-1.3,8.0,.6)@S(P(t,don-.3)); board(sc,mm,("ORGAN","DONOR"),"DC2626",4.2,2.7); heart(sc,mm@T(0,2.4,.2),.9+.1*sin(t*8))
            hug and t<b("s")+.7 and pb_(sc,t,bra-.1,X,14.0,-2,("BRAZIL, 2013",),"16A34A",8.8,2.5)
        if last: h=dave(sc,T(X-1.6,0,1.8)@RY(.5),"happy",dict(la=(.4,.1,.5),ra=(1.7,.5+.2*sin(t*8),.2))); pb_(sc,t,fin-.3,X+1.8,10.4,-1.4,("NOT A SCRATCH",),"8B45E0",7.6,2.2); sc.bx(.9,.5,.5,T(X+1.2+.5*sin(t*8),3.4,1.9),"FFE45C",.2)
def tvroom(sc,t):
    X=V; room(sc,X,"C2703D","7A4B28",24); sofa(sc,T(X-2.6,0,.6)@RY(.5)@S(1.15),"2B6BF3"); dave(sc,T(X-2.4,-.2,1.6)@RY(.6),"smirk" if t<trs-.4 else "happy",dict(ll=(1.4,1.4),rl=(1.4,1.4),la=(.8,.1,.8),ra=(1.9,.1,.8) if t>trs-.4 else (.8,.1,.8)))
    sc.bx(8.4,6.0,.4,T(X+.9,9.8,-5.0),"14161F",.12); sc.bx(7.8,5.4,.1,T(X+.9,9.8,-4.77),"3FA7D6",.03,emis=.25); sc.bx(7.8,1.6,.2,T(X+.9,7.9,-4.74),"D9A441",.02,emis=.2)
    [sc.bx(3.8-.62*i,.44,.3,T(X-.7,8.7+.44*i,-4.6),("F2C14E","E0A93B")[i%2],.02,emis=.15) for i in range(6)]; sc.sp(.5,.5,.2,T(X+3.6,11.6,-4.65),"FFE45C",emis=1.5)
    if t>tl: mm=T(X+2.9,8.5,-4.4)@S(P(t,W("c","pharaohs")-.2)); sc.bx(1.5,2.9,.4,mm@T(0,.5,0),GOLD,.45,spec=1.2); sc.bx(1.0,1.1,.3,mm@T(0,1.2,.15),"F1C39B",.2); [sc.bx(.35,1.5,.42,mm@T(q*.62,1.0,.02),"1D4ED8",.05) for q in(-1,1)]; [sc.sp(.09,.11,.05,mm@T(q*.22,1.35,.33),"14161F") for q in(-1,1)]; sc.bx(.16,.5,.2,mm@T(0,.5,.25),"1D4ED8",.05)
    if t>trs-.2: [sc.cy(.26,.12,T(X-3+7.6*H(i),7.2+.1*i%.4+4*max(0,1-(t-trs+.2)*3),-4.2)@RX(pi/2),GOLD,n=12,spec=1.4,emis=.3) for i in range(14)]
def mobq(sc,t):
    X=Q; [civ(sc,i,T(X-4.4+2.2*(i%5)+(i//5)*1.1,hop(t+i*.7,.35,11),2.0-2.6*(i//5)),"angry",dict(la=(2.6+.3*sin(t*13+i),.1,.2),ra=(2.6+.3*sin(t*11+i),.1,.2))) for i in range(10)]
    for ls,t0,x,y,c,ww in((("SELL IT!",),f1,-2.0,13.6,"DC2626",5.0),(("GIVE IT TO","THE POOR!"),f2,1.4,10.8,"2B6BF3",5.6),(("GIVE IT","TO ME!"),f3,-.6,7.9,"16A34A",5.8)): t0-.1<t<b("g")-.05 and pb_(sc,t,t0,X+x,y,3.0 if c=="16A34A" else 1.2,ls,c,ww,2.0 if len(ls)==1 else 3.0)
    if t>b("g")-.3:
        sc.bx(11.4,8.6,.5,T(X,14.4,-6),"14161F",.15); sc.bx(10.8,8.0,.1,T(X,14.4,-5.7),"B91C1C",.03,emis=.1); [sc.cy(.35,10.4,T(X+q*4.6,5.2,-6.3),"6B7280",n=12) for q in(-1,1)]; plate(sc,T(X,17.3,-5.6),10.2,1.5,("BREAKING NEWS",),"FFFFFF","B91C1C",.9)
        dave(sc,T(X-2.6,11.2,-5.2)@S(.95),"flat"); plate(sc,T(X+2.2,13.6,-5.55),5.0,3.6,("CAR","HOLE","MAN"),"14161F","FFD23F",.9) if t<hat-.1 else board(sc,T(X+2.0,13.8,-5.2)@S(P(t,hat-.1)),("MOST","HATED"),"DC2626",5.0,3.4)
def organs(sc,t):
    X=O; q2=t>b("q")-.3; room(sc,X,"2E8B8B" if not q2 else "3656A8","CBB79A",26,19)
    if q2:
        n=6; [ (sc.bx(1.15,max(.1,g),1.0,T(X-3.4+1.35*i,1.4+g/2,-1.5),"22C55E" if i==n-1 else "9DB7F5",.06)) for i in range(n) for g in[(4.0+.15*(i%2) if i<n-1 else 4.0+1.24*E_(t,up_-.2,pct+.4))]]; sc.bx(9.2,1.4,2,T(X,.7,-1.5),"1E3A8A",.05)
        pb_(sc,t,pct-.1,X-.6,12.4,-2.4,("+31%",),"16A34A",7.0,3.4); t>pct and [heart(sc,T(X-4+8*H(i),5+8*u,.5),.42) for i in range(8) for u in[(t*.6+H(i+3))%1]]; return
    if t<b("o")-.05:
        for i,(t0,x) in enumerate(((h1,-2.9),(h2,0),(h3,2.9))):
            if t<t0-.1: continue
            g=P(t,t0-.1); mm=T(X+x,9.2+.15*sin(t*4+i),0)@S(g); sc.cy(1.5,.4,T(X+x,6.6,0),"FFFFFF",n=24); sc.cy(.35,6.4,T(X+x,3.2,0),"E5E7EB",n=14)
            if i==0: heart(sc,mm,1.15*(1+.1*max(0,sin(t*10))))
            elif i==1: [(sc.sp(.68,.68,.68,mm@T(q*.72,0,0),"FFFFFF",spec=1),sc.sp(.34,.34,.2,mm@T(q*.72+.1*sin(t*3),0,.55),"2B6BF3"),sc.sp(.17,.17,.12,mm@T(q*.72+.1*sin(t*3),0,.72),"14161F")) for q in(-1,1)]
            else: [(sc.sp(.55,.85,.45,mm@T(q*.65,0,0)@RZ(q*.2),"B4534A",spec=.8),sc.sp(.24,.36,.3,mm@T(q*.22,0,.3),"8C3A34")) for q in(-1,1)]
    else:
        gd=t>grd-.7; sc.bx(5.4,1.0,2.6,T(X+1.6,1.4,-1.0),"FFFFFF",.15); sc.bx(5.0,.5,2.4,T(X+1.6,2.1,-1.0),"8CCBF2",.2); sc.bx(.4,3.4,2.6,T(X+4.3,1.7,-1.0),"9AA2B2",.08); civ(sc,2,T(X+2.2,2.6,-1.0)@S(.9)@T(0,-1.6,0),"happy" if t>sav and not gd else "flat")
        y=9.0 if not gd else 9.0-7.6*E_(t,grd-.5,grd+.25); xh=-2.6 if gd else -2.6+2.0*E_(t,sav-.2,sav+.4); heart(sc,T(X+xh,y+.15*sin(t*5),1.4),1.2 if y>2 else .9); sc.cy(1.9,.06,T(X-2.6,.18,1.6),"5B3A1E",n=26); sc.cy(1.6,.08,T(X-2.6,.19,1.6),"2A1A0E",n=26); pb_(sc,t,sav-.1,X+.4,12.4,-3,("SAVES A LIFE",),"16A34A",8.0,2.4,grd-.6); pb_(sc,t,grd-.2,X+.4,12.4,-3,("STRAIGHT IN","THE GROUND"),"DC2626",8.0,3.4)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,40,L=760,road=False); clouds(sc,t,cx); sk=((V-14,V+14),(G-12,G+12),(O-15,O+15)); city(sc,t,cx,20,n=34,x0=-90,skip=sk); trees(sc,cx,20,n=34,x0=-90,skip=sk+((Q-10,Q+10),))
    if vis(V): tvroom(sc,t)
    if vis(G): garden(sc,t)
    if vis(Q): mobq(sc,t)
    if vis(O): organs(sc,t)
    return sc,add(e,add(shake(t,stp,.35,.4),add(shake(t,edg,.2,.3),shake(t,hat,.2,.25)))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=20)
ONETAKE=1; SND=dict(fx=[("whoosh",.35),("crash",dig),("whoosh",1.4),("boom",hc),("coins",wo),("ding",wo),("whoosh",b("c")),("click",tl),("pops",W("c","pharaohs")-.2),("coins",trs),("whoosh",b("d")),("boom",bur),("ding",kng-.1),("pop",whe-.2),("up",drv-.2),("bell",ded),("crowd",b("f")),("pop",f1),("pop",f2),("pop",f3),("horn",f3+.2),("whoosh",b("g")),("boom",nws),("sad",hat),("crash",nop),("boom",big),("whoosh",b("i")),("click",cam_),("click",cam_+.25),("pop",fun-.3),("bell",fun+.2),("pops",flo-.1),("pop",wre-.1),("sad",fcar),("whoosh",b("k")),("squeak",edg-.1),("boom",stp),("crash",stp+.02),("pop",wor),("pop",h1-.05),("pop",h2-.05),("pop",h3-.05),("ding",h3+.3),("up",sav-.2),("ding",sav+.2),("down",grd-.4),("boom",grd+.2),("pop",mad-.3),("crash",mad+.1),("whoosh",nev-.1),("ding",don-.2),("whoosh",b("q")),("up",up_-.2),("boom",pct),("cheer",pct+.2),("whoosh",b("w")),("squeak",hol),("ding",bra),("cheer",b("s")+.7),("boom",her),("whoosh",b("t")),("horn",fin-.2),("ding",fin+.1)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
