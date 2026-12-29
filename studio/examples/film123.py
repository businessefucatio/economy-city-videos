import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
pay=W("a","pays"); jnk=W("a","junk"); bnk=W("a","bank"); pre=W("b","pretend"); adv=W("b","advert"); n95=W("b","ninety"); non=W("c","non"); prt=W("c","printed"); nic=W("c","nice"); stk=W("d","sticks"); jok=W("d","joke"); lau=W("e","laugh"); bn=W("e","bin"); acc=W("f","account"); ext=W("f","extra"); f95=W("f","ninety"); boa=W("g","boat"); g2=W("g","does",1); qui=W("g","quit"); g3=W("g","does",2); mex=W("g","mexico"); nop=W("h","nope"); pen=W("h","penny"); w1=W("i","one"); w2=W("i","two"); w3=W("i","three"); not_=W("j","nothing"); ask=W("j","asks"); saf=W("x","safe"); swp=W("k","swaps"); rea=W("k","real"); lck=W("l","locks"); ins=W("l","inside"); sam=W("l","same"); fnl=W("m","finally"); men=W("m","mental"); eat=W("n","eats"); frz=W("n","freeze"); sec=W("n","security"); giv=W("n","give"); lib=W("o","library"); law=W("o","law"); sht=W("p","short"); bou=W("p","bounce"); mis=W("p","missed"); say=W("q","says"); one=W("q","one"); let=W("r","letter"); mst=W("r","mistake"); arg=W("s","argue"); mon=W("s","months"); gls=W("t","letter"); gvs=W("t","gives"); san=W("u","san"); nin=W("u","nineteen"); stg=W("v","stage"); rnd=W("v","round"); gav=W("w","gave"); thn=W("w","then"); pdd=W("w","paid"); moa=W("w","moan")
A,Hm,Cq,B_,Sc,Q,V,K_,L,Br,Sg=0.,60.,110.,160.,215.,265.,365.,415.,465.,520.,585.
CAM=autocam([(0,A,17.5,6.0),(jnk-.1,A,20,6.4),(b("b")-.1,Hm,19.5,6.2),(adv-.1,Hm,21,6.4),(n95-.2,Hm,20,6.6),(b("c")-.1,Cq,20,6.4),(prt,Cq,17.5,6.6),(nic-.2,Cq,20,6.4),(b("d")-.1,A,21,6.4),(jok-.3,A,20.5,6.6),(b("e")-.1,B_,20.5,6.2),(bn-.2,B_,18.5,6.0),
(b("f")-.1,Sc,22,7.0),(ext-.1,Sc,19,6.6),(f95+.5,Sc,21,6.8),(b("g")-.36,Q,20.5,6.2),(g2+.04,Q+24,20,6.2),(g3-.05,Q+48,20.5,6.3),(b("h")-.32,Hm,20,6.2),(pen-.3,Hm,18,5.8),(b("i")-.1,Hm,21,6.4),(w1-.1,Hm,19.5,6.4),(w3-.1,Hm,18.5,6.3),
(ask-.12,B_,21,6.4),(b("x")-.05,B_,18.5,6.0),(b("k")-.1,B_,21,6.4),(rea-.2,B_,19,6.2),(b("l")-.1,V,20,6.3),(ins-.1,V,24,7.6),(b("m")-.1,B_,19,6.0),(men-.3,B_,21.5,6.6),
(b("n")-.2,A,20,6.6),(frz-.08,Sc,21,6.8),(sec-.25,K_+44-44,21,6.4),(giv-.1,K_,18.5,6.2),(b("o")-.1,L,21,6.4),(law-.3,L,18.5,6.0),(b("p")-.1,B_,21,6.8),(bou-.1,B_,19,6.6),(mis-.2,B_,21,6.8),
(b("q")-.1,V,20,6.2),(one-.2,V,18,5.9),(b("r")-.1,Cq,20.5,6.6),(mst-.3,Cq,18.5,6.6),(b("s")-.1,B_,21,6.4),(mon-.1,B_,19.5,6.2),(b("t")-.1,B_,20,6.2),(gvs-.1,B_,19,6.0),(b("u")-.1,Br,26,8.2),(nin-.1,Br,22,7.0),
(b("v")-.1,Sg,24,7.2),(rnd-.35,Sg,20,6.6),(b("w")-.1,B_,20,6.2),(thn-.1,Sg,22,6.8),(moa-.1,Sg,19.5,6.4)],END)
hop_=lambda t:.12*abs(sin(t*9)); PTR=lambda t:dict(la=(.4,.1,.5),ra=(1.9+.12*sin(t*9),-.1,.1)); DN=dict(la=(1.25,.05,.35),ra=(1.25,.05,.35))
def chq(sc,m,s=1.,real=False,nn=1.):
    m=m@S(s); c="16A34A" if real else "EC4899"; sc.bx(6.8,3.5,.14,m,c,.06); sc.bx(6.4,3.1,.16,m,"F0FDF4" if real else "FFF7D6",.03); plate(sc,m@T(-1.0,1.0,.1),3.8,.8,("REAL CHEQUE" if real else "PAY TO DAVE",),"F0FDF4" if real else "FFF7D6",c,.5); plate(sc,m@T(0,.18,.1),5.6,1.25,("$95,000",),"F0FDF4" if real else "FFF7D6","14161F",.5); [sc.bx(L_,.09,.04,m@T(x,-1.15,.1),"9AA2B2",0) for x,L_ in((-1.6,2.4),(1.6,1.9))]
    real and star(sc,m@T(2.6,1.0,.2),.5); (not real) and nn>.05 and (sc.bx(5.9,1.05,.1,m@T(0,-1.12,.25)@RZ(.06)@S(nn),"DC2626",.03),plate(sc,m@T(0,-1.12,.32)@RZ(.06)@S(nn),5.6,.85,("NON NEGOTIABLE",),"FFFFFF","DC2626",.6))
