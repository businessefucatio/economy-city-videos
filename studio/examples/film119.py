import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
num=W("a","number"); ann=W("a","annoy"); gas=W("b","gas"); ele=W("b","electric"); al=W("b","all"); wnt=W("c","wants"); rng=W("c","ring"); yep=W("c","yep"); sel=W("c","sell"); r1=W("d","ring"); strg=W("d","stranger"); dlt=W("d","delighted"); hng=W("e","hang"); kee=W("e","keep"); lng=W("f","long"); can_=W("f","can"); lon=W("g","lonely"); bor=W("g","bored"); lov=W("g","love"); sol=W("g","solar")
nop=W("h","nope"); hat=W("h","hate"); wat=W("i","watch"); r2=W("i","ring"); mad=W("j","mad"); tly=W("j","telly"); ten=W("k","ten"); new=W("k","new"); mum=W("l","mum"); nrm=W("l","normal"); isn=W("m","isn't"); tp=W("m","ten"); evy=W("m","every"); mnt=W("m","minute"); kp7=W("n","seven"); an2=W("o","annoy"); pay=W("o","paying"); ktk=W("p","keep"); sv=W("p","seven")
cst=W("y","costs"); any_=W("y","anyway"); und=W("q","under"); thr=W("q","three"); wtd=W("r","wanted"); lds=W("s","leeds"); wdg=W("t","watchdog"); hap=W("t","happy"); cpy=W("t","copy"); prb=W("u","problem"); stp=W("u","stopped"); mch=W("u","much"); bst=W("v","best"); snd=W("v","send"); bil=W("v","bill")
A,B_,R,K_,G,S_,N,P_,T_,D_=0.,48.,96.,144.,192.,288.,336.,384.,432.,480.
CAM=autocam([(0,A,17,6.0,1.6),(num-.1,A,20.5,6.8),(ann-.2,A,18,5.4),(b("b")-.1,B_-5,17.5,6.4),(ele-.25,B_+5,17.5,6.4),(al-.1,B_,25,8.0),(b("c")-.1,R,17,5.6),(rng-.3,R,14.5,5.3),(yep-.1,A,20,6.4),(sel-.15,A,17,5.8),
(b("d")-.1,R,19,6.2),(strg-.2,R,16.5,5.8),(dlt-.2,R,18.5,6.4),(b("e")-.1,K_-2.6,16.5,5.6),(W("e","he",1)-.1,K_,21,6.6),(b("f")-.1,K_,19.5,6.4),(b("g")-.1,G,19,6.0),(bor-.35,G+20,19,6.2),(W("g","does")-.05,G+40,20,6.2),(b("h")-.1,R,18,6.0),(hat-.2,R,15.5,5.6),(b("i")-.1,R+1.2,20,6.2),(wat-.1,R+2.8,15,5.4),(r2-.25,R,17.5,5.8),(b("j")-.1,R,14.5,5.5),(W("j","he")-.05,R+1.0,19,6.2),
(b("k")-.1,S_,20,6.4),(new-.3,S_,17,6.2),(b("l")-.1,N,19.5,6.2),(W("l","she")-.1,N+.2,18.5,6.1),(b("m")-.1,P_,21,7.2),(W("m","if")-.1,P_,19,6.8),(evy-.1,P_,21.5,7.6),(b("n")-.1,P_+20,19,6.2),(kp7-.2,P_+20,17,5.9),(b("o")-.1,K_,21.5,6.8),(pay-.3,K_,19,6.4),(b("p")-.1,K_-2.6,15,5.5),(sv-.35,K_-2.4,17.5,6.2),
(b("y")-.1,B_-5,17.5,6.4),(cst-.4,B_-5,15.5,6.2),(W("y","and")-.05,B_,24,7.8),(b("q")-.1,R,20,6.4),(thr-.25,R,17,6.0),(b("r")-.1,A,20,6.4),(wtd-.1,A,17.5,5.8),(b("s")-.1,T_,24,8.0),(lds-.1,T_,20.5,7.0),(b("t")-.1,D_,18.5,6.2),(W("t","they")-.1,D_,16.5,6.0),(b("u")-.1,R,19.5,6.2),(stp-.2,R,16,5.6),(b("v")-.1,A,21,6.6),(bst-.05,A,18,6.0),(snd-.1,A,21.5,6.9)],END)
ED=lambda c="DC2626":(lambda q:(sc_hand(q,c)))
def handset(sc,q,c="DC2626"): sc.bx(.42,1.5,.4,q@T(0,-.05,.2),c,.14); [sc.bx(.5,.45,.55,q@T(0,-.05+s*.62,.05),c,.12) for s in(-1,1)]
def ear(sc,c="DC2626",la=(.4,.1,.5)): return dict(la=la,ra=(2.3,.1,1.95),iry=lambda q:handset(sc,q,c))
def dph(sc,m,t,ring=False,s=1.,off=False,c="DC2626"):
    m=m@RZ(.07*sin(t*55) if ring else 0)@S(s); sc.bx(2.2,.8,1.7,m@T(0,.4,0),c,.18,spec=.8); sc.cy(.55,.14,m@T(0,.75,.45)@RX(.7),"FFFFFF",n=20); [sc.cy(.1,.16,m@T(.34*math.cos(a),.78+.24*sin(a),.55+.3*sin(a)*-.3)@RX(.7),c,n=8) for a in np.arange(0,2*pi,pi/4)]
    if not off: h=m@T(0,1.15+(.28*abs(sin(t*30)) if ring else 0),-.3); sc.bx(2.5,.38,.5,h,c,.15,spec=.8); [sc.bx(.62,.5,.62,h@T(q*.98,-.18,0),c,.14) for q in(-1,1)]
    ring and [sc.bx(.13,.6,.13,m@T(q*(1.6+.45*j),1.5+.15*j,0)@RZ(-q*.6),"FFD23F",.03,emis=1.) for q in(-1,1) for j in range(2) if (int(t*9)+j)%2]
