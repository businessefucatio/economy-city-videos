import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
two=W("a","two"); big=W("a","big"); emp=W("a","empty"); pnt=W("b","paint"); ppl=W("b","people"); dot=W("b","dot"); opn=W("c","opens"); sta=W("c","stares"); d1=W("d","did"); d2=W("d","did",1); d3=W("d","is"); cow=W("d","cow"); nop=W("e","nope"); fin=W("e","finished"); lau=W("f","laughing"); hng=W("f","hangs"); wal=W("f","wall"); wlk=W("g","walk"); noth=W("g","nothing"); bigp=W("h","big"); whe=W("hh","where's"); six=W("hh","sixty"); mk=W("i","make"); rea=W("i","real"); row=W("j","rows"); bnk=W("j","banknotes"); ear=W("jj","earn"); tw2=W("k","two"); len_=W("k","lend"); mou=W("k","mountain"); ins=W("k","inside"); frm=W("l","frames"); csh=W("l","cash"); ide=W("l","idea"); gue=W("m","guess"); tak=W("n","take"); run_=W("n","run"); sig=W("o","signed"); giv=W("o","give"); brk=W("p","breaking"); art=W("p","art"); crt=W("q","court"); nic=W("q","nice"); pay=W("q","pay"); nal=W("r","not"); kee=W("r","keep"); fou=W("r","four"); why=W("s","why"); did=W("s","did"); fee=W("s","fee"); dnk=W("t","denmark"); t21=W("t","twenty"); got=W("u","got"); nt2=W("u","nothing"); tri=W("v","tricked"); wro=W("v","wrote"); lab=W("v","label")
O,R,Q,G,V,M,C_,J=0.,56.,112.,190.,250.,310.,370.,430.
CAM=autocam([(0,O,18.5,6.7),(emp-.5,O,17.2,6.7),(b("b")-.1,O+22,17,6.0),(dot-.35,O+22,16.6,6.3),(b("c")-.1,R,20.5,6.3),(sta-.4,R,19,6.0),(d1-.2,Q,19,6.0),(d2-.05,Q+22,19,6.0),(d3-.1,Q+44,19,6.2),(b("e")-.4,O+22,20,6.6),
(b("f")-.1,G,16.5,5.6),(hng-.15,G,21,7.0),(b("g")-.1,G,20,6.6),(noth-.5,G,17,6.2),(b("h")-.1,V,17,5.6),(b("hh")-.1,V,20,6.4),(six-.2,V,18,6.3),(b("i")-.1,M,19,6.1),(rea-.3,M,21.5,7.4),(b("j")-.1,M,20,7.8),(b("jj")-.1,M,21.5,7.4),
(b("k")-.1,M+24,20,6.4),(mou-.35,M+24,22.5,7.4),(b("l")-.1,M+24,20,6.4),(ide-.55,M+24,17,6.2),(b("m")-.1,G,20.5,6.9),(tak-.12,G,21.5,7.2),(b("o")-.1,C_,20,6.4),(giv-.15,C_,19.5,6.7),(b("p")-.1,C_,19.5,6.4),(art-.3,C_,18,6.4),
(b("q")-.1,J,21.5,7.2),(nic-.15,J,18,8.0),(pay-.15,J,21,6.9),(b("r")-.1,J,20,6.2),(kee-.1,J,18.5,6.2),(b("s")-.1,G,20.5,6.9),(fee-.5,G,19,6.6),(b("t")-.1,O,25,8.2),(t21-.1,O,22,7.6),(b("u")-.1,M+24,20,6.4),(nt2-.8,M+24,21.5,6.9),(b("v")-.1,G,20,6.6),(wro-.1,G,18.5,6.6)],END)
def blank(sc,m,w_=3.6,h=4.6,fr="FFC928"): sc.bx(w_+.7,h+.7,.35,m,fr,.1,spec=.8); sc.bx(w_,h,.1,m@T(0,0,.18),"FFFFFF",.02,emis=.12)
def notes(sc,m,w_,h,c,r,q=1.,fr="FFC928"):
    sc.bx(w_+.7,h+.7,.35,m,fr,.1,spec=.8); sc.bx(w_,h,.1,m@T(0,0,.18),"14532D",.02); cw,ch=w_/c,h/r; n=int(c*r*q+.01)
    for i in range(n): x=-w_/2+cw*(i%c+.5); y=h/2-ch*(i//c+.5); sc.panel(cw*.92,ch*.86,m@T(x,y,.26),k.note(),.35)
def boss(sc,m,kind="flat",pose=None,**q): return k.person(sc,m,"6D28D9",kind,1,pose,hair="8A8F99",extra="stache",legs="1E1B4B",**q)
def staff(sc,i,m,kind="shock",pose=None): return k.person(sc,m,"0E7490",kind,i,pose,hair=["3A2418","111111","D9A441"][i%3],hat="bun" if i==1 else None,legs="1F2937")
def sack(sc,m,s=1.): m=m@S(s); sc.sp(1.1,1.15,.95,m,"D6B06B"); sc.cy(.4,.45,m@T(0,1.15,0),"B08A48",1.3); plate(sc,m@T(0,-.05,.97),1.0,1.0,("£",),"D6B06B","14532D",.4)
HM=lambda t,i:dict(la=(1.2,-.5,1.4),ra=(2.05+.08*sin(t*6+i),-.35,1.45))
SHR=dict(la=(.9,1.0,1.1),ra=(.9,1.0,1.1)); CRS=dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))
def museum(sc,X,t):
    m=T(X,0,-7); sc.bx(19,.8,7,m@T(0,.4,1),"C9C2B0",.05); sc.bx(17,.8,6,m@T(0,1.1,.6),"D8D2C2",.05); sc.bx(16,9.6,5,m@T(0,6.2,-1),"0F766E",.06)
    [sc.cy(.6,7.6,m@T(x,5.2,2.2),"F59E0B",.9) for x in(-6.6,-3.6,3.6,6.6)]; sc.bx(17.4,2.4,4.6,m@T(0,10.2,.6),"B45309",.08); t>10 and plate(sc,m@T(0,10.2,2.95),9.0,1.9,("MUSEUM",),"1E3A8A","FFFFFF",.5)
    [sc.bx(16.6-3.2*i,.62,4.2,m@T(0,11.6+.6*i,.4),"C2410C",.05) for i in range(5)]; sc.bx(4,6.4,.3,m@T(0,4.6,1.6),"5B2A12",.04)
