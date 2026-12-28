import sys
from kx import *
from items import hous
b=lambda key:st(key); END=stage.TOTAL
wal=W("a","wall"); let=W("a","let"); tal=W("b","taller"); hos=W("b","house"); blu=W("b","blue"); far=W("c","farmer"); lot=W("c","lot"); wk_=W("d","walks"); hy=W("d","hay"); mor=W("d","morning"); wif=W("w","wife"); y1=W("e","one"); y2=W("e","two"); y3=W("e","three"); smb=W("f","somebody"); cow_=W("f","cow"); fou=W("g","four"); pul=W("g","pulls"); cas=W("h","castle"); two=W("i","two"); can_=W("i","cannons"); bed=W("i","four"); liv=W("j","living"); vie=W("j","view"); jh=W("j","hay"); per=W("k","permission"); rul=W("l","rule"); f4=W("l","four"); cmp_=W("l","complains"); kp=W("l","keep"); see=W("m","see"); gen=W("n","genius"); fur=W("n","furious"); kno=W("o","knock"); nop=W("o","nope"); jud=W("p","judge"); thk=W("p","think"); bld=W("q","building"); prt=W("q","part"); fin=W("r","finished"); f42=W("r","four"); cnt=W("r","count"); ten=W("s","ten"); los=W("s","loses"); eng=W("t","england"); com=W("u","come"); exc=W("v","except"); vh=W("v","hay"); evy=W("v","everything")
F,I,L,Q=0.,-44.,44.,88.
K_=[(0,)+C(-1.6,9.4,13.0,-1.2,8.2),(wal,)+C(-.6,8.6,16.5,-.4,7.6),(let+.1,)+C(.3,8.0,19.6,.3,7.0),(b("b")-.25,)+C(.3,8.0,19.0,.3,7.0),(b("b")+.45,)+C(-2.3,9.4,27.0,-2.3,8.8),(hos+.3,)+C(-2.3,9.4,26.0,-2.3,8.9),(blu+.1,)+C(0,11.0,20.0,0,9.6),(b("c")-.2,)+C(0,11.0,19.4,0,9.6),(b("c")+.45,)+C(-.6,7.2,16.6,-.6,6.6),(lot,)+C(.4,7.4,18.8,.4,7.0),(b("d")-.2,)+C(.4,7.4,18.2,.4,7.0),(wk_,)+C(-.4,7.2,17.6,-.4,6.6),(hy+.2,)+C(0,7.2,15.6,0,6.4),(mor-.4,)+C(0,8.6,21.0,0,8.4),(b("w")-.15,)+C(0,8.4,20.4,0,8.2),(wif+.2,)+C(0,7.2,16.4,0,6.5),(b("e")-.2,)+C(0,7.2,15.6,0,6.5),(b("e")+.35,)+C(0,9.0,24.4,0,8.0),(y3+.4,)+C(0,9.0,23.2,0,8.0),(b("f")-.15,)+C(0,9.0,22.8,0,8.0),(smb,)+C(0,7.8,18.8,0,7.2),(cow_-.45,)+C(0,8.0,19.4,0,7.6),(cow_+.1,)+C(0,11.4,23.8,0,10.8),(b("g")-.25,)+C(0,11.4,23.2,0,10.8),(b("g")+.4,)+C(-1.0,8.6,19.8,-.8,7.4),(pul,)+C(-1.2,8.0,17.6,-1.0,7.2),(b("h")-.1,)+C(0,8.8,22.4,0,8.0),(cas+.15,)+C(0,9.4,27.6,0,8.6),(b("i")-.15,)+C(0,9.0,26.0,0,8.6),(two+.1,)+C(-2.2,9.4,17.8,-2.6,9.0),(can_-.2,)+C(-1.2,9.2,17.8,-1.6,9.2),(can_+.25,)+C(0,10.0,16.0,0,9.6),(bed+.1,)+C(0,9.2,22.6,0,8.8),(b("j")-.2,)+C(0,9.2,22.0,0,8.8),
(b("j")+.4,)+C(I-.8,8,20.0,I-.8,7.4),(liv+.5,)+C(I-1.0,7.8,18.0,I-1.0,7.2),(vie-.3,)+C(I-.8,7.8,17.6,I-.6,7.4),(vie+.3,)+C(I+1.4,8.6,15.4,I+1.6,8.8),(b("k")-.25,)+C(I+1.5,8.6,13.6,I+1.7,8.8),(b("k")+.4,)+C(L,8,20.4,L,7.6),(per,)+C(L,8,18.6,L,7.8),(b("l")-.2,)+C(L,8,17.8,L,7.8),(rul+.2,)+C(L,9.0,22.0,L,8.5),(kp+.4,)+C(L,9.0,20.6,L,8.6),(b("m")-.2,)+C(L,9.0,20.0,L,8.6),(b("m")+.45,)+C(0,7.8,20.6,0,7.4),(W("m","about"),)+C(0,8.0,19.0,0,7.4),(see+.15,)+C(0,21.0,21.0,0,6.8),(b("n")-.2,)+C(0,21.4,20.4,0,6.8),(b("n")+.4,)+C(0,8.6,22.4,0,8.2),(fur-.1,)+C(1.6,7.4,16.6,1.7,6.8),(b("o")-.2,)+C(1.6,7.4,16.0,1.7,6.8),(kno,)+C(0,8.2,19.6,0,7.6),(nop+.2,)+C(-.6,8.0,18.0,-.6,7.4),(b("p")-.2,)+C(-.6,8.0,17.6,-.6,7.4),(b("p")+.45,)+C(Q,9.0,22.6,Q,8.6),(jud+.1,)+C(Q,10.2,17.6,Q,10.2),(b("q")-.2,)+C(Q,10.2,16.8,Q,10.2),(prt,)+C(Q,9.4,21.6,Q,8.7),(b("r")-.2,)+C(Q,9.4,20.8,Q,8.7),(fin,)+C(Q,9.4,22.0,Q,8.8),(cnt+.4,)+C(Q,9.4,20.6,Q,8.9),(b("s")-.2,)+C(Q,9.4,20.2,Q,8.9),(ten,)+C(Q,9.2,21.6,Q,8.7),(los-.1,)+C(Q,8.8,20.4,Q,8.7),(los+.3,)+C(Q+1.4,8.4,17.4,Q+1.6,8.3),(b("t")-.2,)+C(Q+1.4,8.4,17.0,Q+1.6,8.3),
(b("t")+.45,)+C(0,9.4,26.6,0,9.2),(b("u")-.2,)+C(0,9.4,24.8,0,9.2),(com,)+C(0,8.8,23.6,0,8.0),(b("v")-.15,)+C(0,8.2,21.4,0,7.2),(evy,)+C(0,6.4,16.4,0,5.0),(exc,)+C(0,6.4,15.4,0,5.0),(vh+.25,)+C(0,6.8,18.4,0,5.7),(END,)+C(0,6.8,17.2,0,5.7)]
CAM=path(K_)
HC=("E9BE3C","DDAE2E","F0CB55"); ST="A98F6C"; BLUE="1F5FD6"
def bale(sc,m,i=0,s=1.): m=m@S(s); sc.bx(2.0,1.22,1.5,m,HC[i%3],.12,spec=.05); [sc.bx(.09,1.27,1.55,m@T(q*.55,0,0),"8A5A1E",.02,spec=0) for q in(-1,1)]; [sc.bx(.5,.05,.04,m@T(-.7+.62*j,-.35+.33*((i+j)%3),.76)@RZ(.35*(-1)**(i+j)),"B98A1E",0,spec=0) for j in range(3)]
NR=9; NC=4
def bpos(r,c): return (-3.05+2.03*c+(.5 if r%2 else -.5)*.55,.62+1.23*r,.4)
def haywall(sc,t,rows=NR+1,gap=0.,t0=None):   # rows may be fractional: the newest bales drop in
    for r in range(NR):
        for c in range(NC):
            i=r*NC+c; q=rows*NC-i
            if q<=0: continue
            x,y,z=bpos(r,c); y+=7*(1-min(1,q/1.6))**2; m=T(x,y,z)
            if gap and r<4 and c in(1,2): m=m@T((-1 if c==1 else 1)*1.5*gap,0,.15*gap)
            if t0 is not None:
                u=(t-t0-.028*(NR*NC-1-i)); 
                if u>0:
                    d=(-1 if (c+r)%2 else 1); x+=d*(5+5*H(i))*u; y+=5.5*u-17*u*u; z+=(2.5+3*H(i+3))*u; 
                    if y<.6: continue
                    m=T(x,y,z)@RZ(-d*u*6)@RX(u*4)
            bale(sc,m,i)
