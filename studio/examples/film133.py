import sys
from auto import *
import skia
from items import hous
b=lambda key:st(key); END=stage.TOTAL
A,L_,Ba,Sk,Sy,Be_,Ci,Mu,Co,Ca,Un,Db,Se,We,Pc,Bt,Ac,Mo,Gl,Db2,En,Br,Fi=[62.*i for i in range(23)]
cri=W("a","crisp"); fac=W("a","face"); hat=W("b","hat"); tsh=[x[1] for x in stage.TM["lines"][1]["words"] if "shirt" in x[0].lower()][0]; act=W("b","actual"); bes=W("c","best"); lon=W("d","london"); ald=W("d","all"); was=W("e","wash"); mor=W("e","morning"); pai=W("e","paint"); ski=W("f","skiing"); jum=W("ff","jump"); pln=W("ff","plane")
bet=W("g","bet"); cir=W("g","circus"); mku=[x[1] for x in stage.TM["lines"][8]["words"] if "make" in x[0].lower()][0]; nop=W("h","nope"); mny=W("h","money"); fst=W("i","first"); on1=W("i","one"); tw2=W("j","two"); no_=W("k","no"); evr=W("k","every"); uni=W("l","universities"); wrl=W("l","world"); owe=W("m","owe"); fif=W("m","fifty"); sll=W("n","sell"); hou=W("o","house"); car_=W("o","car"); tw3=W("o","two")
web=W("p","website"); cal=W("p","calendar"); pic=W("p","pick"); rnt=W("p","rent"); up1=W("q","up"); up2=W("q","up",1); f4=W("q","four"); bt_=W("r","betting"); thn=W("r","then"); acc=W("r","accounting"); six=W("s","six"); thi=W("s","thirty"); wld=W("s2","world"); ema=W("s2","emailing"); too=W("s2","too"); yr=W("t","year"); gon=W("t","gone"); rl=W("u","real"); eng=W("u","england"); brn=W("v","brains"); pad=W("v2","paid"); out=W("v2","outside")
CAM=autocam([(0,A+.35,13.2,5.0,.6,.9),(fac-.2,A+.2,15,5.2,.8),(b("b")-.3,A,18.5,6.2),(act-.2,A,12.5,5.2,.6),(b("c")-.3,A+.4,18.5,5.6),(b("d")-.3,L_,22,5.8),(ald-.1,L_,18.5,5.4),(b("e")-.3,Ba,19,5.6),(mor-.4,Ba,18,5.4),(b("f")-.3,Sk,22,5.6),(b("ff")-.3,Sy,23,6.6),(pln-.1,Sy,19.5,6.4),
(b("g")-.38,Be_,19,5.6),(W("g","did",1)-.12,Ci,20.5,6.0),(b("gg")-.38,Mu,17.5,5.6),(b("h")-.3,Co,19,5.8),(b("i")-.2,Co,21,6.2),(on1-.2,Co,18.5,6.0),(b("j")-.2,Co,17,5.8),(b("k")-.3,Ca,20,6.2),(evr-.2,Ca,18,6.2),
(b("l")-.3,Un,25,7.0),(uni-.2,Un,21,6.2),(b("m")-.3,Db,21,6.2),(fif-.3,Db,18.5,6.0),(b("n")-.3,Se,18,5.6),(b("o")-.2,Se,21,6.2),(tw3-.2,Se,17,5.6),(b("p")-.3,We,20,6.4),(W("p","you")-.2,We,17.5,7.2),(rnt-.2,We,20,6.2),(b("q")-.3,Pc,21,6.2),(f4-.3,Pc,19.5,6.4),
(b("r")-.3,Bt,20,6.0),(thn-.3,Ac,24,7.0),(acc-.1,Ac,20.5,6.4),(b("s")-.3,Mo,21,6.2),(thi-.2,Mo,18.5,6.2),(b("s2")-.3,Gl,22,6.6),(ema-.2,Gl,19.5,6.4),(b("t")-.3,Db2,20,6.0),(W("t","the")-.2,Db2,18,5.8),(b("u")-.3,En,24,7.0),(eng-.2,En,21,6.4),(b("v")-.3,Br,20,6.4),(b("v2")-.3,Fi,18.5,5.8),(pad-.0,Fi,15,5.4,.8)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
@k.functools.lru_cache(None)
def pface(kind,bg,fg,word):
    """painted face: advert on forehead and cheeks, real eyes and mouth"""
    s,cv=k.canvas(256,256,bg); I="17131A"; k.ctext(cv,word,128,46,62,fg,226)
    for x in(-1,1): cv.drawCircle(128+x*44,112,25,k.paint("FFFFFF")); cv.drawCircle(128+x*44,112,12 if kind!="shock" else 8,k.paint(I)); cv.drawCircle(128+x*44,112,25,k.stroke(I,5))
    p=skia.Path()
    if kind=="shock": cv.drawOval(skia.Rect(106,156,150,216),k.paint("6A2323")); cv.drawOval(skia.Rect(106,156,150,216),k.stroke(I,6))
    elif kind=="happy": p.moveTo(74,160); p.quadTo(128,180,182,160); p.quadTo(128,246,74,160); p.close(); cv.drawPath(p,k.paint("6A2323")); cv.drawPath(p,k.stroke(I,7))
    elif kind=="sad": p.moveTo(84,206); p.quadTo(128,156,172,206); cv.drawPath(p,k.stroke(I,10))
    elif kind=="smirk": p.moveTo(88,186); p.quadTo(140,206,176,166); cv.drawPath(p,k.stroke(I,10))
    else: cv.drawLine(94,186,162,186,k.stroke(I,10))
    [cv.drawCircle(x,y,9,k.paint(fg)) for x,y in((30,170),(226,170),(44,206),(212,206))]
    return k.done(s)
ADS=dict(crisps=("FFC928","DC2626","CRISPS"),pizza=("16A34A","FFFFFF","PIZZA"),bets=("15803D","FFD23F","BETS"),sums=("FFD23F","14161F","SUMS"),shoes=("2563EB","FFFFFF","SHOES"),tea=("BE185D","FFFFFF","TEA"),sold=("DC2626","FFFFFF","SOLD"),rent=("8B45E0","FFFFFF","RENT ME"),uk=("1E3A8A","FFFFFF","ADVERT"))
def P2(sc,m,kind="smirk",pose=None,ad=None,who=0,grad=False,shirt=None):
    """who 0 = Dave, 1 = his best mate. ad = painted advert or None"""
    c=shirt or ("F07A1A","2563EB")[who]; h=k.person(sc,m,c,kind,(0,3)[who],pose,hat="cap" if who==0 and not grad and not ad else None,hair=("5B2A12","D9A441")[who]); q=h@T(0,-.66,0); sc.panel(1.6,.6,q@T(0,-.75,.515),k.label((("DAVE","MATE")[who],),320,120,"FFFFFF","14161F"),.3)
    if ad: a=ADS[ad]; sc.bx(1.36,1.3,1.36,h@T(0,-.03,0),a[0],.14); sc.panel(1.26,1.24,h@T(0,-.04,.7),pface(kind,*a),.35)
    if grad: sc.cy(.8,.3,h@T(0,.75,0),"14161F",n=20); sc.bx(2.1,.12,2.1,h@T(0,.95,0)@RY(pi/4*0),"14161F",.02); sc.bx(.08,.7,.08,h@T(.95,.65,.95),"FFD23F",0)
    return h
def hs(sc,x,z,i,h=7):
    c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]; sc.bx(1.3,2.6,.15,T(x,1.3,z+2.55),"14532D",.04)
def bag_(sc,m,s=1.): m=m@S(s); sc.bx(2.2,3.0,.7,m,"DC2626",.25,spec=1.2); sc.bx(2.3,.3,.4,m@T(0,1.5,0),"FFC928",.04); sc.bx(2.3,.3,.4,m@T(0,-1.5,0),"FFC928",.04); plate(sc,m@T(0,.3,.37),1.9,.8,("CRISPS",),"DC2626","FFFFFF",.5,130); [sc.sp(.42,.3,.06,m@T(-.4+.8*i,-.6-.2*i,.37),"FFD98A") for i in(0,1)]
def crisp(sc,m): sc.sp(.55,.4,.07,m,"FFC95A"); sc.sp(.3,.2,.08,m,"FFDf9A".upper())
def tee(sc,m,s=1.): m=m@S(s); sc.bx(2.4,2.8,.5,m,"16A34A",.12); [sc.bx(1.1,1.0,.5,m@T(q*1.5,.9,0)@RZ(-q*.5),"16A34A",.1) for q in(-1,1)]; plate(sc,m@T(0,.1,.27),2.0,.8,("CRISPS",),"16A34A","FFFFFF",.4,120)
def hat_(sc,m,s=1.): m=m@S(s); sc.cy(1.1,1.0,m@T(0,.2,0),"2563EB",.85,n=26); sc.bx(2.0,.16,1.4,m@T(0,-.25,1.2),"2563EB",.08); plate(sc,m@T(0,.15,1.08),1.7,.7,("CRISPS",),"2563EB","FFFFFF",.4,120)
def xx(sc,m,g,s=1.): g>.02 and [sc.bx(3.6*s*g,.42,.2,m@RZ(a),"DC2626",.05) for a in(.78,-.78)]
def coin1(sc,m,s=1.): m=m@S(s); sc.cy(1.0,.22,m@RX(pi/2),"FFC928",n=36,spec=1.2,emis=.15); sc.cy(.82,.26,m@RX(pi/2),"F5B700",n=36); [sc.panel(1.2,1.2,m@RY(a)@T(0,0,.15),k.label(("£1",),180,180,"F5B700","7C2D12"),.4) for a in(0,pi)]
def wA(sc,t):
    X=A; room(sc,X,"7C3AED","4B3A66",32,24); c_=t>b("c")-.45; bb=b("b")-.3<t<act-.15; n_=t>bes-.45; x0=-1.7*E_(t,b("c")-.4,bes-.1)
    P2(sc,T(X+x0,hop(t,.12,8),1.2)@RY(.16*sin(t*3.1)),"happy" if t<b("b")-.2 or c_ else "smirk",dict(la=(.6,.4,1.8),ra=(2.5+.25*sin(t*9),.25,.4)) if t<b("b")-.2 else dict(la=(1.9,-.45,1.9),ra=(1.9,-.45,1.9)) if act-.2<t<b("c")-.4 else dict(la=(.5,.1,.5),ra=(.5,.1,.5)),"crisps")
    if t<b("b")-.2: [crisp(sc,T(X-5+10*H(i),13-((t*5+13*H(i+3))%13),-2.2+1.5*H(i+6))@RZ(t*3+i)@RY(t*4+i)) for i in range(20)]; bag_(sc,T(X+2.35,5.3+.2*sin(t*8),.4)@RZ(-.12+.12*sin(t*8)),.66)
    if bb: g=P(t,hat-.2); hat_(sc,T(X-2.1,9.4,-1)@S(g),1.15); xx(sc,T(X-2.1,9.4,1.2),P(t,hat+.05) if t>hat else 0,1.05); t>tsh-.25 and tee(sc,T(X+2.1,9.4,-1)@S(P(t,tsh-.2)),1.0); t>tsh+.05 and xx(sc,T(X+2.1,9.4,1.0),P(t,tsh+.05),1.05)
    if act-.2<t<b("c")-.3: pb_(sc,t,act-.15,X,8.2,-2,("HIS FACE!",),"DC2626",5.4,1.5)
    if n_: u=E_(t,bes-.4,bes); P2(sc,T(X+2.3+7*(1-u),hop(t,.35,9),1.2)@RY(-.1),"happy",CHEER(t),"crisps",1); pb_(sc,t,bes,X+.4,9.9,-2,("HIM TOO!",),"16A34A",6.6,1.8)
def wL(sc,t):
    X=L_; u=(t*4.5)%7.5; n0=int(t*4.5/7.5); [hs(sc,X-22.5+7.5*i-u,-7,(i+n0)%6,7.5) for i in range(8)]; sc.bx(60,.1,9,T(X,.05,2.4),"B9BEC9",0); sc.bx(60,.08,4,T(X,.06,-2.8),"3B3F4A",0); bx_=X+12-((t-b("d"))*7); sc.bx(6.6,4.6,2.4,T(bx_,3.1,-3.2),"DC2626",.12); [sc.bx(1.0,1.0,.1,T(bx_-2.5+1.25*i,y,-1.96),"DFF3FF",.03,emis=.2) for i in range(5) for y in(2.6,4.5)]; [sc.cy(.65,.3,T(bx_+q*2.0,.75,-1.95)@RX(pi/2),"14161F",n=18) for q in(-1,1)]
    for i in(0,1): P2(sc,T(X-1.5+2.9*i,hop(t+i*.2,.15,8),2.0)@RY(.45),"happy",walk(t*8+i),"crisps",i)
    [civ(sc,i+1,T(X+x,0,-.4)@RY(-x*.18),"shock",dict(la=(.5,.1,.5),ra=(1.7,.05,.1))) for i,x in enumerate((-4.4,4.6))]; pb_(sc,t,lon-.2,X,11.2,-1,("LONDON",),"1E3A8A",6.4,1.8,ald-.12); pb_(sc,t,ald-.1,X,11.2,-1,("ALL DAY LONG",),"C2410C",8.0,1.8)
def wBa(sc,t):
    X=Ba; m_=t>mor-.35; room(sc,X,"0891B2" if not m_ else "EA580C","CBD5E1",30,24); [sc.bx(30,.07,.1,T(X,1.8*i,-7.1),"67C6DD" if not m_ else "F59E5B",0) for i in range(1,9)]; sc.bx(4.6,5.0,.3,T(X+.0,9.8,-6.9),"FFFFFF",.1); sc.bx(4.1,4.5,.35,T(X+.0,9.8,-6.9),"BAE6FD",.05,spec=1.5,emis=.15); sc.bx(7.4,.7,2.0,T(X,2.4,-3.4),"FFFFFF",.2); sc.cy(.6,2.2,T(X,1.1,-3.4),"FFFFFF")
    c=E_(t,was,W("e","off")+.1)
    for i in(0,1):
        x=X-1.7+3.4*i
        if not m_: P2(sc,T(x,0,1.2),"flat" if c<.5 else "happy",dict(la=(2.0+.25*sin(t*22),-.45,1.7),ra=(2.0-.25*sin(t*22),-.45,1.7)),"crisps" if c<.5 else None,i); [sc.sp(.2+.22*H(j),.2+.22*H(j),.2,T(x-1.0+2.0*H(j+2*i),4.0+1.6*H(j+5)+.15*sin(t*9+j),2.15),"FFFFFF",emis=.2) for j in range(int(14*min(1,max(0,(t-was+.4)*3))*(1-.55*(c>.9))))]
        else: q=t>pai+.12; P2(sc,T(x,0,1.2)@RY(.3*(1-2*i)),"smirk" if not q else "happy",dict(la=(.5,.1,.5),ra=(1.9+.25*sin(t*18),-.2,.4),iry=lambda n:brush(sc,n@T(0,-.6,.3)@RX(1.4),"16A34A",.6)) if i==0 else dict(la=(1.9+.25*sin(t*18),-.2,.4),ra=(.5,.1,.5),ily=lambda n:brush(sc,n@T(0,-.6,.3)@RX(1.4),"16A34A",.6)),"pizza" if q else None,i)
    pb_(sc,t,was-.15,X,13.0,-4,("WASH IT OFF",),"2563EB",7.6,1.5,mor-.35); pb_(sc,t,mor-.3,X,13.0,-4,("NEXT DAY...",),"1E3A8A",7.6,1.5,W("e","new")-.15); pb_(sc,t,W("e","new")-.12,X,13.0,-4,("NEW ADVERT!",),"16A34A",7.8,1.5)
def wSk(sc,t):
    X=Sk; sc.bx(58,.3,40,T(X,-.02,0),"F1F5F9",0); sc.bx(58,26,.4,T(X,12,-16),"3B9BE8",0); [sc.bx(9,9,3,T(X-22+9*i,1.5+2*H(i),-13)@RZ(pi/4),("DCE6F2","C7D6E8")[i%2],.05) for i in range(6)]; u=(t*12)%8
    [ (sc.bx(3.4-.9*j,1.3,3.4-.9*j,T(X-24+8*i-u,1.8+1.2*j,-6),"15803D" if j<2 else "FFFFFF",.15),j==0 and sc.bx(.5,1.6,.5,T(X-24+8*i-u,.6,-6),"7A4A26")) for i in range(8) for j in range(3)]
    for i in(0,1): y=.5+.25*sin(t*7+i); x=X-1.9+3.7*i; P2(sc,T(x,y,1.6)@RY(.55)@RX(.12),"happy",dict(la=(1.2,.5,.9),ra=(1.2,.5,.9),ll=(.5,.7),rl=(.5,.7)),"shoes",i); [sc.bx(.35,.12,4.4,T(x+q*.45,y+.1,1.7)@RY(.55),"DC2626",.05) for q in(-1,1)]; [puff(sc,t,b("f")-.4+.22*j,(x-1.4,.6,1.4),7,"FFFFFF",5,.5,.4) for j in range(6)]
    pb_(sc,t,ski-.15,X,10.6,-1,("SKIING!",),"DC2626",6.6,1.9)
def wSy(sc,t):
    X=Sy; sc.bx(58,50,.4,T(X,14,-16),"2F8FE8",0); sc.bx(58,.4,60,T(X,.0,8),"2F8FE8",0); [sc.bx(5+3*H(i),1.8,2.4,T(X-14+28*H(i+4),((t*15+30*H(i+2))%32)-6,-9-3*H(i)),"FFFFFF",.5,emis=.3) for i in range(12)]; plane(sc,T(X-6+4.2*(t-b("ff")+.3),13.8,-5)@RZ(.06),1.0)
    for i in(0,1): a=.25*sin(t*4+i*2); P2(sc,T(X-2.2+4.4*i,3.0+.5*sin(t*3+i),1.2)@RZ(a+(.25 if i else -.25))@RX(.35),"shock" if i else "happy",dict(la=(.1,1.9+.2*sin(t*15),.2),ra=(.1,1.9+.2*sin(t*15+1),.2),ll=(-.5,1.0),rl=(-.3,1.1)),"tea",i)
    [sc.bx(.08,2.4,.08,T(X-5+10*H(i),(t*30+17*H(i+1))%17,-7),"FFFFFF",0,emis=.5) for i in range(9)]
    t>jum-.1 and t<W("ff","on")+.5 and pb_(sc,t,jum-.05,X,10.6,-1,("DON'T TRY THIS",),"DC2626",7.8,1.5)
def wBe_(sc,t):
    X=Be_; room(sc,X,"15803D","3B2A1E",30,24); P2(sc,T(X-1.8,0,1.4)@RY(.3),"sad",dict(la=(.5,.1,.5),ra=(1.5,-.2,.8)),"pizza"); P2(sc,T(X+1.8,0,1.4)@RY(-.3),"sad",dict(la=(1.5,-.2,.8),ra=(.5,.1,.5)),"pizza",1); m=T(X,8.0+.5*abs(sin(t*7)),-1)@RY(t*2.2)@RX(t*1.7); sc.bx(1.8,1.8,1.8,m,"FFFFFF",.25); [sc.cy(.22,.1,m@R_@T(x,y,.9)@RX(pi/2),"14161F",n=14) for R_ in(RY(0),RY(pi/2),RY(pi),RY(-pi/2),RX(pi/2),RX(-pi/2)) for x,y in((-.45,.45),(.45,-.45),(0,0))]; pb_(sc,t,bet-.3,X,10.9,-2,("LOST A BET?",),"C2410C",7.4,1.8)
def wCi(sc,t):
    X=Ci; sc.bx(40,30,.5,T(X,12,-10),"FDE68A",0); [sc.bx(2.6,30,.3,T(X-18.2+5.2*i,12,-9.7),"DC2626",0) for i in range(8)]; sc.cy(7,.4,T(X,.1,0),"C08A4E",n=40); [sc.cy(7.0,.7,T(X,.2,-.2),"DC2626",n=40)]; 
    for i in(0,1): h=P2(sc,T(X-1.9+3.8*i,.6+hop(t+i*.3,.6,8),1.0),"happy",dict(la=(2.0,.5,.8),ra=(2.0,.5,.8)),"tea",i); sc.sp(.24,.24,.22,h@T(0,-.12,.85),"DC2626",spec=1.2)
    [sc.sp(.35,.35,.35,T(X+2.6*math.cos(t*5+j*1.257),8.0+1.5*sin(t*5+j*1.257),.6),CC[j]) for j in range(5)]; pb_(sc,t,cir-.35,X,11.8,-2,("A CIRCUS?",),"8B45E0",7.0,1.8)
def wMu(sc,t):
    X=Mu; room(sc,X,"DB2777","6B2A4A",30,24); sc.bx(5.4,6.0,.3,T(X,7.6,-6.6),"FFFFFF",.1); sc.bx(4.8,5.4,.35,T(X,7.6,-6.6),"BAE6FD",.05,emis=.15); [sc.sp(.3,.3,.3,T(X+q*2.7,5.2+1.2*j,-6.3),"FFF3C4",emis=1.6) for q in(-1,1) for j in range(5)]
    for i in(0,1): 
        h=P2(sc,T(X-1.7+3.4*i,0,1.4)@RY(.25*(1-2*i)),"flat",dict(la=(.5,.1,.5),ra=(2.0+.3*sin(t*15),-.35,1.5),iry=lambda n:sc.cy(.13,.8,n@T(0,-.3,.2),"DC2626",n=10)),None,i); [sc.sp(.24,.2,.06,h@T(q*.45,-.15,.67),"F472B6") for q in(-1,1)]; sc.sp(.42,.2,.08,h@T(.1,-.36,.68)@RZ(.2),"DC2626"); [sc.bx(.5,.2,.05,h@T(q*.3,.42,.68)@RZ(q*.2),"38BDF8",.05) for q in(-1,1)]
    pb_(sc,t,mku-.3,X,11.8,-3,("BAD MAKE-UP?",),"C2410C",7.4,1.7)
def wCo(sc,t):
    X=Co; m2=t>b("i")-.35; room(sc,X,"1D4ED8" if not m2 else "0F766E","33415E",32,24); o=t>on1-.15; j=t>b("j")-.1
    for i in(0,1): P2(sc,T(X-1.8+3.6*i,hop(t+i*.2,.3,9)*(not m2),1.2)@RY(.25*(1-2*i)),"smirk" if not m2 else "happy" if not o else "sad" if not j else "flat",dict(la=(.6,.1,.6),ra=(.6,.1,.6)) if not m2 else dict(la=(1.5,-.2,.6),ra=(1.5,-.2,.6)),"rent",i)
    pb_(sc,t,nop-.1,X,9.6,-2,("NOPE.",),"DC2626",6.0,2.0,mny-.15); 
    if mny-.1<t<b("i")-.3: pb_(sc,t,mny-.1,X,9.8,-2,("FOR MONEY!",),"16A34A",7.4,1.9); [bundle(sc,T(X-5+10*H(i),13-((t*8+13*H(i+2))%13),-4)@RX(t*4+i)) for i in range(9)]
    pb_(sc,t,fst-.15,X,12.2,-2,("DAY ONE",),"1E3A8A",6.0,1.6)
    if o: y=8.6+max(0,3.5*(1-(t-on1+.15)/.25)); coin1(sc,T(X,y,.4)@RY(.5*sin(t*3)),1.7)
    j and pb_(sc,t,tw2-.1,X,5.8,.2,("50p EACH",),"C2410C",3.6,1.1)
def wCa(sc,t):
    X=Ca; room(sc,X,"BE185D","4B2A3A",32,24); e_=t>evr-.2; d=1+int(max(0,(t-evr+.2)*7)) if e_ else 1; ks=("crisps","pizza","shoes","tea","bets","sums"); q=((t-evr+.2)*7)%1 if e_ else 0
    m=T(X,9.6,-2.6); sc.bx(6.0,5.4,.3,m,"FFFFFF",.1); sc.bx(6.0,1.3,.34,m@T(0,2.1,0),"DC2626",.08); plate(sc,m@T(0,2.1,.2),5.2,.9,("DAY",),"DC2626","FFFFFF",.5); plate(sc,m@T(0,-.6,.18),5.4,3.4,(str(d),),"FFFFFF","14161F",.4); e_ and sc.bx(5.8,3.8,.06,m@T(0,1.3,.3)@RX(-2.6*q)@T(0,-1.9,0),"F8FAFC",.02)
    for i in(0,1): P2(sc,T(X-1.9+3.8*i,hop(t+i*.2,.35,11)*(t>no_),1.4)@RY(.15*(1-2*i)),"sad" if t<no_-.1 else "happy",None if t<no_-.1 else CHEER(t,i),ks[d%6],i)
def wUn(sc,t):
    X=Un; sc.bx(60,.12,14,T(X,.05,3),"8FC36B",0); [sc.bx(7,12+3*(i%2),5,T(X-16+8*i,6+1.5*(i%2),-10),("D9B98A","C9A776")[i%2],.05) for i in range(5)]; [sc.cy(1.4,5,T(X+q*4.2,15.5,-8),"8A6B45",.02,n=8) for q in(-1,1)]; [sc.cy(1.2,14,T(X+q*4.2,7,-8),"D9B98A",n=14) for q in(-1,1)]; sc.bx(4,6,.4,T(X,3,-7.3),"4A2A14",.3); [sc.bx(1.2,2.4,.2,T(X-16+4*i,8,-7.4),"BAE6FD",.3,emis=.2) for i in range(9)]
    u=max(0,t-wrl+.1)
    for i in(0,1): P2(sc,T(X-1.8+3.6*i,hop(t+i*.2,.35,9),1.8),"happy",CHEER(t,i) if t>uni-.3 else dict(la=(.5,.1,.5),ra=(1.2,-.2,1.2),iry=lambda n:sc.cy(.2,1.6,n@T(0,-.2,.1)@RZ(pi/2),"FFFDF5",n=12)),None,i,True,"14161F")
    pb_(sc,t,W("l","best")-.2,X,10.8,-1,("TOP UNIVERSITY",),"1E3A8A",8.4,1.8); conf(sc,t,uni,X,0,40)
def rockd(sc,m,ls,s=1.): m=m@S(s); sc.bx(6.6,3.8,3.2,m,"374151",.5); sc.bx(5.8,4.3,2.8,m@RZ(.08),"4B5563",.5); plate(sc,m@T(0,.1,1.65),5.6,2.4,ls,"374151","FF5A4D",.6)
def wDb(sc,t):
    X=Db; room(sc,X,"4338CA","3B2F4A",32,24); f=fif-.1; y=3.2+4.25+max(0,8*(1-((t-f+.35)/.35)**2)) if t>f-.35 else 30; dn=t>f
    for i in(0,1): P2(sc,T(X-1.8+3.6*i,0,.6)@S(1,.93 if dn else 1,1),"flat" if t<owe-.1 else "shock" if t<f+.3 else "sad",dict(la=(2.75,.05,.2),ra=(2.75,.05,.2)) if t>owe else dict(la=(.5,.1,.5),ra=(.5,.1,.5)),None,i)
    y<25 and rockd(sc,T(X,y+.06*sin(t*31)*dn,.2),("£50,000",)); dn and puff(sc,t,f,(X,5.5,1.5),18,["FFFFFF","CBD5E1"],8); pb_(sc,t,owe-.1,X,11.6,-3,("THEY OWE...",),"DC2626",7.0,1.7)
def wSe(sc,t):
    X=Se; room(sc,X,"B45309","4B3A2A",32,24); o=t>b("o")-.3; r=t>tw3-.2
    for i in(0,1): P2(sc,T(X-1.7+3.4*i,0,1.4)@RY((.45 if not o else .1)*(1-2*i)),"flat" if not r else "shock" if t<tw3+.5 else "happy",dict(la=(.6,.9,1.6),ra=(.6,.9,1.6)) if not r else dict(la=(1.9,-.45,1.9),ra=(1.9,-.45,1.9)),None,i)
    not o and [sc.bx(.5,.7,.3,T(X-1.7+3.4*i+q*1.25,1.9,1.6)@RZ(q*.6),"FFFFFF",.12) for i in(0,1) for q in(-1,1)]; pb_(sc,t,sll-.7,X,9.6,-2,("WHAT TO SELL?",),"1E3A8A",7.6,1.8,b("o")-.25)
    if o and not r: hous(sc,T(X-2.3,8.3,-2)@S(P(t,hou-.2)),.62); t>hou+.12 and xx(sc,T(X-2.3,10.2,1),P(t,hou+.12),1.0); t>car_-.25 and car(sc,T(X+2.3,8.8,-2)@RY(.9)@S(P(t,car_-.2)*.72),"2563EB"); t>car_+.1 and xx(sc,T(X+2.3,9.6,1),P(t,car_+.1),1.0)
    if r: pb_(sc,t,tw3-.1,X,9.8,-2,("2 FACES",),"16A34A",6.4,2.0); [sc.bx(1.6,.35,.1,T(X-1.7+3.4*i,7.0+.25*sin(t*9),1.6)@RZ(a)@T(0,0,0),"FFD23F",.03) for i in(0,1) for a in()]
def wWe(sc,t):
    X=We; room(sc,X,"334155","1F2937",32,24); m=T(X,8.8,-2.6); sc.bx(8.8,6.6,.4,m,"14161F",.15); sc.bx(8.2,6.0,.1,m@T(0,0,.2),"F1F5F9",.03,emis=.15); sc.bx(8.2,.9,.12,m@T(0,2.55,.2),"8B45E0",.03); plate(sc,m@T(0,2.55,.3),6,.7,("RENT OUR FACES",),"8B45E0","FFFFFF",.5); pk=t>pic
    if t>cal-.35:
        for r in range(4):
            for c in range(7): i=r*7+c; g=P(t,cal-.35+.012*i); on=i==16 and pk; sold=i<9; sc.bx(.98*g,.98*g,.1,m@T(-3.42+1.14*c,1.35-1.12*r,.27),"16A34A" if on else "DC2626" if sold else "CBD5E1",.05); sc.panel(.8*g,.8*g,m@T(-3.42+1.14*c,1.35-1.12*r,.34),k.label((str(i+1),),90,90,"16A34A" if on else "DC2626" if sold else "CBD5E1","FFFFFF" if on or sold else "14161F"),.4)
        u=E_(t,cal,pic); cx=-3.42+1.14*2; cy=1.35-1.12*2; cm=m@T(cx+3.5*(1-u)+.25,cy-2.2*(1-u)-.35,.8)@RZ(.5)@S(1-.2*(abs(t-pic)<.08)); sc.bx(.35,1.0,.12,cm@T(0,-.55,0),"14161F",.02); sc.cy(.45,.8,cm@T(0,.1,0),"14161F",.02,n=3)
    else: [sc.bx(7.0-1.2*i,.35,.1,m@T(-.4*i,1.0-.8*i,.27),"CBD5E1",.03) for i in range(4)]
    for i in(0,1): P2(sc,T(X-2.1+4.2*i,0,1.4)@RY(.2*(1-2*i)),"happy",dict(la=(1.2+.1*sin(t*21),0,.5),ra=(1.2+.1*sin(t*21+2),0,.5)) if t<pic else CHEER(t,i),"rent" if t<rnt else "sold",i)
    pb_(sc,t,rnt-.15,X,13.0,-2.4,("FACES RENTED!",),"16A34A",7.8,1.4)
def wPc(sc,t):
    X=Pc; room(sc,X,"6D28D9","3B2F4A",32,30); h=1.4*E_(t,up1-.15,up1+.25)+1.4*E_(t,up2-.15,up2+.25)+.5*E_(t,f4-.2,f4+.2)
    for i in(0,1): x=X-1.9+3.8*i; hh=h+.3; sc.bx(2.8,hh,2.6,T(x,hh/2,.4),("F5B700","16A34A")[i],.06); [sc.bx(2.86,.12,2.66,T(x,.6+.9*j,.4),"FFFFFF",0) for j in range(4) if .6+.9*j<hh]; P2(sc,T(x,hh,.6),"happy" if t>up1-.2 else "flat",CHEER(t,i) if t>f4 else UP if t>up1 else None,"tea",i)
    v="£1" if t<up1-.1 else "£50" if 0 else "UP!" if t<up2-.1 else "UP! UP!" if t<f4-.12 else "£400 A DAY"; t0=[b("q")-.2,up1-.1,up2-.1,f4-.12][("£1","UP!","UP! UP!","£400 A DAY").index(v)]; pb_(sc,t,t0,X,11.8+.1*h,-2,(v,),"DC2626" if v=="£1" else "C2410C" if "UP" in v else "16A34A",8.2 if "4" in v else 6.4,2.1)
def suit_(sc,m,i,kind="happy",pose=None): h=k.person(sc,m,("1F2937","14532D","7F1D1D")[i%3],kind,i,pose,hair=HAIR[i%5],legs="111827"); q=h@T(0,-.66,0); sc.bx(.5,1.1,.08,q@T(0,-.6,.53),"FFFFFF",.02); sc.bx(.2,.95,.1,q@T(0,-.65,.55),"DC2626",.03); return h
def wBt(sc,t):
    X=Bt; room(sc,X,"14532D","3B2A1E",32,24)
    for i in(0,1): P2(sc,T(X-3.0+2.7*i,hop(t+i*.2,.2,9),1.2)@RY(.3),"happy",dict(la=(.5,.1,.5),ra=(2.3+.2*sin(t*9),.1,.2)),"bets",i)
    suit_(sc,T(X+3.0,0,1.0)@RY(-.4),1,"happy",dict(la=(1.6+.15*sin(t*8),0,.3),ra=(1.6,0,.3),ily=lambda n:bundle(sc,n@T(0,-.35,.2)@S(.9)))); pb_(sc,t,bt_-.1,X,10.6,-2,("BETTING COMPANY",),"C2410C",8.4,1.8); [sc.bx(.4,1.3,.35,T(X+1.8*math.cos(a),8.0+1.2*sin(a),-3)@RZ(a),GOLD,.08,spec=1.2) for a in()]
    [ (sc.bx(1.2,1.2,1.2,m,"FFFFFF",.2),[sc.cy(.15,.1,m@R_@T(x,y,.6)@RX(pi/2),"14161F",n=12) for R_ in(RY(0),RY(pi/2),RY(pi),RY(-pi/2)) for x,y in((-.3,.3),(.3,-.3))]) for q in(-1,1) for m in(T(X+1.3*q,7.6+.4*abs(sin(t*6+q)),-2)@RY(t*2*q)@RX(.3),)]
def wAc(sc,t):
    X=Ac; [sc.bx(8,20+5*(i%3),6,T(X-18+9*i,10+2.5*(i%3),-13),("5F7FA8","475569","334155")[i%3],.05) for i in range(5)]; [sc.bx(1.1,1.5,.1,T(X-20.6+1.7*i+(i//4)*2.2,3+2.6*j,-9.9),"FDE68A" if (i*3+j)%4 else "BAE6FD",.02,emis=.4) for i in range(20) for j in range(7)]; sc.bx(60,.1,14,T(X,.05,1),"B9BEC9",0)
    for i in(0,1): P2(sc,T(X-1.5+3.0*i,0,2.2),"happy",CHEER(t,i),"sums",i)
    [suit_(sc,T(X+x,0,-.2)@RY(-x*.1),i,"happy",dict(la=(.8,.1,1.2),ra=(.9+.3*sin(t*14+i),.0,1.0))) for i,x in enumerate((-4.6,4.6))]; pb_(sc,t,acc-.4,X,11.4,-1,("ACCOUNTING GIANT",),"1E3A8A",8.4,1.8)
def wMo(sc,t):
    X=Mo; room(sc,X,"0E7490","1F3B4A",32,24); cash(sc,X,-1.6,min(1,max(.05,(t-b("s")+.2)/1.3)),0,.95); 
    for i in(0,1): P2(sc,T(X-2.9+5.8*i,hop(t+i*.2,.3,9),1.4)@RY(.3*(1-2*i)),"happy",CHEER(t,i),"pizza",i)
    pb_(sc,t,six-.15,X,11.6,-2,("6 MONTHS",),"C2410C",6.8,1.8,thi-.15); pb_(sc,t,thi-.12,X,11.6,-2,("£30,000+",),"16A34A",8.0,2.2); conf(sc,t,thi,X,-1,36)
def wGl(sc,t):
    X=Gl; room(sc,X,"1E1B4B","312E81",34,26); [sc.sp(.09,.09,.05,T(X-9+18*H(i),5+13*H(i+3),-7),"FFFFFF",emis=1.5) for i in range(40)]; g=T(X,9.6,-3.4)@RY(t*.9); sc.sp(3.0,3.0,3.0,g,"2F8FE8",spec=.7); [sc.sp(r,r*.8,.5,g@RY(a)@RX(-l_)@T(0,0,2.72),"4DB85B") for r,a,l_ in((1.1,0,.4),(.9,.9,-.4),(1.2,2.0,.5),(1.0,3.1,-.2),(.9,4.1,.5),(1.1,5.2,-.3))]
    for i in range(9 if t>ema-.4 else 3): p=((t*.9+i/9)%1); a=i*2.4; m=T(X+(1-p)*4.6*math.cos(a),(9.6+3.2*sin(a))*(1-p)+4.6*p,-.5+2.2*p)@RZ(.2*sin(t*6+i))@S(.55); sc.bx(2.4,1.6,.14,m,"FFFFFF",.04,emis=.15); [sc.bx(1.42,.1,.05,m@T(q*.6,.32,.08)@RZ(q*.62),"DC2626",.01) for q in(-1,1)]
    for i in(0,1): P2(sc,T(X-1.9+3.8*i,0,1.6)@RY(.15*(1-2*i)),"shock",UP,"rent",i)
    pb_(sc,t,W("s2","asking")-.1,X,13.9,-1,("ME TOO!",),"16A34A",6.0,1.6)
def wDb2(sc,t):
    X=Db2; g=t>gon-.12; room(sc,X,"4338CA" if not g else "16A34A","3B2F4A",32,24)
    for i in(0,1): P2(sc,T(X-1.8+3.6*i,hop(t+i*.2,.6,9)*g,.8),"flat" if not g else "happy",dict(la=(2.75,.05,.2),ra=(2.75,.05,.2)) if not g else CHEER(t,i),"crisps",i)
    if not g: rockd(sc,T(X,7.0+.08*sin(t*25),.2)@RZ(.03*sin(t*19)),("£50,000",) if t<yr-.1 else ("DEBT",),.86)
    else: puff(sc,t,gon-.1,(X,6.6,0),30,["374151","9CA3AF","FFD23F"],10,.9,.6); pb_(sc,t,gon-.05,X,9.6,1.0,("DEBT: £0",),"1E3A8A",7.0,2.1); conf(sc,t,gon,X,0,46)
def wEn(sc,t):
    X=En; [hs(sc,X-15+7.5*i,-11,i+1,7.5) for i in range(5)]; sc.bx(60,.1,10,T(X,.05,2.4),"B9BEC9",0); sc.cy(.13,9.5,T(X+4.4,4.7,-3),"E5E7EB",n=8); uk(sc,T(X+2.5,8.2,-3)@RY(.12*sin(t*4))); sc.bx(1.9,5.0,1.9,T(X+3.9,2.5,.2),"DC2626",.1); [sc.bx(1.2,.95,.1,T(X+3.9,1.6+1.1*j,1.17),"DFF3FF",.03,emis=.15) for j in range(3)]; sc.sp(1.0,.4,1.0,T(X+3.9,5.0,.2),"DC2626")
    for i in(0,1): P2(sc,T(X-2.6+2.9*i,0,1.8),"happy",dict(la=(.5,.1,.5),ra=(2.75,.3,.3+.4*sin(t*12+i))),"uk",i)
    pb_(sc,t,rl-.15,X,11.9,-1,("REAL STORY",),"16A34A",8.0,1.9,eng-.1); pb_(sc,t,eng-.08,X,11.9,-1,("ENGLAND, 2011",),"1E3A8A",8.4,1.9)
def wBr(sc,t):
    X=Br; room(sc,X,"0F766E","3B4A3A",32,24); brain(sc,T(X,10.0+.15*sin(t*5),-2.2)@S(1+.12*E_(t,b("v"),brn+.2)+.03*sin(t*9)),t,1.35)
    for i in range(8): p=(t*1.1+i/8)%1; q=-1 if i%2 else 1; sc.bx(1.3,.35,1.0,T(X+q*4.6*(1-p),5.4+3.6*p+1.2*sin(p*pi),.2)@RZ(t*3+i),CC[i%5],.05); 
    for i in(0,1): P2(sc,T(X-1.9+3.8*i,0,1.4)@RY(.2*(1-2*i)),"smirk",dict(la=(1.3,-.2,1.0),ra=(1.3,-.2,1.0),iry=lambda n:sc.bx(1.8,.2,1.3,n@T(-.5,-.2,.2)@RX(.6),"2563EB",.03)),None,i,True,"14161F")
def wFi(sc,t):
    X=Fi; room(sc,X,"7C3AED","4B3A66",32,24); o=t>pad-.1
    for i in(0,1): P2(sc,T(X-1.35+2.7*i,hop(t+i*.2,.2,8),1.6)@RY(.12*(1-2*i)+.08*sin(t*4)),"smirk" if not o else "happy",dict(la=(.5,.1,.5),ra=(.5,.1,.5)) if not o else dict(la=(1.9,-.45,1.9),ra=(1.9,-.45,1.9)),"sold",i)
    pb_(sc,t,out-.25,X,8.3,-1,("PAID IN FULL",),"16A34A",6.0,1.5); o and [bundle(sc,T(X-5+10*H(i),13-((t*6+13*H(i+2))%13),-4)@RX(t*4+i)) for i in range(12)]
WS=[(A,wA,18,-16,16),(L_,wL,32,-28,28),(Ba,wBa,18,-15,15),(Sk,wSk,30,-29,29),(Sy,wSy,30,-29,29),(Be_,wBe_,18,-15,15),(Ci,wCi,21,-20,20),(Mu,wMu,18,-15,15),(Co,wCo,18,-16,16),(Ca,wCa,18,-16,16),(Un,wUn,28,-20,20),(Db,wDb,18,-16,16),(Se,wSe,18,-16,16),(We,wWe,18,-16,16),(Pc,wPc,18,-16,16),(Bt,wBt,18,-16,16),(Ac,wAc,28,-23,23),(Mo,wMo,18,-16,16),(Gl,wGl,19,-17,17),(Db2,wDb2,18,-16,16),(En,wEn,28,-19,19),(Br,wBr,18,-16,16),(Fi,wFi,18,-16,16)]
def fill(sc,cx,t):
    for (a,_,_,_,wa),(c,_,_,wc,_) in zip(WS[:-1],WS[1:]):
        lo,hi=a+wa,c+wc
        if hi-lo<3 or cx<lo-18 or cx>hi+18: continue
        L=hi-lo; n=max(1,round(L/7.5)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]; [stage.tree(sc,lo+L*i/n,-4,1.0,i) for i in range(1,n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,680,L=1800,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r,_,_ in WS:
        if abs(x-cx)<12+r: f(sc,t)
    sh=(0,0,0)
    for q in(hat,tsh,act,nop,on1,no_,fif,f4,gon): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("crash",.05),("pop",cri),("ding",fac),("pop",hat-.1),("horn",hat+.05),("pop",tsh-.1),("horn",tsh+.05),("boom",act),("steps",bes-.4),("ding",bes),("cheer",bes+.1),("horn",lon-.2),("steps",lon),("steps",ald),("whoosh",was-.2),("squeak",was),("squeak",was+.2),("squeak",was+.4),("bell",mor-.3),("squeak",pai),("squeak",pai+.25),("ding",W("e","new")),("whoosh",ski-.1),("cheer",ski),("whoosh",jum-.1),("down",jum),("whoosh",pln+.3),("pop",bet-.3),("sad",bet),("horn",cir-.2),("cheer",cir),("squeak",mku-.5),("pop",mku-.3),("boom",nop),("ding",mny),("coins",mny+.05),("pop",fst),("boom",on1),("coins",on1+.1),("pop",tw2),("sad",tw2+.2),("boom",no_),("flip",evr),("pops",evr+.1),("pops",evr+.6),("pop",W("l","best")),("cheer",uni),("pop",owe),("down",fif-.5),("boom",fif-.1),("pop",sll-.7),("pop",hou),("horn",hou+.12),("pop",car_),("horn",car_+.1),("ding",tw3),("cheer",tw3+.3),("click",web),("pops",cal-.35),("click",pic),("ding",pic+.05),("cheer",rnt),("up",up1-.1),("up",up2-.1),("boom",f4),("coins",f4+.1),("pop",bt_),("coins",bt_+.3),("ding",acc-.3),("cheer",acc),("pop",six),("coins",six+.2),("ding",thi),("cheer",thi+.1),("pop",wld),("pops",ema-.1),("pops",ema+.5),("ding",W("s2","asking")),("sad",yr-.2),("boom",gon-.1),("cheer",gon),("ding",rl),("pop",eng),("pops",b("v")+.1),("up",brn-.2),("ding",pad),("coins",pad+.1),("cheer",out-.1)]+[("whoosh",b(x)-.2) for x in("b","d","e","f","ff","g","gg","h","k","l","m","n","p","q","r","s","s2","t","u","v","v2")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