def outside(sc,t):
    X=O; sc.bx(46,.12,30,T(X,.0,-2),"D9C9A8",0); 
    if abs(CAM(t)[3]-X)<14:
        museum(sc,X,t); [stage.tree(sc,X+q*11,-5,1.3,i) for i,q in enumerate((-1,1))]
        if t<b("b")+.3:
            y=.14*abs(sin(t*9)); u=min(t,emp); x=X-.8+.2*u
            dave(sc,T(x,y,1.4)@RY(.25),"smirk",dict(walk(t*9,.55),la=(2.85,.05,.2),ra=(2.85,.05,.2))); blank(sc,T(x+.2,y+7.75,1.5)@RY(.1+.06*sin(t*5))@RZ(.05*sin(t*9)),5.8,3.8); board(sc,T(X,12.5,-2.2),('MUSEUM',),'1E3A8A',7.6,2.0)
            civ(sc,2,T(x+2.9,.14*abs(sin(t*9+1)),-.7)@RY(.2),"flat",dict(walk(t*9+1,.5),la=(1.5,0,.3),ra=(1.5,0,.3))); blank(sc,T(x+3.0,3.0+y,.5)@RY(.1)@RZ(.04*sin(t*9)),2.7,2.9,"DC2626")
        elif t>b("t")-.4:
            for q in(-1,1):
                sc.cy(.12,9,T(X+q*3.7,4.5,1.0),"9AA2B2",n=8); [sc.bx(.52,2.2,.1,T(X+q*3.7+.4+.5*i,7.7+.14*sin(t*6+i*.9),1.0),"DC2626",.0) for i in range(5)]; sc.bx(2.6,.36,.14,T(X+q*3.7+1.4,7.7,1.0),"FFFFFF",0); sc.bx(.36,2.2,.14,T(X+q*3.7+1.05,7.7,1.0),"FFFFFF",0)
            dave(sc,T(X,.3*abs(sin(t*8)),2.2),"happy",UP); pb_(sc,t,dnk-.12,X,13.6,-1.5,("DENMARK, 2021",),"DC2626",9.0,2.2)
    X=O+22
    if abs(CAM(t)[3]-X)<12:
        room(sc,X,"DB2777","8A5A33",21); e=t>b("e")-.4; blank(sc,T(X,6.6,-3.6),7.6,7.0)
        if not e:
            u=(t-b("b")); mx=X+2.2*sin(u*2.6); my=6.9+1.3*sin(u*3.7); m=T(mx,my,-1.6)@RZ(-.5); [sc.sp(.13,.13,.13,m@T(1.25*math.cos(a),1.25*sin(a),0),"14161F") for a in np.arange(0,2*pi,pi/14)]; sc.cy(.2,2.0,m@T(0,-2.2,0),"8A5A33",n=12); sc.cy(1.15,.05,m@RX(pi/2),"BFE8FF",n=26,spec=2.)
            civ(sc,0,T(X-3.1,0,.6)@RY(.6),"shock",UP); 
            for t0,x,ls in((pnt,-2.4,"PAINT"),(ppl,2.4,"PEOPLE")): 
                pb_(sc,t,t0-.12,X+x,11.8,-1.8,(ls,),"14161F",4.3,1.7); t>t0+.1 and [sc.bx(4.0,.35,.3,T(X+x,11.8,-1.3)@S(P(t,t0+.1))@RZ(a),"DC2626",.04) for a in(-.35,.35)]
            if t>dot-.15: g=P(t,dot-.12); [sc.sp(.12,.12,.06,T(X+2.9*math.cos(a),0+6.6+2.2*sin(a),-3.2),"DC2626") for a in np.arange(0,2*pi,pi/12)] if 0 else None
        else:
            dave(sc,T(X-2.4,0,1.4)@RY(.3),"flat" if t<fin-.1 else "happy",CRS if t<fin-.1 else dict(la=(.4,.1,.5),ra=(2.7,.2,.2))); pb_(sc,t,nop-.05,X,11.9,-1.8,("NOPE.",),"DC2626",6.0,2.0,fin-.12); pb_(sc,t,fin-.1,X,11.9,-1.8,("FINISHED!",),"16A34A",8.0,2.0); conf(sc,t,fin,X,0,30)