def sheet(sc,q=1.,fly=0.): 
    if q<=0: return
    m=T(9*fly,11.55+9*(1-q)**2+7*fly,.3)@RZ(-1.2*fly)@RX(1.0*fly); sc.bx(9.4,.22,2.4,m,BLUE,.08); [sc.bx(1.3,1.9+.5*(j%2),.16,m@T(-4.0+1.33*j,-.9-.2*(j%2),1.18),BLUE if j%2 else "2B6EEA",.05) for j in range(7)]
def crt(sc,m,r,n=10,s=.62): [sc.bx(s,.8,s,m@T(r*math.cos(a),.35,r*sin(a))@RY(-a),ST,.05) for a in np.arange(n)*2*pi/n]
def cannon(sc,m): sc.cy(.42,2.0,m@RX(pi/2),"2B2F38",.8,n=18,spec=1.2); sc.cy(.27,2.06,m@RX(pi/2),"0B0B10",n=14); [sc.cy(.5,.25,m@T(q*.5,-.3,-.3)@RZ(pi/2),"6B3E1F",n=14) for q in(-1,1)]
def castle(sc,t,fall=None,flags=True,z0=-4.2):
    def P(i,x,y,z): # falling pieces
        if fall is None: return T(x,y,z+z0)
        u=max(0,t-fall-.09*i); return T(x+.6*u*sin(i*3),y-9*u*u,z+z0)@RZ(.5*u*sin(i*2.3))
    k0=[(-1,2),(1,3)]
    m=P(4,0,3.3,0); sc.bx(5.6,6.6,4.4,m,"F3EAD2",.05); [sc.bx(.32,3.2,.12,m@T(x,1.55,2.22),"4A2A14",.02) for x in(-2.6,-1.3,0,1.3,2.6)]; [sc.bx(5.6,.3,.14,m@T(0,y,2.22),"4A2A14",.02) for y in(3.1,1.5,-.05)]; [sc.bx(.24,1.9,.1,m@T(x,2.3,2.2)@RZ(q),"4A2A14",.02) for x,q in((-2.0,.6),(2.0,-.6))]
    [ (sc.bx(1.0,1.05,.1,m@T(x,.72,2.24),"8CCBF2",.03,emis=.25),sc.bx(.08,1.05,.12,m@T(x,.72,2.26),"4A2A14",0)) for x in(-1.95,1.95)]; sc.bx(5.62,3.2,4.42,m@T(0,-1.75,0),ST,.05); sc.bx(2.2,2.6,.2,m@T(0,-2.0,2.25),"5B3A1E",.05); sc.cy(1.1,.2,m@T(0,-.7,2.25)@RX(pi/2),"5B3A1E",n=24); sc.sp(.13,.13,.13,m@T(.7,-2.1,2.42),GOLD)
    mr=P(1,0,6.6,0); [sc.bx(.75,.85,.5,mr@T(-2.4+1.2*i,.4,2.0),ST,.05) for i in range(5)]
    [cannon(sc,P(0,q*1.2,7.6,2.3)@RX(-.12)) for q in(-1,1)]
    for s,i in k0:
        for j in range(3): mt=P(i+3*(2-j),s*3.9,1.5+3.0*j,.6); sc.cy(1.7,3.02,mt,ST,n=26); [sc.bx(.7,.32,.1,mt@T(-.8+.8*g+.3*(h%2),-1+.9*h,1.6),"8F7756",.02) for g in range(3) for h in range(3)] if 1 else 0; j and sc.bx(.65,1.2,.2,mt@T(0,.1,1.65),"2B3A55",.05,emis=.1)
        mc=P(i-1,s*3.9,9.0,.6); sc.cy(1.95,.5,mc@T(0,.2,0),"8F7756",n=26); crt(sc,mc@T(0,.4,0),1.6,9)
        if flags: sc.cy(.07,2.6,mc@T(0,1.8,0),"4A2A14",n=8); sc.bx(1.6,.85,.06,mc@T(.82,2.6,0)@RY(.25*sin(t*6+s)),"DC2626",.02)
