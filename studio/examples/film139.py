import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Dk,Ph,Lo,Pg,La,Co,Fa,Mo,Cl,Cr,Sc,Te,Us,St,Sk,En=[70.*i for i in range(17)]
bor=W("a","boring"); wld=W("a","world"); pur=W("a","purpose"); nbk=W("b","book"); sml=W("b","small"); hol=W("b","holiday"); ins=W("b","insurance"); fou=W("c","four"); lng=W("c","long"); tin=W("c","tiny"); nob=W("d","nobody"); tik=W("d","tick"); lif=W("d","life")
lon=W("e","london"); fri=W("e","friends"); evr=W("e2","every"); wrd=W("e2","word"); stp=W("f","stop"); nop=W("f","nope"); p2=W("g","two"); p3=W("g","three"); p4=W("g","four"); las=W("i","last"); spt=W("i","spots"); thr=W("i","three"); pay=W("j","pays"); rea=W("j","read")
cmp_=W("k","company"); nb2=W("k","nobody"); hid=W("k","hidden"); rd2=W("l","read"); one=W("l","one"); few=W("l","few"); fst=W("m","first"); win=W("m","wins"); ten=W("m","ten"); dol=W("m","dollars"); gav=W("n","gave"); yea=W("n","year"); fnd=W("o","found"); twe=W("o","twenty"); hrs=W("o","hours")
doz=W("o2","dozens"); sam=W("o2","same"); tng=W("o2","thing"); how=W("p","how"); tea=W("p","teacher"); exa=W("q","exact"); tri=W("q","trick"); hds=W("r","hides"); sec=W("r","secret"); tst=W("r","tests"); skp=W("s","skip"); que=W("s","question"); cir=W("s2","circle"); ext=W("s2","extra")
rl=W("u","real"); ame=W("u","america"); twn=W("u","twenty"); mon=W("v","money"); sco=W("v","scotland"); bot=W("v","both"); schs=W("v","schools"); alw=W("w","always"); sm2=W("w","small"); tsg=W("x","tiny"); hi2=W("x","hidden"); did=W("y","did"); sp2=W("y","spot")
CAM=autocam([(0,A+.1,20,6.0,1.0,-1.0),(W("a","most")-.2,A+.1,18.6,5.9,.8),(pur-.4,A+.1,21,6.6),(b("b")-.3,Dk,20.5,6.2),(W("b","it's",1)-.25,Dk,22,7.0),(b("c")-.3,Dk,19,7.2,.6),(b("d")-.3,Ph,22.5,6.8),(tik-.35,Ph,20,6.6),(lif-.45,Ph,22.5,6.6),
(b("e")-.3,Lo,24.5,7.4),(b("e2")-.3,Lo,19,5.4),(b("f")-.3,Pg,21.5,6.4),(nop-.25,Pg,18.5,6.0),(b("g")-.25,Pg,22,7.4),(b("i")-.3,La,22,6.8),(W("i","and")-.2,La,19.5,7.4,.6),(b("j")-.25,La,21,6.8,.6),(b("k")-.3,Co,22,6.4),(W("k","so")-.2,Co,19.5,5.8),
(b("l")-.3,Fa,22,7.2,.6),(one-.3,Fa,20,7.0,.6),(b("m")-.3,Mo,20.5,6.0),(ten-.35,Mo,23.5,7.0),(b("n")-.3,Cl,21.5,6.8),(b("o")-.3,Cl,20,6.4),(b("o2")-.3,Cr,23,6.4),(W("o2","they")-.2,Cr,20.5,6.0),
(b("p")-.3,Sc,20,6.2),(tea-.5,Sc,22.5,6.6),(b("q")-.25,Sc,20,6.4),(b("r")-.3,Sc+20,21.5,6.2),(b("s")-.3,Te,20.5,7.2,.6),(b("s2")-.25,Te,18.5,6.4,.6),(b("u")-.3,Us,26,7.4),(twn-.3,Us,23,7.0),
(b("v")-.3,St,25,7.2),(sco-.4,St,22.5,6.6),(bot-.4,Sk,22.5,6.4),(b("w")-.3,En,20.5,6.0),(b("x")-.3,En,21.5,6.4),(b("y")-.25,En,17.5,5.8)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
RED="DC2626"; BLU="1D4ED8"; GRN="16A34A"; ORG="C2410C"; PUR="7C3AED"; PAP="FFFDF5"
HOLD=dict(la=(1.35,-.25,.9),ra=(1.35,-.25,.9))
_rm=room
def room(sc,X,c,f,W_=32,h=26): _rm(sc,X,c,f,W_,h); sc.bx(W_,.28,10,T(X,0,11.8),f,0)
def sue(sc,m,kind="smirk",pose=None,sp_=True,**q):
    h=k.person(sc,m,"DB2777",kind,0,pose,hat="bun",hair="7C3A12",legs="312E81",**q); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("SUE",),300,120,"FFFFFF","14161F"),.3)
    if sp_: [(sc.add(k.rprism(.54,.44,.05,.16),h@T(z*.31,.17,.67),"14161F"),sc.add(k.rprism(.42,.32,.07,.12),h@T(z*.31,.17,.67),"EAF6FF",spec=1.5),sc.sp(.08,.11,.05,h@T(z*.31,.17,.72),"0B0B10")) for z in(-1,1)]; sc.bx(.14,.06,.08,h@T(0,.2,.7),"14161F",.02)
    return h