def unbox(sc,t):
    X=R; room(sc,X,"0F766E","9A7B4F",24); q=E_(t,opn-.25,opn+.35)
    for s,w_,c in((-1,3.5,"FFC928"),(1,3.0,"DC2626")):
        x=X+s*2.45; sc.bx(4.3,2.6,2.2,T(x,1.3,-2.2),"C08A4E",.05); [sc.bx(4.4,.25,2.3,T(x,y,-2.2),"8A5A33",.03) for y in(.3,2.3)]; blank(sc,T(x,2.2+4.3*q,-2.3)@RZ(.03*sin(t*6+s)),w_,4.4,c)
        sc.bx(4.4,.25,2.3,T(x+s*3.2*q,2.75+5.5*sin(min(pi,q*pi))*.5-2.4*q,-2.2+.5*q)@RZ(-s*2.2*q),"8A5A33",.04)
    puff(sc,t,opn-.1,(X,3,-1),16,"F3E8D2",7); stare=t>W("c","everybody")-.1
    for i,(x,z) in enumerate(((-2.9,1.2),(2.9,1.1))): staff(sc,i,T(X+x,0,z)@RY((2.5 if x<0 else -2.5) if t<opn else (.5 if x<0 else -.5)),"flat" if t<opn else "shock",dict(la=(1.6+.3*sin(t*12),0,.3),ra=(1.6-.3*sin(t*12),0,.3)) if t<opn else UP if not stare else HM(t,i))
    boss(sc,T(X,0,2.0),"flat" if t<opn else "shock",dict(la=(.4,.1,.5),ra=(.4,.1,.5)) if t<opn else HM(t,2) if stare else UP); [board(sc,T(X-2.9+2.9*i,8.6+.2*sin(t*6+i),.8)@S(P(t,sta-.3+.12*i)),("?",),"8B45E0",1.6,1.8) for i in range(3) if t>sta-.35]
def quiz(sc,t):
    X=Q; room(sc,X,"C2410C","6B4A2F",20); dave(sc,T(X,.12*abs(sin(t*9)),1.4),"shock",dict(la=(2.5,0,1.8),ra=(2.5,0,1.8))); pb_(sc,t,d1-.05,X,9.8,-2,("FORGOT?",),"2B6BF3",7.0,2.0); [sc.sp(.12,.2,.12,T(X+q*(1.0+.8*((t*2)%1)),5.6+.8*((t*2)%1),2.0),"7DD3FC") for q in(-1,1)]
    Y=Q+22; room(sc,Y,"16A34A","6B4A2F",20); m=T(Y+1.7,5.6+.3*abs(sin(t*16)),2.0)@RZ(2.7); dave(sc,T(Y-.6,0,1.2)@RY(.35),"sad",dict(la=(1.5,-.2,.8),ra=(2.2+.25*sin(t*16),-.1,.4))); sc.cy(.8,1.5,m,"D7DCE3",n=20,spec=1.); sc.cy(.7,.1,m@T(0,.76,0),"4B5563",n=20); u=(t*2.2)%1; sc.sp(.12,.18,.12,T(Y+2.0,4.6-3*u,2.2),"2B6BF3"); [(sc.cy(.6,1.1,T(Y+x,.55,2.4)@RZ(0),"D7DCE3",n=18),) for x in(3.2,-3.4)]; pb_(sc,t,d2-.05,Y,9.8,-2,("NO PAINT LEFT?",),"DC2626",8.2,2.0)
    Z=Q+44; sc.bx(20,.2,18,T(Z,.0,-1),"FFFFFF",0,emis=.1); sc.bx(24,20,.4,T(Z,10,-8),"7CC4F0",0); [stage.tree(sc,Z+q*6.6,-5.5,1.2,i) for i,q in enumerate((-1,1))]; [sc.sp(.14,.14,.14,T(Z-7+14*H(i),14-((t*3.5+14*H(i+3))%14),-3+6*H(i+5)),"FFFFFF",emis=.4) for i in range(60)]
    m=T(Z+.1,.1*abs(sin(t*8)),.6)@RY(-.7); sc.bx(4.4,2.3,2.0,m@T(0,3.0,0),"FFFFFF",.35); [sc.bx(.6,2.2,.6,m@T(x,1.0,z),"F3F4F6",.08) for x in(-1.6,1.6) for z in(-.6,.6)]; h=m@T(2.7,4.3,0)@RZ(.08*sin(t*6)); sc.bx(1.7,1.7,1.5,h,"FFFFFF",.3); sc.bx(.8,.95,1.3,h@T(1.0,-.4,0),"F9A8D4",.2); [sc.sp(.17,.2,.14,h@T(.82,.25,z),"0B0B10") for z in(-.42,.42)]; [sc.sp(.12,.14,.14,h@T(1.42,-.35,z),"BE5A86") for z in(-.3,.3)]; [sc.bx(.5,.3,.8,h@T(-.2,.4,z*1.1),"F3F4F6",.1) for z in(-1,1)]; [sc.cy(.16,.7,h@T(0,1.1,z*.5)@RX(z*.4),"E8C98A",.4,n=10) for z in(-1,1)]; sc.sp(.6,.4,.6,m@T(-.4,1.75,0),"F9A8D4"); sc.bx(.14,2.0,.14,m@T(-2.4,2.8,0)@RZ(-.25+.3*sin(t*7)),"F3F4F6",.03)
    pb_(sc,t,cow-.35,Z,10.6,-1.5,("COW IN SNOW?",),"8B45E0",8.2,2.0)