def cow(sc,m,s=1.,t=0.):
    m=m@S(s); sc.bx(3.4,1.9,1.7,m@T(0,2.2,0),"FFFFFF",.35); [sc.sp(a_,b_,.12,m@T(x,y,.84),"14161F") for a_,b_,x,y in((.6,.5,-.8,2.5),(.5,.4,.6,1.9),(.35,.3,1.2,2.8))]; [sc.bx(.42,1.4,.42,m@T(x,.7,z),"FFFFFF",.08) for x in(-1.2,1.2) for z in(-.5,.5)]; cowh(sc,m@T(-2.0,3.0,.4)@RY(.3)@RZ(.06*sin(t*5)),t)
def cowh(sc,h,t=0.): sc.bx(1.4,1.5,1.3,h,"FFFFFF",.3); sc.bx(1.3,.75,.8,h@T(0,-.6,.5),"F4A6B7",.25); [sc.sp(.1,.13,.06,h@T(q*.28,-.5,.92),"8A3B52") for q in(-1,1)]; [(sc.sp(.2,.24,.12,h@T(q*.38,.2,.62),"FFFFFF"),sc.sp(.12,.15,.1,h@T(q*.38,.2,.7),"0B0B10"),sc.cy(.13,.6,h@T(q*.55,.95,0)@RZ(-q*.4),"E8DCC0",.3,n=10),sc.bx(.7,.35,.2,h@T(q*.95,.45,0)@RZ(-q*.3),"14161F",.1)) for q in(-1,1)]; sc.bx(.5,.6,.1,h@T(.35,.45,.62),"14161F",.05)
def wife(sc,m,kind="happy",pose=None): return k.person(sc,m,"EC4899",kind,3,pose,hat="bun",hair="5B2A12",legs="7A2A5A")
def fork(q): return lambda sc:None
def council(sc,m,kind="angry",pose=None):
    h=k.person(sc,m,"1F2937",kind,0,pose,hair="8A8F99",legs="111827"); q=h@T(0,-.66,0); sc.bx(.5,1.1,.08,q@T(0,-.6,.53),"FFFFFF",.02); sc.bx(.2,.95,.1,q@T(0,-.65,.55),"16A34A",.03); sc.panel(1.5,.42,q@T(0,-1.5,.53),k.label(("COUNCIL",),300,84,"FFFFFF","14161F"),.3); return h
