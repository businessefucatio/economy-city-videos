import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Ex,Dr,Pg,Gd,Ty,Dw,Gr,Tw,En,Di=0.,55.,110.,170.,225.,280.,335.,390.,445.,505.,560.
GRN,RED,BLU,ORG,PUR="16A34A","DC2626","1E3A8A","C2410C","7C3AED"
bro=W("a","brother"); pho=W("a","phone"); few=W("b","few"); ide=W("b","idea"); con=W("c","concert"); aus=W("c","australia"); fin=W("c","finished"); hom=W("d","home"); wnt=W("d","wants"); bnd=W("d","band"); prb=W("e","problem"); him=b("e2")
pas=W("f","pass"); lst=W("f","list"); kno=W("f","know"); fne=W("g","fine"); fam=W("g","family"); prf=W("h","proof"); shw=W("h","shows"); ph2=W("h","phone"); pge=W("i","page"); enc=W("i","encyclopedia"); nme=W("i","name"); fm2=W("i","family"); idc=W("j","id"); sam=W("j","same"); let=W("k","lets"); hw=W("l","how"); gt=W("l","get")
anb=W("m","anybody"); chg=W("m","change"); evn=b("m2"); typ=W("n","typed"); rgt=W("n","right"); wai=W("o","waiting"); drs=W("o","dressing"); fiv=W("o","five"); nev=W("p","never"); opn=W("q","opens"); hbr=W("q","brother"); thr=W("r","thrown"); nop=W("r1","nope"); ber=W("r1","beer"); mor=W("r2","more")
gen=W("s","genius"); sen=W("s","seen"); onl=W("t","online"); mad=W("t","mad"); rea=W("u","real"); mel=W("u","melbourne"); two=W("u","two"); loo=W("v","look"); ton=W("v","tonight"); unc=W("w","uncle")
CAM=autocam([(0,A+.3,14.5,5.0,1.2,-.7),(W("a","on")-.25,A-1.5,11.5,4.9),(b("b")-.25,A,18,5.6),(W("b","and")-.2,A,21.5,6.6),(b("c")-.3,A,26,7.6,2.2),(W("c","the")-.2,A,21,6.6),(b("d")-.3,Ex,21,6.0),(W("d","but")-.25,Ex,18.5,6.4),(bnd-.5,Ex,19,6.6),
(b("e")-.3,Gd,19,5.8),(him-.3,Gd+1.4,13,6.4),(b("f")-.25,Gd,20.5,6.2),(lst-.5,Gd,18.5,6.0),(W("f","and")-.2,Gd,20.5,6.2),(b("g")-.25,Gd,18.5,6.0),(W("g","i'm")-.2,Gd-.6,15,5.4),(b("h")-.25,Gd,20,6.2),(shw-.4,Gd,16.5,5.8),
(b("i")-.3,Pg,21,7.2),(enc-.35,Pg-.2,20,7.2),(W("i","and")-.2,Pg-.2,18,6.9),(b("j")-.3,Gd,19,6.0),(sam-.5,Gd+.1,17.5,7.2),(b("k")-.25,Gd,21,6.4),(b("l")-.3,Pg,21,7.2),(b("m")-.3,Ty,23,7.0,2.0),(evn-.2,Ty,14.5,5.2),(b("n")-.25,Ty,19,6.4),(rgt-.2,Ty,15.5,6.0),
(b("o")-.3,Dw,20,6.0),(fiv-.3,Dw,18,6.2),(b("p")-.25,Dw,15.5,5.4),(b("q")-.25,Dw,20,6.0),(W("q","and")-.2,Dw+.9,15.5,5.6),(b("r")-.3,Gr,21,6.2),(nop-.25,Gr,18.5,5.8),(b("r2")-.25,Gr,21,6.0),(b("s")-.25,Gr,16.5,5.6),(gen-.4,Gr,19,6.2),(b("t")-.3,Tw,21,7.0),(W("t","they're")-.2,Tw,19.5,7.2),
(b("u")-.3,En,25,7.8,1.8),(mel-.25,En,22,7.2,1.8),(b("v")-.3,Di,20,6.0),(ton-.5,Di,18,5.8),(b("w")-.25,Di,19.5,6.3)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
FOLD=dict(la=(.9,1.,1.),ra=(.9,1.,1.)); THINK=dict(la=(.5,.1,.5),ra=(.5,.1,1.9)); SIT=dict(ll=(1.45,1.4),rl=(1.45,1.4))
TYPE=lambda t:dict(la=(1.25,-.3,.75),ra=(1.35+.1*sin(t*21),-.3,.75))
# ---------- props
def ph(sc,m,ls=None,s=1.,bg="FFFFFF",fg="14161F"):
    """smartphone facing +z"""
    m=m@S(s); sc.bx(1.5,2.7,.2,m,"14161F",.16,spec=1.); sc.bx(1.3,2.35,.04,m@T(0,0,.1),bg,.03,emis=.4); ls and plate(sc,m@T(0,.3,.13),1.25,1.1,ls,bg,fg,.6,150)
def phback(sc,m,s=1.): m=m@S(s); sc.bx(1.5,2.7,.2,m,"2563EB",.16,spec=1.); sc.bx(.5,.5,.06,m@T(-.4,.95,.12),"14161F",.1); sc.cy(.15,.08,m@T(-.4,.95,.15)@RX(pi/2),"7AB8E8",n=14,spec=2)
def bouncer(sc,m,kind="flat",pose=None,s=1.5):
    m=m@S(s); h=k.person(sc,m,"17171C",kind,0,pose or FOLD,hair="8A8F99",legs="17171C"); sc.bx(1.42,.12,.12,h@T(0,.3,.68),"14161F",.02); [sc.bx(.6,.42,.12,h@T(q*.34,.13,.72),"14161F",.1,spec=1.8) for q in(-1,1)]; [sc.bx(.2,.06,.04,h@T(q*.34-.1,.22,.8),"9CCBF0",.01,emis=.4) for q in(-1,1)]
    q=h@T(0,-.66,0); plate(sc,q@T(0,-.62,.52),1.6,.55,("SECURITY",),"17171C","FFD23F",.5,180); sc.sp(.1,.14,.1,h@T(.7,0,.1),"FFFFFF"); return h
def star1(sc,m,kind="happy",pose=None):
    h=k.person(sc,m,"DB2777",kind,1,pose,hair="FFE14D",legs="14161F"); [sc.cy(.2,1.0,h@T(-.5+.25*i,1.0+.12*sin(i*2),0)@RZ(.35-.17*i),"FFE14D",.05,n=8) for i in range(5)]; return h
def star2(sc,m,kind="happy",pose=None): h=k.person(sc,m,"0891B2",kind,0,pose,hair="5B2A12",legs="14161F"); sc.bx(1.44,.25,1.44,h@T(0,.42,0),"DC2626",.06); return h
def pintg(sc,m,s=1.,f=1.): m=m@S(s); sc.cy(.42,1.2,m@T(0,.6,0),"F5B700",1.1,n=18,emis=.15); sc.cy(.48,.28,m@T(0,1.3,0),"FFFDF5",n=18); [sc.sp(.17,.16,.17,m@T(.3*sin(a),1.45,.3*math.cos(a)),"FFFFFF") for a in np.arange(0,2*pi,pi/3)]; sc.bx(.12,.75,.16,m@T(.68,.65,0),"E8D9A8",.04); [sc.bx(.25,.12,.16,m@T(.55,y,0),"E8D9A8",.04) for y in(.3,1.0)]
def speaker(sc,x,z,n=3): [(sc.bx(2.6,2.6,2.2,T(x,1.3+2.6*i,z),"1F2330",.08),sc.cy(.95,.15,T(x,1.3+2.6*i,z+1.1)@RX(pi/2),"4B5563",n=22),sc.cy(.45,.2,T(x,1.3+2.6*i,z+1.12)@RX(pi/2),"9AA2B2",n=18)) for i in range(n)]
def beams(sc,X,t,n=6,y=16): 
    for i in range(n): a=.35*sin(t*1.7+i*1.3); m=T(X-8+16*i/(n-1),y,-6.0)@RZ(a); sc.cy(.5,.9,m,"2B2F3A",n=12); sc.sp(.5,.35,.5,m@T(0,-.5,0),("FF4FA3","4FC3FF","FFD23F","7CFF6B")[i%4],emis=1.8); sc.bx(.16,8.5,.06,m@T(0,-4.9,0),("FF4FA3","4FC3FF","FFD23F","7CFF6B")[i%4],0,emis=.9)
def stagew(sc,X,t,lit=True):
    sc.bx(34,30,.5,T(X,15,-8.5),"3B1D7A",.05); sc.bx(17,2.4,5,T(X,1.2,-5.2),"1F2330",.06); sc.bx(17.1,.3,5.1,T(X,2.4,-5.2),"7C3AED",.04,emis=.3); [speaker(sc,X+q*7.1,-3.4) for q in(-1,1)]; beams(sc,X,t); sc.bx(40,.1,24,T(X,.0,4),"2A2240",0)
def heads(sc,X,t,n=14,z=5.2,up=True):
    for i in range(n): x=X-7.5+15*(i%7)/6+(.9 if i>=7 else 0); zz=z-2.3*(i//7); civ(sc,i+1,T(x,.3*abs(sin(t*8+i)) if up else 0,zz)@RY(pi),"happy",CHEER(t,i) if up else None)
def rope(sc,X,z):
    for q in(-1,1): sc.cy(.16,2.6,T(X+q*1.9,1.3,z),GOLD,n=12,spec=1.2); sc.sp(.28,.28,.28,T(X+q*1.9,2.7,z),GOLD,spec=1.2); sc.cy(.5,.12,T(X+q*1.9,.06,z),GOLD,n=18)
    [sc.sp(.17,.17,.17,T(X-1.9+3.8*i/16,2.35-.75*sin(pi*i/16),z),"DC2626") for i in range(17)]
def bdoor(sc,X,op=0.,ls=("BACKSTAGE",),c="7C2D12"):
    sc.bx(4.4,7.6,.3,T(X,3.8,-6.9),"14161F",.05); sc.bx(3.7,7.0,.2,T(X,3.5,-6.78),"FFE9A8",.02,emis=.7*op); m=T(X-1.85,3.5,-6.6)@RY(-1.9*op if 0 else 1.75*op*-1)@T(1.85,0,0); sc.bx(3.7,7.0,.25,m,c,.05); [sc.bx(2.8,2.5,.08,m@T(0,y,.14),"9A3412",.05) for y in(1.6,-1.6)]; sc.sp(.2,.2,.2,m@T(1.45,0,.25),GOLD,spec=1.4); ls and board(sc,T(X,8.7,-6.3),ls,"14161F",6.4,1.5,"FFD23F")
def wiki(sc,m,t,w0,hi=1.,nm=True,caret=False,title="THE BAND"):
    """giant encyclopedia page. 8.6 x 10.6 centred"""
    sc.bx(8.9,10.9,.3,m@T(0,0,-.12),"14161F",.12); sc.bx(8.5,10.5,.1,m@T(0,0,.04),"FFFFFF",.03); sc.bx(8.5,1.0,.06,m@T(0,4.75,.2),"E5E7EB",.0); [sc.cy(.17,.08,m@T(-3.8+.5*i,4.75,.24)@RX(pi/2),c,n=14) for i,c in enumerate(("DC2626","F5B700","16A34A"))]; plate(sc,m@T(.9,4.75,.25),5.6,.66,("ANYBODY CAN EDIT",) if t>b("m")-.5 else ("BIG ENCYCLOPEDIA",),"FFFFFF","6B7280",.4)
    plate(sc,m@T(-1.5,3.4,.2),5.2,1.1,(title,),"FFFFFF","14161F",.4); sc.bx(7.9,.06,.05,m@T(0,2.75,.2),"9AA2B2",0); [sc.bx(4.6-.7*H(i+2),.2,.05,m@T(-1.55-.35*H(i+2),2.25-.42*i,.2),"C3C8D2",0) for i in range(5)]
    sc.bx(2.5,2.6,.05,m@T(2.65,1.2,.2),"7C3AED",.02); [(sc.bx(.75,.8,.06,m@T(2.1+1.1*i,.5,.24),c,.03),sc.bx(.5,.5,.06,m@T(2.1+1.1*i,1.2,.24),"F1C39B",.05),sc.bx(.55,.2,.07,m@T(2.1+1.1*i,1.5,.25),h_,.02)) for i,(c,h_) in enumerate((("DB2777","FFE14D"),("0891B2","5B2A12")))]
    plate(sc,m@T(-2.3,-.65,.2),3.6,.95,("FAMILY:",),"FFFFFF","1D4ED8",.4); sc.bx(7.9,.05,.05,m@T(0,-1.2,.2),"9AA2B2",0)
    if nm: 
        s="DAVE"; n=len(s) if w0 is None else int(max(0,min(len(s),(t-w0)/.17))); bg="FFF08A" if (w0 is None or n==len(s)) else "FFFFFF"
        sc.bx(7.4*hi,1.9*hi,.06,m@T(0,-2.35,.19),bg,.04); n and plate(sc,m@T(-.9+0*(4-n),-2.35,.24)@S(hi),1.35*n if 0 else 4.8,1.6,(s[:n],),bg,"DC2626" if 0 else "14161F",.5); (w0 is not None and n<4 and int(t*6)%2==0) and sc.bx(.14,1.3,.06,m@T(-2.6+1.1*n,-2.35,.26),"2563EB",0)
        (w0 is None or n==4) and plate(sc,m@T(2.45,-2.35,.24)@S(hi),2.3,.7,("BROTHER",),bg,"DC2626",.5,120)
    [sc.bx(7.6-1.6*H(i+6),.2,.05,m@T(-.8*H(i+6),-3.8-.4*i,.2),"C3C8D2",0) for i in range(3)]
# ---------- worlds
def wA(sc,t):
    X=A; stagew(sc,X,t)
    if t<b("c")-.15:
        b_=t>W("b","and")-.2; z0=t<W("a","on")-.2; x=X-1.5
        if t<b("b")-.1:
            dave(sc,T(x,0,2.0)@RY(.18+.05*sin(t*5)),"smirk",TYPE(t)); phback(sc,T(x+.05,3.05+.05*sin(t*21),3.55)@RX(-.45),.72); g=P(t,bro-.35)
            star2(sc,T(X-.1,2.5+.4*abs(sin(t*9+1)),-4.4),"happy",CHEER(t)); t<bro-.45 and star1(sc,T(X+2.3,2.5+.4*abs(sin(t*9)),-4.2),"happy",dict(la=(1.3,.1,.9),ra=(2.7,.1,.2)))
            if t>bro-.45: hh=star1(sc,T(X+1.75,1.2*(1-min(1,g)) ,1.5+0)@S(max(.05,min(1.08,g)))@RY(-.25),"shock",dict(la=(.5,.1,.5),ra=(.5,.1,.5))); puff(sc,t,bro-.15,(X+1.75,2.5,2.5),16,CC,8); 
            else: sc.bx(1.9,.05,1.9,T(X+1.75,.08,1.6),"FFD23F",.02,emis=.9); plate(sc,T(X+1.75,3.0+.1*sin(t*8),1.5),1.9,2.3,("?",),"7C3AED","FFFFFF",.7)
            pb_(sc,t,bro-.1,X+.2,9.0,-.5,("NEW BROTHER!",),PUR,6.4,1.6,W("a","on")-.2); [sc.sp(.12+.05*i,.12+.05*i,.1,T(x+1.1+.25*i,3.6+.9*i+.2*sin(t*6+i),3.0),"4FC3FF",emis=1.) for i in range(4) if t>1.7]
        elif not b_:
            dave(sc,T(X-1.5,0,2.0),"happy",CHEER(t)); star1(sc,T(X+1.8,0,1.5),"flat",None); m=T(X,9.7,-.4); pb_(sc,t,few-.2,X,10.0,-.5,("A FEW SECONDS",),"2563EB",7.4,1.8)
        else:
            dave(sc,T(X-2.5,0,2.2)@RY(.5),"smirk",THINK); h=star1(sc,T(X+1.7,2.5,-3.8)@RY(.3*sin(t*2)),"happy",dict(la=(2.5,-.2,.2),ra=(1.4,-.3,1.0))); pb_(sc,t,ide-.3,X,12.2,-.5,("NO IDEA",),RED,6.6,1.9); star2(sc,T(X-1.6,2.5,-4.2),"happy",CHEER(t))
        return
    fn=t>fin-.1; star1(sc,T(X-1.9,2.5+.5*abs(sin(t*9))*(not fn),-4.2),"happy",dict(la=(1.3,.1,.9),ra=(2.7,.1,.2)) if not fn else dict(la=(.3,.1,.3),ra=(2.7,.35+.2*sin(t*12),.2))); star2(sc,T(X+1.9,2.5+.5*abs(sin(t*9+1))*(not fn),-4.2),"happy",dict(la=(1.3+.3*sin(t*14),-.1,.4),ra=(1.3-.3*sin(t*14),-.1,.4)) if not fn else dict(ra=(.3,.1,.3),la=(2.7,.35+.2*sin(t*12),.2))); sc.bx(3.0,1.4,1.2,T(X+1.9,3.2,-2.9),"DB2777",.06); [sc.cy(.45,.1,T(X+1.2+1.4*i,3.95,-2.9),"14161F",n=18) for i in(0,1)]
    heads(sc,X,t,14); conf(sc,t,fin-.1,X,-1); pb_(sc,t,con-.1,X,14.0,-2,("A CONCERT",),PUR,8.6,2.0,aus-.1); pb_(sc,t,aus-.05,X,14.0,-2,("AUSTRALIA",),GRN,8.8,2.0,W("c","the")-.1); pb_(sc,t,fin-.15,X,12.0,-2,("THE END!",),RED,7.6,2.0)
def wEx(sc,t):
    X=Ex; v=t>W("d","but")-.2; room(sc,X,"4338CA","2A2240",34,22); sc.bx(34,.3,9,T(X,0,10.5),"2A2240",.03); sc.bx(5,7.5,.3,T(X+5.5,3.75,-7.0),"FFE9A8",.03,emis=.6); board(sc,T(X+5.5,8.6,-6.6),("EXIT",),GRN,4.0,1.5) 
    for i in range(8):
        x=X-9+((t-b("d"))*4.2+i*2.6)%19; abs(x-X)<13 and (not v or i%2==0) and civ(sc,i+1,T(x,.1*abs(sin(t*9+i)),-1.8-1.4*(i%2))@RY(1.25),"happy" if i%3 else "flat",walk(t*9+i,.6))
    dave(sc,T(X-.3,0,1.7)@RY(0 if v else .5*sin(t*4)),"flat" if not v else "smirk",THINK if not v else dict(la=(.5,.1,.5),ra=(.5,.1,1.9)) if t<bnd-.3 else CHEER(t)); pb_(sc,t,hom-.2,X,11.2,-.8,("HOME TIME",),BLU,7.4,1.9,W("d","but")-.1)
    if t>wnt-.1: q=P(t,wnt); [sc.sp(r,r,r*.6,T(X+.4+.5*i,6.0+.55*i,1.0)@S(min(1,q)),"FFFFFF",emis=.4) for i,r in enumerate((.18,.28))]; m=T(X+.3,9.3,-.6)@S(q); sc.sp(4.1,2.5,.5,m,"FFFFFF",emis=.35); t>wnt+.1 and (star1(sc,m@T(-1.9,-1.9,.5)@S(.62),"happy",CHEER(t)),star2(sc,m@T(1.9,-1.9,.5)@S(.62),"happy",CHEER(t,2)),dave(sc,m@T(0,-1.9,.8)@S(.62),"happy",CHEER(t,4)))
def wGd(sc,t):
    X=Gd; room(sc,X,"B45309","3B2F4A",30,22); [sc.bx(.25,22,.2,T(X+x,11,-7.05),"92400E",0) for x in(-9,-6,6,9)]; inn=t>b("k")-.15; op=E_(t,let-.3,let+.1) if inn else 0; bdoor(sc,X+1.6 if not inn else X+.6,op); dx=1.7
    if t<b("f")-.12:
        u=t>him-.18; bouncer(sc,T(X+dx,0,-2.0),"flat" if not u else "angry",FOLD,1.5*(1+.05*(u and max(0,1-(t-him)*5)))); rope(sc,X+dx,1.2); dave(sc,T(X-2.6,0,2.4)@RY(2.3 if 0 else .9),"smirk" if not u else "shock",walk(t*9,.4) if not u else UP); pb_(sc,t,prb-.15,X,12.9,-1,("1 PROBLEM",),RED,7.4,1.8,him-.2); pb_(sc,t,him-.05,X+1.4,10.8,-.6,("HIM.",),RED,4.6,1.7); return
    if inn:
        bouncer(sc,T(X+4.3,0,-1.8)@RY(-.5),"flat",dict(la=(.5,.1,.5),ra=(1.6,-.5,.1)) if 0 else dict(la=(.1,1.35+.08*sin(t*9),.1),ra=(.3,.2,.3)),1.45); q=E_(t,b("k")-.1,b("k")+1.3); dave(sc,T(X-2.6+3.2*q,0,2.6-6.6*q)@RY(.9+2.0*q if q<.9 else 2.9),"happy",walk(t*11,.7)); pb_(sc,t,let-.1,X,12.0,-1,("IN HE GOES",),GRN,7.8,1.9); return
    bp=dict(la=(.9,1.,1.),ra=(.9,1.,1.)); s_=0; kd="flat"
    if b("h")-.1<t<b("i"): bp=dict(la=(1.5,-.05,.2),ra=(.5,.5,.9)) if t<shw else dict(la=(.5,.1,.5),ra=(.6,.0,2.0)); 
    if b("j")-.4<t: bp=dict(la=(.5,.1,.5),ra=(.6,.0,2.0)); kd="flat" if t<sam else "shock"
    bouncer(sc,T(X+2.3,0,-1.4)@RY(-.3),kd,bp,1.42); g=t>b("g")-.15; h_=t>b("h")-.15
    if t<b("f")+99 and not g: 
        dave(sc,T(X-2.0,0,1.8)@RY(.5),("flat","shock","sad")[0 if t<lst-.3 else 1 if t<W("f","and") else 2],dict(la=(.5,.1,.5),ra=(.5,.5,.9)) if t<lst-.3 else THINK if t<W("f","and") else dict(la=(.6,1.0,.9),ra=(.6,1.0,.9)))
        for w0,w1,ls,c in((pas-.15,lst-.45,"PASS",BLU),(lst-.3,W("f","and")+.1,"ON THE LIST",ORG),(kno-.05,b("g")-.1,"KNOWS ANYBODY",PUR)): pb_(sc,t,w0,X,12.3,-1,(ls,),c,8.0,2.2,w1); w0+.25<t<w1 and [sc.bx(7.8*P(t,w0+.28),.2,.3,T(X,12.3,-.5)@RZ(a),"EF2B2B",.05,emis=.2) for a in(.24,-.24)]
        return
    if not h_:
        u=E_(t,b("g")-.1,W("g","says")); dave(sc,T(X-4.4+2.4*u,0,2.0)@RY(.75 if t<fne else .35),"smirk",walk(t*11,.7) if u<.95 else dict(la=(.5,.1,.5),ra=(2.2,.15,.3)) if t<W("g","i'm")-.1 else dict(la=(.6,1.0,.9),ra=(.6,1.0,.9))); pb_(sc,t,fam-.15,X-.5,10.7,-.2,("I'M FAMILY",),GRN,6.2,1.7); return
    if t<b("i"):
        v=t>shw-.15; dave(sc,T(X-2.0,0,1.8)@RY(.6),"flat" if not v else "smirk",THINK if not v else dict(la=(.5,.1,.5),ra=(2.05,-.15,.1))); pb_(sc,t,prf-.15,X,12.2,-1,("PROOF?",),RED,6.8,1.9,shw-.15)
        if v: gg=P(t,shw-.05); m=T(X-.2,5.9,2.3)@RY(.15)@S(1.15*gg); ph(sc,m,("FAMILY:","DAVE"),1.,"FFFFFF","14161F"); [sc.bx(.1,.5,.06,m@RZ(a+t)@T(0,2.0,-.1),"FFD23F",.02,emis=.9) for a in np.arange(0,2*pi,pi/5)]
        return
    gg=P(t,idc-.2); ok=t>sam-.15; dave(sc,T(X-2.3,0,1.8)@RY(.5),"smirk",dict(la=(2.0,.1,.1),ra=(2.0,-.1,.1)))
    if t>idc-.25:
        m=T(X-.3,8.6 if not ok else 9.2,1.6)@S(gg); sc.bx(4.6,2.8,.2,m,"BFDBFE",.18); sc.bx(4.62,.55,.22,m@T(0,1.05,0),BLU,.05); plate(sc,m@T(0,1.05,.13),2.0,.42,("ID CARD",),BLU,"FFFFFF",.5,160); sc.bx(1.2,1.4,.06,m@T(-1.4,-.25,.1),"FFFFFF",.03); sc.bx(.72,.72,.06,m@T(-1.4,-.15,.14),"F1C39B",.08); sc.bx(.8,.25,.07,m@T(-1.4,.26,.15),"F07A1A",.03); [sc.sp(.06,.08,.04,m@T(-1.4+q*.17,-.12,.19),"14161F") for q in(-1,1)]; plate(sc,m@T(.75,-.05,.12),2.5,1.0,("DAVE",),"FFF08A" if ok else "BFDBFE","14161F",.5,150); sc.bx(2.2,.14,.05,m@T(.7,-.9,.12),"60A5FA",0)
    if ok: pb_(sc,t,sam-.1,X,11.7,1.2,("SAME NAME!",),GRN,6.0,1.4)
def wPg(sc,t):
    X=Pg; sc.bx(40,30,.5,T(X,14,-9),"1E1B4B",0); sc.bx(40,.2,20,T(X,-.1,0),"312E81",0); [star(sc,T(X-9+18*H(i),4+16*H(i+4),-8.4),.25+.1*sin(t*3+i),"A78BFA") for i in range(12)]
    l_=t>b("l")-.2; m=T(X,8.4,-3.4); wiki(sc,m,t,None,(P(t,nme-.15) if t>nme-.2 else .05) if not l_ else 1.,t>nme-.2)
    if not l_: dave(sc,T(X-3.1,0,2.0)@RY(.4),"smirk",dict(la=(.5,.1,.5),ra=(1.9 if t<nme else 1.6,.05,.1)))
    else:
        dave(sc,T(X,0,2.2),"smirk",dict(la=(.6,1.0,.9),ra=(.6,1.0,.9))); [plate(sc,T(X+x,y+.25*sin(t*5+i),.2)@RZ(.15*sin(t*4+i))@S(P(t,hw-.1+.1*i)),1.7,1.9,("?",),c,"FFFFFF",.6) for i,(x,y,c) in enumerate(((-3.4,11.6,PUR),(3.3,10.2,RED),(-3.3,7.0,"2563EB"),(3.4,6.0,GRN))) if t>hw-.2+.1*i]
def wTy(sc,t):
    X=Ty; sc.bx(44,30,.5,T(X,14,-9.5),"0F766E",0); sc.bx(44,.2,22,T(X,-.1,0),"134E4A",0); m2=evn-.15<t<b("n")-.12
    if t<evn-.15:
        wiki(sc,T(X,9.8,-5.0)@S(.86),t,1e9,1.,False)
        for i in range(7):
            x=-5.4+1.8*i; z=1.6-1.5*(i%2); f=(lambda sc,m,kd,p,i=i:civ(sc,i,m,kd,p)); ps=dict(la=(.5,.1,.5),ra=(2.3+.3*sin(t*13+i),.05,.2),iry=lambda q:(sc.cy(.13,1.9,q@T(0,-.5,.1)@RX(.1),"FFD23F",n=8),sc.cy(.13,.35,q@T(0,-1.6,.1)@RX(pi+.1),"F1C39B",.1,n=8)))
            g=P(t,anb-.25+.07*i); nan(sc,T(X+x,.2*abs(sin(t*9+i)),z)@S(g),"happy",ps) if i==2 else civ(sc,i+1,T(X+x,.2*abs(sin(t*9+i)),z)@S(g),"happy",ps)
        pb_(sc,t,anb-.05,X,16.2,-1,("ANYBODY CAN CHANGE IT",),GRN,9.6,1.7); return
    if m2: dave(sc,T(X,0,1.5),"smirk",dict(la=(.5,.1,.5),ra=(2.3,.1,1.2),iry=None) if t<evn+.2 else FOLD); pb_(sc,t,evn,X,8.9,-.5,("EVEN DAVE",),RED,6.2,1.7); return
    w0=typ-.05; dn=t>w0+.7; m=T(X+.5,7.9,-1.8)@RZ(.02*sin(t*3)); sc.bx(6.6,10.6,.5,m,"14161F",.5,spec=.8); sc.bx(5.9,9.3,.1,m@T(0,.1,.24),"FFFFFF",.1); plate(sc,m@T(0,3.9,.32),5.2,1.0,("FAMILY:",),"FFFFFF","1D4ED8",.5)
    n=int(max(0,min(4,(t-w0)/.17))); bg="FFF08A" if n==4 else "F3F4F6"; sc.bx(5.4,1.9,.06,m@T(0,2.1,.3),bg,.05); n and plate(sc,m@T(0,2.1,.35),4.6,1.6,("DAVE"[:n],),bg,"14161F",.5); int(t*6)%2==0 and n<4 and sc.bx(.12,1.3,.06,m@T(1.9 if n else -2.2,2.1,.37),"2563EB",0)
    for r in range(3):
        for c in range(9-r): hot=int(t*9)%27==(r*9+c)%27 and not dn; sc.bx(.5,.62,.12 if not hot else .05,m@T(-2.4+.3*r+.6*c,-1.5-.8*r,.34),"D1D5DB" if not hot else "FFD23F",.06)
    sv=t>rgt-.1; sc.bx(4.0,.95,.14,m@T(0,.3,.33),GRN if dn else "4B5563",.12); plate(sc,m@T(0,.3,.42),3.4,.75,("SAVED!",) if sv else ("SAVE",),GRN if dn else "4B5563","FFFFFF",.5)
    dave(sc,T(X-2.5,0,2.6)@RY(.55),"smirk" if not sv else "happy",dict(la=(.4,.1,.5),ra=(1.7+.35*abs(sin(t*19))*(not dn),-.1,.1)) if not sv else CHEER(t)); puff(sc,t,rgt,(X+.5,8.2,-.5),16,CC,8)
def wDw(sc,t):
    X=Dw; room(sc,X,"DB2777","4A2A3A",30,22); [sc.bx(30,.25,.15,T(X,y,-7.1),"BE185D",0) for y in(3.2,)]; op=E_(t,opn-.15,opn+.25); bdoor(sc,X+1.6,op,("DRESSING ROOM",) if t<b("q")+9 else None); star(sc,T(X+1.6,6.0,-6.3),.55) if op<.05 else None; cz=t>fiv-.15
    if t>opn-.15: u=E_(t,opn,hbr-.3); star1(sc,T(X+1.9+.1*u,0,-6.0+5.0*u)@RY(-.3*u),"happy",walk(t*9,.4) if u<.95 else dict(la=(.4,.1,.4),ra=(2.5,.35+.3*sin(t*12),.2)))
    p=t>b("p")-.15; q_=t>b("q")-.15
    dave(sc,T(X-1.9,0,1.3)@RY(.4 if not q_ else .9),"flat" if not p else "sad" if not q_ else "shock",dict(la=(.3,.1,.4),ra=(.4,.1,1.9 if int(t*2.5)%2 else .5),ll=(.25*abs(sin(t*9)),.2)) if not p else dict(la=(2.3,-.25,1.9),ra=(2.3,-.25,1.9)) if not q_ else UP if t<hbr else dict(la=(1.6,.6,.2),ra=(1.6,.3,.2)))
    if not q_: clock(sc,T(X-4.0,9.3,-6.8),t,.1+.083*E_(t,fiv-.1,b("p")) ,1.5); pb_(sc,t,fiv-.1,X,12.0,-1,("5 MINUTES...",),ORG,8.0,1.8,b("p")-.1); bub(sc,t,nev-.15,X,10.7,0,("NEVER GOING","TO WORK"),"14161F",6.0,2.4)
    pb_(sc,t,hbr-.1,X+.9,9.6,-.3,("HEY, BRO!",),GRN,6.0,1.7)
def wGr(sc,t):
    X=Gr; room(sc,X,"15803D","5B3A1E",30,22); sc.bx(30,.3,9,T(X,0,10.5),"5B3A1E",.03); [sc.bx(3.0,3.6,.2,T(X+x,9.6,-7.0),c,.04,emis=.15) for x,c in((-5.6,"F472B6"),(5.6,"38BDF8"))]; [sc.sp(.24,.24,.24,T(X-8+1.3*i,13.2+.5*sin(i*1.3),-6.6),("FFD23F","FF4FA3","4FC3FF")[i%3],emis=1.5) for i in range(13)]; sofa(sc,T(X,0,-3.6)@S(2.1),"7C2D5B"); r2=t>b("r2")-.12; s2=t>b("s")-.12; nb=t>nop-.12
    sc.bx(6.0,.3,2.2,T(X,2.1,2.6),"8A5A33",.06); [sc.bx(.35,2.0,.35,T(X+q*2.6,1.0,2.6),"5B3A1E",.04) for q in(-1,1)]
    if not nb:
        bouncer(sc,T(X+3.2,0,-.9)@RY(-.5),"angry",dict(la=(1.7,-.2,.3),ra=(1.7,-.2,.3)),1.4); dave(sc,T(X-.3,0+.4*abs(sin(t*12)),.2)@RY(.4),"shock",UP); star1(sc,T(X-3.6,0,-.6)@RY(.5),"flat",FOLD); pb_(sc,t,thr-.2,X,11.8,-1,("KICKED OUT?",),RED,8.2,1.9); return
    n=0 if t<ber-.2 else 1; dk=dict(la=(.5,.2,.5),ra=(2.35+.12*sin(t*7),.1,.5),iry=lambda q:pintg(sc,q@T(.1,.15,.35)@RX(pi*0-2.3),.85)) ; cheers=dict(la=(.5,.2,.5),ra=(2.4,.1,.1),iry=lambda q:pintg(sc,q@T(0,-.2,.5)@RX(2.4),.85))
    dave(sc,T(X,.25*abs(sin(t*9)),.0),"happy",CHEER(t) if not s2 else dict(la=(.6,1.0,.9),ra=(.6,1.0,.9))); star1(sc,T(X-2.9,0,-.3)@RY(.4),"happy" if not s2 else "shock",dict(la=(2.6,.3,.1),ra=(1.3,.6,.1)) if not s2 else dict(la=(.5,.1,.5),ra=(1.9,.3,.1))); star2(sc,T(X+2.9,0,-.3)@RY(-.4),"happy",dict(ra=(2.6,.3,.1),la=(1.3,.6,.1)) if not s2 else CHEER(t))
    N=1 if not r2 else 1+int(4*cl((t-b("r2"))/.75)); g=P(t,ber-.2)
    if t>ber-.25:
        for i in range(N): x=(0,-1.3,1.3,-2.4,2.4,-.65,.65)[i]; yy=3.0*(1-min(1,(t-b("r2")-.125*(i))/.15 if i else 1)) if r2 else 0; pintg(sc,T(X+x,2.25+max(0,yy),2.7+(.4 if i>4 else 0))@S(g),1.0)
    pb_(sc,t,nop-.05,X,10.6,-1,("NOPE!",),GRN,6.4,2.0,ber-.2); pb_(sc,t,ber-.1,X,10.6,-1,("1 BEER",) if not r2 else ("A FEW MORE",),ORG,7.0,2.0,b("s")-.1); conf(sc,t,ber,X,0)
    if s2: pb_(sc,t,gen-.15,X,10.6,-1,("GENIUS!",),PUR,7.8,2.2); m=T(X,7.3+.1*sin(t*5),0) ; t>gen-.1 and bulb(sc,T(X,5.9,.2)@S(.42*P(t,gen)))
def wTw(sc,t):
    X=Tw; sc.bx(40,30,.5,T(X,14,-9),"1D4ED8",0); sc.bx(40,.2,20,T(X,-.1,0),"1E3A8A",0); m=T(X,8.3,-3.0); sc.bx(8.8,8.6,.4,m,"FFFFFF",.3); sc.cy(.75,.12,m@T(-3.3,3.3,.25)@RX(pi/2),"DB2777",n=26); sc.bx(.6,.6,.1,m@T(-3.3,3.3,.34),"F1C39B",.08); plate(sc,m@T(.2,3.3,.24),4.8,1.0,("THE BAND",),"FFFFFF","14161F",.5)
    a=t>W("t","they're")-.15; sc.bx(7.6,4.6,.1,m@T(0,-.1,.2),"7C3AED",.1); [f(sc,m@T(x,-2.3,.45)@S(.82,.82,.3),"happy",CHEER(t,i)) for i,(f,x) in enumerate(((star1,-2.3),(lambda *q:dave(*q),0),(star2,2.3)))]
    n=int(1+(t-b("t"))*9800); sc.bx(.42,.42,.1,m@T(-3.1,-3.25,.25)@RZ(pi/4),"EF2B5B",.06,emis=.4); [sc.cy(.21,.1,m@T(-3.1+q*.15,-3.1,.25)@RX(pi/2),"EF2B5B",n=14,emis=.4) for q in(-1,1)]; sc.bx(4.6,.24,.05,m@T(.2,-3.2,.22),"D1D5DB",.02)
    for i in range(12): u=(t*.7+i/12)%1; t>onl-.1 and (lambda q:(sc.bx(.5,.5,.14,q@RZ(pi/4),"EF2B5B",.06,emis=.4),[sc.cy(.25,.14,q@T(s_*.18,.18,0)@RX(pi/2),"EF2B5B",n=14,emis=.4) for s_ in(-1,1)]))(T(X-4.2+8.4*H(i+2),1.5+13*u,.8))
    [civ(sc,i+2,T(X+q*3.1,.3*abs(sin(t*9+i)),2.4)@RY(pi+q*.3),"happy",CHEER(t,i)) for i,q in enumerate((-1,1))]; pb_(sc,t,onl-.15,X,14.0,-1,("POSTED!",),GRN,7.6,1.8,W("t","they're")-.15); pb_(sc,t,W("t","not")-.15,X,13.5,-.8,("NOT EVEN MAD",),PUR,7.4,1.6)
def wEn(sc,t):
    X=En; stagew(sc,X,t); [f(sc,T(X+x,2.5+.5*abs(sin(t*9+i)),-3.6),"happy",CHEER(t,i)) for i,(f,x) in enumerate(((star1,-3.2),(lambda *q:dave(*q),0),(star2,3.2)))]; heads(sc,X,t,14,5.6); conf(sc,t,rea,X,-1)
    pb_(sc,t,rea-.1,X,14.2,-2,("TRUE STORY",),GRN,9.0,2.1,mel-.1); pb_(sc,t,mel-.05,X,13.6,-2,("MELBOURNE",),BLU,9.0,2.2,two-.08); pb_(sc,t,two-.05,X,13.6,-2,("2015",),RED,7.4,2.6)
def wDi(sc,t):
    X=Di; room(sc,X,"C2410C","6B4A2F",28,22); [(sc.bx(2.6,3.2,.25,T(X+x,9.6,-7.0),GOLD,.05),sc.bx(2.1,2.7,.1,T(X+x,9.6,-6.85),c,.02),sc.bx(.9,.9,.1,T(X+x,9.8,-6.75),sk_,.1),sc.bx(1.4,.8,.1,T(X+x,8.8,-6.76),c2,.05)) for x,c,sk_,c2 in((-4.6,"93C5FD","F1C39B","C084D8"),(4.6,"FDE68A","8A5A33","16A34A"))]
    w_=t>b("w")-.12; f=t>ton-.3
    if not w_:
        civ(sc,2,T(X-2.4,0,.6)@RY(.4),"flat" if t<loo else "shock",dict(la=(1.25,-.3,.75),ra=(1.35+.1*sin(t*15),-.3,.75))); phback(sc,T(X-1.75,3.1,2.0)@RX(-.45)@RY(.3),.72); m=T(X+2.0,5.6,-.6)@RY(-.1)@S(P(t,b("v")-.1)); sc.bx(4.6,7.2,.3,m,"14161F",.3); sc.bx(4.1,6.4,.1,m@T(0,0,.13),"FFFFFF",.1); plate(sc,m@T(0,2.3,.2),3.8,.9,("YOUR FAMILY",),"FFFFFF","1D4ED8",.5)
        [plate(sc,m@T(0,1.2-1.05*i,.2),3.4,.85,(s,),"F3F4F6","14161F",.5) for i,s in enumerate(("MUM","DAD","NAN"))]; f and plate(sc,m@T(0,-2.15,.22)@S(P(t,ton-.15)),3.9,1.15,("UNCLE DAVE",),"FFF08A","DC2626",.6); pb_(sc,t,loo-.2,X,11.4,-.8,("GO AND CHECK",),PUR,7.6,1.8)
    else:
        sc.bx(8.4,.35,2.8,T(X,2.4,2.0),"8A5A33",.06); sc.bx(8.5,1.0,2.9,T(X,2.05,2.0),"FFFFFF",.05); sc.cy(1.1,.15,T(X,2.66,2.2),"E5E7EB",n=26); sc.sp(.9,.6,.7,T(X,3.15,2.2),"C97B3A"); [sc.sp(.25,.25,.5,T(X+q*.75,3.3,2.5)@RX(-.5),"C97B3A") for q in(-1,1)]
        civ(sc,2,T(X-3.1,1.0,-.6)@RY(.4),"shock",UP); nan(sc,T(X+3.1,1.0,-.6)@RY(-.4),"shock",UP); h=dave(sc,T(X,1.0,-.5),"happy" if t>unc-.1 else "smirk",dict(la=(1.3,.1,.5),ra=(2.6,.35+.25*sin(t*12),.2))); sc.cy(.7,1.5,h@T(0,1.45,0),"EC4899",.05,n=14); sc.sp(.2,.2,.2,h@T(0,2.25,0),"FFD23F"); pb_(sc,t,unc-.15,X,11.4,-.8,("UNCLE DAVE!",),GRN,8.2,2.0); conf(sc,t,unc,X,0)
def hs(sc,x,z,i,h=7): c=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
WL=[(A,wA,20),(Ex,wEx,17),(Pg,wPg,20),(Gd,wGd,16),(Ty,wTy,22),(Dw,wDw,16),(Gr,wGr,16),(Tw,wTw,20),(En,wEn,20),(Di,wDi,15)]
def fill(sc,cx,t):
    for (a,_,wa),(c,_,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<4 or cx<lo-16 or cx>hi+16: continue
        L=hi-lo; n=max(1,round(L/7)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,280,L=1600,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in WL:
        if abs(x-cx)<11+r: f(sc,t)
    sh=(0,0,0)
    for q in(bro-.15,him,evn,nop,gen,unc): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 32)
ONETAKE=1; SND=dict(fx=[("click",.15),("click",.3),("click",.5),("click",.7),("click",.9),("up",bro-.45),("boom",bro-.15),("cheer",bro),("ding",pho),("machine",few-.1),("ding",few+.2),("squeak",ide),("crowd",b("c")),("cheer",con),("bell",aus),("cheer",fin),("boom",fin-.1),("steps",b("d")),("steps",hom),("pop",wnt),("ding",bnd),("sad",prb),("boom",him),("down",him+.1),("pop",pas-.1),("boom",pas+.1),("pop",lst-.1),("boom",lst+.1),("pop",kno-.1),("boom",kno+.1),("steps",b("g")),("steps",b("g")+.4),("ding",fam),("horn",prf),("flip",shw-.1),("ding",ph2),("pop",pge),("machine",enc-.2),("boom",nme),("ding",fm2),("flip",idc-.2),("ding",sam),("cheer",sam+.1),("squeak",let-.1),("steps",let+.1),("pops",hw-.1),("pops",anb-.2),("click",chg),("click",chg+.15),("click",chg+.3),("boom",evn),("click",typ),("click",typ+.17),("click",typ+.34),("click",typ+.51),("ding",rgt),("click",wai),("click",wai+.5),("bell",fiv-.1),("machine",fiv+.1),("sad",nev),("squeak",opn-.1),("whoosh",opn),("ding",hbr),("cheer",hbr+.1),("horn",thr),("squeak",thr+.2),("boom",nop),("pop",ber-.1),("coins",ber),("cheer",ber+.2),("pops",b("r2")),("pops",b("r2")+.35),("ding",mor),("boom",gen),("ding",gen+.1),("click",onl-.1),("ding",onl),("pops",mad-.3),("cheer",mad),("ding",rea),("crowd",rea),("bell",mel),("pop",two),("pop",loo),("boom",ton),("boom",unc),("cheer",unc+.1)]+[("whoosh",b(x)-.25) for x in("b","c","d","e","f","i","j","l","m","n","o","q","r","t","u","v","w")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