CX=(-2.5,2.4)
def gal(sc,t):
    X=G; sc.bx(40,.3,20,T(X,-.02,-1),"C08A4E",.02,spec=.6); sc.bx(40,17,.5,T(X,8.5,-7.4),"0F5E8C",.05); sc.bx(40,.7,.7,T(X,.6,-7.0),"FFFFFF",.05); sc.bx(40,.6,.7,T(X,16.4,-7.0),"FFC928",.05); [(sc.cy(.35,.6,T(X+x,14.9,-4.6)@RX(-.5),"14161F",n=14),sc.sp(.24,.24,.2,T(X+x,14.6,-4.7),"FFF6D8",emis=2)) for x in CX]
    h0=t<b("g")-.05
    if t>hng-.2:
        for i,x in enumerate(CX): q=E_(t,hng-.1+.25*i,hng+.3+.25*i) if h0 else 1; q>.01 and blank(sc,T(X+x,9.4+8*(1-q),-6.8),(4.1,3.2)[i],(4.8,3.9)[i],("FFC928","DC2626")[i])
    if h0:
        l=t<hng-.1; boss(sc,T(X-.1,.35*abs(sin(t*13)) if l else 0,1.6),"happy",dict(la=(.9+.15*sin(t*26),-.35,1.5),ra=(.9-.15*sin(t*26),-.35,1.5)) if l else CHEER(t),nod=-.25+.2*sin(t*26) if l else 0)
        if l: [board(sc,T(X-3.0+6.0*(i%2)+.3*sin(t*7+i),5.6+1.9*(i//2)+.25*sin(t*9+i),-.5)@RZ(.2*(-1)**i)@S(P(t,lau-.35+.12*i)),("HA!",),("DC2626","16A34A","C2410C","8B45E0")[i],2.5,1.4) for i in range(4) if t>lau-.4+.12*i]
        else: [staff(sc,i,T(X+q*3.6,0,.4)@RY(-q*.4),"shock",UP) for i,q in enumerate((-1,1))]
    elif t<b("h")+.3:
        for i,(x,z) in enumerate(((-3.5,.6),(-1.2,1.8),(1.2,.8),(3.5,1.7))): q=E_(t,b("g")-.35+.08*i,wlk+.25+.08*i); civ(sc,i,T(X+x+(6 if x>0 else -6)*(1-q),.2*abs(sin(t*10+i))*(q<1),z)@RY((-1.2 if x>0 else 1.2)*(1-q)+(.25 if x<0 else -.25)),"flat",HM(t,i) if q>.97 else walk(t*10+i))
        pb_(sc,t,noth-.15,X,13.2,-4,("NOTHING",),"8B45E0",6.8,1.8)
    elif t<b("o")+.2:
        r=t>tak-.1
        if not r: [staff(sc,i,T(X+q*3.2,0,.9)@RY(-q*.3),"flat",HM(t,i)) for i,q in enumerate((-1,1))]; boss(sc,T(X,0,1.8),"flat",HM(t,2)); board(sc,T(X,9.2+.2*sin(t*5),-4)@S(1.15*P(t,gue-.2)),("???",),"DC2626",5.0,2.8)
        else:
            m=T(X,11.0,-4.0)@S(P(t,tak-.1)); sc.bx(9.0,4.6,.4,m,"FFC928",.1,spec=.8); plate(sc,m@T(0,0,.22),8.3,3.9,("TAKE THE MONEY","AND RUN"),"FFFFFF","14161F",.5)
            u=t-tak; x=X-7.5+8.6*u; dave(sc,T(x,.35*abs(sin(t*15)),2.2)@RY(1.15),"happy",dict(run(t*15),la=(2.6,.3,.3),ra=(2.6,.3,.3))); sack(sc,T(x,7.0*.92+.35*abs(sin(t*15)),2.0)@RZ(.1*sin(t*15)),1.25); [sc.bx(1.1,.08,.6,T(x-1.0-1.3*i-H(i),4.6-.5*i+.9*sin(t*6+i),2.0+H(i))@RZ(t*6+i)@RX(t*3+i),"4FBF70",.02) for i in range(7) if x-1.3*i>X-9]
            [staff(sc,i,T(X+q*3.4,0,-1.4)@RY(-q*.2),"shock",UP) for i,q in enumerate((-1,1))]
    elif t<b("t")+.3:
        g=t>fee-.35; boss(sc,T(X+1.9,0,1.5)@RY(-.45),"angry" if g else "flat",dict(la=(1.6,.1,.2),ra=(.4,.1,.5),ily=lambda q:bills(sc,q@T(0,-.2,.2)@RX(.5),4)) if g else CRS); dave(sc,T(X-1.9,0,1.5)@RY(.45),"happy" if g else "smirk",dict(la=(.4,.1,.5),ra=(1.6,-.1,.2)) if g else dict(la=(.4,.1,.5),ra=(2.75,.1,.1)))
        pb_(sc,t,why-.05,X,13.4,-4,("WHY?",),"DC2626",5.4,1.8,did-.2); t>did-.2 and [sc.bx(.42,L,.3,T(X+x+dx,11.2+dy,-5.4)@S(P(t,did-.15))@RZ(a),"16A34A",.05,emis=.2) for x in CX for L,dx,dy,a in((1.1,-.5,-.45,.75),(2.2,.35,-.1,-.6))]; pb_(sc,t,fee-.15,X,13.6,-2.5,("ARTIST'S FEE",),"16A34A",6.4,1.6)
    else:
        m=T(X,9.2,-5.6); w2=t>wro-.15; dave(sc,T(X-2.0,.3*abs(sin(t*9))*(t>lab),1.6)@RY(.35),"smirk" if t<lab else "happy",dict(la=(.4,.1,.5),ra=(2.5+.08*sin(t*10),.15,.1)) if t<lab else CHEER(t)); boss(sc,T(X+2.3,0,1.2)@RY(-.35),"flat" if not w2 else "shock",CRS if not w2 else dict(la=(2.4,-.1,1.7),ra=(2.4,-.1,1.7)))
        if w2: g=P(t,wro-.12); l=T(X,8.9,-2.4)@S(g); sc.bx(9.0,3.8,.3,l,"FFC928",.08,spec=.8); plate(sc,l@T(0,0,.17),8.4,3.2,("TAKE THE MONEY","AND RUN"),"FFFFFF","14161F",.5)
        pb_(sc,t,tri-.3,X,13.2,-4,("TRICKED?",),"DC2626",6.6,1.8,wro-.2)
def vault(sc,t):
    X=V; room(sc,X,"475569","6B7280",24); e=t>b("hh")-.15; q=E_(t,b("hh")-.2,whe-.1)
    sc.bx(6.6,6.6,3.4,T(X+1.1,4.4,-4.2),"94A3B8",.12); sc.bx(5.4,5.4,.2,T(X+1.1,4.4,-2.46),"1F2937",.04); [sc.bx(5.2,.18,.3,T(X+1.1,y,-2.35),"64748B",.02) for y in(3.6,5.4)]
    d=T(X+3.85,4.4,-2.3)@RY(1.9*q)@T(-2.75,0,.25); sc.bx(5.6,5.6,.5,d,"CBD5E1",.12,spec=1.); sc.cy(1.1,.3,d@T(0,0,.35)@RX(pi/2)@RY(t*3*(q<1)),"FFC928",n=8,spec=1.2); [sc.bx(2.8,.24,.24,d@T(0,0,.55)@RZ(a+t*2),"9AA2B2",.05) for a in(0,pi/2)]
    q>.5 and [sc.bx(.28*abs(sin(t*18+i))+.06,.3,.05,T(X+1.1+1.6*sin(t*1.7+i*2.1),4.6+1.4*math.cos(t*2.1+i*1.7),-1.2+.4*i)@RZ(.5*sin(t*3+i)),"FDE68A",.02) for i in range(4)]
    boss(sc,T(X-2.5,0,1.2)@RY(.5),"flat" if not e else "shock" if t<six else "angry",HM(t,1) if not e else UP if t<six else CRS); 
    pb_(sc,t,bigp-.15,X,10.6,-1.4,("PROBLEM!",),"DC2626",7.2,2.0,b("hh")-.15); pb_(sc,t,whe-.15,X,11.0,-1.4,("WHERE'S OUR",) ,"14161F",7.4,1.7); pb_(sc,t,six-.12,X,9.0,-1.0,("£60,000?!",),"DC2626",7.8,2.3)
def money(sc,t):
    X=M; Y=M+24
    if abs(CAM(t)[3]-X)<12:
        room(sc,X,"7C3AED","8A5A33",22); q=E_(t,b("i")+.3,b("j")-.2) if t<b("j")-.2 else 1; notes(sc,T(X,8.4,-4.4),7.4,6.6,5,8,q)
        a=int(40*q); xx=X-2.96+1.48*(a%5) if q<1 else X; w_=t<b("j")-.15
        dave(sc,T(X-2.6 if not w_ else X+1.6*sin(t*3),0,.8 if not w_ else -.2)@RY(.4 if not w_ else 2.6),"happy",dict(la=(2.6+.3*sin(t*14),.2,.2),ra=(2.6-.3*sin(t*14),.2,.2)) if w_ else dict(la=(.4,.1,.5),ra=(2.4,.2,.1)))
        pb_(sc,t,rea-.15,X,13.5,-2.2,("REAL MONEY",),"16A34A",8.0,1.9,b("j")-.1); pb_(sc,t,b("jj")+.05,X,13.5,-2.2,("ONE YEAR'S WAGES",),"C2410C",9.0,1.9)
        if b("j")-.15<t<b("jj")-.1: r=int((t-b("j"))*7)%8; sc.bx(7.7,.95,.08,T(X,8.4+3.3-.825*(r+.5),-4.05),"FFD23F",.02,emis=.7) if 0 else [sc.bx(7.7,.1,.1,T(X,8.4+3.3-.825*(r+j),-4.0),"FFD23F",.02,emis=1.) for j in(0,1)]
        if t>b("jj")-.1: civ(sc,3,T(X+2.8,.25*abs(sin(t*9)),.8)@RY(-.4),"happy",dict(la=(1.0,.1,.6),ra=(1.4+.5*sin(t*12),.1,.4),iry=lambda q_:(sc.cy(.13,1.5,q_@T(0,-.4,0),"8A5A33",n=8),sc.bx(1.1,.5,.5,q_@T(0,-1.1,0),"4B5563",.05)))); sc.cy(1.1,.6,T(X+2.8,.0,2.2),"4B5563",n=6)
    if abs(CAM(t)[3]-Y)<12:
        late=t>b("u")-.5; room(sc,Y,"0E7490" if not late else "BE185D","8A5A33",24)
        if not late:
            for s,w_,h_,c in((-1,2.9,3.8,"FFC928"),(1,2.5,3.2,"DC2626")):
                g=P(t,tw2-.15+.12*(s>0)); m=T(Y+s*3.0,9.8,-4.6)@S(g); sc.bx(w_+.7,h_+.7,.35,m,c,.1,spec=.8); sc.bx(w_,h_,.1,m@T(0,0,.18),"0A4A5C",.02)
            f=E_(t,len_-.1,mou+.45); f>.02 and cash(sc,Y+1.6,-1.6,f,0,.82)
            l=t>b("l")-.1; v=t>ide-.35; 
            if not l: boss(sc,T(Y+3.4,0,1.9)@RY(-.5),"happy",dict(la=(1.6+.2*sin(t*12),.1,.2),ra=(1.6-.2*sin(t*12),.1,.2)))
            dave(sc,T(Y-2.4,.3*abs(sin(t*11))*(v),1.6)@RY(.2),"shock" if (mou<t<b("l")-.1) else "flat" if not v else "smirk",UP if mou<t<b("l")-.1 else HM(t,0) if not v else dict(la=(.4,.1,.5),ra=(2.9,.1,.1)),yaw=0 if not l or v else .1 if t<csh-.45 else .9,nod=-.35 if l and t<csh-.45 else 0)
            if l and not v: xx=(Y-3.0,9.8) if t<csh-.4 else (Y+1.6,5.2); m=T(xx[0],xx[1]+3.0+.3*sin(t*12),-.2); sc.bx(.5,1.3,.4,m@T(0,.5,0),"FFD23F",.05,emis=.5); sc.bx(.9,.9,.4,m@T(0,-.3,0)@RZ(pi/4),"FFD23F",.05,emis=.5)
            v and bulb(sc,T(Y-2.4,8.0,1.6)@S(.8*P(t,ide-.3)))
        else:
            [bundle(sc,T(Y-2.6+1.75*(i%4)-.0,.45+.66*(i//4),1.6-.2*(i//4)),("4FBF70","45AE63")[i%2]) for i in range(8)]; dave(sc,T(Y,1.35,.3),"happy",CHEER(t))
            blank(sc,T(Y-2.7,9.6,-3.6)@RZ(.03*sin(t*4)),3.2,3.9); blank(sc,T(Y+2.5,9.6,-3.6)@RZ(-.03*sin(t*4)),2.7,3.3,"DC2626"); pb_(sc,t,got-.15,Y,13.4,-2.0,("£4,500",),"16A34A",6.2,2.0,nt2-.35); pb_(sc,t,nt2-.3,Y,13.4,-2.0,("FOR NOTHING!",),"DC2626",8.4,2.0); [sc.bx(1.1,.08,.6,T(Y-5+10*H(i),14-((t*4+14*H(i+3))%14),-1.5+2*H(i+5))@RZ(t*4+i)@RX(t*3+i),"4FBF70",.02) for i in range(14)]
def office(sc,t):
    X=C_; room(sc,X,"B45309","5B3A1E",22); p_=t>b("p")-.12
    def con(m,w_,sg=True):
        sc.bx(w_,5.4,.14,m,"FFFDF5",.04); plate(sc,m@T(0,2.0,.09),w_*.8,.9,("CONTRACT",),"FFFDF5","14161F",.4); [sc.bx(w_*(.8-.15*(i%2)),.16,.04,m@T(0,1.1-.42*i,.09),"B7BCC8",.01) for i in range(5)]; sg and (sc.bx(w_*.7,.07,.05,m@T(0,-1.9,.09),"14161F",0),plate(sc,m@T(0,-1.4,.1),w_*.6,.9,("DAVE",),"FFFDF5","2B6BF3",.4))
    if not p_:
        boss(sc,T(X+2.9,0,1.2)@RY(-.4),"angry",dict(la=(1.7+.15*sin(t*14),-.1,.1),ra=(.4,.1,.5)) if t<giv-.1 else dict(la=(1.6,0,.1),ra=(1.6,0,.1))); con(T(X-.2,8.6,-1.5)@RZ(.03*sin(t*4))@S(P(t,b("o")+.02)),4.4,t>sig-.1); dave(sc,T(X-2.9,0,1.4)@RY(.4),"flat" if t<giv else "shock",None); sig-.1<t<sig+.5 and puff(sc,t,sig-.1,(X,7,-1),8,"2B6BF3",4)
        pb_(sc,t,giv-.1,X,12.9,-1,("GIVE IT BACK!",),"DC2626",8.2,1.9)
    else:
        q=E_(t,brk-.05,brk+.3); f=t>art-.45; x0=(.55+1.0*q); 
        for s in(-1,1): m=T(X+s*x0,8.6,-2.6)@RZ(-s*.16*q); sc.bx(2.1,5.4,.14,m,"FFFDF5",.04); [sc.bx(1.6-.3*(i%2),.16,.04,m@T(0,1.5-.42*i,.09),"B7BCC8",.01) for i in range(8)]; [sc.bx(.36,.36,.13,m@T(-s*1.02,-2.3+.7*i,0)@RZ(pi/4),"FFFDF5",.01) for i in range(7)]
        sc.bx(7.4,6.6,.1,T(X,8.6,-3.0),"1E3A8A",.02) if f else None
        if f: g=P(t,art-.4); [sc.bx(8.0*g,.6,.5,T(X,8.6+q_*3.5,-2.6),"FFC928",.1,spec=.8) for q_ in(-1,1)]; [sc.bx(.6,7.4*g,.5,T(X+q_*3.9,8.6,-2.6),"FFC928",.1,spec=.8) for q_ in(-1,1)]
        dave(sc,T(X-1.7,0,1.4)@RY(.2),"smirk",dict(la=(1.9,.9*q,.3),ra=(1.9,.9*q,.3)) if not f else dict(la=(.4,.1,.5),ra=(2.7,.1,.1))); boss(sc,T(X+2.6,0,1.0)@RY(-.4),"shock",UP); pb_(sc,t,art-.12,X,13.2,-1.6,("ART!",),"8B45E0",5.4,1.8); puff(sc,t,brk,(X,8.6,-1),12,"FFFDF5",6)
def court(sc,t):
    X=J; room(sc,X,"7C4A21","5B3A1E",26,20); [sc.bx(.4,15,.3,T(X-10+4*i,8,-7),"5B3216",.03) for i in range(6)]; sc.bx(9.4,5.6,2.4,T(X,2.8,-4.6),"8A4B1F",.08); sc.bx(9.9,.4,2.8,T(X,5.7,-4.6),"A9642F",.06); 
    pn=t>nic-.1; pp=t>pay-.1; g=.5+.5*math.cos((t-(nic if t<pay-.2 else pay))*14) if (nic-.2<t<nic+.25 or pay-.2<t<pay+.35) else 0
    h=k.person(sc,T(X,4.4,-6.2),"17171C","flat" if not pn else "smirk" if not pp else "angry",0,dict(la=(.8,.1,.8),ra=(1.4+1.1*(1-g),.1,.4),iry=lambda q:(sc.cy(.12,1.4,q@T(0,-.1,.2)@RX(1.2),"8A5A33",n=8),sc.cy(.42,.9,q@T(0,.2,.8)@RZ(pi/2),"6B3E1F",n=14))),hair="F3F4F6",legs="17171C"); [sc.sp(.34,.34,.34,h@T(s*.85,.35-.42*i,-.1),"F3F4F6") for s in(-1,1) for i in range(4)]
    cur=t<b("r")-.1
    if cur:
        dave(sc,T(X-2.7,0,1.2)@RY(.35),"smirk" if t<pay else "shock",dict(la=(.4,.1,.5),ra=(.4,.1,.5)) if not pn else SHR if not pp else UP); boss(sc,T(X+2.8,.25*abs(sin(t*9))*pp,1.2)@RY(-.35),"flat" if not pp else "happy",dict(la=(.4,.1,.5),ra=(1.7,-.2,.1)) if not pp else CHEER(t)); pb_(sc,t,crt-.3,X,13.6,-4,("COURT",),"1E3A8A",6.0,1.8,nic-.12); pb_(sc,t,nic-.1,X,13.0,-3.6,("NICE TRY.",),"14161F",6.6,1.8,pay-.1); pb_(sc,t,pay-.1,X,13.0,-3.6,("PAY IT BACK!",),"DC2626",8.0,1.9)
    else:
        ke=t>kee-.2; q=E_(t,kee-.15,fou+.2); cash(sc,X+1.6+5.2*q,-.4,1,0,.78); boss(sc,T(X+3.6+5*q,0,1.6)@RY(-1.0+2.*(q>.02)),"happy",dict(la=(1.6,0,.1),ra=(1.6,0,.1))); dave(sc,T(X-1.7,.25*abs(sin(t*9))*(t>fou),1.4)@RY(.3),"sad" if not ke else "happy",None if not ke else dict(la=(.4,.1,.5),ra=(1.6,.0,.3),iry=lambda q_:bills(sc,q_@T(0,-.2,.2)@RX(.5),4)))
        ke and [bundle(sc,T(X+.6+1.7*i,.35,2.2)@S(P(t,kee-.1+.1*i))) for i in range(3)]; pb_(sc,t,nal-.15,X,12.9,-1.8,("NOT ALL OF IT",),"8B45E0",8.0,1.8,kee-.2); pb_(sc,t,fou-.15,X,12.2,-1.8,("KEEP £4,500",),"16A34A",7.4,2.0)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,215,L=1100,road=False); clouds(sc,t,cx)
    if cx<14: city(sc,t,cx,20,n=12,x0=-46,skip=[(-10,10)])
    for x,f,r in((O+11,outside,24),(R,unbox,11),(Q+22,quiz,34),(G,gal,18),(V,vault,11),(M+12,money,24),(C_,office,10),(J,court,12)):
        if abs(x-cx)<10+r: f(sc,t)
    sh=(0,0,0)
    for q in(nop,bigp,six,nic,pay): sh=add(sh,shake(t,q,.2,.3))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("steps",.1),("steps",.9),("squeak",.5),("whoosh",emp-.4),("ding",emp),("whoosh",b("b")),("pop",pnt),("pop",ppl),("squeak",dot),("whoosh",b("c")),("crash",opn),("sad",sta),("whoosh",d1-.1),("pop",d1),("whoosh",d2-.1),("squeak",d2+.2),("whoosh",d3-.1),("horn",cow),("whoosh",b("e")),("boom",nop),("ding",fin),("cheer",fin),("whoosh",b("f")),("crowd",lau-.1),("pops",lau),("boom",hng+.2),("boom",hng+.45),("whoosh",b("g")),("steps",wlk-.1),("sad",noth),("whoosh",b("h")),("boom",bigp),("whoosh",b("hh")),("squeak",b("hh")+.2),("machine",b("hh")),("boom",six),("whoosh",b("i")),("flip",mk),("coins",rea),("whoosh",b("j")),("pops",row),("pops",bnk),("bell",ear),("whoosh",b("k")),("pop",tw2),("coins",len_),("boom",mou+.2),("coins",mou+.3),("whoosh",b("l")),("pop",frm-.1),("coins",csh-.1),("ding",ide),("whoosh",b("m")),("pop",gue),("up",gue+.4),("boom",tak),("steps",tak+.1),("steps",run_),("coins",run_),("cheer",run_),("whoosh",b("o")),("pop",sig),("horn",giv),("whoosh",b("p")),("crash",brk),("ding",art),("whoosh",b("q")),("crowd",crt),("boom",nic),("boom",pay),("sad",pay+.2),("whoosh",b("r")),("pop",nal),("coins",kee),("ding",fou),("whoosh",b("s")),("pop",why),("ding",did),("coins",fee),("whoosh",b("t")),("ding",dnk),("cheer",dnk+.2),("whoosh",b("u")),("coins",got),("pop",nt2),("whoosh",b("v")),("pop",tri),("boom",wro),("ding",lab),("cheer",lab+.1)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