NOD=dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))
def farm(sc,t):
    ph=lambda f=13:t*f
    if t<b("b")-.05:
        rows=4.6+3.9*E_(t,-.5,let+.2); haywall(sc,t,rows); top=.62+1.23*math.ceil(rows-.35)-.62
        y=5.6+3.7*E_(t,.0,let) ; u=(t*2.2)%1; dave(sc,T(-1.5,y+.2*abs(sin(t*9)),.5),"smirk",dict(la=(2.6-.7*u,.1,.3),ra=(2.6-.7*u,.1,.3))); bale(sc,T(-1.5+.9*u*0,y+6.2+.8*sin(pi*u),1.1)@RZ(.12*sin(t*8)),1,.9)
        civ(sc,2,T(3.0,hop(t,.4,9),4.2)@RY(2.7),"shock",dict(la=(2.6,.1,.2),ra=(2.6,.1,.2))); pb_(sc,t,let-.05,.8,8.2,1.6,("KEEP OUT!",),"DC2626",6.0,2.0)
    elif t<b("d"):
        haywall(sc,t); sheet(sc,E_(t,blu-.25,blu+.15) if t<blu+.2 else 1.)
        if t<b("c")+.1:
            hous(sc,T(-6.6,0,.4),.8); pb_(sc,t,hos-.3,-2.4,16.4,0,("TALLER THAN A HOUSE",),"2B6BF3",9.6,2.1,blu-.15); t<blu and [ (sc.bx(.25,11.0,.2,T(4.9,5.6,1.2),"DC2626",.02),[sc.bx(.9,.25,.22,T(4.9,.4+1.2*i,1.25),"DC2626",.02) for i in range(10)])]
            dave(sc,T(2.6,0,3.4)@RY(-.3),"happy",dict(la=(.5,.1,.4),ra=(2.7,.1,.2)))
        else:
            cow(sc,T(2.6,0,3.4)@RY(.25),.92,t); dave(sc,T(-3.0,0,3.4)@RY(.3),"smirk",dict(la=(.4,.1,.4),ra=(1.35,.12,.5))); mm=T(-1.45,2.9,4.6); sc.cy(.1,4.6,mm,"8A5A33",n=8); [sc.bx(.1,1.0,.1,mm@T(-.35+.35*i,2.75,0),"9AA2B2",.02) for i in range(3)]; sc.bx(.85,.12,.12,mm@T(0,2.3,0),"9AA2B2",.02)
            pb_(sc,t,far-.1,-1.0,9.4,1.6,("FARMER",),"16A34A",4.6,1.5,lot-.35)
            bub(sc,t,lot-.2,.4,9.8,1.8,("THAT'S A LOT","OF HAY"),"8A5A1E",6.6,2.9,1e9,1)
    elif t<b("e")-.02:
        w_=t>b("w")-.12; o=E_(t,wk_-.1,wk_+.3)-E_(t,hy+.35,hy+.65) if not w_ else E_(t,b("w")-.1,wif)-E_(t,W("w","too"),W("w","too")+.3); haywall(sc,t,gap=o); sheet(sc)
        if o>.02: sc.bx(4.0,4.9,.3,T(0,2.45,-.7),"3A2410",.02); sc.bx(2.2,4.3,.1,T(0,2.15,-.45),"FFC96B",.03,emis=1.1)
        q=E_(t,b("d")+.1,hy+.35) if not w_ else E_(t,b("w")-.1,W("w","too")+.1); mk=T(-3.4*(1-min(1,q*1.5)),.12*abs(sin(ph())),3.8-4.6*max(0,(q-.4)/.6))@RY(pi*.62 if q<.6 else pi)
        if q<.97: (wife if w_ else dave)(sc,mk,"smirk" if not w_ else "happy",walk(ph()))
        t>mor-.7 and pb_(sc,t,mor-.55,0,7.8,1.6,("ALL NIGHT?!",),"8B45E0",6.8,2.0,b("w")-.1)
        [sc.sp(.16,.16,.16,T(-14+28*H(i),12+12*H(i+40),-22),"FFFFFF",emis=3) for i in range(30)]; sc.sp(1.5,1.5,.8,T(4.6,16.6,-16),"FFF6D8",emis=2.4)
    elif t<b("h")+2 and t<b("i")-.0 or b("m")-.6<t<b("n")-.1:
        fl=b("m")-.6<t; g=t>=pul-.05 and not fl
        if g or fl and t>see-.35: castle(sc,t,flags=not fl)
        haywall(sc,t,t0=pul if g else None); sheet(sc,1.,0 if not g else min(1.4,(t-pul)*1.6)) if not g or t<pul+.9 else 0
        if fl:
            for i,x in enumerate((-2.6,2.4)): civ(sc,i+1,T(x,0,3.8)@RY(pi-.5+1.0*i if t<see-.6 else pi),"flat",dict(la=(1.9,-.2,1.2),ra=(1.9,-.2,1.2)))
            bub(sc,t,W("m","complain")-.1,-.9,8.4,3.2,("WHAT HOUSE?",),"2B6BF3",6.0,2.0,see-.3); return
        if t<b("f"):
            n,t0=(1,y1) if t<y2-.1 else (2,y2) if t<y3-.1 else (3,y3); board(sc,T(0,14.6,.6)@S(P(t,t0-.1)),("%d YEAR%s"%(n,"" if n==1 else "S"),),"2B6BF3",7.6,2.2); a=(t-b("e"))*4.6; sc.sp(1.1,1.1,.5,T(-6.5*math.cos(a),17+3.4*abs(sin(a)),-12),"FFE45C",emis=1.5); cow(sc,T(2.4,0,3.6)@RY(.2),.8,t); dave(sc,T(-2.8,0,3.4)@RY(.2),"smirk",NOD)
        elif t<b("g")-.1:
            for i,x in enumerate((-2.7,2.7)): civ(sc,i*2+1,T(x,0,3.6)@RY(.5-1.0*i),"flat" if t<cow_ else "shock",dict(la=(.5,.1,.6),ra=(2.2,-.2,1.6)))
            bub(sc,t,smb-.25,-.5,9.0,2.4,("HIDING?",),"8B45E0",5.4,1.9,cow_-.45); r=B(t,cow_-.3,.3)
            if r>.02: cowh(sc,T(0,7.4+7.2*r,-2.2)@RZ(.08*sin(t*6))@S(3.0),t); pb_(sc,t,cow_-.05,0,8.2,1.8,("BIG COW?",),"DC2626",5.6,1.9)
        else:
            if t<b("h")+.15: dave(sc,T(-3.6+.0,0,3.8)@RY(.3 if not g else .7),"happy",dict(la=(2.0,.1,.4),ra=(2.0+.4*sin(t*14),.1,.4))); 
            pb_(sc,t,fou-.1,-.8,9.6,1.7,("4 YEARS LATER",),"8B45E0",6.8,2.0,pul+.05)
            if t>b("h")+.15: dave(sc,T(-1.9,0,3.8),"happy",CHEER(t)); conf(sc,t,cas,0,2,50)
    elif t<b("j")+.3:
        castle(sc,t); dave(sc,T(-1.9,0,3.8),"happy",CHEER(t)); wife(sc,T(1.9,0,3.8),"happy",CHEER(t,2)); conf(sc,t,cas,0,2,50)
        pb_(sc,t,two-.05,-2.1,13.4,1.0,("2 TOWERS",),"F97316",5.0,1.6,can_-.15); 
        for i in range(2): q=t-can_-.12-.3*i; x=-1.2+2.4*i; 0<q<.5 and (sc.sp(.9*(1-q*2)+.05,.9*(1-q*2)+.05,.6,T(x,7.8,-.4),"FFB020",emis=2)); puff(sc,t,can_+.12+.3*i,(x,7.8,0),14,"FFFFFF",6,.8,.7)
        pb_(sc,t,bed-.05,0,14.0,0,("4 BEDROOMS",),"2B6BF3",7.4,2.0)
    elif t<b("p")+.5:
        castle(sc,t); ang=t>fur-.3; j=hop(t,.5,13) if ang and t<b("o") else 0
        no=t>nop-.1; dave(sc,T(-2.2,0,3.6)@RY(.45),"happy" if t<b("o") else "smirk",CHEER(t) if t<fur-.2 else NOD if t<b("o") else dict(la=(.5,.1,1.9),ra=(1.7,.1,.2)))
        t<gen+1 and sc.sp(0.01,.01,.01,T(0,-3,0),"FFFFFF"); pb_(sc,t,gen-.05,0,14.2,.4,("GENIUS!",),"16A34A",7.0,2.3,fur-.1)
        council(sc,T(2.5,j,3.6)@RY(-.45),"angry" if t>gen else "flat",dict(la=(2.6,.1,.5+.3*sin(t*15)),ra=(2.6,-.1,.5-.3*sin(t*15))) if ang else NOD)
        ang and [sc.sp(.3+.25*q,.3+.25*q,.3,T(2.5+s*(.9+1.3*q),5.2+j+1.6*q,3.6),"FFFFFF") for s in(-1,1) for i in range(3) for q in[(t*2.2+i/3)%1]]
        bub(sc,t,kno-.1,1.0,11.0,2.0,("KNOCK IT","DOWN!"),"DC2626",6.0,3.0,nop-.15,1); bub(sc,t,nop-.1,-1.5,9.6,4.4,("NOPE.",),"16A34A",3.8,1.6)
    elif t<b("u")-.1: 
        castle(sc,t); pb_(sc,t,eng-.1,0,15.4,.0,("ENGLAND, 2006",),"1E3A8A",9.6,2.3); dave(sc,T(-1.9,0,3.8),"happy",CHEER(t)); wife(sc,T(1.9,0,3.8),"happy",CHEER(t,2)); cow(sc,T(5.4,0,2.4),.7,t)
    else:
        f0=b("u")+.45
        if t<f0+2.0: castle(sc,t,f0)
        [puff(sc,t,f0+.35+.16*i,(-4+8*H(i),.8+1.2*H(i+2),0),10,"D9CDB4",7,.9,.7) for i in range(11)]
        [sc.bx(.9+.5*H(i),.5,.7,T(-4.6+9.2*H(i+1),.22,-3+2.4*H(i+5))@RY(i),ST if i%2 else "8F7756",.08) for i in range(18) if t>f0+.6]
        if t<b("v")-.1: dave(sc,T(-3.0,0,3.8)@RY(.5),"shock" if t>f0-.1 else "flat",UP if t>f0-.1 else None); council(sc,T(3.0,0,3.8)@RY(-.4),"smirk",NOD)
        else:
            bale(sc,T(0,.75,3.2),0,1.25); fell=t>vh+.08; dave(sc,T(0,-.42,3.6),"sad" if t<exc else "flat" if not fell else "shock",dict(la=(.5,.1,.5),ra=(.5,.1,.5),ll=(1.45,1.3),rl=(1.45,1.3)))
            for i in range(9):
                u=min(1,max(0,(t-vh+.3-.07*i)/.34)); x=(0,-2.5,2.5,-2.0,2.2,0,-3.4,3.4,0)[i]; y=(5.65,.6,.6,1.85,1.85,6.9,.6,.6,8.1)[i]; z=(3.5,3.6,3.6,3.4,3.4,3.4,2.4,2.4,3.4)[i]; u>0 and bale(sc,T(x,y+14*(1-u*u),z)@RZ(.1*sin(i*5)+(1-u)*2),i)
            puff(sc,t,vh+.1,(0,5.6,3.8),16,"F0CB55",6)