def sales(sc,i,m,kind="happy",pose=None):
    h=k.person(sc,m,("E5E7EB","BFDBFE","FBCFE8","FDE68A")[i%4],kind,(i*2)%5,pose,hair=HAIR[(i*3+1)%5],legs="1E2A4A",hat="bun" if i%4==2 else None); q=h@T(0,-.66,0); sc.bx(.26,1.2,.08,q@T(0,-.65,.53),("DC2626","2B6BF3","16A34A","8B45E0")[i%4],.03); sc.bx(1.6,.14,.3,h@T(0,.86,0),"14161F",.05); [sc.sp(.17,.3,.3,h@T(s*.74,.02,0),"14161F") for s in(-1,1)]; sc.bx(.1,.1,.75,h@T(-.72,-.32,.42),"14161F",.03); return h
def ncard(sc,m,s=1.): m=m@S(s); sc.bx(1.9,1.1,.08,m,"FFFFFF",.05); sc.bx(1.9,.3,.1,m@T(0,.4,0),"F07A1A",.02); [sc.bx(.22,.3,.1,m@T(-.68+.27*i,-.15,0),"14161F",.02) for i in range(6)]
def p10(sc,m,s=1.): m=m@S(s); sc.cy(.8,.18,m,"D7DCE3",n=24,spec=1.4,emis=.06); sc.cy(.62,.22,m,"B8C0CC",n=24,spec=1.2)
def penny(sc,m,s=1.): m=m@S(s); sc.cy(.8,.18,m,"C9713A",n=24,spec=1.3,emis=.08); sc.cy(.62,.22,m,"DB8547",n=24,spec=1.)
HS=dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)); REACH=lambda t,i:dict(la=(2.5+.2*sin(t*12+i),.1,.2),ra=(2.5+.2*sin(t*12+i+1),.1,.2))
def plaza(sc,t):
    X=A; sc.bx(22,.2,16,T(X,.0,-1),"C7CCD6",0); [sc.bx(.08,.04,16,T(X-10+2.5*i,.12,-1),"A3AAB8",0) for i in range(9)]; sc.bx(20,13,2,T(X,6.5,-9.5),"0F766E",.1); [sc.bx(2.4,2.2,.15,T(X-7.2+3.6*i,4.6+3.8*j,-8.45),"99E4DA",.04,emis=.12) for i in range(5) for j in range(2)]
    if t<b("b")+.4:
        d=dict(la=(2.6+.5*sin(t*13),.3,.3),ra=(2.6-.5*sin(t*13),.3,.3)); sc.bx(3.0,2.2,2.4,T(X,1.1,-1.6),"8A5A33",.08); dave(sc,T(X,2.2+.25*abs(sin(t*9)),-1.6)@RY(.3*sin(t*5)),"happy",d)
        for i in range(18):
            u=(t*.75+H(i))%1; sx=(1 if i%2 else -1); ncard(sc,T(X+sx*(1.9+(1.0+3.2*H(i+3))*u),6.6+5.5*u-9.0*u*u,-1.4+2.8*u*(.4+H(i+7)))@RY(t*3+i)@RZ(.6*sin(t*4+i)),.55+.25*H(i))
        for i,(x,z,r) in enumerate(((-3.7,-.6,.6),(3.7,-.6,-.6),(-2.3,2.0,2.7),(2.3,2.0,-2.7),(-5.2,1.6,1.6),(5.2,1.6,-1.6))): 
            tf=t>ann-.2; sales(sc,i,T(X+x,.3*abs(sin(t*10+i)),z)@RY(r if not tf else .2*sin(i)),"happy",REACH(t,i) if not tf else ear(sc,"14161F"))
        pb_(sc,t,num-.15,X,12.0,-2.0,("RING ME!",),"DC2626",7.0,2.2)
    elif t<b("d"):
        for i,(x,z) in enumerate(((-3.6,.8),(0,1.4),(3.6,.8))):
            g=P(t,yep-.1+.08*i); it=[lambda q:(sc.bx(2.1,2.3,.2,q@T(0,-.7,.3)@RX(-1.7),"FFFFFF",.05),sc.bx(1.7,1.9,.24,q@T(0,-.7,.3)@RX(-1.7),"8CCBF2",.03,emis=.15)),lambda q:vac(sc,q@T(0,-1.0,.2)@RX(-1.7),"DC2626",.7),lambda q:panel_(sc,q@T(0,-.7,.3)@RX(-1.7),1.15)][i]; sales(sc,i,T(X+x,.3*abs(sin(t*10+i)),z)@S(g),"happy",dict(la=(.6,.4,.6),ra=(1.7+.12*sin(t*11+i),.05,.2),iry=it))
        pb_(sc,t,sel-.15,X,9.0,-2.0,("BUY MY STUFF!",),"C2410C",8.0,1.9)
    elif t<b("s")+.3:
        w_=t>wtd-.15; dave(sc,T(X,1.6+.3*abs(sin(t*8)),-1.4),"happy",CHEER(t)); sc.bx(3.0,1.6,2.4,T(X,.8,-1.4),"8A5A33",.08); [bundle(sc,T(X-1.6+1.6*(i%3),.4+.64*(i//3),.6)@RY(.1*i)) for i in range(6)]
        for i,(x,z) in enumerate(((-4.0,1.6),(4.0,1.6),(-3.4,-2.6),(3.4,-2.6))): sales(sc,i,T(X+x,0,z)@RY(-.25 if x>0 else .25),"happy" if not w_ else "shock",dict(la=(1.6,.1,.3),ra=(1.6,.1,.3)) if not w_ else UP)
        pb_(sc,t,b("r")+.1,X,9.6,-2.4,("GIVE US MONEY!",),"2B6BF3",8.0,1.9,wtd-.15); pb_(sc,t,wtd-.1,X,9.4,-2.4,("OH NO.",),"DC2626",6.0,2.0)
    else:
        go=t>bil+.05; run_=max(0,t-bil-.05); sb=t>snd-.15
        L=1.0+5.4*E_(t,snd-.1,bil+.1); m=T(X+.0,9.4-L/2+1.2,-2.0)
        if sb: sc.bx(5.0,L,.14,m,"FFFDF5",.03); plate(sc,T(X,9.7,-1.9),4.6,1.4,("BILL",),"DC2626","FFFFFF",.6); [(sc.bx(2.2,.28,.05,T(X-1.0,8.2-.75*i,-1.9),"9AA2B2",.01),plate(sc,T(X+1.45,8.2-.75*i,-1.88),1.3,.62,("10p",),"FFFDF5","14161F",.3)) for i in range(5) if 1.6+.75*i<L]
        dave(sc,T(X,.2*abs(sin(t*8))*go,1.4),"smirk" if not go else "happy",dict(la=(.4,.1,.5),ra=(.4,.1,.5)) if not sb else dict(la=(2.7,.3,.2),ra=(2.7,.3,.2)))
        for i,(x,z) in enumerate(((-3.2,.4),(3.2,.4),(-3.7,-3.0),(3.7,-3.0))): s=1 if x>0 else -1; sales(sc,i,T(X+x+s*4.2*run_,.3*abs(sin(t*16+i))*go,z)@RY(s*1.4 if go else -s*.5),"happy" if not sb else "shock",ear(sc,"14161F") if not sb else run(t*17+i) if go else UP)
        pb_(sc,t,bst-.1,X,9.6,-2.4,("NEW TRICK",),"16A34A",6.8,1.9,snd-.2)
def panel_(sc,m,s=1.):
    m=m@S(s); sc.bx(2.4,2.8,.14,m,"E5E7EB",.03); [sc.bx(.68,.6,.18,m@T(-.75+.75*i,-1.0+.67*j,0),"1E3A8A",.02,spec=1.6) for i in range(3) for j in range(4)]
def comps(sc,t):
    X=B_; sc.bx(30,.2,14,T(X,.0,-1),"9AA2B2",0)
    late=t>b("y")-.4
    for j,(x,c,nm,t0) in enumerate(((-5,"F59E0B","GAS CO.",gas),(5,"2B6BF3","ELECTRIC CO.",ele))):
        Y=X+x; sc.bx(9.0,11.5,6,T(Y,5.75,-7),c,.1); [sc.bx(1.7,1.6,.15,T(Y-2.7+2.7*i,6.4,-3.95),"FFF6D8",.03,emis=.35) for i in range(3)]; (late and t<W('y','and')-.05) or board(sc,T(Y,10.6,-3.7),(nm,),"C2410C" if j==0 else "1E3A8A",8.0,1.9)
        sc.bx(7.2,2.2,1.6,T(Y,1.1,-1.6),"FFFFFF",.08); sc.bx(7.6,.3,2.0,T(Y,2.3,-1.6),"6B7280",.05)
        for i,s in enumerate((-1,1)):
            on=late and t>W("y","ring")-.1; sales(sc,i+2*j,T(Y+s*2.2,.9,-3.2),"happy" if not late or on else "flat",dict(la=(1.5,.1,.3),ra=(1.5,.1,.3)) if not late and t<t0 else ear(sc,"14161F") if on else HS if late else CHEER(t,i)); on and [sc.bx(.12,.5,.12,T(Y+s*2.2+q*1.3,7.0,-3)@RZ(-q*.5),"FFD23F",.03,emis=1.) for q in(-1,1) if int(t*9)%2]
        if not late:
            f=E_(t,t0-.35,t0+.05); ncard(sc,T(Y,3.2+3.2*sin(pi*f)*(f<1),2.4-3.9*f)@RX(-.25)@RY(6.28*f),1.5); 
        else: 
            ncard(sc,T(Y,3.6,-1.2)@RX(-.1),1.5)
    if not late:
        x=-7.6+9.6*E_(t,gas+.45,ele-.3); dave(sc,T(X+x,.1+.15*abs(sin(t*10))*(gas+.45<t<ele-.3),1.8)@RY(1.2 if gas+.45<t<ele-.3 else 2.6 if t<gas+.45 or t<al-.3 else 0),"happy",dict(la=(.4,.1,.5),ra=(1.7,0,.2)) if t<al-.3 else CHEER(t))
        pb_(sc,t,al-.1,X,14.4,-3.0,("ALL OF THEM",),"DC2626",8.0,2.2)
    else:
        bub(sc,t,b("y")+.1,X-6.2,8.7,1.0,("THIS COSTS","MONEY!"),"DC2626",5.6,2.7,W("y","and")-.1); dave(sc,T(X-7.4,.1,2.2)@RY(.7),"smirk",dict(la=(.4,.1,.5),ra=(1.8+.1*sin(t*9),.1,.2))); pb_(sc,t,W("y","ring")-.1,X,14.4,-3.0,("RINGING ANYWAY",),"16A34A",9.0,2.1)
def soap(sc,m,t,on=True):   # a telly with a soppy show
    sc.bx(5.6,4.2,.6,m,"14161F",.15); sc.bx(5.0,3.6,.2,m@T(0,0,.25),"F9A8D4",.04,emis=.3)
    if on: [k.person(sc,m@T(q*.95,-1.75,.45)@RY(-q*.9)@S(.6,.6,.25),("8B45E0","16A34A")[i],"happy" if int(t*3)%2 else "shock",i,dict(la=(1.2,.1,.4),ra=(1.2,.1,.4)),hat="bun" if i else None) for i,q in enumerate((-1,1))]; hy=1.1+.12*sin(t*6); [sc.sp(.26,.26,.1,m@T(q*.18,hy,.5),"DC2626") for q in(-1,1)]; sc.bx(.36,.36,.14,m@T(0,hy-.18,.5)@RZ(pi/4),"DC2626",.04)
def lounge(sc,t):
    X=R; past=b("h")-.4<t<b("k")+.2; late=t>b("u")-.4; rich=b("q")-.4<t<b("r")+.2; room(sc,X,"7C3AED" if not past else "8A6B52","8A6B45",26,18); [sc.bx(.4,18,.2,T(X-12+4*i,9,-7.05),"6D28D9" if not past else "7A5C44",.03) for i in range(7)]
    tb=T(X+2.6,0,1.2); sc.cy(1.5,.25,tb@T(0,2.5,0),"C08A4E",n=26); sc.cy(.22,2.4,tb@T(0,1.2,0),"8A5A33",n=10); pt=tb@T(0,2.63,0)
    if past:
        rg=t>r2-.05 and t<W("j","he"); sofa(sc,T(X-1.4,0,-.6)@S(1.35),"DC7A2B" if 0 else "2563A8"); 
        if t<b("i")-.05:
            pb_(sc,t,nop-.1,X,9.6,-2,("NOPE",),"DC2626",5.6,2.0,hat-.2); pb_(sc,t,hat-.15,X,9.4,-2,("HATED THEM",),"DC2626",7.4,1.9); dave(sc,T(X-1.3,0,1.6)@RY(.4),"angry",HS); dph(sc,pt,t,t>hat-.2,.95)
        else:
            tv=T(X+4.2,6.6,-3.4)@RY(-.35); sc.bx(4,3.2,1.6,T(X+4.4,1.6,-3.8),"6B3E1F",.08); soap(sc,tv,t); dph(sc,T(X+2.0,2.63,1.2) if 1 else pt,t,rg,.9)
            jm=rg; kd="happy" if not rg else "shock" if t<b("j") else "angry"; ps=dict(la=(1.0,.2,.8),ra=(1.5+.1*sin(t*8),0,1.2),ll=(1.45,1.4),rl=(1.45,1.4)) if not rg else UP if t<b("j") else dict(la=(2.4,.4,1.9),ra=(2.4,.4,1.9))
            sit=not rg and t<b("j") or t>=W("j","he"); dave(sc,T(X-1.5,-.3 if sit else 0,.5 if sit else 1.5)@RY(.35 if sit else 0),kd if t<W("j","he") else "sad",ps if not (t>=W("j","he")) else dict(la=(1.7,.1,.1),ra=(1.7,.1,.1),ll=(1.45,1.4),rl=(1.45,1.4)))
            pb_(sc,t,wat-.4,X+3.4,10.1,-2.6,("BEST BIT!",),"DB2777",5.4,1.5,r2-.15); pb_(sc,t,r2-.05,X,9.4,-1.2,("RING RING!",),"DC2626",7.4,2.0,b("j")-.05)
            if b("j")<t<W("j","he"): [sc.sp(.3+.4*u,.3+.4*u,.3,T(X-1.5+q*(1.0+1.6*u),5.4+2.4*u,1.4),"FFFFFF",emis=.2) for q in(-1,1) for i in range(3) for u in[(t*1.6+i/3)%1]]; pb_(sc,t,mad-.1,X-.1,9.2,-1.2,("AAARGH!",),"DC2626",5.8,1.8)
        return
    if t<b("d")-.05:
        dph(sc,pt,t,False,1.0); dave(sc,T(X-1.0,0,1.8)@RY(.75),"smirk" if t<rng-.2 else "happy",dict(la=(1.5,-.35,.6),ra=(1.5,-.35,.6))); bub(sc,t,wnt-.1,X+.0,8.6,.4,("PLEASE RING!",),"DC2626",5.9,1.9); return
    if t<b("e")+.3:
        rg=t<strg-.25; j=t>dlt-.2; dph(sc,pt,t,rg,1.05,not rg); dave(sc,T(X-1.2,.9*abs(sin(t*9))*(j or rg),1.6)@RY(.5 if rg else .1),"happy",UP if rg else ear(sc) if not j else ear(sc,la=(2.8,.3,.2)))
        pb_(sc,t,r1-.08,X,10.0,-1.6,("RING RING!",),"DC2626",7.6,2.1,strg-.3); pb_(sc,t,strg-.2,X,10.0,-1.6,("A STRANGER!",),"8B45E0",7.6,2.0,dlt-.2); pb_(sc,t,dlt-.15,X,10.4,-1.6,("YAAAY!",),"16A34A",6.4,2.2); conf(sc,t,dlt-.1,X,0,34); return
    if rich:
        g=t>thr-.2; sofa(sc,T(X-.6,0,-2.0)@S(1.5),"DB2777"); dph(sc,pt,t,True,.95); dave(sc,T(X-1.4,.0,1.4)@RY(.1),"smirk" if not g else "happy",dict(la=(.4,.1,.5),ra=(1.8,.1,.4),iry=lambda q:bills(sc,q@T(0,-.2,.2)@RX(.6),3)) if not g else CHEER(t)); pb_(sc,t,und-.1,X,10.0,-1.6,("UNDER 2 YEARS",),"2B6BF3",8.0,1.9,thr-.25); pb_(sc,t,thr-.2,X,10.2,-1.6,("£300",),"16A34A",6.6,2.6)
        if g:
            for i in range(14): u=(t*.6+H(i))%1; sc.bx(1.3,.08,.7,T(X-5+10*H(i+3),12-12*u,-3+4*H(i+5))@RX(t*4+i)@RZ(t*3+i),"4FBF70",.02)
        return
    # nobody rings any more
    s0=t>stp-.15; dph(sc,pt,t,False,1.05); wb=T(X+2.6,5.0,1.0); s0 and [sc.bx(1.9,.05,.05,T(X+2.6,4.1,1.5)@RZ(a),"FFFFFF",.01,emis=.3) for a in(.3,.9,1.5,2.1,2.7)]
    dave(sc,T(X-1.2,0,1.8)@RY(.7),"flat" if not s0 else "sad",dict(la=(1.2,-.4,1.3),ra=(2.05,-.35,1.45))); pb_(sc,t,prb-.2,X,9.8,-1.6,("NEW PROBLEM",),"DC2626",7.4,1.9,stp-.2); pb_(sc,t,stp-.15,X,9.4,-1.6,("SO QUIET...",),"8B45E0",7.0,1.8)
    if s0: u=(t-stp)/2.; r=T(X-6+12*u,1.0+.5*abs(sin(t*6)),3.6)@RZ(-t*6); [sc.bx(1.7,.1,.1,r@RZ(a)@RY(a*2),"B08A4E",.02) for a in np.arange(0,pi,.35)]
def beard(sc,h,q,c="E5E7EB"): q>.03 and (sc.bx(1.2,.2+2.6*q,.3,h@T(0,-.45-1.3*q,.72),c,.12),sc.bx(1.36,.5,.3,h@T(0,-.45,.68),c,.12))
def call(sc,t):
    X=K_; [ (sc.bx(9.6,18,.5,T(X+q*4.9,9,-7.4),("7C3AED","0E7490")[i],.05),sc.bx(9.6,.3,15,T(X+q*4.9,0,-.6),("8A6B45","6B7280")[i],.03)) for i,q in enumerate((-1,1))]; sc.bx(.5,16,9,T(X,8,-3.0),"FFFFFF",.05)
    f=E_(t,b("f")-.1,can_+.2) if t<b("g")+.4 else 0; money=t>b("o")-.4
    sofa(sc,T(X-3.0,0,-2.6)@S(1.0),"DB2777"); h1=dave(sc,T(X-2.9,.2*abs(sin(t*8))*money,1.6)@RY(.35),"happy" if not(b("f")<t<b("g")) else "smirk",ear(sc,la=(.75+.3*sin(t*6),.3,1.0))); 
    sc.bx(3.6,2.4,1.4,T(X+3.0,1.2,2.6),"F3F4F6",.06); py=2.4 if 0 else 1.1; tk=.12*abs(sin(t*13)); h2=sales(sc,1,T(X+3.0,.9+tk*.5,.6)@RY(-.3),"happy" if not f>.5 and not(money and t>pay) else "flat" if not money else "shock",dict(la=(.9+.4*sin(t*9),.3,1.0),ra=(.9+.4*sin(t*8+2),.3,1.0)) if not(money and t>pay) else UP)
    beard(sc,h1,f,"C9CDD4"); beard(sc,h2,f)
    if t<b("g")+.4:
        bub(sc,t,b("e")+.05,X-3.0,8.7,.8,("DON'T GO!",),"DC2626",5.2,1.7,W("e","he",1)-.1); pb_(sc,t,kee-.1,X,10.2,2.2,("TELL ME MORE",),"16A34A",8.0,1.9,b("f")-.1)
        if t>b("f")-.15:
            cm=T(X,10.4,2.2)@S(P(t,b("f")-.1)); sc.cy(2.3,.4,cm@RX(pi/2),"14161F",n=32); sc.cy(2.0,.46,cm@RX(pi/2),"F3F4F6",n=32); [sc.bx(.14,.4,.1,cm@RZ(a)@T(0,1.65,.26),"14161F",0) for a in np.arange(12)*pi/6]; [sc.bx(wd,ln,.1,cm@T(0,0,.3)@RZ(-a)@T(0,ln/2-.1,0),cc,.03) for ln,wd,a,cc in((1.4,.18,t*14,"14161F"),(1.0,.24,t*2.2,"DC2626"))]
    else:
        for i in range(6):
            u=(t*.8+i/6)%1; x=X+2.6-5.2*u; y=7.2+2.0*sin(pi*u); penny(sc,T(x,y,2.0)@RX(pi/2)@RY(t*4+i),.62)
        pb_(sc,t,an2-.3,X+.0,10.9,2.2,("ANNOYING HIM",),"DC2626",7.8,1.8,pay-.25); pb_(sc,t,pay-.2,X,10.9,2.2,("PAYING HIM!",),"16A34A",7.8,2.0,b("p")-.05)
        pb_(sc,t,ktk-.05,X-2.9,10.5,2.4,("KEEP TALKING",),"8B45E0",5.8,1.5,W("p","that's")-.1); pb_(sc,t,sv-.4,X-2.6,11.0,2.4,("+7p",),"16A34A",5.0,2.2); [sc.cy(.6,.16,T(X-4.7,.1+.17*i,2.2),("C9713A","DB8547")[i%2],n=18,spec=1.2) for i in range(int(6+3*max(0,t-b("o"))))]
def quiz(sc,t):
    X=G; [room(sc,X+20*i,c,"6B4A2F",20) for i,c in enumerate(("1D4ED8","C2410C","0F766E"))]
    dave(sc,T(X,0,1.4)@RZ(.06*sin(t*4)),"sad",dict(la=(1.5,-.45,1.1),ra=(1.5,-.45,1.1))); dph(sc,T(X,3.0,2.6)@RZ(.06*sin(t*4)),t,False,.9); pb_(sc,t,lon-.15,X,9.6,-1.5,("LONELY?",),"8B45E0",6.8,2.0)
    Y=X+20; a=t*5; sc.cy(.25,2.0,T(Y,1.0,1.0),"9AA2B2",n=10); sc.bx(2.6,.4,2.2,T(Y,2.0,1.0)@RY(a),"14161F",.1); dave(sc,T(Y,.6,1.0)@RY(a),"flat",dict(la=(.3,1.3,.1),ra=(.3,1.3,.1),ll=(1.45,.3),rl=(1.45,.3))); pb_(sc,t,bor-.15,Y,9.6,-1.5,("BORED?",),"8B45E0",6.4,2.0)
    Z=X+40; dave(sc,T(Z-1.0,.4*abs(sin(t*8)),1.2)@RY(.5),"happy",dict(la=(1.5,.2,.5),ra=(1.5,.2,.5))); panel_(sc,T(Z+1.5,3.4+.4*abs(sin(t*8)),2.0)@RY(-.35)@RZ(.08*sin(t*6)),1.35); [panel_(sc,T(Z-6+4*i,10.4+.0*i,-6.6),1.0) for i in range(4)] if t<sol-.2 else pb_(sc,t,sol-.15,Z,9.8,-1.5,("SOLAR PANELS?",),"8B45E0",8.2,2.0)
    for i in range(4): u=(t*.6+i/4)%1; hm=T(Z-2.4+1.6*i,5.6+3.4*u,.2)@S(.9*(1-u)+.1); [sc.sp(.36,.36,.2,hm@T(q*.25,.2,0),"EC4899",emis=.2) for q in(-1,1)]; sc.bx(.5,.5,.3,hm@RZ(pi/4),"EC4899",.06,emis=.2)
def shop_(sc,t):
    X=S_; room(sc,X,"16803C","8A6B45",26); board(sc,T(X,12.6,-6.8),("NUMBER SHOP",),"1E3A8A",8.6,2.0); [ncard(sc,T(X-5.2+2.6*(i%5),9.9-1.6*(i//5),-6.9),1.05) for i in range(10)]
    sc.bx(9,2.8,2,T(X+.4,1.4,-1.2),"8A5A33",.08); sc.bx(9.4,.3,2.4,T(X+.4,2.9,-1.2),"FFFFFF",.05); n2=t>new-.2; clk=k.person(sc,T(X+2.4,.9,-3.2),"F5B700","happy",3,dict(la=(1.6,.1,.2),ra=(1.6,.1,.2)),hat="bun"); 
    dave(sc,T(X-1.8,.3*abs(sin(t*9))*n2,1.6)@RY(.5 if not n2 else .1),"smirk" if not n2 else "happy",dict(la=(.4,.1,.5),ra=(1.75,-.1,.2),iry=lambda q:(sc.bx(2.0,1.1,.08,q@T(0,-.6,.2),"F0A070",.02),plate(sc,q@T(0,-.6,.25),1.5,.8,("£10",),"F0A070","7C2D12",.3))) if not n2 else dict(la=(2.7,.2,.1),ra=(2.7,.2,.1)))
    pb_(sc,t,ten-.15,X,8.6,-.6,("ABOUT £10",),"C2410C",6.8,1.8,new-.25)
    if n2: g=P(t,new-.15); m=T(X-.1,8.6,.6)@S(g*.92)@RZ(.04*sin(t*7)); sc.bx(6.6,3.0,.25,m,"FFFFFF",.12); sc.bx(6.6,1.0,.3,m@T(0,1.0,0),"F07A1A",.08); plate(sc,m@T(0,1.0,.17),6.0,.8,("NEW NUMBER",),"F07A1A","FFFFFF",.4); plate(sc,m@T(0,-.5,.15),6.0,1.6,("08?? ???",),"FFFFFF","14161F",.4)
def mums(sc,t):
    X=N; room(sc,X,"DB2777","B98A5A",26); [sc.sp(.35,.35,.1,T(X-9+3*i+(j%2)*1.5,5+3*j,-7.1),"F9A8D4") for i in range(7) for j in range(5)]; s2=t>W("l","she")-.1
    h=nan(sc,T(X-1.9,.15*abs(sin(t*7)),1.6)@RY(.2),"happy" if s2 else "sad",ear(sc,"2B6BF3") if s2 else HS); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("MUM",),300,120,"FFFFFF","14161F"),.3)
    m=T(X+2.2,6.4,.4)@S(P(t,mum)); 
    if not s2: ncard(sc,m,1.9); t>W("l","doesn't")-.1 and [sc.bx(4.2,.5,.3,m@T(0,0,.25)@RZ(a),"DC2626",.05) for a in(-.5,.5)]
    else: sc.bx(3.7,2.1,.2,m,"FFFFFF",.08); sc.bx(3.7,.6,.24,m@T(0,.75,0),"2B6BF3",.04); [sc.bx(.42,.55,.24,m@T(-1.3+.52*i,-.25,0),"14161F",.03) for i in range(6)]; [sc.sp(.3,.3,.12,T(X+1.2+1.0*i,9.0+.3*sin(t*4+i),.4),"DC2626") for i in range(0)]
    pb_(sc,t,W("l","get")-.1,X,9.9,-1.6,("NOT FOR MUM",),"DC2626",7.6,1.9,W("l","she")-.15); pb_(sc,t,nrm-.2,X,9.9,-1.6,("NORMAL ONE",),"2B6BF3",7.4,1.9)
def price(sc,t):
    X=P_; room(sc,X,"0369A1","6B7280",26,20); m=T(X,.2,-3.4)@S(2.6); dph(sc,T(X,2.6,-2.8),t,t<isn+.5,2.5); sc.bx(7.6,2.6,4.4,T(X,1.3,-2.8),"8A5A33",.1)
    pb_(sc,t,isn-.1,X,11.2,-1.0,("NOT NORMAL",),"8B45E0",7.6,2.0,W("m","if")-.05); pb_(sc,t,W("m","pay")-.1,X,11.4,-1.0,("10p",),"DC2626",5.4,2.6,evy-.12); pb_(sc,t,evy-.08,X,12.0,-1.0,("10p A MINUTE",),"DC2626",8.4,2.4)
    if t>W("m","if"): sales(sc,0,T(X-3.0,0,2.0)@RY(.3),"happy" if t<tp else "shock",ear(sc,"14161F") if t<tp else UP); dave(sc,T(X+3.0,0,2.0)@RY(-.3),"smirk" if t<evy else "happy",HS if t<evy else CHEER(t))
    if t>tp-.1:
        for i in range(7): u=(t*.9+i/7)%1; p10(sc,T(X-3+6*u,6.6+3.4*sin(pi*u),1.6)@RX(pi/2)@RY(t*5+i),.55) if t>evy-.1 or i<2 else None
def split_(sc,t):
    X=P_+20; room(sc,X,"C2410C","6B4A2F",19,18); g=E_(t,kp7-.25,kp7+.3)
    for i in range(10):
        r=i//5; c=i%5; mine=i<7; x=-3.2+1.6*c; y=9.2-1.8*r; z=-1.0; 
        if mine: x,y=x+( -.0)*g,y+.18*sin(t*6+i)*g
        else: x,y=x+(1.2)*g,y-1.0*g
        penny(sc,T(X+x,y,z)@RX(pi/2),.9 if mine else .9-.35*g)
    h=dave(sc,T(X-1.6,.3*abs(sin(t*9))*(g>.5),1.6),"smirk" if g<.5 else "happy",dict(la=(2.6,.3,.2),ra=(2.6,.3,.2))); pb_(sc,t,b("n")+.05,X,12.2,-1.0,("10p",),"2B6BF3",4.6,1.7,kp7-.25); pb_(sc,t,kp7-.2,X,12.2,-1.0,("7p FOR HIM",),"16A34A",7.6,1.9)
def leeds(sc,t):
    X=T_; sc.bx(40,.1,8,T(X,.0,6),"3B3F4A",0); sc.bx(40,.3,5,T(X,.0,-.5),"B1B8C4",.05)
    for i in range(5):
        x=X-10.4+5.2*i; sc.bx(5.1,8,6,T(x,4,-6.5),("B4533A","A84832")[i%2],.05); sc.bx(5.3,.4,4.6,T(x,9.1,-4.9)@RX(.6),"4B5563",.04); sc.bx(5.3,.4,4.6,T(x,9.1,-8.3)@RX(-.6),"4B5563",.04); sc.bx(1.2,2.2,1.2,T(x+1.5,10.8,-6.6),"8E3B28",.05); [sc.cy(.22,.7,T(x+1.25+.5*q,12.2,-6.6),"E0A050",n=10) for q in(0,1)]
        sc.bx(1.4,3.0,.2,T(x-1.3,1.6,-3.45),CC[i%5],.05); [sc.bx(1.5,1.7,.15,T(x+dx,y,-3.45),"FFF6D8",.04,emis=.25) for dx,y in((1.1,2.5),(-1.3,6.0),(1.1,6.0))]
    for q in(-1,1): sc.cy(.16,11,T(X+q*8.5,5.5,1.0),"6B4A2F",n=8); sc.bx(2.4,.2,.2,T(X+q*8.5,10.4,1.0),"6B4A2F",.03)
    [sc.bx(17,.06,.06,T(X,10.2-.5*j,1.0+.2*j),"14161F",0) for j in range(2)]; u=(t-b("s"))*1.1; [sc.bx(.5,.3,.3,T(X-8+16*((u+i/4)%1),10.25,1.0),"FFD23F",.05,emis=1.2) for i in range(4)]
    dave(sc,T(X,.2,2.0),"happy",ear(sc,la=(2.7,.3+.3*sin(t*10),.2))); pb_(sc,t,lds-.15,X,13.2,1.2,("LEEDS, 2013",),"1E3A8A",8.6,2.2)
def watchdog(sc,t):
    X=D_; room(sc,X,"1E3A8A","6B4A2F",26); sc.bx(8.6,3.0,2.4,T(X,1.5,1.0),"6B3E1F",.1); sc.bx(9.0,.35,2.8,T(X,3.1,1.0),"8A5A33",.06); m=T(X,3.0,-1.6)@RZ(.04*sin(t*7)); c="C98A4B"
    no=t>W("t","please")-.1; sc.bx(2.4,2.6,1.6,m@T(0,1.0,0),"14161F",.2); sc.bx(.5,1.1,.1,m@T(0,1.4,.82),"FFFFFF",.02); sc.bx(.2,1.0,.12,m@T(0,1.35,.85),"DC2626",.03); h=m@T(.25*sin(t*9)*(1 if no else 0),3.3,.1)@RY(.35*sin(t*9)*(1 if no else 0)); sc.bx(2.3,2.0,1.8,h,c,.4); sc.bx(1.3,.95,1.1,h@T(0,-.45,1.1),"F0D3A8",.3); sc.sp(.3,.22,.2,h@T(0,-.15,1.68),"14161F"); sc.bx(.7,.1,.1,h@T(0,-.62,1.65),"7A2B2B",.03)
    [(sc.sp(.22,.26,.12,h@T(q*.5,.35,.9),"FFFFFF"),sc.sp(.12,.15,.08,h@T(q*.47,.32,1.0),"0B0B10"),sc.bx(.6,.14,.14,h@T(q*.5,.7,.95)@RZ(q*.3 if t>hap-.4 else -q*.1),"5B3A1E",.03),sc.bx(.6,1.6,.7,h@T(q*1.3,.1,-.1)@RZ(q*.25),"7A4A26",.2)) for q in(-1,1)]
    sc.bx(2.0,.5,1.8,h@T(0,1.2,0),"16244F",.14); sc.bx(1.7,.1,.6,h@T(0,1.0,1.0),"0B0F1E",.03); sc.bx(.4,.4,.08,h@T(0,1.25,.95),"FFD23F",.03); dph(sc,T(X+2.9,3.3,1.0),t,False,.85,c="2B6BF3"); [sc.bx(.8,1.6,.8,m@T(q*1.5,.9,1.0)@RX(-1.2),c,.2) for q in(-1,1)]
    pb_(sc,t,wdg-.15,X,11.6,-2,("PHONE WATCHDOG",),"C2410C",8.4,1.8,hap-.3); pb_(sc,t,hap-.25,X,11.4,-2,("NOT HAPPY",),"DC2626",7.0,1.9,W("t","please")-.15); pb_(sc,t,W("t","please")-.1,X,11.0,-2,("DON'T COPY HIM",),"DC2626",7.8,1.9)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; L_=((A,plaza,10),(B_,comps,14),(R,lounge,12),(K_,call,9),(G+20,quiz,31),(S_,shop_,12),(N,mums,12),(P_,price,8),(P_+20,split_,7),(T_,leeds,14),(D_,watchdog,12)); sk=[(x-19,x+19) for x,_,_ in L_]+[(G-14,G+54)]
    land(sc,240,L=1300,road=False); clouds(sc,t,cx); city(sc,t,cx,20,n=76,x0=-90,skip=sk[2:]); trees(sc,cx,20,n=80,x0=-90,skip=sk)
    for x,f,r in L_:
        if abs(x-cx)<10+r: f(sc,t)
    return sc,add(e,add(shake(t,mad,.25,.4),add(shake(t,thr,.2,.3),add(shake(t,evy,.2,.3),shake(t,r2,.15,.3))))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("pops",.05),("crowd",.1),("flip",.5),("pops",num-.2),("boom",num),("bell",ann),("whoosh",b("b")),("ding",gas),("steps",gas+.455),("ding",ele),("boom",al),("whoosh",b("c")),("squeak",wnt),("pop",wnt-.05),("whoosh",yep-.2),("pops",yep),("horn",sel),("whoosh",b("d")-.15),("bell",r1),("bell",r1+.45),("pop",strg-.1),("cheer",dlt),("ding",dlt),("whoosh",b("e")),("pop",b("e")+.1),("whoosh",W("e","he",1)-.1),("ding",kee),("whoosh",b("f")),("click",lng-.2),("click",lng),("click",lng+.2),("click",lng+.4),("whoosh",b("g")),("sad",lon),("whoosh",bor-.4),("squeak",bor),("squeak",bor+.3),("whoosh",W("g","does")-.1),("ding",lov),("pop",sol-.1),("whoosh",b("h")),("boom",nop),("bell",hat),("whoosh",b("i")),("ding",wat-.2),("bell",r2),("bell",r2+.45),("boom",mad),("crash",mad),("sad",tly),("whoosh",b("k")),("coins",ten),("ding",new),("cheer",new),("whoosh",b("l")),("pop",mum),("boom",W("l","get")),("ding",nrm),("whoosh",b("m")),("bell",isn-.3),("coins",tp),("boom",evy),("coins",mnt),("whoosh",b("n")),("coins",kp7),("ding",kp7),("whoosh",b("o")),("horn",an2),("coins",pay),("cheer",pay),("whoosh",b("p")),("pop",ktk),("coins",sv),("ding",sv),("whoosh",b("y")),("pop",b("y")+.1),("bell",W("y","ring")),("bell",W("y","ring")+.45),("whoosh",b("q")),("pop",und),("boom",thr),("coins",thr),("cheer",thr),("whoosh",b("r")),("sad",wtd),("whoosh",b("s")),("ding",lds),("whoosh",b("t")),("horn",wdg),("sad",hap),("boom",cpy),("whoosh",b("u")),("pop",prb),("sad",stp),("squeak",mch),("whoosh",b("v")),("ding",bst),("flip",snd),("boom",bil),("steps",bil+.1),("crowd",bil+.1)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