def suit(sc,m,kind="flat",pose=None,hair="C9CDD4",c="1F2937",tie="38BDF8",**q): h=k.person(sc,m,c,kind,0,pose,hair=hair,legs="111827",**q); q_=h@T(0,-.66,0); sc.bx(.5,1.1,.08,q_@T(0,-.6,.53),"FFFFFF",.02); sc.bx(.2,.95,.1,q_@T(0,-.65,.55),tie,.03); return h
def envl(sc,m,s=1.,c="FFFFFF"): m=m@S(s); sc.bx(1.8,1.2,.1,m,c,.03); [sc.bx(1.06,.06,.04,m@T(q*.45,.24,.06)@RZ(q*.62),"9AA2B2",0) for q in(-1,1)]; sc.bx(.3,.3,.04,m@T(0,0,.08),"DC2626",.05)
# ---------- cash machine in a wall
def atm(sc,t):
    X=A; sc.bx(40,.1,20,T(X,.0,0),"B1B8C4",0); [sc.bx(.08,.03,20,T(X-15+3*i,.06,0),"8F97A6",0) for i in range(11)]; sc.bx(40,20,1,T(X,10,-5.5),"0F766E",0); [sc.bx(40,.1,.1,T(X,1.6*i,-4.98),"0B5D57",0) for i in range(1,12)]; sc.bx(13,2.6,.6,T(X,13.6,-4.8),"14161F",.1); plate(sc,T(X,13.6,-4.45),11.6,2.0,("THE BANK",),"14161F","FFD23F",.6)
    m=T(X+1.7,0,-4.2); e=b("n")-.4<t<b("o"); sh=.06*sin(t*50) if (.2<t<b("b") or stk<t<jok or (e and t>eat)) else 0; m=m@T(sh,0,0)
    sc.bx(6.0,10.2,1.6,m@T(0,5.4,0),"CBD5E1",.15,spec=.8); sc.bx(6.0,1.5,1.7,m@T(0,9.6,0),"DC2626",.1); plate(sc,m@T(0,9.6,.87),4.8,1.1,("CASH",),"DC2626","FFFFFF",.5)
    tx,c=("HELLO","2563EB"); 
    if t<b("b"): tx,c=("PAY IN","2563EB") if t<bnk-.1 else ("THANKS!","16A34A")
    elif t<b("e"): tx,c=("PAY IN","2563EB") if t<jok-.2 else ("THANKS!","16A34A")
    if e: tx,c=("CARD?","2563EB") if t<eat-.05 else ("YUM.","DC2626")
    sc.bx(4.6,2.6,.2,m@T(0,7.2,.8),"14161F",.08); plate(sc,m@T(0,7.2,.93),4.2,2.2,(tx,),c,"FFFFFF",.9); sc.bx(4.4,.5,.3,m@T(0,5.2,.8),"14161F",.06); sc.bx(4.8,.3,1.6,m@T(0,3.6,1.2)@RX(.2),"94A3B8",.05); [sc.bx(.55,.18,.35,m@T(-1.2+.7*(i%4),3.85-.0*(i//4),.9+.5*(i//4)),"FFFFFF",.05) for i in range(8)]
    if e:
        o=.5+.5*sin(t*16) if t>eat-.1 else .2; [ (sc.bx(3.9,.2,.4,m@T(0,5.2+q*(.45*o+.25),.95),"DC2626",.05),[sc.bx(.4,.45,.2,m@T(-1.6+.53*j,5.2+q*(.45*o+.02),1.0),"FFFFFF",.06) for j in range(7)]) for q in(-1,1)]; [ (sc.sp(.45,.5,.2,m@T(q*1.2,8.5,.95),"FFFFFF"),sc.sp(.2,.24,.12,m@T(q*1.2+.0,8.4,1.15),"0B0B10")) for q in(-1,1)]
        g=E_(t,b("n")+.1,eat+.1); t<eat+.12 and (sc.bx(1.7,1.05,.1,T(X-1.4+3.0*g,4.9+.3*g,.6-3.6*g)@RZ(.1),"FFC928",.08),sc.bx(1.7,.22,.12,T(X-1.4+3.0*g,5.2+.3*g,.6-3.6*g)@RZ(.1),"14161F",.01)); dave(sc,T(X-2.6,0,.6)@RY(.9 if t<eat else .35),"smirk" if t<eat else "shock",dict(la=(.4,.1,.5),ra=(1.7,-.1,.1)) if t<eat else UP); t>eat and [sc.bx(.35,.25,.08,T(X+1.7+3.2*(H(i)-.5),5.0-3.5*(((t-eat)*1.8+H(i+3))%1),-2.6),"FFC928",.02) for i in range(8)]; pb_(sc,t,eat+.05,X,13.4,-3.6,("CARD GONE",),"DC2626",9.0,2.4); return
    o1=t<b("b"); g=E_(t,.15,bnk-.1) if o1 else E_(t,stk-.1,jok-.35); y=5.15+.05*sin(t*40)
    if g<.98:
        q=1.7*(1-g); chq(sc,T(X+1.7+sh-.6*(1-g),y+.9*(1-g),-3.1+2.9*(1-g))@RX(-.35*(1-g)-.0)@RZ(.08*sin(t*18)),.62,nn=1.)
    dave(sc,T(X-1.9,hop_(t),.7)@RY(.75 if g<.98 else .3),"smirk" if g<.98 or not o1 else "happy",dict(la=(1.5+.2*sin(t*22),-.2,.2),ra=(1.7+.2*sin(t*22),-.2,.1)) if g<.98 else CHEER(t)); 
    [envl(sc,T(X-5+10*H(i),((14-(t*5+13*H(i+3))%14)),-2+5*H(i+7))@RZ(t*2+i)@RY(t*3+i),.7,("FFFFFF","FDE68A","FBCFE8")[i%3]) for i in range(9)] if o1 else None
    o1 and pb_(sc,t,jnk-.1,X,13.5,-3.6,("JUNK MAIL",),"DB2777",9.2,2.5,bnk-.1); (not o1) and (pb_(sc,t,stk,X,13.4,-3.6,("DON'T TRY THIS",),"DC2626",9.0,2.4,jok-.25),pb_(sc,t,jok-.2,X,13.4,-3.6,("JUST A JOKE",),"8B45E0",9.0,2.4))
# ---------- home
def home(sc,t):
    X=Hm; room(sc,X,"F59E0B","8A5A33",24); [sc.bx(.5,18,.1,T(X-11+3*i,9,-7.1),"FBBF24",0) for i in range(8)]; sc.bx(4.4,4.6,.2,T(X-3.6 if t<b("h") else X-3.8,9.0,-7.0),"FFFFFF",.05); sc.bx(3.9,4.1,.2,T(X-3.6 if t<b("h") else X-3.8,9.0,-6.9),"7CC4F0",.03,emis=.3)
    if t<b("c"):
        sc.bx(7.6,.3,2.8,T(X,2.5,1.6),"6B3E1F",.05); [sc.bx(.35,2.4,.35,T(X+q*3.4,1.2,2.4),"5B3A1E",.03) for q in(-1,1)]; dave(sc,T(X,.9,-.7),"happy" if t<n95 else "shock",dict(la=(1.2,.2,1.0),ra=(1.2+.2*sin(t*12),.2,1.0)) if t<n95 else UP); [envl(sc,T(X-3+.9*i,2.75+.12*(i%3),1.8+.3*(i%2))@RX(-1.4)@RZ(i),.9,("FFFFFF","FDE68A","FBCFE8")[i%3]) for i in range(8)]
        m=T(X,9.6,-1.6)@RZ(.04*sin(t*5))
        if t<adv-.1: chq(sc,m@S(1.12*P(t,pre-.15)),nn=0.); 
        elif t<n95-.2: q=m@S(P(t,adv-.1)); sc.bx(5.6,6.2,.2,q,"FDE047",.05); plate(sc,q@T(0,2.2,.13),5.2,1.3,("GET RICH!",),"DC2626","FFFFFF",.6); [star(sc,q@T(x,0,.2)@RZ(t),.7,"EC4899") for x in(-1.8,1.8)]; plate(sc,q@T(0,-.1,.14),2.2,1.6,("$$$",),"FDE047","16A34A",.5); plate(sc,q@T(0,-2.2,.13),4.8,1.0,("JUST AN ADVERT",),"FDE047","14161F",.5)
        else: chq(sc,m@T(0,-.3,0)@S(1.3*P(t,n95-.2)),nn=0.); conf(sc,t,n95,X,0,24)
    elif t<b("i")-.12:
        sc.bx(7.6,.3,2.8,T(X,2.5,1.6),"6B3E1F",.05); [sc.bx(.35,2.4,.35,T(X+q*3.4,1.2,2.4),"5B3A1E",.03) for q in(-1,1)]; dave(sc,T(X,.9,-.7),"flat" if t<pen else "smirk",dict(la=(1.2,.2,1.0),ra=(1.3+.35*sin(t*9),.1,1.2),iry=lambda q:sc.bx(.12,.9,.2,q@T(0,-.3,.2),"E5E7EB",.03,spec=1.4)),yaw=.35*sin(t*13) if t<nop+.6 else 0); sc.cy(.9,.35,T(X,2.85,1.9),"FFFFFF",1.25,n=24); [sc.sp(.16,.12,.16,T(X+.6*math.cos(i*2.4)*(i/9),3.1,1.9+.6*sin(i*2.4)*(i/9)),"C2410C") for i in range(10)]; pb_(sc,t,nop,X,10.6,-3,("NOPE.",),"DC2626",6.2,2.1,pen-.3); pb_(sc,t,pen-.25,X,10.4,-3,("SPENT: $0",),"16A34A",7.8,2.2)
    else:
        sofa(sc,T(X-.4,0,-1.4)@S(1.5),"2563EB"); n=0 if t<w1-.1 else 1 if t<w2-.1 else 2 if t<w3-.1 else 3; x_=.5*n; dave(sc,T(X-.4,.15,-.3),"flat",dict(la=(1.0,-.1,.6),ra=(1.0,-.1,.6),ll=(1.45,1.4),rl=(1.45,1.4)),yaw=.5*sin(t*2.2) if n<3 else 0); sc.cy(.75,2.2,T(X+3.6,1.1,1.0),"6B3E1F",n=18); sc.bx(1.5,.5,1.1,T(X+3.6,2.45,1.0),"DC2626",.12); sc.bx(1.9,.35,.5,T(X+3.6,2.95,1.0),"DC2626",.12)
        m=T(X,9.8,-2.6); sc.bx(6.4,4.2,.35,m,"FFFFFF",.1); sc.bx(6.4,1.1,.4,m@T(0,1.6,0),"DC2626",.08); [sc.cy(.13,.6,m@T(x,2.2,.1),"9AA2B2",n=8) for x in(-2,2)]; tx="WAITING..." if n==0 else "%d WEEK%s"%(n,"" if n==1 else "S"); plate(sc,m@T(0,-.5,.2),5.8,2.4,(tx if t<b("j")-.05 else "NOTHING.",),"FFFFFF","14161F" if t<b("j")-.05 else "DC2626",.5)
        n>0 and [sc.bx(1.2,.9,.05,T(X-5+10*H(i),13-((t-w1)*7+9*H(i+3))%13,1+2*H(i+5))@RZ(t*3+i)@RX(t*4+i),"FFFFFF",.01) for i in range(7)]
        if n>1: [sc.bx(.04,3.4,.04,T(X+4.6,8.6,-6.6)@RZ(a),"FFFFFF",0) for a in np.arange(0,pi,pi/4)]; sc.sp(.35,.3,.35,T(X+4.6,8.4+.5*sin(t*4),-6.3),"14161F")
def closeq(sc,t):
    X=Cq; sc.bx(28,.1,24,T(X,.02,-1),"4C1D95",0); sc.bx(28,24,.5,T(X,12,-7.6),"6D28D9",.05); [sc.bx(.5,20,.1,T(X,9,-7.2)@RZ(a+t*.12)@T(0,8,0),"7C3AED",0) for a in np.arange(0,2*pi,pi/6)]
    if t<b("d"):
        chq(sc,T(X,9.6,-1.4)@RZ(.03*sin(t*4)),1.28,nn=max(0,P(t,non-.1)) if t>non-.2 else 0); dave(sc,T(X,0,1.8),"flat" if t<nic-.1 else "smirk",dict(la=(.4,.1,.5),ra=(2.5,.0,.2+.2*sin(t*9))) if t<nic-.1 else dict(la=(.7,.5,1.0),ra=(.7,.5,1.0))); pb_(sc,t,nic-.1,X,13.4,-1.2,("NICE TRY!",),"C2410C",6.6,1.7)
    else:
        m=T(X,9.5,-1.4)@RZ(.03*sin(t*4))@S(P(t,let-.15)); sc.bx(6.8,7.2,.2,m,"FFFDF5",.05); plate(sc,m@T(0,2.7,.13),5.8,1.0,("DEAR DAVE,",),"FFFDF5","14161F",.5); [sc.bx(5.4-1.3*(i%2),.18,.05,m@T(-.3*(i%2),1.6-.5*i,.12),"B7BCC8",.01) for i in range(2)]; q=P(t,mst-.35); t>mst-.4 and plate(sc,m@T(0,-.5,.2)@S(q),6.0,2.1,("WE MADE","A MISTAKE"),"DC2626","FFFFFF",.6); plate(sc,m@T(0,-2.5,.13),4.8,.9,("SORRY, THE BANK",),"FFFDF5","6B7280",.5); dave(sc,T(X,0,1.8),"happy",CHEER(t))
# ---------- bank office
def bnkr(sc,t):
    X=B_; sc.bx(26,18,.5,T(X,9,-7.4),"14784A",.05); sc.bx(26,.3,16,T(X,0,-.6),"9A6A3F",.03); [sc.cy(.75,18,T(X+q,9,-6.4),"FEF3C7",n=20) for q in(-7.4,7.4)]
    dsk=lambda x,w_=5:(sc.bx(w_,2.9,1.8,T(x,1.45,.8),"7C2D12",.08),sc.bx(w_+.4,.3,2.2,T(x,3.0,.8),"5B2110",.05))
    if t<b("f"):
        q=t>bn-.25; dsk(X,7); [suit(sc,T(X-2.4+2.4*i,.7+.18*abs(sin(t*13+i)),-1.4),"happy",dict(la=(.6,.3,1.9),ra=(.6,.3,1.9)) if i!=1 else (UP if not q else dict(la=(.4,.1,.5),ra=(1.7,-.1,.1))),hair=HAIR[(0,1,3)[i]],c=("1F2937","1E3A8A","3F3F46")[i]) for i in range(3)]
        sc.cy(1.0,2.2,T(X+3.2,1.1,3.0),"6B7280",1.2,n=20)
        if not q: chq(sc,T(X,7.6,-.6)@RZ(.06*sin(t*12)),.75); [bub(sc,t,lau-.25+.2*i,X-2.9+5.8*i,10.8+.8*i,-1,("HA HA!",),"DC2626",3.6,1.5) for i in range(2)]
        else: u=E_(t,bn-.2,bn+.25); chq(sc,T(X+3.2*u,7.6-5.0*u+1.5*sin(pi*u),-.6+3.4*u)@RZ(-3*u),.75-.45*u); pb_(sc,t,bn-.05,X,10.8,-2,("BINNED?",),"6B7280",6.6,1.9)
    elif t<b("k")-.12:
        s_=t>b("x")-.12; dsk(X+2.0,4.6); suit(sc,T(X+2.2,.9,-1.0)@RY(-.3),"flat" if not s_ else "happy",dict(la=(1.2,.1,.8),ra=(1.2,.1,.8)) if not s_ else dict(la=(1.2,.1,.8),ra=(2.2,.1,.3+.2*sin(t*9)))); dave(sc,T(X-2.3,0,1.6)@RY(.5),"flat" if not s_ else "shock" if t>saf-.1 else "flat",PTR(t) if not s_ else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); pb_(sc,t,W("j","manager")-.2,X+.4,10.2,-3,("BANK MANAGER",),"1E3A8A",8.2,1.9,b("x")-.1); bub(sc,t,b("x")+.05,X-2.4,8.6,0,("ER... HELP?",),"14161F",3.8,1.5,saf-.2); pb_(sc,t,saf-.1,X,10.8,-3,("SAFE TO SPEND!",),"16A34A",8.6,2.1)
    elif t<b("l")+.2:
        r=t>rea-.25; dsk(X,7.4); suit(sc,T(X+2.4,.8,-1.2)@RY(-.2),"flat",DN); dave(sc,T(X-2.4,.8,-1.2)@RY(.2),"smirk" if not r else "happy",DN if not r else UP); 
        if not r: cash(sc,X,.9,1-.7*E_(t,swp,rea-.2),3.1,.62)
        else: chq(sc,T(X,8.9,.4)@RZ(.05*sin(t*6))@S(1.15*P(t,rea-.2)),1,True); conf(sc,t,rea,X,1,26)
    elif t<b("n"):
        g=t>men-.2; dsk(X+.6,6); sh=.08*sin(t*45) if g else 0; suit(sc,T(X+sh,.8,-1.0),"flat" if t<fnl else "shock" if not g else "angry",DN if t<fnl else UP if not g else CHEER(t*1.5)); [sc.bx(1.2,.1,.9,T(X-6+12*H(i),2.5+9*((t*1.3+H(i+3))%1),-2+4*H(i+5))@RZ(t*4+i)@RX(t*5+i),"FFFFFF",.01) for i in range(16 if g else 0)]
        [suit(sc,T(X+q*4.2+1.2*sin(t*5+q),.2*abs(sin(t*14)),1.8)@RY(math.cos(t*5+q)*1.2),"shock",run(t*16),hair=HAIR[0],c="1E3A8A") for q in((-1,1) if g else ())]; 
        if t>fnl-.1: [sc.bx(1.8,.8,.8,T(X+q*3.6,12.6,-4),"EF2B2B",.2,emis=1.6 if int(t*8)%2 else .2) for q in(-1,1)]; pb_(sc,t,fnl,X,10.6,-3,("WAIT... WHAT?!",),"DC2626",8.6,2.0)
    elif t<b("q"):
        # big clock + bouncing cheque
        u=E_(t,b("p"),mis); m=T(X,9.6,-4.4); sc.cy(4.1,.5,m@RX(pi/2),"14161F",n=36); sc.cy(3.7,.6,m@RX(pi/2),"FFFFFF",n=36); [sc.bx(.25,.8,.1,m@RZ(i*pi/6)@T(0,3.1,.35),"14161F",.02) for i in range(12)]; [sc.bx(.3,L_,.12,m@RZ(-a)@T(0,L_/2,.42+z),c,.03) for a,L_,c,z in((u*2*pi*3,2.9,"DC2626",.1),(u*2*pi*.75,2.0,"14161F",0))]
        l_=t>mis-.12; x=X-6.5+5.0*min(1,(t-b("p"))/(mis-b("p"))); suit(sc,T(x if not l_ else X-1.6,.15*abs(sin(t*15)),1.6)@RY(1.0 if not l_ else .2),"shock" if not l_ else "sad",run(t*17) if not l_ else dict(la=(2.6,-.5,1.8),ra=(2.6,-.5,1.8))); bv=t>bou-.1 and not l_; chq(sc,T(X+2.0,1.4+(2.6*abs(sin((t-bou)*7)) if bv else .3),1.8)@RY(-.2)@RZ(.2*sin(t*7) if bv else .05),.62); pb_(sc,t,mis-.1,X,10.2,-1.8,("TOO LATE!",),"DC2626",8.2,2.4); pb_(sc,t,sht-.1,X,14.4,-3.6,("BE QUICK!",),"C2410C",6.4,1.6,mis-.1)
    elif t<b("t")-.1:
        q=.8*sin(t*6); real=T(X+q,3.4,2.0)@RZ(.05*sin(t*18)); chq(sc,real,.62,True); dave(sc,T(X-3.0+q,0,1.4)@RY(1.0),"angry",dict(la=(1.5,-.05,.1),ra=(1.5,-.05,.1),lean=-.25)); suit(sc,T(X+3.0+q,0,1.4)@RY(-1.0),"angry",dict(la=(1.5,-.05,.1),ra=(1.5,-.05,.1),lean=-.25)); bub(sc,t,arg-.1,X-2.6,8.0,.4,("LETTER!",),"C2410C",3.8,1.6,mon-.15); bub(sc,t,arg+.12,X+2.6,9.6,.4,("MONEY!",),"16A34A",3.8,1.6,mon-.15); pb_(sc,t,mon-.12,X,10.0,-2.6,("FOR MONTHS",),"8B45E0",8.0,2.2)
    elif t<b("u"):
        g=t>gvs-.15; suit(sc,T(X+2.5,0,1.2)@RY(-.45),"flat" if not g else "happy",dict(la=(.4,.1,.5),ra=(1.6,-.1,.1)) if not g else dict(la=(1.6,.1,.1),ra=(1.6,-.1,.1))); dave(sc,T(X-2.5,0,1.2)@RY(.45),"happy",dict(la=(1.6,.1,.1),ra=(1.6,-.1,.1))); u=E_(t,gvs-.1,gvs+.5); 
        if not g: v=E_(t,b("t"),gls); sc.bx(2.2,2.8,.1,T(X+.9-1.1*v,3.9+1.2*sin(pi*v),2.6),"FFFDF5",.03); plate(sc,T(X+.9-1.1*v,3.9+1.2*sin(pi*v)+.6,2.7),2.0,.9,("SORRY",),"FFFDF5","DC2626",.5); [sc.bx(1.6,.12,.05,T(X+.9-1.1*v,3.7+1.2*sin(pi*v)-.45*i,2.68),"B7BCC8",.0) for i in range(2)]; pb_(sc,t,gls-.1,X,9.8,-2.6,("GOT IT!",),"16A34A",6.6,2.1)
        else: chq(sc,T(X-1.2+2.0*u,3.5+.8*sin(pi*u),2.8)@RZ(.1*sin(t*6)),.5,True); pb_(sc,t,gvs,X,9.8,-2.6,("ALL GIVEN BACK",),"2B6BF3",8.6,2.0)
    else:
        dsk(X+1.8,5); suit(sc,T(X+2.2,.9,-1.0)@RY(-.2),"happy",CHEER(t)); cash(sc,X+2.0,.8,1.,3.1,.45); dave(sc,T(X-2.6,0,1.6)@RY(.45),"smirk",dict(la=(.4,.1,.5),ra=(2.6,.15+.3*sin(t*11),.2))); pb_(sc,t,gav-.05,X,10.4,-3,("- $95,000",),"DC2626",8.0,2.2)
def screen_(sc,t):
    X=Sc; sc.bx(28,.1,24,T(X,.02,-1),"1E3A8A",0); sc.bx(28,24,.5,T(X,12,-7.6),"1D4ED8",.05); ic=t>b("i"); m=T(X,9.2,-3.6); sc.bx(8.8,8.0,.8,m,"14161F",.25); c="0F172A"; plate(sc,m@T(0,2.6,.42),7.6,1.5,("YOUR ACCOUNT",),c,"93C5FD",.7)
    if not ic:
        n=int(95000*E_(t,ext-.1,f95+.5)); plate(sc,m@T(0,-.2,.43),8.0,2.6,("${:,}".format(n) if t>ext-.1 else "$...",),c,"4ADE80",1.0); t>f95+.4 and plate(sc,m@T(0,-2.7,.43)@S(P(t,f95+.45)),6.6,1.4,("EXTRA!",),"16A34A","FFFFFF",.7); dave(sc,T(X,0,1.8),"flat" if t<ext else "shock",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<ext else UP); t>f95 and [bundle(sc,T(X+(1 if i%2 else -1)*(4.0+1.6*H(i)),14-((t-f95)*8+13*H(i+2))%14,-1.5+3*H(i+4))@RZ(t*3+i)@RX(t*2+i)) for i in range(16)]
    else:
        plate(sc,m@T(0,-.6,.43),8.0,2.6,("FROZEN",),"0C4A6E","BAE6FD",1.0); g=P(t,frz-.1); [sc.cy(.45,1.6+1.2*H(i),m@T(-4+1.0*i,-4.0-.6*H(i),.4)@RX(pi)@S(g),"E0F7FF",.05,n=8,spec=1.8,emis=.2) for i in range(9)]; [sc.bx(1.2+H(i),.8+.6*H(i+2),.9,m@T(-4.2+1.05*i,4.1,.1)@RZ(.3*sin(i)),"F0FBFF",.25,emis=.2) for i in range(9)]; dave(sc,T(X+.07*sin(t*50),0,1.8),"shock",dict(la=(.9,-.5,1.9),ra=(.9,-.5,1.9))); [sc.sp(.13,.13,.13,T(X-6+12*H(i),14-((t*4+14*H(i+3))%14),-1+4*H(i+5)),"FFFFFF",emis=.5) for i in range(26)]
def quiz(sc,t):
    X=Q; sc.bx(22,.4,24,T(X,.3,-2),"2872B8",0,spec=1.); [sc.bx(2.2,.1,.2,T(X-8+((3.4*i+t*2)%17),.55,-4+2.4*(i%4)),"BFE8FF",.03) for i in range(9)]; m=T(X,.8+.3*sin(t*4),-.4)@RZ(.06*sin(t*4)); sc.bx(8.4,2.2,3.0,m@T(0,.6,0),"FFFFFF",.4,spec=1.); sc.bx(8.5,.5,3.1,m@T(0,1.1,0),"DC2626",.1); sc.bx(3.2,1.8,2.2,m@T(2.0,2.4,0),"F3F4F6",.2); sc.bx(2.8,.8,2.3,m@T(2.0,2.7,0),"7DD3FC",.05); h=dave(sc,m@T(-1.7,1.6,.5),"happy",CHEER(t)); sc.bx(1.5,.35,1.4,h@T(0,.72,0),"FFFFFF",.1); pb_(sc,t,boa-.25,X,11.4,-2,("A BOAT?",),"2B6BF3",7.0,2.0)
    Y=Q+24; room(sc,Y,"64748B","475569",19); sc.bx(5,.3,2.4,T(Y+1.8,2.7,.6),"FFFFFF",.05); [sc.bx(.3,2.6,2,T(Y+1.8+q*2.2,1.3,.6),"9AA2B2",.04) for q in(-1,1)]; suit(sc,T(Y+2.4,.6,-1.2)@RY(-.3),"shock",UP); u=max(0,t-qui); dave(sc,T(Y-2.0,hop_(t),1.6)@RY(.4),"happy",CHEER(t)); [sc.bx(1.3,.06,1.0,T(Y-1.6+2.6*(H(i)-.5)*(1+2*u),5+6*u*(.5+H(i+2))-5*u*u,1.6+2*H(i+4))@RZ(t*5+i)@RX(t*4+i),"FFFFFF",.01) for i in range(12 if t>qui-.05 else 0)]; pb_(sc,t,qui-.1,Y,10.6,-3,("I QUIT!",),"DC2626",6.8,2.1)
    Z=Q+48; sc.bx(22,.1,24,T(Z,.03,-2),"E9B97A",0); sc.sp(2.2,2.2,.4,T(Z+3.6,14.2,-9),"FFD23F",emis=1.2); 
    for x,z,s in((-4.6,-4,1.3),(4.8,-3,1.1)): m=T(Z+x,0,z)@S(s); sc.cy(.6,5,m@T(0,2.5,0),"16A34A",n=14); sc.sp(.6,.5,.6,m@T(0,5,0),"16A34A"); [ (sc.bx(1.2,.5,.5,m@T(q*.9,2.4+.5*q,0),"16A34A",.2),sc.bx(.5,1.6,.5,m@T(q*1.4,3.2+.5*q,0),"16A34A",.2)) for q in(-1,1)]
    h=dave(sc,T(Z,.15*abs(sin(t*12)),1.4)@RY(.3),"happy",run(t*15)); sc.cy(1.7,.14,h@T(0,.68,0),"E0B050",n=26); sc.cy(.75,1.0,h@T(0,1.15,0),"E0B050",.6,n=18); sc.cy(.78,.22,h@T(0,.85,0),"DC2626",n=18); sc.bx(1.4,1.6,.7,T(Z+1.9,1.9+.15*abs(sin(t*12)),1.6),"7C2D12",.12); pb_(sc,t,mex-.2,Z,10.4,-3,("MEXICO?",),"16A34A",7.0,2.1)
def vault(sc,t):
    X=V; sc.bx(26,18,.5,T(X,9,-7.4),"475569",.05); sc.bx(26,.3,16,T(X,0,-.6),"94A3B8",.03)
    [ (sc.bx(2.2,1.6,.5,T(X-6.9+2.3*i,1.2+1.7*j,-6.9),"94A3B8",.05,spec=1.2),sc.sp(.16,.16,.16,T(X-6.2+2.3*i,1.2+1.7*j,-6.6),GOLD)) for i in range(7) for j in range(5)]
    if t<b("n"):
        cl_=E_(t,lck-.1,lck+.25); m=T(X+1.8,3.2,.4); sc.bx(4.8,5.2,2.6,m@T(0,0,-.2),"334155",.12,spec=1.); sc.bx(4.0,4.4,.3,m@T(0,0,1.1),"0F172A",.03); t<lck+.25 and chq(sc,m@T(-3.6*(1-E_(t,b("l"),lck-.1)),.2+1.2*(1-E_(t,b("l"),lck-.1)),1.4),.5,True); d=m@T(2.2,0,1.35)@RY(1.9*(1-cl_))@T(-2.2,0,0); sc.bx(4.4,4.8,.35,d,"64748B",.1,spec=1.2); sc.cy(1.0,.3,d@T(0,0,.3)@RX(pi/2),GOLD,n=24,spec=1.4); [sc.bx(.22,2.6,.2,d@T(0,0,.45)@RZ(a+cl_*4),GOLD,.05) for a in(0,pi/3,2*pi/3)]
        dave(sc,T(X-2.6,0,1.6)@RY(.6),"smirk",PTR(t)); pb_(sc,t,lck+.15,X,10.6,-3.6,("LOCKED",),"14161F",6.6,1.9,ins-.12)
        if t>ins-.15: pb_(sc,t,sam-.1,X,13.0,-3.6,("SAME BANK!",),"DC2626",9.0,2.4)
    else:
        o=t>one-.15; dave(sc,T(X-2.4,0,1.6)@RY(.4),"smirk",dict(la=(.6,.6,1.6),ra=(1.5,.3,.6)) if not o else dict(la=(.4,.1,.5),ra=(2.7,.05,.1))); suit(sc,T(X+2.4,0,1.2)@RY(-.4),"angry" if not o else "flat",dict(la=(1.6,.1,.1),ra=(1.6,-.1,.1)) if not o else dict(la=(.4,.1,.5),ra=(.8,.1,1.9))); [suit(sc,T(X+4.6,0,-1.6)@RY(-.4),"angry",None,hair="14161F",c="1E3A8A")]; bub(sc,t,say,X-1.6,8.6,0,("SURE.",),"16A34A",4.0,1.7,one-.2); pb_(sc,t,one-.1,X,10.4,-3.6,("ONE THING...",),"8B45E0",8.2,2.1)
def call(sc,t):
    X=K_; g=t>giv-.12
    for q,c in((-1,"C2410C"),(1,"1E3A8A")): sc.bx(12,24,.5,T(X+q*6.1,11,-7),c,0); sc.bx(12,.2,16,T(X+q*6.1,0,-1),("7C2D12","172554")[q>0],0)
    sc.bx(.35,24,.4,T(X,11,-5.5),"FFFFFF",0); hs=lambda q:(sc.bx(.45,1.5,.45,q@T(0,-.1,.2),"14161F",.1),[sc.bx(.6,.45,.7,q@T(0,y,.35),"14161F",.1) for y in(-.8,.6)])
    dave(sc,T(X-2.5,0,1.0)@RY(.15),"flat" if not g else "shock",dict(la=(.4,.1,.5),ra=(1.0,.1,2.1),iry=hs)); suit(sc,T(X+2.5,0,1.0)@RY(-.15),"angry",dict(la=(1.9+.4*sin(t*14),.2,.4),ra=(1.0,.1,2.1),iry=hs),hair="14161F",c="334155",tie="FFD23F"); [sc.sp(.12,.5,.12,T(X-2.5+q*(1.6+.3*j),7.0,.4)@RZ(-q*.4),"FFD23F",emis=1.) for q in(-1,1) for j in range(2) if (int(t*8)+j)%2 and not g]; pb_(sc,t,sec-.1,X+2.4,9.4,-2,("SECURITY",),"14161F",4.2,1.4,giv-.15); g and pb_(sc,t,giv-.1,X,10.4,-2,("GIVE IT BACK!",),"DC2626",8.6,2.3)
def libr(sc,t):
    X=L; room(sc,X,"7C2D12","8A6B45",26); 
    for j in range(5):
        sc.bx(22,.25,1.6,T(X,2.2+2.6*j,-6.4),"5B2110",.03)
        for i in range(30): h=1.5+.6*H(i*3+j); sc.bx(.55,h,1.1,T(X-10.4+.7*i,2.35+2.6*j+h/2,-6.3),("DC2626","2563EB","16A34A","F59E0B","8B45E0","E5E7EB")[(i*5+j*3)%6],.03)
    sc.bx(8,.3,3,T(X,2.4,2.0),"5B3A1E",.05); [sc.bx(.4,2.3,.4,T(X+q*3.5,1.15,2.8),"4A2A14",.03) for q in(-1,1)]; [sc.bx(2.0,.4,1.4,T(X+q*2.9,2.75+.42*i,1.8)@RY(.2*i),CC[(i+(q>0)*2)%5],.04) for q in(-1,1) for i in range(4)]; g=t>law-.1
    dave(sc,T(X,.9,-.5),"flat" if not g else "happy",dict(la=(1.3,-.1,.7),ra=(1.3,-.1,.7)) if not g else dict(la=(1.3,-.1,.7),ra=(2.7,.1,.1)),nod=.12 if not g else 0); m=T(X,3.9,1.9)@RX(-.5); [sc.bx(1.6,2.1,.2,m@T(q*.8,0,0)@RY(-q*.25),"7F1D1D",.03) for q in(-1,1)]; plate(sc,m@T(0,0,.0)@T(-.0,0,.3)@S(.0+1),1.6,.8,("LAW",),"7F1D1D","FFD23F",.5)
    pb_(sc,t,lib-.1,X,11.0,-3.4,("LIBRARY",),"16A34A",7.4,1.9,law-.15); pb_(sc,t,law-.1,X,11.0,-3.4,("AHA!",),"FFD23F",6.0,2.3,1e9,"14161F")
def sf_(sc,t):
    X=Br; sc.bx(90,.3,60,T(X,-.1,-20),"2872B8",0,spec=1.); [sc.bx(3,.1,.25,T(X-18+((5*i+t*2)%36),.1,-14+2.3*(i%7)),"BFE8FF",.03) for i in range(16)]; [sc.sp(14,5+2*i,6,T(X-20+20*i,-1,-46),"4DA85B") for i in range(3)]
    for q in(-1,1): [sc.bx(1.0,17,1.0,T(X+q*8.5+dx,8.5,-14),"E2452D",.05) for dx in(-1,1)]; [sc.bx(2.6,.7,.9,T(X+q*8.5,y,-14),"E2452D",.04) for y in(8,12,16)]
    sc.bx(60,.7,2.4,T(X,5.2,-14),"C93A24",.05); f=lambda x:6.6+10*(abs(x)/8.5)**2 if abs(x)<8.5 else max(5.6,16.6-(abs(x)-8.5)*1.1)
    for i in range(40): x=-20+i; y0,y1=f(x),f(x+1); sc.bx(math.hypot(1,y1-y0)+.1,.28,.28,T(X+x+.5,(y0+y1)/2,-13.2)@RZ(math.atan2(y1-y0,1)),"E2452D",.02); i%2==0 and sc.bx(.1,max(.1,y0-5.4),.1,T(X+x,(y0+5.4)/2,-13.2),"E2452D",0)
    [car(sc,T(X-22+((t*7+11*i)%44),5.5,-14)@RY(pi/2)@S(.5),CC[i%5]) for i in range(4)]; sc.bx(14,.5,6,T(X,.25,1),"E9B97A",.1); dave(sc,T(X,.5,1.8),"happy",CHEER(t)); pb_(sc,t,san-.05,X,13.4,-4,("SAN FRANCISCO",),"1E3A8A",9.8,2.3,nin-.05); pb_(sc,t,nin-.03,X,11.2,-4,("1995",),"DC2626",6.6,2.6)
def stage__(sc,t):
    X=Sg; sc.bx(34,.1,30,T(X,.0,0),"1E1B4B",0); sc.bx(34,24,.5,T(X,12,-8),"7F1D1D",0); [sc.bx(1.3,18,.8,T(X-10.4+1.3*i,9,-7.3+.25*(i%2)),("B91C1C","991B1B")[i%2],.3) for i in range(17)]; sc.bx(16,1.6,7,T(X,.8,-3.2),"8A5A33",.05); sc.cy(3.4,.06,T(X,1.64,-2.6),"FFF6C9",n=30,emis=.5); [sc.sp(.22,.22,.22,T(X-7+1.0*i,1.7,.4),"FFE08A",emis=1.6 if (i+int(t*6))%2 else .4) for i in range(15)]
    v=rnd-.35<t<b("w"); mo=t>b("w"); dave(sc,T(X-(1.2 if not v else 0),1.6,-2.4),"happy" if not mo or t<moa else "angry",talk(t*1.6) if not v else UP); 
    if not v: sc.cy(.09,3.8,T(X+.5,3.4,-1.6),"9AA2B2",n=8); sc.sp(.28,.36,.28,T(X+.5,5.4,-1.6),"14161F")
    if v: g=P(t,rnd-.3); m=T(X,9.6,-3)@S(g); sc.sp(2.7,2.7,2.7,m,"2872B8",spec=1.); [sc.sp(.95,.75,.35,m@RY(t*1.6+a)@RX(tl)@T(0,0,2.5),"4DB85B") for a,tl in((0,.3),(1.2,-.4),(2.3,.2),(3.3,-.2),(4.3,.5),(5.3,-.1))]; plane(sc,m@RZ(.3)@T(3.9*math.cos(t*3),0,3.9*sin(t*3))@RY(-t*3-pi/2),.32)
    for r in range(2):
        for i in range(6): x=X-6.4+2.5*i+(1.1 if r else 0); z=2.6+2.3*r; mb=mo and r==0 and i==3; (suit(sc,T(x,-1.6-.5*r,z)@RY(pi-.0),"angry") if mb else civ(sc,(i+2*r)%6,T(x,-1.6-.5*r+.2*abs(sin(t*10+i)),z)@RY(pi),"happy",CHEER(t+i) if (i+r)%2 else None))
    pb_(sc,t,stg-.15,X,10.6,-3.4,("MY BANK STORY",),"8B45E0",8.6,2.0,rnd-.4)
    if mo: pb_(sc,t,pdd-.15,X,11.0,-3.4,("PAID TO MOAN",),"16A34A",8.6,2.1); t>pdd-.1 and [bundle(sc,T(X-5.5+11*H(i),14-((t-pdd)*7+13*H(i+2))%14,-6+2*H(i+4))@RZ(t*3+i)@RX(t*2+i)) for i in range(14)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,290,L=1400,road=False) if abs(cx-Br)>40 else None; clouds(sc,t,cx)
    for x,f,r in((A,atm,12),(Hm,home,10),(Cq,closeq,8),(B_,bnkr,8),(Sc,screen_,8),(Q+24,quiz,36),(V,vault,8),(K_,call,8),(L,libr,8),(Br,sf_,16),(Sg,stage__,12)):
        if abs(x-cx)<12+r: f(sc,t)
    sh=(0,0,0)
    for q in(f95+.45,nop,men,eat,giv,mis,mst): sh=add(sh,shake(t,q,.2,.3))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 28)
ONETAKE=1; SND=dict(fx=[("machine",.1),("up",.3),("pop",jnk),("ding",bnk),("whoosh",b("b")),("pop",pre),("flip",adv-.2),("coins",n95),("boom",n95),("whoosh",b("c")),("boom",non),("sad",nic),("whoosh",b("d")),("machine",stk),("ding",jok),("whoosh",b("e")),("cheer",lau),("down",bn-.1),("crash",bn+.2),("whoosh",b("f")),("up",ext),("coins",f95),("boom",f95+.45),("cheer",f95+.6),("whoosh",b("g")),("horn",boa),("whoosh",g2-.1),("flip",qui-.1),("whoosh",g3-.1),("steps",mex-.3),("bell",mex),("boom",nop),("ding",pen),("whoosh",b("i")),("flip",w1-.15),("flip",w2-.15),("flip",w3-.15),("sad",not_),("whoosh",ask-.3),("pop",ask),("whoosh",b("x")-.1),("ding",saf),("cheer",saf+.1),("whoosh",b("k")),("coins",swp),("ding",rea),("boom",rea),("whoosh",b("l")),("boom",lck+.2),("click",lck+.3),("whoosh",ins),("boom",sam),("whoosh",b("m")),("pop",fnl),("bell",fnl+.1),("crash",men),("crowd",men),("whoosh",b("n")),("machine",eat-.2),("crash",eat),("whoosh",frz-.2),("ding",frz),("whoosh",sec-.2),("bell",sec),("boom",giv),("horn",giv+.1),("whoosh",b("o")),("pop",lib),("flip",law-.2),("whoosh",b("p")),("steps",b("p")+.3),("squeak",bou),("squeak",bou+.45),("boom",mis),("sad",mis+.2),("whoosh",b("q")),("pop",say),("ding",one),("whoosh",b("r")),("pop",let),("boom",mst-.3),("whoosh",b("s")),("squeak",arg),("squeak",arg+.4),("boom",mon),("whoosh",b("t")),("ding",gls),("whoosh",gvs-.1),("coins",gvs+.1),("whoosh",b("u")),("ding",san),("boom",nin),("whoosh",b("v")),("cheer",stg),("up",rnd-.3),("whoosh",b("w")),("coins",gav),("whoosh",thn-.1),("coins",pdd),("cheer",moa),("boom",moa+.4)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print(round(END,1)); stage.main()