def inside(sc,t):
    X=I; room(sc,X,"8C5A6B","8A5A33",26); [sc.bx(.5,18,.3,T(X-11+3.7*i,9,-7.0),"5B3240",.03) for i in range(7)]
    # window full of hay
    wx=X+1.9; sc.bx(6.6,6.4,.3,T(wx,9.6,-6.9),"4A2A14",.08); sc.bx(5.9,5.7,.1,T(wx,9.6,-6.72),"6B4A12",0); [bale(sc,T(wx-2.0+2.0*c+(.0 if r%2 else .0),7.45+1.1*r,-6.5)@S(.96,.88,.3),r*3+c) for r in range(5) for c in range(3)]; [sc.bx(.28,6.2,.3,T(wx+q,9.6,-6.0),"F3EAD2",.03) for q in(-3.05,0,3.05)]; [sc.bx(6.4,.28,.3,T(wx,9.6+q,-6.0),"F3EAD2",.03) for q in(-2.95,0,2.95)]; [sc.bx(1.2,7.0,.4,T(wx+q*3.9,9.4,-5.8),"DC2626",.15) for q in(-1,1)]; sc.bx(9.4,.3,.3,T(wx,13.1,-5.7),GOLD,.05)
    sofa(sc,T(X-2.6,0,.6)@S(1.45),"2B6BF3"); v=t>vie-.2
    tea=lambda q:(sc.cy(.34,.55,q@T(0,-.1,.25)@RX(-1.2),"FFFFFF",n=16))
    dave(sc,T(X-3.6,.75,1.7)@RY(.35 if not v else .8),"happy",dict(la=(.5,.1,.6),ra=(1.5+.25*sin(t*5),.0,.9),ll=(1.4,1.2),rl=(1.4,1.2),iry=tea)); wife(sc,T(X-1.2,.75,1.7)@RY(-.1 if not v else .6),"happy",dict(la=(.5,.1,.6),ra=(.5,.1,.6),ll=(1.4,1.2),rl=(1.4,1.2)))
    pb_(sc,t,liv-.1,X-1.2,11.2,-2.0,("HOME SWEET HOME",),"F97316",7.4,1.9,vie-.35); pb_(sc,t,vie-.05,X+1.8,13.3,-4.6,("LOVELY VIEW",),"16A34A",5.8,1.6)