def suit(sc,i,m,kind="flat",pose=None): h=k.person(sc,m,("1E293B","1E3A8A","4B5563")[i%3],kind,(0,3,1)[i%3],pose,hair=("111111","8A8F99","5B2A12")[i%3],legs="1E293B"); q=h@T(0,-.66,0); sc.bx(.6,1.1,.06,q@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.2,.95,.08,q@T(0,-.55,.55),RED,.02); return h
def table(sc,X,w_=8.4,z=1.2,c="6B3E1F"): sc.bx(w_,2.4,1.9,T(X,1.2,z),c,.08); sc.bx(w_+.4,.28,2.2,T(X,2.5,z),"8A5A33",.05)
def plinth(sc,x,z,h,c="8A5A33",w_=3.4): sc.bx(w_,h,2.6,T(x,h/2,z),c,.08); sc.bx(w_+.3,.25,2.9,T(x,h,z),"C08A4E",.05)
def smalls(sc,m,W_,y0,y1,dy=.34,off=0.,seed=0,c="8B93A5",z=.1):
    """rows of tiny words, y0 top, y1 bottom"""
    n=int((y0-y1)/dy); o=off%dy
    for i in range(n):
        y=y0-i*dy-dy+o; j=i-int(off//dy); x=-W_/2
        for q in range(4):
            L=W_*(.12+.14*H(j*5+q+seed)); 
            if x+L>W_/2: break
            sc.bx(L,dy*.38,.03,m@T(x+L/2,y,z),c,0); x+=L+W_*.03
def lens(sc,m,r=1.5,eye=None,t=0.):
    """magnifying glass facing z; eye=True shows a giant eye"""
    [sc.bx(2*pi*r/22*1.15,.32,.35,m@RZ(2*pi*i/22)@T(0,r,0),"FFC928",.06,spec=1.3) for i in range(22)]; sc.bx(.5,2.4,.5,m@RZ(.6)@T(0,-r-1.3,0),"7A4A26",.1); sc.cy(r*.96,.08,m@RX(pi/2),"CFEFFF",n=36,emis=.15,spec=2)
    if eye: sc.sp(r*.72,r*.6,.2,m@T(0,0,.1),"FFFFFF",emis=.2); sc.sp(r*.32,r*.34,.16,m@T(.25*sin(t*3),.05,.24),"7A4A26"); sc.sp(r*.17,r*.19,.14,m@T(.25*sin(t*3),.05,.34),"0B0B10"); sc.sp(.13,.13,.08,m@T(.25*sin(t*3)+.18,.25,.42),"FFFFFF",emis=.8); sc.bx(r*1.3,.2,.2,m@T(0,r*.72,.25)@RZ(.08),"7C3A12",.05)
def mg(sc,m,t,s=1.): m=m@S(s); lens(sc,m,1.0)
def ring_(sc,m,rx,ry,q,c=RED,n=40,th=.22):
    for i in range(int(n*cl(q)+.01)): a=pi/2-2*pi*i/n; da=2*pi/n; x,y=rx*math.cos(a),ry*sin(a); x2,y2=rx*math.cos(a-da),ry*sin(a-da); L=math.hypot(x2-x,y2-y); sc.bx(L+.1,th,.08,m@T((x+x2)/2,(y+y2)/2,0)@RZ(math.atan2(y2-y,x2-x)),c,.01,emis=.3)
def tickm(sc,m,q,c=GRN,s=1.):
    m=m@S(s); a=cl(q*2.5); b_=cl(q*2.5-1); a>0 and sc.bx(.9*a+.01,.34,.2,m@T(-.55+.3*(a-1),-.1,0)@RZ(-.8),c,.05,emis=.3); b_>0 and sc.bx(2.1*b_+.01,.34,.2,m@T(-.25+.68*b_,-.4+.75*b_,0)@RZ(.85),c,.05,emis=.3)
def page(sc,m,w_,h_,num=None,off=0.,seed=0,top=None):
    sc.bx(w_,h_,.16,m,PAP,.03); y0=h_/2-.35
    if top: plate(sc,m@T(0,h_/2-.85,.1),w_*.9,1.1,(top,),PAP,"14161F",.4); y0-=1.2
    smalls(sc,m,w_*.86,y0,-h_/2+(1.0 if num else .3),.36,off,seed); num and plate(sc,m@T(0,-h_/2+.5,.1),w_*.6,.7,(num,),PAP,"4B5563",.4)
def wA(sc,t):
    X=A; room(sc,X,"0E7490","6B4A2F"); m=T(X+1.9,7.6,-2.6); sc.cy(.55,6.6,T(X+1.9,13.9,-2.4)@RZ(pi/2),"B8863A",n=18); page(sc,m,6.0,12.6,None,t*1.5,1); sc.bx(6.0,.14,5,T(X+1.9,1.3,-.2)@RX(.05),PAP,.02); sc.cy(.6,6.0,T(X+1.9,.9,2.4)@RZ(pi/2)@RY(t*2),PAP,n=18); [sc.bx(.05,.1,6.02,T(X+1.9,.9,2.4)@RX(a+t*2)@T(0,.6,0)@RY(pi/2),"B7BCC8",0) for a in np.arange(0,2*pi,pi/4)]
    p=t>pur-.3; h=sue(sc,T(X-2.1,hop(t,.3,9)*p,1.2)@RY(.35),"happy",dict(la=(.4,.1,.5),ra=(1.9,-.25,.9)) if not p else CHEER(t),nod=-.05)
    if not p: lens(sc,T(X-1.75+.14*sin(t*4),4.85+.12*sin(t*3),3.2)@RZ(.35),1.3,True,t)
    pb_(sc,t,bor-.3,X,11.7,0,("SO BORING",),RED,8.0,2.0,pur-.3); pb_(sc,t,pur-.25,X,12.3,0,("ON PURPOSE!",),PUR,8.6,2.1)
def book(sc,m,t): sc.bx(4.2,5.6,1.0,m,RED,.08); sc.bx(4.0,5.3,.7,m@T(.15,0,0),PAP,.02); plate(sc,m@T(0,1.1,.52),3.6,1.5,("A GOOD","BOOK"),RED,"FFD23F",.4); star(sc,m@T(0,-1.2,.6),1.0)
def wDk(sc,t):
    X=Dk; room(sc,X,"B45309","4B2E1E"); n_=t>W("b","it's",1)-.15
    if not n_: book(sc,T(X+1.9,6.6+.15*sin(t*5),-.5)@RY(-.2+.1*sin(t*3)),t); sue(sc,T(X-2.4,0,1.2)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(1.7,.0+.3*sin(t*14),1.0)),yaw=.3*sin(t*12)); q=P(t,nbk-.1); t>nbk-.15 and [sc.bx(7.0*q,.6,.3,T(X+1.9,6.6,.9)@RZ(a),"111827",.05) for a in(.8,-.8)]; return
    c=t>b("c")-.12; m=T(X+1.2,7.6,-2.2); page(sc,m,7.4,10.8,None,t*(0 if not c else 1.3),3,"HOLIDAY INSURANCE")
    if not c: pb_(sc,t,sml-.1,X+.2,9.0,1.0,("SMALL PRINT",),BLU,8.0,1.9); [plane(sc,T(X-5+9*cl((t-hol)/1.0),13.9,-1),.45) for _ in(1,) if t>hol-.1]; sue(sc,T(X-2.5,0,1.5)@RY(.3),"happy",HOLD); page(sc,T(X-2.0,3.3,3.0)@RY(.3)@RX(-.6),1.5,1.9,None,0,2)
    else:
        n4=int(4000*ez(cl((t-fou+.35)/.75))); board(sc,T(X,11.2,.6),("%s+ WORDS"%format(n4,","),),RED,8.6,2.0); u=.5+.5*sin(t*2.4); lens(sc,T(X+.2+2.2*u,7.0-1.0*u,1.4),1.5); [sc.bx(.3+.25*H(i+5),.16,.05,T(X-.9+2.2*u+.62*(i%4),7.5-.42*(i//4)-1.0*u,1.55),"14161F",0) for i in range(12)]; sue(sc,T(X-2.6,0,1.5)@RY(.35),"happy",dict(la=(.5,.1,.5),ra=(1.9,.05,.3)))
def wPh(sc,t):
    X=Ph; room(sc,X,"7C3AED","3B1F6B"); m=T(X+1.1,7.3,-2.0)@RZ(.02*sin(t*3)); sc.bx(6.2,11.8,.6,m,"14161F",.5); sc.bx(5.5,10.4,.1,m@T(0,0,.3),"F8FAFC",.1); smalls(sc,m,4.9,4.9,-.6,.34,t*4 if t<tik else tik*4,4,z=.38); k_=t>tik-.05
    sc.bx(1.2,1.2,.15,m@T(-1.9,-1.6,.38),"FFFFFF",.05); [sc.bx(a,b_,.2,m@T(-1.9+x,-1.6+y,.4),"14161F",.02) for a,b_,x,y in((1.3,.14,0,.6),(1.3,.14,0,-.6),(.14,1.3,.6,0),(.14,1.3,-.6,0))]; plate(sc,m@T(.75,-1.6,.4),3.6,1.0,("I HAVE READ IT",),"F8FAFC","14161F",.4); tickm(sc,m@T(-1.85,-1.45,.6),(t-tik)/.35,GRN,.75); sc.bx(4.4,1.5,.2,m@T(0,-3.6,.4),GRN if k_ else "9CA3AF",.3); plate(sc,m@T(0,-3.6,.52),3.6,1.0,("BUY",),GRN if k_ else "9CA3AF","FFFFFF",.6)
    g=t>lif-.35; u=cl((t-lif+.35)/.7); dave(sc,T(X-2.6-3.0*u*0,hop(t,.5,12)*g,1.6)@RY(.45 if not g else .1),"flat" if not k_ else "happy",dict(la=(.4,.1,.5),ra=(1.9+.5*cl((t-tik+.2)/.2)*(t<tik+.2),.0,.1)) if not g else CHEER(t))
    pb_(sc,t,nob-.1,X,13.9,0,("TOO LONG!",),ORG,7.6,1.8,tik-.2); pb_(sc,t,tik+.1,X,13.9,0,("DONE!",),GRN,6.4,1.8)
def bus(sc,m,t): sc.bx(7.2,5.2,2.8,m@T(0,3.4,0),RED,.2,spec=.9); sc.bx(7.25,.2,2.85,m@T(0,3.5,0),"FFF3C4",.03); [sc.bx(1.3,1.2,.1,m@T(-2.5+1.65*i,y,1.42),"BFE8FF",.04,emis=.2) for i in range(4) for y in(2.6,4.8)]; [sc.cy(.75,.4,m@T(x,.75,1.3)@RX(pi/2),"14161F",n=20) for x in(-2.3,2.3)]; [sc.cy(.35,.46,m@T(x,.75,1.3)@RX(pi/2),"D1D5DB",n=14) for x in(-2.3,2.3)]
def bigclock(sc,X,z,t): c="C9A15A"; sc.bx(4.2,15,4.2,T(X,7.5,z),c,.08); [sc.bx(.35,14.6,.3,T(X+q,7.4,z+2.15),"A97F3E",.03) for q in(-1.7,-.6,.6,1.7)]; sc.bx(5,4.8,5,T(X,16.6,z),c,.08); clock(sc,T(X,16.6,z+2.7),t,(t*.3)%1,2.0); sc.cy(3.6,5.0,T(X,21.4,z)@RY(pi/4),"3F5B4B",.03,n=4)
def case(sc,m,c): sc.bx(1.5,2.0,.8,m@T(0,1.1,0),c,.12); sc.bx(.7,.16,.16,m@T(0,2.5,0),"14161F",.03); [sc.bx(.1,.5,.1,m@T(q*.3,2.3,0),"14161F",0) for q in(-1,1)]
def wLo(sc,t):
    X=Lo; sc.bx(50,.16,9,T(X,.0,-4.0),"3B3F4A",0,spec=.05); [sc.bx(2.2,.03,.28,T(X-22+i*5,.1,-3.0),"FFF3C4",0) for i in range(10)]; sc.bx(50,.24,12,T(X,-.02,6.2),"B9BEC9",.05); bigclock(sc,X-1.9,-15,t); [hs(sc,X+x,-15,i+2,7.5) for i,x in enumerate((-15.5,-9,4.5,11,17.5))]; r=t>b("e2")-.3; u=t-b("e")+.3; bus(sc,T(X+11-5.2*u if not r else X+11-5.2*2.2-7*(t-b("e2")+.3),.1,-5.0),t)
    for i,x in enumerate((-3.5,3.4) if 1 else ()): civ(sc,i+1,T(X+x,.1+hop(t+i,.3,9),.8)@RY(-.25*x/3),"happy" if not r else "flat",CHEER(t,i) if not r else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); case(sc,T(X+x+1.5*(-1)**i*-1*0+(-1.5 if i==0 else 1.5)*0+(1.6 if i==0 else -1.6),.1,-.2),("F5B700","2BB673")[i])
    if not r: sue(sc,T(X,.1,2.0),"happy",CHEER(t)); pb_(sc,t,lon-.15,X,13.3,-3,("LONDON!",),RED,8.0,2.0); 
    else: sue(sc,T(X,.1,2.0),"happy",dict(la=(1.5,-.25,1.1),ra=(1.5,-.25,1.1))); page(sc,T(X,3.6,3.5)@RX(-.5),2.0,2.0,None,t,6); pb_(sc,t,evr-.1,X,9.2,-1,("EVERY WORD",),PUR,7.8,1.9)
def wPg(sc,t):
    X=Pg; g=t>b("g")-.15; room(sc,X,"BE123C","4A1F2B")
    if not g: n_=t>nop-.12; sue(sc,T(X,0,1.4),"smirk" if n_ else "flat",dict(la=(1.5,-.25,1.1),ra=(1.5,-.25,1.1)),yaw=.5*sin(t*11)*n_); page(sc,T(X,3.4,2.9)@RX(-.5),2.0,2.0,None,t,6); [civ(sc,i+1,T(X+x,0,.3)@RY(-.5*x/3),"angry" if i else "sad",dict(la=(2.0 if i else .4,.1,.5),ra=(.4 if i else 2.0,.1,.5))) for i,x in enumerate((-3.5,3.5))]; pb_(sc,t,stp-.15,X,10.2,-1,("STOP?",),ORG,6.6,2.0,nop-.1); pb_(sc,t,nop-.06,X,9.9,-1,("NOPE.",),RED,7.2,2.3)
    else:
        for i,(t0,n_) in enumerate(((p2,"2"),(p3,"3"),(p4,"4"))): q=cl((t-t0+.15)/.16); x=(-2.9,0,2.9)[i]; t>t0-.15 and (lambda m:(page(sc,m,3.6,5.6,None,0,i*3),sc.cy(1.0,.2,m@T(0,0,.2)@RX(pi/2),(RED,BLU,GRN)[i],n=26),sc.panel(1.2,1.2,m@T(0,0,.33),k.label((n_,),120,120,(RED,BLU,GRN)[i],"FFFFFF"),.5)))(T(X+x,10.0+.5*(i==1),-2+.4*i+7*(1-q))@RZ((.08,-.03,-.09)[i]+.5*(1-q)))
        sue(sc,T(X,hop(t,.4,9),1.5),"happy",CHEER(t)); [star(sc,T(X+x,5.0+.3*sin(t*6+x),1)@RZ(t*2),.45) for x in(-3.2,3.2)]
def wLa(sc,t):
    X=La; room(sc,X,"1E3A8A","0F1B3D"); j=t>b("j")-.18
    if not j:
        d=E_(t,b("i")-.3,las-.1); m=T(X+.9,8.6+7*(1-d),-2.4); page(sc,m,7.6,10.0,"PAGE 7",0,7); y=-2.4; s_=t>spt-.1
        u=cl((t-spt+.9)/.9); lx,ly=X-1.5+2.6*ez(u),12-5.6*ez(u); lens(sc,T(lx,ly,.9),1.7)
        [(t>thr-.15+.09*i) and sc.bx((1.0,.55,1.0)[i],.42,.08,T(lx+(-.95,0,.95)[i],ly,1.05)@S(P(t,thr-.1+.09*i)),RED,.03,emis=.4) for i in range(3)]
        sue(sc,T(X-2.6,0,1.5)@RY(.3),"smirk" if not s_ else "shock",dict(la=(.5,.1,.5),ra=(2.2,.0,.2)) if not s_ else UP); pb_(sc,t,las-.1,X,13.6,0,("LAST PAGE",),ORG,7.4,1.7,spt-.1); pb_(sc,t,thr+.1,X,12.9,0,("3 WORDS?",),RED,7.0,1.8)
    else:
        m=T(X,9.2,-2.2); sc.bx(9.2,8.8,.2,m,PAP,.04); smalls(sc,m,8.2,4.1,2.9,.36); smalls(sc,m,8.2,-3.0,-4.2,.36,0,3); [t>t0-.1 and plate(sc,m@T(0,y,.14)@S(P(t,t0-.05)),8.0,h_,(s,),PAP,c,.35,120) for s,t0,y,h_,c in(("PAYS",pay,1.7,2.1,"14161F"),("TO READ",W("j","to"),-.8,2.1,RED))]; sue(sc,T(X,0,1.6),"shock",dict(la=(1.5,-.3,2.2),ra=(1.5,-.3,2.2))); conf(sc,t,rea+.2,X,1)
def wCo(sc,t):
    X=Co; room(sc,X,"15803D","2F4A35"); h_=t>W("k","so")-.15; sc.bx(9.0,1.9,.3,T(X,13.0,-6.6),"1E3A8A",.06); plate(sc,T(X,13.0,-6.4),8.6,1.5,("INSURANCE",),"1E3A8A","FFD23F",.5)
    if not h_: table(sc,X,8.4,2.0); [suit(sc,i,T(X+x,1.0,-.2)@RY(-.1*x),"smirk",dict(la=(1.1,.0,1.0),ra=(1.1+(.9 if i==1 else 0),-.1,1.0 if i!=1 else .4))) for i,x in enumerate((-2.9,0,2.9))]; pb_(sc,t,nb2-.15,X,9.7,-1,("READERS: 0",),RED,7.6,1.9)
    else:
        n=14; [sc.bx(4.4,.3,3.0,T(X+1.3+.12*sin(i*3),.2+.32*i,0)@RY(.08*sin(i*2)),PAP if i%2 else "E5E7EB",.02) for i in range(n)]; u=E_(t,hid-.3,hid+.45); m=T(X+1.3+2.6*(1-u),3.0,1.3+.5*(1-u)); u<.97 and board(sc,m,("$ SHHH $",),"FFC928",3.0,1.0,"14161F"); u>=.97 and sc.bx(2.4,.16,.5,T(X+1.3,3.0,1.4),"FFC928",.02,emis=.5+.4*sin(t*9))
        suit(sc,1,T(X-2.6,0,1.4)@RY(.5),"smirk",dict(la=(.3,.1,.3),ra=(2.1,-.35,2.2)),); suit(sc,0,T(X+4.6,0,.2)@RY(-.5),"smirk",dict(la=(1.5,.0,.3),ra=(1.5,.0,.3))); bub(sc,t,W("k","something")-.1,X-1.9,8.3,0,("SHHH...",),PUR,4.4,1.6)
def wFa(sc,t):
    X=Fa; room(sc,X,"6D28D9","3B2F4A"); m=T(X,9.2,-2.4); sc.bx(9.4,9.6,.2,m,PAP,.04); smalls(sc,m,8.4,4.5,3.7,.36); smalls(sc,m,8.4,-3.9,-4.7,.36,0,2)
    for s,t0,y,c,h_ in(("IF YOU'VE READ",W("l","if"),2.9,"14161F",1.35),("THIS FAR...",W("l","this"),1.5,"14161F",1.35),("YOU ARE ONE OF",one-.15,-.4,RED,1.35),("THE VERY FEW",W("l","very"),-1.9,RED,1.5)): t>t0-.15 and plate(sc,m@T(0,y,.14)@S(P(t,t0-.1)),8.4,h_,(s,),PAP,c,.35,110)
    sue(sc,T(X-1.6,hop(t,.35,10)*(t>few-.1),1.6)@RY(.1),"shock" if t<few else "happy",dict(la=(1.5,-.3,2.2),ra=(1.5,-.3,2.2)) if t<few else CHEER(t)); lens(sc,T(X+2.4,3.6+.2*sin(t*4),2.0)@RZ(.1),1.2,True,t)
bundl=dollars(lambda sc,x,z,f,s:cash(sc,x,z,f,0,s))
def wMo(sc,t):
    X=Mo; room(sc,X,"0F766E","134E4A"); g=t>ten-.3
    if not g: plinth(sc,X,.6,1.4,"FFC928"); sue(sc,T(X,1.5,.9),"happy",CHEER(t)); pb_(sc,t,fst-.15,X,11.2,-1,("1ST TO FIND IT",),PUR,8.4,1.8,win-.1); pb_(sc,t,win-.08,X,11.2,-1,("WINS...",),GRN,6.8,1.9); [civ(sc,i+2,T(X+x,0,0)@RY(-.1*x),"flat",dict(la=(.3,.1,.3),ra=(1.9,-.2,2.2))) for i,x in enumerate((-3.5,3.5))]
    else: cash(sc,X+1.0,-1.2,cl((t-ten+.3)/.5),0,1.0); sue(sc,T(X-2.8,hop(t,.5,10),2.0)@RY(.3),"shock",UP); pb_(sc,t,ten-.15,X,10.4,-.5,("$10,000",),RED,8.8,2.7); dollars(rain)(sc,t,10,10,16,(-3,5)) if 0 else [sc.bx(1.3,.1,.7,T(X-5+10*H(i),16-((t*6+16*H(i+3))%16),-5.5+3*H(i+5))@RY(t*3+i)@RX(t*4+i),"4FBF70",.02) for i in range(14)]
def wCl(sc,t):
    X=Cl; o=t>b("o")-.15; room(sc,X,"C2410C" if not o else "0369A1","4B2E1E" if not o else "1E3A5F")
    if not o:
        u=cl((t-b("n"))/.95); n=int(1+364*ez(u)); m=T(X,8.6,-2); sc.bx(7.6,8.0,.5,m,"FFFFFF",.1); sc.bx(7.6,1.7,.56,m@T(0,3.2,0),RED,.08); plate(sc,m@T(0,3.2,.3),6.8,1.2,("DAY",),RED,"FFFFFF",.5); plate(sc,m@T(0,-.6,.28),6.6,4.0,(str(n),),"FFFFFF","14161F",.35,70); [sc.bx(3.6,2.8,.04,T(X+(-1)**i*(3.2+2.5*v),9.0-9*v*v,.6+2*v)@RZ(v*4+i)@RX(v*3),"FFFFFF",.01) for i in range(5) for v in [((t*1.5+i/5)%1)]]; [suit(sc,i,T(X+x,0,1.3)@RY(-.1*x),"smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))) for i,x in enumerate((-2.9,2.9))]; pb_(sc,t,yea-.1,X,13.9,-.5,("A WHOLE YEAR",),BLU,8.2,1.7)
    else:
        f=cl((t-fnd)/1.2); clock(sc,T(X+1.7,7.9,-1.5),t,f*3%1,2.9); sue(sc,T(X-2.4,hop(t,.4,10)*(t>twe),1.4)@RY(.3),"happy",CHEER(t) if t>twe-.1 else dict(la=(.5,.1,.5),ra=(2.3,.1,.1))); pb_(sc,t,twe-.15,X,12.7,-.5,("23 HOURS",),GRN,8.4,2.2); suit(sc,1,T(X+3.3,0,1.6)@RY(-.4),"shock",UP if t>twe else None); t>twe and conf(sc,t,twe+.1,X,1)
def wCr(sc,t):
    X=Cr; room(sc,X,"475569","374151",34); z=t>W("o2","they")-.12
    for i in range(8):
        r=i//4; x=(-3.9,-1.3,1.3,3.9)[i%4]+(.0 if r==0 else 1.3*0); y=1.8*(1-r)+.0; zz=-3.4*(1-r)+.9; y and sc.bx(2.5,1.8,2.2,T(X+x,.9,zz),"334155",.05)
        h=(dave if i==5 else lambda a,m,kd,p:civ(a,i,m,kd,p))(sc,T(X+x,y,zz),"flat" if not z else "happy",dict(la=(1.35,-.25,.9),ra=(1.35,-.25,.9)) if not z else dict(la=(.3,.1,.3),ra=(2.5+.2*sin(t*9+i),.15,.1))); 
        if not z: page(sc,h@T(0,-1.75,1.1)@RX(-.35),1.3,1.5,None,0,i)
        else: u=cl((t-W("o2","they")+.05*i*0)/.7); sc.bx(1.3,1.5,.05,T(X+x+.8*sin(i*3+u*6),y+3.5+6*u-9*u*u,zz+1.2+2*u)@RZ(u*5+i)@RX(u*4),PAP,.01)
    pb_(sc,t,sam-.25,X,12.0,-2,("SAME PAGE",),BLU,8.0,1.9,W("o2","they")-.15); pb_(sc,t,W("o2","spot")-.1,X,12.0,-2,("SPOTTED: NOTHING",),RED,9.0,1.8)
def bboard(sc,X,ls,y=9.8): sc.bx(9.6,5.2,.3,T(X,y,-6.9),"8A5A33",.05); plate(sc,T(X,y,-6.7),9.0,4.6,ls,"14532D","FFFFFF",.35,90)
def secretsign(sc,x,y,z): sc.bx(1.75,.5,.06,T(x,y,z),"FFD23F",.02); sc.panel(1.65,.42,T(x,y,z+.045),k.label(("WELL SPOTTED!",),560,140,"FFD23F","14161F"),.4)
def wSc(sc,t):
    X=Sc; te=t>tea-.3; room(sc,X,"CA8A04","6B4A2F",24); bboard(sc,X,("HOW?",) if not te else ("MISS SUE",) if t<b("q")-.1 else ("SAME TRICK!",)); sue(sc,T(X+(0 if not te else 2.4),.0,.6 if not te else -3.0)@RY(0 if not te else -.25),"smirk" if te else "happy",dict(la=(.4,.1,.5),ra=(1.5,-.3,2.1)) if not te else dict(la=(.4,.1,.5),ra=(2.5,.25,.1)))
    te and [sc.cy(.07,2.2,T(X+4.3,6.6,-3.0)@RZ(-.3),"8A5A33",n=8)]
    sc.bx(2.6,2.2,1.5,T(X-3.9,1.1,-4.2),"6B3E1F",.06); sc.sp(.45,.42,.45,T(X-3.9,2.65,-4.0),RED,spec=1); sc.cy(.04,.4,T(X-3.9,3.15,-4.0),"3F2A14",n=6)
    if te:
        for i,x in enumerate((-3.2,0,3.2)): sc.bx(2.5,.2,1.6,T(X+x,2.0,2.2),"E0B070",.04); [sc.bx(.18,1.9,.18,T(X+x+a,.95,2.2+c),"6B7280",.02) for a in(-1.05,1.05) for c in(-.6,.6)]; sc.bx(1.2,.04,1.0,T(X+x,2.13,2.3)@RY(.1*x),"FFFFFF",.01)
def wSt2(sc,t):
    X=Sc+20; room(sc,X,"DB2777","5B2A4A",16); bboard(sc,X,("TEST TODAY",),10.4); secretsign(sc,X+2.2,.75,2.03)
    table(sc,X+.9,6.4,1.0); sue(sc,T(X-2.9,0,1.8)@RY(.5),"smirk",dict(la=(1.3,-.5,2.3) if t>sec-.2 else (.4,.1,.5),ra=(1.7+.15*sin(t*14),-.05,.2),iry=lambda q:sc.cy(.1,1.3,q@T(0,-.2,.2)@RX(1.0),RED,n=8)))
    m=T(X+1.1,5.0,.9)@RX(-.12); sc.bx(5.0,4.6,.15,m,PAP,.02); plate(sc,m@T(0,1.8,.1),4.4,.8,("TEST",),PAP,"14161F",.4,120); [(sc.sp(.13,.13,.06,m@T(-2.0,.95-.62*i,.1),"14161F"),sc.bx(3.2-.5*(i%2),.16,.08,m@T(.0-.25*(i%2),.95-.62*i,.12),"6B7280",0)) for i in range(5) if i!=2]; g=t>sec-.25; g and (sc.bx(3.9,.5,.05,m@T(0,-.29,.11),"FFE45C",.01,emis=.4),plate(sc,m@T(0,-.29,.15),3.7,.42,("TOP SECRET!",),"FFE45C",RED,.5,160)); pb_(sc,t,hds-.1,X,8.0,-1.5,("SNEAKY!",),PUR,5.0,1.5) if 0 else None
def wTe(sc,t):
    X=Te; room(sc,X,"0369A1","1E3A5F"); m=T(X,8.6,-2.4); sc.bx(9.2,11.4,.2,m,PAP,.04); plate(sc,m@T(0,4.7,.14),8,1.2,("TEST",),PAP,"14161F",.4,90); c=t>b("s2")-.15
    if not c:
        for s,t0,y,co in(("4.  IF YOU'RE READING",b("s"),2.7,BLU),("THIS, SKIP THE",skp-.3,1.3,BLU),("NEXT QUESTION.",que-.45,-.1,BLU)): t>t0-.15 and plate(sc,m@T(0,y,.14)@S(P(t,t0-.1)),8.4,1.35,(s,),PAP,co,.35,110)
        plate(sc,m@T(-1.3,-1.9,.14),5.4,1.1,("5.  9 x 17 = ?",),PAP,"4B5563",.4,90); q=cl((t-que+.1)/.2); q>0 and sc.bx(6.6*q+.05,.3,.12,m@T(-1.3-3.3*(1-q),-1.9,.22),RED,.03,emis=.4)
    else: plate(sc,m@T(0,.9,.14),5.0,4.0,("10",),PAP,"14161F",.35,80); ring_(sc,m@T(0,.9,.25),2.5,2.0,(t-cir+.1)/.5); pb_(sc,t,ext-.1,X+.2,5.3,0,("+ EXTRA POINTS",),GRN,8.0,1.7) if 0 else None; t>ext-.15 and (lambda g:board(sc,T(X,11.9,-1.4)@S(g)@RZ(.04),("EXTRA POINTS!",),GRN,8.2,1.8))(P(t,ext-.1))
    dave(sc,T(X-3.2,0,1.8)@RY(.3),"shock" if t<skp else "happy",dict(la=(.5,.1,.5),ra=(1.9,-.2,2.2)) if t<skp else CHEER(t)); sue(sc,T(X+3.2,0,1.8)@RY(-.3),"smirk",dict(la=(1.2,-.3,1.9),ra=(1.2,-.3,1.9)))
def wUs(sc,t):
    X=Us; sc.bx(60,.15,24,T(X,.0,2),"6CBF52",0); [sc.sp(rx,h_,9,T(X+x,-1,-50),c,spec=0) for x,rx,h_,c in((-22,20,13,"5DA64C"),(18,24,15,"6CB556"))]; sc.cy(.22,15,T(X-4.4,7.5,-3),"E5E7EB",n=12,spec=1.); sc.sp(.4,.4,.4,T(X-4.4,15.1,-3),"FFC928")
    for i in range(9): [sc.bx(.66,.5,.1,T(X-4.1+.63*j,14.2-.5*i,-3+.35*sin(t*5-j*.55)),RED if i%2==0 else "FFFFFF",0) for j in range(13) if not(i<5 and j<5)]
    [sc.bx(.66,2.5,.1,T(X-4.1+.63*j,13.2,-3+.35*sin(t*5-j*.55)),"1E3A8A",0) for j in range(5)]; [sc.sp(.13,.13,.05,T(X-4.0+.7*(i%4),14.1-.6*(i//4),-2.85+.35*sin(t*5-(i%4)*.6)),"FFFFFF",emis=.5) for i in range(16)]
    [sc.bx(2.9,h_,2.4,T(X+x,h_/2,.6),"1E3A8A",.06) for x,h_ in((0,2.2),(-3,1.3),(3,1.3))]; sue(sc,T(X,2.2,.7),"happy",CHEER(t)); dave(sc,T(X-3,1.3,.8),"happy",CHEER(t,1)); civ(sc,1,T(X+3,1.3,.8),"happy",CHEER(t,2))
    pb_(sc,t,rl-.1,X,9.6,-1.5,("TRUE STORY",),GRN,8.0,1.6,ame-.1); pb_(sc,t,ame-.06,X,9.6,-1.5,("AMERICA",),"1E3A8A",8.0,1.6,twn-.08); pb_(sc,t,twn-.04,X,9.6,-1.5,("2019",),RED,7.0,1.8)
def castle(sc,m): c="8E96A6"; sc.bx(9,6,4,m@T(0,3,0),c,.05); [(sc.cy(1.5,9.5,m@T(x,4.7,.6),"9DA5B4",n=18),sc.cy(1.9,2.8,m@T(x,10.8,.6),"4B5A78",.03,n=18)) for x in(-4.6,4.6)]; [sc.bx(.9,.9,.8,m@T(-3.6+1.8*i,6.4,1.6),c,.03) for i in range(5)]; sc.bx(2.2,3.6,.3,m@T(0,1.8,2.1),"5B3A1E",.05); [sc.bx(.7,1.3,.2,m@T(x,4.0,2.05),"2B2F38",.02) for x in(-2.4,2.4)]
def kilt(sc,m): sc.cy(1.2,1.3,m@T(0,1.75,0),"991B1B",.86,n=18); [sc.cy(1.27,.08,m@T(0,1.4+.35*i,0),"166534",.97,n=18) for i in range(3)]; [sc.bx(.08,1.25,.06,m@RY(a)@T(0,1.72,1.16),"166534",0) for a in np.arange(0,2*pi,pi/5)]
def wSt(sc,t):
    X=St; sc.bx(64,.16,26,T(X,.0,2),"4F9A45",0); [sc.sp(rx,h_,9,T(X+x,-1,-46),c,spec=0) for x,rx,h_,c in((-20,20,17,"6B5B95"),(16,26,21,"5D6FA3"),(0,16,12,"55886B"))]; castle(sc,T(X+1.8,1.0,-17)); sc.sp(12,2.2,6,T(X+1.8,0,-17),"5BA94F"); s_=t>sco-.35
    sc.cy(3.4,.1,T(X+3.0,.1,-4.5)@S(1.5,1,.8),"2C7FB8",n=36,spec=1.); [sc.sp(.55-.05*i,.6+.3*(i==0),.5,T(X+2.2+1.35*i,.35+.25*sin(t*4+i),-4.5),"15803D") for i in range(3)]; sc.cy(.3,2.2,T(X+1.4,1.3+.2*sin(t*3),-4.5)@RZ(.15),"15803D",n=12); sc.sp(.65,.4,.45,T(X+1.0,2.5+.2*sin(t*3),-4.4),"15803D"); sc.sp(.1,.12,.08,T(X+.75,2.65+.2*sin(t*3),-4.0),"FFFFFF",emis=.4)
    sue(sc,T(X-1.5,.1+hop(t,.3,8),1.6)@RY(.2),"happy",CHEER(t)); m=T(X+1.6,.1+hop(t+.2,.3,8),1.6)@RY(-.2); dave(sc,m,"happy",CHEER(t,1)); kilt(sc,m)
    if not s_: [sc.bx(1.3,.1,.7,T(X-5+10*H(i),15-((t*7+16*H(i+3))%16),-1+3*H(i+5))@RY(t*3+i)@RX(t*4+i),"4FBF70",.02) for i in range(16)]
    pb_(sc,t,mon-.1,X,10.0,-1,("$$$",),GRN,5.6,1.9,sco-.3); pb_(sc,t,sco-.2,X,10.0,-1,("SCOTLAND!",),BLU,8.4,2.0)
def wSk(sc,t):
    X=Sk; sc.bx(50,.2,16,T(X,-.05,3),"6CBF52",0)
    for i,x in enumerate((-5.0,5.0)):
        m=T(X+x,0,-8); sc.bx(8.6,7.0,5,m@T(0,3.5,0),("B5533A","C98A3C")[i],.06); sc.bx(9.0,.6,5.4,m@T(0,7.1,0),"5B2F22",.05); [sc.bx(1.5,1.7,.2,m@T(a,y,2.55),"DFF3FF",.03,emis=.15) for a in(-2.9,2.9) for y in(2.0,5.0)]; sc.bx(1.8,3.0,.3,m@T(0,1.5,2.6),"14532D",.05); board(sc,m@T(-.7*(-1)**(i+1),8.0,2.9),("SCHOOL",),BLU,4.6,1.6); u=E_(t,schs-.35+.15*i,schs+.05+.15*i); v=m@T(-.7*(-1)**(i+1),10.4+6*(1-u),2.2); sc.sp(1.35,1.5,1.1,v,"C9A56B"); sc.cy(.45,.5,v@T(0,1.6,0),"A07C45",n=12); sc.panel(1.3,1.3,v@T(0,0,1.15),k.label(("$",),130,130,"C9A56B","14532D"),.3)
    sue(sc,T(X,.1,1.6),"happy",CHEER(t)); [civ(sc,i+2,T(X+x,.1+hop(t+i,.3,9),.6)@RY(-.2*x/3),"happy",CHEER(t,i)) for i,x in enumerate((-3.2,3.2))]; pb_(sc,t,bot+.1,X,14.0,-3,("SCHOOLS WIN TOO",),GRN,8.8,1.8)
def wEn(sc,t):
    X=En; x_=t>b("x")-.15; y_=t>b("y")-.12; room(sc,X,"7C3AED" if not x_ else "1E1B4B","3B1F6B" if not x_ else "0F0B2A")
    if not x_: page(sc,T(X+1.9,6.8,-1.6)@RZ(-.04+.02*sin(t*4)),5.2,8.4,None,t*.7,9); sue(sc,T(X-2.3,0,1.3)@RY(.25),"smirk",dict(la=(.5,.1,.5),ra=(2.1+.2*sin(t*9),-.05,.1))); pb_(sc,t,alw-.1,X,12.3,0,("READ IT!",),RED,7.2,2.0)
    elif not y_:
        u=t*2.2; lens(sc,T(X+2.6*sin(u),8.4+1.3*sin(2*u),.5),2.0); [plate(sc,T(X+2.6*sin(u),8.4+1.3*sin(2*u),.62),2.2,2.2,("?",),"CFEFFF",PUR,.5,90)]; sue(sc,T(X-2.1,0,1.3),"shock",dict(la=(.5,.1,.5),ra=(1.9,-.2,2.2)),yaw=.7*sin(u)); dave(sc,T(X+2.1,0,1.3),"flat",dict(la=(1.9,-.2,2.2),ra=(.5,.1,.5)),yaw=.7*sin(u)); pb_(sc,t,hi2-.2,X,12.9,0,("WHERE?",),ORG,6.8,1.7)
    else: sue(sc,T(X-1.9,0,1.3)@RY(.15),"smirk",dict(la=(.5,.1,.5),ra=(1.7,-.1,.0))); dave(sc,T(X+2.1,0,1.3)@RY(-.1),"shock",UP); lens(sc,T(X-.1,5.0,3.0)@RZ(.1),.95,True,t); pb_(sc,t,did,X,10.1,-1,("WATCH IT AGAIN",),GRN,8.4,1.8)
BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
def hs(sc,x,z,i,h=7): c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
WL=[(A,wA,16),(Dk,wDk,16),(Ph,wPh,16),(Lo,wLo,25),(Pg,wPg,16),(La,wLa,16),(Co,wCo,16),(Fa,wFa,16),(Mo,wMo,16),(Cl,wCl,16),(Cr,wCr,17),(Sc,wSc,12),(Sc+20,wSt2,8),(Te,wTe,16),(Us,wUs,30),(St,wSt,32),(Sk,wSk,25),(En,wEn,16)]
def fill(sc,cx,t):
    for (a,_,wa),(c,_,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<4 or cx<lo-16 or cx>hi+16: continue
        L=hi-lo; n=max(1,round(L/7)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,560,L=1600,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in WL:
        if abs(x-cx)<11+r: f(sc,t)
    sh=(0,0,0)
    for q in(pur,nbk,tik,nop,p2,p3,p4,thr,pay,rea,ten,twe,skp): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 32)
ONETAKE=1; SND=dict(fx=[("flip",.05),("whoosh",.4),("sad",bor-.1),("boom",pur),("cheer",pur+.1),("pop",b("b")+.1),("boom",nbk),("pop",sml),("whoosh",hol),("ding",ins),("machine",fou-.3),("ding",lng),("squeak",tin),("sad",nob),("machine",nob+.3),("click",tik),("ding",tik+.15),("cheer",lif-.2),("horn",b("e")),("bell",lon),("cheer",lon+.1),("flip",b("e2")+.1),("pop",evr),("ding",wrd),("pop",stp),("boom",nop),("boom",p2),("boom",p3),("boom",p4),("cheer",p4+.2),("whoosh",las-.5),("ding",las),("up",spt-.2),("pops",thr),("boom",pay),("boom",rea),("coins",rea+.15),("pop",cmp_),("sad",nb2),("flip",hid-.1),("squeak",W("k","something")),("pop",W("l","if")),("pop",rd2),("boom",one),("ding",few),("cheer",few+.1),("pop",fst),("up",win),("boom",ten),("coins",ten+.1),("coins",dol),("cheer",ten+.3),("machine",gav),("flip",yea),("whoosh",fnd),("boom",twe),("bell",twe+.1),("cheer",hrs),("crowd",doz),("pop",sam),("flip",W("o2","they")),("sad",tng-.1),("pop",how),("bell",tea-.3),("ding",tea),("pop",exa),("ding",tri),("squeak",hds),("pop",sec),("ding",sec+.1),("flip",tst),("pop",b("s")),("pop",skp-.3),("boom",que),("squeak",cir),("up",cir+.1),("ding",ext),("cheer",ext+.1),("ding",rl),("pop",ame),("ding",twn),("coins",mon),("cheer",sco),("boom",schs),("boom",schs+.15),("coins",schs+.2),("pop",alw),("flip",sm2),("pop",hi2),("squeak",tsg),("ding",did),("up",sp2-.1)]+[("whoosh",b(x)-.2) for x in("b","c","d","e","f","i","k","l","m","n","o","o2","p","r","s","u","v","w","x")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