def rule(sc,t):
    X=L; room(sc,X,"3F7FA6","8A6B45",26)
    if t<b("l")-.02:
        sc.bx(8.4,3.0,2.6,T(X,1.5,-.6),"8A5A33",.08); council(sc,T(X+2.2,.6,-2.8),"flat",dict(la=(1.2,.1,.5),ra=(1.4,.1,.5))); dave(sc,T(X-3.0,0,2.2)@RY(.6),"smirk",dict(la=(1.0,.9,.9),ra=(1.0,.9,.9)))
        m=T(X,10.6,-3.4)@S(P(t,b("k")+.3)); paper(sc,m,6.6,6.4,4,3); plate(sc,m@T(0,2.3,.12),5.6,1.3,("CASTLE PLAN",),"FFFDF5","14161F",.5); sc.bx(2.4,1.3,.1,m@T(0,-1.4,.12),ST,.03); [sc.bx(.8,2.2,.1,m@T(q*1.5,-1.1,.14),"8F7756",.03) for q in(-1,1)]
        g=B(t,per-.1,.16); g>.02 and board(sc,m@T(0,-.3,.7)@RZ(.16)@S(min(1.25,1.9-.9*min(1,g))),("NO PERMISSION",),"DC2626",7.2,2.0)
    else:
        m=T(X,10.0,-3.6)@S(P(t,rul-.2)); sc.bx(9.2,10.6,.4,m,"6B3E1F",.15); sc.bx(8.6,10.0,.2,m@T(0,0,.2),"FFF7E0",.05); plate(sc,m@T(0,3.8,.34),7.6,1.6,("THE RULE",),"FFF7E0","14161F",.5)
        for ls,t0,y,c in((("4 YEARS",),f4,1.7,"2B6BF3"),(("NO COMPLAINTS",),cmp_-.15,-.8,"8B45E0"),(("YOU KEEP IT!",),kp,-3.3,"16A34A")): t>t0-.12 and board(sc,m@T(0,y,.6)@S(P(t,t0-.12)),ls,c,7.8,2.1)
        dave(sc,T(X-2.6,hop(t,.35,11)*(t>kp),2.6)@RY(.3),"smirk" if t<kp else "happy",dict(la=(.4,.1,.5),ra=(1.0,.1,1.9)) if t<kp else CHEER(t))
def judge(sc,m,kind,q): 
    h=k.person(sc,m,"14161F",kind,1,dict(la=(.6,-.2,2.0) if q<.05 else (1.3,.1,.5),ra=(2.7-1.5*q,.1,.3),iry=lambda n:(sc.bx(.16,1.6,.16,n@T(0,-.8,.1),"8A5A33",.02),sc.cy(.32,1.0,n@T(0,-1.6,.1)@RZ(pi/2),"6B3E1F",n=14))),hair="F3F4F6",legs="14161F"); [sc.sp(.36,.42,.36,h@T(z*.72,-.1-.42*i,0),"F3F4F6") for z in(-1,1) for i in range(3)]; sc.bx(1.5,.5,1.4,h@T(0,.62,0),"F3F4F6",.2)
def court(sc,t):
    X=Q; sc.bx(26,20,.5,T(X,10,-7.6),"8A5A33",.05); sc.bx(26,.3,16,T(X,0,-.6),"6B3E1F",.03); [sc.bx(4.2,13,.3,T(X-10.2+5.1*i,8,-7.2),"A9713F",.1) for i in range(5)]
    sc.bx(9.0,5.4,3,T(X,2.7,-5.0),"6B3E1F",.12); sc.bx(9.6,.5,3.4,T(X,5.6,-5.0),"4A2A14",.08); sc.cy(1.1,.2,T(X,3.2,-3.4)@RX(pi/2),"FFC928",n=26,spec=1.2)
    hit=max([E_(t,q-.3,q-.03)-E_(t,q+.25,q+.5) for q in(prt,los)]); judge(sc,T(X,3.7,-6.0),"flat" if t<los else "angry",hit)
    bale(sc,T(X,6.55,-4.0) if t<b("r") else T(X-3.0,6.55,-4.2),0,1.05) if t<b("q") else bale(sc,T(X-3.4,6.45,-4.2),0,.95)
    if thk-.15<t<b("q")-.05: m=T(X+2.6,13.2,-4.6)@S(P(t,thk-.1)); sc.sp(2.3,1.6,.5,m,"FFFFFF",emis=.2); [sc.sp(r,r,.3,T(X+x,y,-4.8),"FFFFFF",emis=.2) for r,x,y in((.35,1.5,11.3),(.22,1.15,10.6))]; bale(sc,m@T(0,0,.7)@RY(t*2),1,1.0)
    lose=t>los-.05; [sc.bx(3.4,1.4,2.4,T(X+q*3.0,.7,-.2),"4A2A14",.08) for q in(-1,1)]
    dave(sc,T(X+3.0,1.4,-.2)@RY(-.3),"smirk" if t<prt else "shock" if t<b("s") else "angry" if not lose else "sad",NOD if t<prt else UP if t<b("s") else dict(la=(1.6+.5*sin(t*11),.1,.5),ra=(1.9-.5*sin(t*11),.1,.5)) if not lose else None)
    council(sc,T(X-3.0,1.4+(hop(t,.5,11) if lose else 0),-.2)@RY(.3),"flat" if t<prt else "happy" if lose or t<b("s") else "angry",NOD if t<b("s") else dict(la=(1.6-.5*sin(t*11),.1,.5),ra=(1.9+.5*sin(t*11),.1,.5)) if not lose else CHEER(t))
    pb_(sc,t,prt-.1,X,14.6,-2.8,("HAY =","BUILDING WORK"),"DC2626",8.4,3.8,b("r")-.05)
    pb_(sc,t,fin-.3,X,15.2,-2.8,("NOT FINISHED!",),"F97316",8.6,2.2,b("s")-.05)
    if f42-.15<t<b("s")-.05: z=t>cnt-.1; board(sc,T(X,12.4,-2.6)@S(P(t,cnt-.1 if z else f42-.1)),("0 YEARS",) if z else ("4 YEARS",),"DC2626" if z else "2B6BF3",7.6,2.3)
    if b("s")-.05<t<b("t")+.4:
        n=min(9,1+int(max(0,(t-b("s"))/(ten+.25-b("s")))*8.99)); not lose and board(sc,T(X,14.0,-2.8),("YEAR %d"%n,),"8B45E0",7.6,2.4); pb_(sc,t,los-.08,X+1.5,11.6,.2,("HE LOSES",),"DC2626",6.6,2.2)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,20,L=760,road=False); clouds(sc,t,cx); [stage.tree(sc,-120+9.3*i,-19-6*H(i),1.5+.5*H(i+1),i) for i in range(28) if abs(-120+9.3*i-cx)<30]; [sc.sp(26,9+3*H(i),12,T(-110+34*i,-1.5,-52),("5FB548","6CC253")[i%2]) for i in range(8) if abs(-110+34*i-cx)<70]
    if abs(cx)<24: [ (sc.bx(.35,1.9,.35,T(x,.95,-9),"8A5A33",.04),sc.bx(2.8,.24,.16,T(x+1.4,1.5,-9),"A9713F",.03),sc.bx(2.8,.24,.16,T(x+1.4,.8,-9),"A9713F",.03)) for x in np.arange(-19.6,19.6,2.8)]
    if vis(F): farm(sc,t)
    if vis(I): inside(sc,t)
    if vis(L): rule(sc,t)
    if vis(Q): court(sc,t)
    d0=dict(k.DAY,fog=.002,sun=(.25,.5,.83)); n0=dict(d0,sunc=(.34,.40,.62),amb=(.24,.28,.50),gnd=(.12,.12,.2),top=(.02,.03,.14),hor=(.10,.13,.34)); nq=E_(t,b("d")-.15,b("d")+.4)-E_(t,b("e")-.15,b("e")+.25); env=mixenv(d0,n0,nq) if nq>.01 else d0
    return sc,add(e,add(shake(t,per,.2,.3),add(shake(t,prt,.25,.3),add(shake(t,los,.3,.35),shake(t,vh+.05,.3,.35))))),g,51,env,dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("pop",.1),("pop",.55),("pop",1.0),("pop",1.45),("boom",let),("whoosh",b("b")),("ding",hos-.2),("whoosh",blu-.3),("flip",blu+.1),("whoosh",b("c")),("pop",far-.1),("pop",lot-.2),("whoosh",b("d")-.1),("steps",wk_-.1),("squeak",hy),("boom",hy+.5),("pop",mor-.55),("steps",b("w")),("boom",b("w")+.95),("whoosh",b("e")-.1),("ding",y1),("ding",y2),("ding",y3),("pop",smb-.25),("up",cow_-.35),("horn",cow_),("whoosh",b("g")),("pop",fou-.1),("crash",pul+.05),("pops",pul+.3),("pops",pul+.7),("boom",cas),("cheer",cas+.05),("whoosh",two-.3),("pop",two),("boom",can_+.1),("boom",can_+.4),("ding",bed),("whoosh",b("j")),("pop",liv-.1),("up",vie-.2),("ding",jh),("whoosh",b("k")),("boom",per),("horn",per+.1),("whoosh",rul-.25),("ding",f4),("ding",cmp_),("ding",kp),("cheer",kp+.1),("whoosh",b("m")),("pop",W("m","complain")-.1),("whoosh",see-.35),("whoosh",b("n")),("ding",gen),("machine",fur-.2),("horn",kno),("pop",nop-.1),("whoosh",b("p")),("boom",jud),("pop",thk-.1),("boom",prt),("crowd",prt+.1),("pop",fin-.3),("ding",f42),("sad",cnt),("whoosh",b("s"))]+[("click",b("s")+.12*i) for i in range(9)]+[("boom",los),("sad",los+.15),("whoosh",b("t")),("ding",eng),("crash",b("u")+.55),("boom",b("u")+.8),("crash",b("u")+1.1),("boom",b("u")+1.4),("whoosh",b("v")-.1),("whoosh",exc),("boom",vh+.05),("pops",vh+.2),("squeak",vh+.5)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
