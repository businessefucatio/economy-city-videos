import sys
from kx import *
from items import hous
b=lambda key:st(key); END=stage.TOTAL
esx=W("a","essex"); pln=W("a","plane"); ger=W("a","germany"); w1=W("b","home"); w2=W("b","germany"); thr=W("c","three"); tak=W("c","take"); thi=W("c","thirteen"); nob=W("d","nobody"); pld=W("d","planned"); bln=W("e","berlin"); gat=W("e","gate"); fre=W("f","free"); gov=W("f","government"); los=W("g","lost"); spy=W("g","spy"); asl=W("g","asleep"); nop=W("h","nope"); sau=W("h","sausage"); apt=W("i","airport"); fli=W("i","flies"); eng=W("i","england"); tho=W("j","thousand"); way=W("j","way"); nrm=W("k","normal"); why=W("l","why"); see=W("m","see"); loo=W("m","look"); f47=W("m","forty"); one_=W("n","one"); noS=W("n","no"); lkp=W("o","looked"); fl1=W("o","flight"); p12=W("o","twelve"); fl2=W("p","flight"); p10=W("p","ten"); two=W("q","two"); hlf=W("q","half"); otr=W("q","one"); add_=W("r","adds"); rp=W("r","planes"); rb=W("r","buses"); rs=W("r","sausage"); r44=W("r","forty"); trn=W("s","train"); lun=W("s","lunch"); f52=W("s","fifty"); day_=W("t","day"); sav=W("t","saved"); svn=W("t","seven"); en2=W("u","england"); t13=W("v","thirteen"); s60=W("v","sixty"); agn=W("w","again"); dfn=W("w","definitely")
A,T_,M,B_,D,F,P_,R,H_=0.,-40.,40.,80.,120.,160.,200.,240.,280.
def h(key): return b(key)-.22
def n(key): return b(key)+.38
K_=[(0,)+C(A-.9,5.8,13.4,A-.7,5.6),(esx,)+C(A-.6,6.4,16.,A-.5,5.8),(pln-.1,)+C(A-.4,7,18.6,A-.3,6.0),(ger+.25,)+C(A-.3,6.8,17.,A-.2,5.9),(h("b"),)+C(A-.3,6.8,16.6,A-.2,5.9),(w1+.1,)+C(A-.4,7.2,20.,A-.2,6.3),(h("c"),)+C(A-.3,7.2,18.6,A-.2,6.3),
(n("c"),)+C(T_,7,20.5,T_,5.8),(tak,)+C(T_,7,18.6,T_,5.8),(h("d"),)+C(T_,7,17.4,T_,5.8),(n("d"),)+C(M,7,20.0,M,6.0),(pld,)+C(M,7,18.0,M,6.2),(h("e"),)+C(M,7,17.0,M,6.2),
(n("e"),)+C(B_-1.5,7,21.5,B_-1,6.6),(gat,)+C(B_,6.4,22.5,B_,7.0),(h("f"),)+C(B_,6.4,20.5,B_,6.8),(n("f"),)+C(D,7,22.,D,6.6),(gov+.3,)+C(D,6.6,20.,D,6.4),(h("g"),)+C(D,6.6,19.2,D,6.4),
(n("g")-.1,)+C(B_-.3,6.2,17.,B_-.3,5.4),(asl,)+C(B_-.3,6.2,15.6,B_-.3,5.4),(b("h")-.3,)+C(B_-.3,6.2,15.2,B_-.3,5.4),(nop+.2,)+C(B_+.2,5.8,12.4,B_+.2,4.9),(sau+.3,)+C(B_+.4,5.6,9.8,B_+.4,4.7),(h("i"),)+C(B_+.4,5.6,9.4,B_+.4,4.7),
(b("i")+.45,)+C(D+4,7,19.,D+4,5.6),(apt+.25,)+C(D+4.8,7,18.,D+4.8,5.6),(fli+.2,)+C(F+2,11,21,F+1,10.2),(h("j"),)+C(F-2,11,19,F-2,10.2),(n("j"),)+C(M,7,20.,M,6.2),(way+.2,)+C(M,7,17.8,M,6.4),(h("k"),)+C(M,7,17.4,M,6.4),
(n("k"),)+C(T_,7,21,T_,5.8),(h("l"),)+C(T_,7,18.8,T_,5.7),(b("l")+.3,)+C(T_-.4,6.4,15.6,T_-.4,5.4),(h("m"),)+C(T_-.4,6.4,14.4,T_-.4,5.4),(b("m")+.4,)+C(T_+15,6.6,17.4,T_+15,5.8),(f47+.4,)+C(T_+15,6.8,14.6,T_+15,6.2),(h("n"),)+C(T_+15,6.8,14.2,T_+15,6.2),(n("n"),)+C(T_+15,6.6,17.5,T_+15,5.8),(h("o"),)+C(T_+15,6.6,16.4,T_+15,5.8),
(n("o"),)+C(P_,8,21,P_,6.8),(p12,)+C(P_,8.4,18.6,P_,7.2),(h("p"),)+C(P_,8.4,18.,P_,7.2),(p10,)+C(P_,8,20,P_,6.8),(h("q"),)+C(P_,8,19.6,P_,6.8),(hlf,)+C(P_,8,21.4,P_,6.6),(h("r"),)+C(P_,8,19.8,P_,6.6),
(n("r"),)+C(R-.4,8,20,R-.2,6.8),(rs,)+C(R-.4,8,17.6,R-.2,7.),(r44+.1,)+C(R,7.4,18.8,R,6.4),(h("s"),)+C(R,7.4,18.,R,6.4),(n("s"),)+C(R,8,20.6,R,6.8),(h("t"),)+C(R,8,19.4,R,6.8),(b("t")+.4,)+C(B_,6.4,19.,B_,6.4),(b("t")+1.35,)+C(B_,6.4,17.4,B_,6.2),(sav+.05,)+C(R,7.4,19.,R,6.2),(h("u"),)+C(R,7.4,16.8,R,6.2),
(n("u"),)+C(H_,7.4,22.5,H_,6.8),(h("v"),)+C(H_,7.2,20.5,H_,6.6),(s60+.2,)+C(H_,7,18,H_,6.4),(h("w"),)+C(H_,7,17.4,H_,6.4),(agn+.2,)+C(H_+.2,6.2,15.4,H_+.2,5.6),(dfn,)+C(H_+.2,6.4,17.5,H_+.2,6.0),(END,)+C(H_+.2,6.2,15.5,H_+.2,5.7)]
CAM=path(K_)
def aero(sc,m,s=1.,c="F59E0B"):
    m=m@S(s); sc.cy(1.5,10,m@RZ(pi/2),"FFFFFF",n=26,spec=.8); sc.sp(1.6,1.5,1.5,m@T(5,0,0),"FFFFFF"); sc.sp(2.2,1.3,1.3,m@T(-5,.2,0),"FFFFFF"); sc.bx(.9,.5,1.8,m@T(5.5,.5,0),"14161F",.15); [(sc.bx(10,.35,.1,m@T(0,-.35,q*1.46),c,.02),[sc.bx(.42,.5,.1,m@T(-3.6+.95*i,.3,q*1.45),"7DD3FC",.1) for i in range(9)]) for q in(-1,1)]; sc.bx(2.2,.3,13,m@T(-.4,-.4,0),"D1D5DB",.05); sc.bx(1.7,3.0,.35,m@T(-5.6,2.0,0)@RZ(.35),c,.08); [sc.cy(.62,1.5,m@T(.2,-1.2,z)@RZ(pi/2),"9AA2B2",n=16) for z in(3.0,-3.)]
def saus(sc,m,s=1.):  # sausage on a paper tray, red sauce
    m=m@S(s); sc.bx(3.4,.25,1.7,m,"FFFFFF",.1); [sc.bx(3.4,.5,.12,m@T(0,.2,z),"FFFFFF",.05) for z in(-.8,.8)]; [sc.sp(.36,.34,.44,m@T(-1.2+.48*i,.5,0),"B45309" if i%2 else "A3420B",spec=1.) for i in range(6)]; [sc.sp(.3,.14,.3,m@T(-1.1+.45*i,.8,.1*(-1)**i),"DC2626",spec=1.2) for i in range(6)]
SUIT=lambda sc,m:0
def backpack(sc,hm): sc.bx(1.5,1.7,.7,hm@T(0,-1.6,-.85),"2B6BF3",.15)
def D_(sc,m,kind="smirk",pose=None): q=dave(sc,m,kind,pose); backpack(sc,q); return q
WV=lambda t:dict(la=(.4,.1,.5),ra=(2.75,.3,.3+.4*sin(t*12)))
def train(sc,m,s=1.,c="16A34A"):
    m=m@S(s)
    for j in range(2):
        q=m@T(-9.4*j,0,0); sc.bx(9,3.6,3.2,q@T(0,2.8,0),c,.3,spec=.8); sc.bx(9.05,1.2,3.26,q@T(0,3.4,0),"BFE8FF",.1,spec=1.); [sc.bx(.35,1.3,3.3,q@T(-4+2*i,3.4,0),c,.03) for i in range(5)]; sc.bx(9.05,.3,3.28,q@T(0,2.2,0),"FFD23F",.03); [sc.cy(.6,3.0,q@T(-3+2*i,.7,0)@RX(pi/2),"14161F",n=16) for i in range(4)]
    sc.bx(1.4,2.9,3.1,m@T(4.7,2.45,0),"FFD23F",.35,spec=.8)
def apron(sc,X,w_=30): sc.bx(w_,.12,18,T(X,.02,0),"9AA2B2",0)
def airfield(sc,t):
    X=A; apron(sc,X,34); [sc.bx(2,.05,.3,T(X-14+4*i,.12,5.2),"FFFFFF",0) for i in range(8)]
    aero(sc,T(X+7.4,4.6,-4.8),1.15); [sc.bx(1.1,.45,2.0,T(X+2.4+.75*i,.3+.5*i,-1.6),"E5E7EB",.03) for i in range(5)]
    # post with two arrows
    sc.cy(.22,10.4,T(X-1.0,5.2,-2.),"6B7280",n=12)
    g1=1+.18*max(0,1-abs(t-w1-.2)/.25); g2=1+.18*max(0,1-abs(t-w2-.1)/.25)
    m=T(X-1.2,9.7,-1.7)@S(g1); sc.bx(.95,.95,.3,m@T(-1.7,0,0)@RZ(pi/4),"16A34A",.03); board(sc,m,("HOME",),"16A34A",3.4,1.5)
    m=T(X-.5,7.7,-1.6)@S(g2); sc.bx(.95,.95,.3,m@T(2.2,0,0)@RZ(pi/4),"DC2626",.03); board(sc,m,("GERMANY",),"DC2626",4.4,1.5)
    q=E_(t,0,ger+.1); go=t<b("b")-.1; x=X-3.0+3.8*q
    if go: D_(sc,T(x,.35*abs(sin(t*13)),1.6)@RY(1.05),"happy",run(t*14))
    else: D_(sc,T(X+.9,0,1.8)@RY(-.5 if t<w2-.1 else .6),"smirk",dict(la=(1.75,.8,.1),ra=(.4,.1,.5)) if t<w2-.1 else dict(la=(.4,.1,.5),ra=(1.75,.8,.1)))
    if go: [civ(sc,i+1,T(X+3.0+1.8*i,.0,.6-1.6*i)@RY(-.9),"flat" if t<pln else "shock") for i in range(2)]
def station(sc,t):
    X=T_; sc.bx(40,.9,7,T(X+4,.45,1.6),"C9CDD4",.05); sc.bx(40,.05,.5,T(X+4,.93,-1.4),"FFD23F",0); [sc.bx(44,.2,.2,T(X+4,.3,z),"6B7280",0) for z in(-5.4,-3.0)]; sc.bx(44,9,.5,T(X+4,4.5,-8),"D97757",.03); [sc.bx(1.2,9.6,.7,T(X-14+6*i,4.8,-7.8),"B45F42",.03) for i in range(7)]
    late=t>b("k")-.4
    x=X+1.5 if late else X-9+6.5*(t-b("c")); 
    if t<b("m")+.2: train(sc,T(min(x,X+20),.2,-4.2),1.12)
    if t<b("d")+.1:
        pb_(sc,t,thr-.1,X,11.6,-1,("TRAIN: 3½ HOURS",),"16A34A",8.6,1.8); pb_(sc,t,thi-.1,X,9.3,-.8,("HIM: 13 HOURS!",),"DC2626",8.6,1.9); D_(sc,T(X-.3,.9,1.8)@RY(.1),"smirk",WV(t) if t>tak else None); [civ(sc,i+2,T(X-3.4+6.4*i,.9,1.0)@RY(.3-.6*i),"flat" if t<thi else "shock",None if t<thi else UP) for i in range(2)]
    elif t<b("l")-.15:
        pb_(sc,t,b("k")+.4,X,11.4,-1.2,("TRAIN HOME",),"16A34A",8.4,1.9); [civ(sc,i+1,T(X-3.6+2.4*i+.0,.9,1.4)@RY(2.6),"happy",WV(t+i)) for i in(0,3)]; k.person(sc,T(X-.2,.9,1.8),"1E3A8A","flat",1,dict(la=(.4,.1,.5),ra=(1.6+.5*sin(t*8),.7,.2)),hat="police")
    elif t<b("m")+.2:
        D_(sc,T(X-.4,.9,2.4),"smirk",None); [civ(sc,i+1,T(X-3.5+6.3*i,.9,1.6)@RY(.6-1.2*i),"shock",dict(la=(1.3,.4,1.4),ra=(1.3+.3*sin(t*14),-.4,1.4))) for i in range(2)]; bub(sc,t,why-.1,X-.4,10.0,1.0,("WHY?!",),"DC2626",6.2,2.4)
    if vis(X+15,CAM(t)[3]) and t>b("l"):
        Y=X+15; sc.bx(5.4,8.6,2.2,T(Y+1.0,5.2,-.8),"2B6BF3",.2,spec=.7); plate(sc,T(Y+1.0,8.6,.34),4.8,1.1,("TICKETS",),"1E3A8A","FFFFFF",.6); sc.bx(4.6,2.6,.1,T(Y+1.0,6.5,.34),"14161F",.05); plate(sc,T(Y+1.0,6.5,.42),4.3,2.3,("HOME",) if t<f47-.1 else ("£47",),"14161F","22C55E" if t<f47-.1 else "FF5A4F",.9); sc.bx(2.4,.3,.2,T(Y+1.0,4.4,.36),"14161F",.05)
        t<b("n") and pb_(sc,t,f47-.1,Y+.2,11.4,.2,("ONE TRAIN: £47",),"DC2626",6.6,1.7)
        D_(sc,T(Y-2.4,.9,2.2)@RY(.7 if t<f47 else .2),"flat" if t<f47 else "shock",dict(la=(.4,.1,.5),ra=(1.8,.2,.4)) if t<f47 else UP)
        if t>b("n")-.05:
            pb_(sc,t,one_-.1,Y,11.6,.3,("1 TRAIN",),"16A34A",5.6,1.5,noS-.1); g=P(t,noS-.1); 
            if t>noS-.2: mm=T(Y+.6,9.0,2.2)@S(g); saus(sc,mm@RX(.5),1.35); [sc.bx(5.6,.5,.3,mm@T(0,.3,1.4)@RZ(a),"DC2626",.05,emis=.3) for a in(.6,-.6)]
def vis(x,cx,r=10): return abs(x-cx)<13+r
def mapr(sc,t):
    X=M; room(sc,X,"8B5CF6","8A6B45",26); m=T(X,8.6,-4.6); sc.bx(10,8.0,.3,m,"8A5A33",.08); sc.bx(9.4,7.4,.1,m@T(0,0,.16),"3B9BE8",.03)
    G=lambda x,y,w_,h_,c,a=0.:sc.bx(w_,h_,.16,m@T(x,y,.24)@RZ(a),c,.07)
    G(-2.9,-.9,2.0,2.2,"34A853"); G(-3.0,.8,1.3,1.8,"34A853",.15); G(-3.2,2.3,1.5,1.5,"2E9A4A",-.2); G(-2.2,-1.2,1.0,1.1,"34A853"); G(-3.9,-1.9,1.5,.5,"34A853",.25)
    G(-.4,-2.8,3.4,1.6,"9BC46A",.2); G(.9,-1.3,1.6,1.4,"B7CF6A",.1); G(3.0,-.6,2.6,3.2,"FFC94D"); G(2.6,-2.3,2.0,1.1,"FFC94D"); G(4.2,-2.8,1.0,1.6,"E5C07B")
    plate(sc,m@T(-2.9,3.1,.36),2.9,.7,("ENGLAND",),"1E3A8A","FFFFFF",.5); plate(sc,m@T(2.9,1.65,.36),2.9,.7,("GERMANY",),"DC2626","FFFFFF",.5)
    p0,p1,p2=(-2.9,.1),(3.5,-.1),(-2.0,-1.2); d_=t<b("e"); q=E_(t,pld-.3,b("e")-.5) if d_ else 1.
    N=26
    for i in range(N*2):
        u=i/(2*N-1)
        if u>q: break
        a,c_,bow=(p0,p1,1.9) if i<N else (p1,p2,-1.2); v_=(i%N)/(N-1); x=a[0]+(c_[0]-a[0])*v_; y=a[1]+(c_[1]-a[1])*v_+bow*sin(pi*v_); sc.sp(.13,.13,.1,m@T(x,y,.42),"FF2D2D" if i<N else "FFFFFF",emis=.8)
    for (x,y),c in((p0,"14161F"),(p1,"14161F"),(p2,"DC2626")): sc.sp(.26,.26,.2,m@T(x,y,.42),c,spec=1)
    if d_: D_(sc,T(X-2.6,0,2.0)@RY(.5),"smirk",dict(la=(.5,.1,1.0),ra=(2.2+.2*sin(t*10),.2,.2))); pb_(sc,t,nob-.1,X+1.4,13.7,-3.4,("NOBODY MADE HIM",) if t<pld-.15 else ("HIS OWN PLAN",),"C2410C",7.,1.4)
    else:
        u=((t-b("j"))/2.0)%1; i=u*2; a,c_,bow=(p0,p1,1.9) if i<1 else (p1,p2,-1.2); v_=i%1; aero(sc,m@T(a[0]+(c_[0]-a[0])*v_,a[1]+(c_[1]-a[1])*v_+bow*sin(pi*v_)+.3,1.2)@RY(0 if i<1 else pi),.16)
        pb_(sc,t,tho-.1,X,13.5,-3.2,("+1,000 MILES",),"DC2626",8.0,1.9); D_(sc,T(X-2.6,0,2.0)@RY(.2),"happy",CHEER(t)); civ(sc,2,T(X+2.7,0,1.8)@RY(-.4),"shock",UP)
def gate(sc,t):
    X=B_; sc.bx(34,.1,26,T(X,.0,-2),"D6CDBB",0); c="E3CFA0"
    [ (sc.cy(.62,7.4,T(X-6.25+2.5*i,4.2,-6),"F0DDB0",.9),sc.bx(1.7,.6,1.7,T(X-6.25+2.5*i,.4,-6),c,.05)) for i in range(6)]; [sc.bx(.7,7.4,4,T(X-6.25+2.5*i,4.0,-8.4),"CDB887",.03) for i in range(6)]
    sc.bx(15.2,1.0,5,T(X,8.4,-7),c,.05); sc.bx(14.4,1.7,4.4,T(X,9.7,-7),"F0DDB0",.05); sc.bx(15.6,.4,5.2,T(X,10.7,-7),c,.05); sc.bx(6,1.1,3,T(X,11.4,-7),"F0DDB0",.05)
    for i in range(4): x=X-1.9+1.25*i; sc.bx(.5,.9,1.4,T(x,12.7,-6.4),"3F8F7A",.12); sc.bx(.4,.9,.45,T(x,13.5,-5.8)@RX(.3),"3F8F7A",.1)
    [sc.bx(1.6,.5,.15,T(X-8.6,11.6-.5*i,-5),("14161F","DC2626","FFC928")[i],0) for i in range(3)]; sc.cy(.12,11.8,T(X-9.5,5.9,-5),"9AA2B2",n=8)
    if t<b("g")-.1:
        q=E_(t,b("e"),gat); D_(sc,T(X-5+4*q,.3*abs(sin(t*12))*(q<1),1.6)@RY(1.2 if q<1 else .3),"happy",walk(t*11) if q<1 else CHEER(t)); pb_(sc,t,bln-.1,X,14.9 if 0 else 12.9,-2,("BERLIN",),"DC2626",6.6,1.9,gat+.2); [civ(sc,i+1,T(X+2.4+2.2*i,0,.4+i)@RY(-.4),"happy",dict(la=(1.9,.2,.9),ra=(1.9,.2,.9))) for i in range(2)]
        if t>gat-.1: cam3(sc,T(X+2.4,3.9,2.0)@RY(-2.6),t,max(0,1-abs(t-gat-.25)/.12))
    elif t<b("h")-.12:
        kd="shock" if t<spy-.2 else "smirk" if t<asl-.15 else "flat"; ps=UP if t<spy-.2 else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<asl-.15 else dict(la=(.2,.05,.1),ra=(.2,.05,.1)); hd=D_(sc,T(X-.3,0,1.2)@RZ(.0 if t<asl-.15 else .12*sin(t*3)),kd,ps)
        if spy-.2<t<asl-.15: [sc.bx(.5,.36,.12,hd@T(q*.32,.08,.72),"14161F",.05) for q in(-1,1)]; sc.bx(.3,.1,.1,hd@T(0,.1,.72),"14161F",.02)
        if t>=asl-.15: [board(sc,T(X+1.3+2.2*q,6.0+3.0*q,1.6)@S(.35+.4*q),("Z",),"8B45E0",1.6,1.6) for i in range(2) for q in[(t*.9+i/2)%1]]
        for ls,t0,t1 in((("LOST?",),los,spy-.2),(("A SPY?",),spy-.2,asl-.15),(("ASLEEP?",),asl-.1,1e9)): bub(sc,t,t0-.1,X-.6,9.4,1.0,ls,"8B45E0",5.6,2.1,t1)
    else:
        sun=t>b("t")-1
        D_(sc,T(X-.8,0,1.6)@RY(.25),"happy",dict(la=(.5,.1,.8),ra=(1.7+.25*sin(t*13),-.2,1.0)) if not sun else CHEER(t)); 
        if not sun:
            sc.bx(9,2.6,2.2,T(X+.4,1.1,4.6),"DC2626",.1); sc.bx(9.4,.25,2.6,T(X+.4,2.5,4.6),"FFFFFF",.05); saus(sc,T(X+1.7,3.0,4.7)@RY(-.2)@RX(.25),.95); g=.12*abs(sin(t*6.5)); sc.cy(.05,1.5,T(X+.75,4.35+g,3.6)@RZ(.5),"D7DCE3",n=8); sc.sp(.45,.3,.3,T(X+.35,4.8+g,3.3),"B45309",spec=1); [sc.sp(.12,.25,.08,T(X+1.2+.7*i+.12*sin(t*4+i),4.0+.7*((t*.8+i*.3)%1),4.4),"FFFFFF") for i in range(3)]
        else: saus(sc,T(X+2.6,6.7+.2*sin(t*6),1.8)@RX(.5),1.0); pb_(sc,t,day_-.1,X,10.9,-1,("DAY OUT!",),"16A34A",8.2,2.0); conf(sc,t,day_,X,-1,40); [civ(sc,i+1,T(X-4.0+7.2*i,.4*abs(sin(t*10+i)),.6),"happy",CHEER(t+i)) for i in range(2)]
def govt(sc,t):
    X=D; sc.bx(40,.1,26,T(X,.0,-2),"C5D9A8",0); c="E5DCC8"; sc.bx(19,7.4,6,T(X,3.7,-8),c,.08); [sc.bx(3.4,9.4,6.6,T(X+q*8.6,4.7,-8),c,.08) for q in(-1,1)]; [sc.cy(.5,6.4,T(X-3.75+1.5*i,3.7,-4.2),"FFFFFF",.9) for i in range(6)]; sc.bx(9.4,1.0,2.2,T(X,7.3,-4.4),"F3ECDC",.05); [sc.bx(9-1.7*i,.45,1.8,T(X,8.0+.45*i,-4.5),"F3ECDC",.03) for i in range(5)]; [sc.bx(1.1,2.4,.1,T(X+q*(5.6+0*j),2.2+3*j,-4.95),"7DB4DA",.02) for q in(-1,1) for j in range(2)]
    [sc.sp(3.3-.0*i,3.6,3.3,T(X,10.0,-8.6),"9FD8F5",spec=1.8,emis=.12) for i in range(1)]; [sc.bx(.16,.16,6.7,T(X,10+.0,-8.6)@RY(i*.52),"FFFFFF",.02) for i in range(6)]
    if t<b("g"):
        [sc.cy(.16,2.2,T(X-4+2.7*i,1.1,4.6),"FFC928",n=10) for i in range(4)]; q=E_(t,b("f"),b("g")+.3); k.person(sc,T(X+1.8+1.2*q,.2*abs(sin(t*10)),1.6)@RY(.2),"0F766E","happy",1,dict(la=(.4,.1,.5),ra=(2.9,.1,.1)),hair="111111"); sc.cy(.07,3.4,T(X+.9+1.2*q,6.6,1.6),"8A5A33",n=8); board(sc,T(X+.9+1.2*q,8.2,1.7),("TOUR",),"DC2626",2.9,1.3); D_(sc,T(X-1.4+1.0*q,.25*abs(sin(t*10+1)),1.8)@RY(.4),"happy",walk(t*9)); [civ(sc,i+2,T(X-3.6-2*i+1.*q,.2*abs(sin(t*10+i)),.9)@RY(.5),"happy",walk(t*9+i)) for i in range(2)]; pb_(sc,t,fre-.1,X,11.6,.4,("FREE!",),"16A34A",5.4,1.9)
    elif t>b("i")-.4:
        Y=X+4.8; q=E_(t,b("i"),apt+.3); D_(sc,T(Y-3+3*q,.35*abs(sin(t*13)),2.0)@RY(1.0),"happy",run(t*14)); board(sc,T(Y,10.0,-1.5),("AIRPORT",),"2B6BF3",7.4,1.9); [sc.cy(.2,9,T(Y+z*3,4.5,-1.8),"9AA2B2",n=10) for z in(-1,1)]; [civ(sc,i+3,T(Y+2.7,0,.6+.0*i)@RY(-.5),"happy",WV(t)) for i in range(1)]
def sky(sc,t):
    X=F; sc.bx(70,.5,90,T(X,.1,-20),"2C7FB8",0,spec=.6); [sc.bx(3,.06,.2,T(X-22+44*H(i)+.8*sin(t*1.6+i),.4,6-30*H(i+7)),"CFEFFF",0,emis=.3) for i in range(30)]; q=(t-fli+.2)/1.6; aero(sc,T(X+7-11*q,10.2+.4*sin(t*4),0)@RY(pi)@RZ(.04*sin(t*5)),1.05); [cloud(sc,X-8+7*i+3*(t-fli),7+6*H(i+2),-9-4*H(i),.6) for i in range(4)]
    m=T(X+7-11*q-.9,10.6+.4*sin(t*4),1.6); sc.sp(.75,.75,.2,m,"BFE8FF"); sc.bx(.95,.95,.3,m@T(0,-.02,.12),"F1C39B",.15); sc.panel(.8,.85,m@T(0,-.02,.29),k.face("happy",k.SK[0]),.2); sc.bx(1.0,.3,.36,m@T(0,.42,.12),"F07A1A",.1)
    pb_(sc,t,eng-.15,CAM(t)[3],15.0,0,("BACK TO ENGLAND",),"1E3A8A",8.0,1.8)
def planes(sc,t):
    X=P_; apron(sc,X,40); room(sc,X,"38BDF8","9AA2B2",28,20)
    def tag(y,t0,ls,c,t1=1e9): pb_(sc,t,t0,X+.2,y,3.0,ls,c,5.8,1.7,t1)
    if t<b("q")-.1:
        q=E_(t,fl1-.3,fl1+.35); q<.999 or 1; aero(sc,T(X-14+14*q,8.9+.15*sin(t*4),-1),.78); tag(11.7,p12-.35,("TO BERLIN: £11.83",),"16A34A")
        if t>fl2-.4: q=E_(t,fl2-.3,fl2+.3); aero(sc,T(X+14-14*q,5.6+.15*sin(t*4+1),0)@RY(pi),.72,"2B6BF3"); pb_(sc,t,p10-.3,X-.2,7.6,2.2,("BACK: £9.54",),"16A34A",5.,1.5)
    else:
        aero(sc,T(X-2.7,10.0+.1*sin(t*5),-1),.37); aero(sc,T(X-2.7,7.9+.1*sin(t*5+1),0)@RY(pi),.37,"2B6BF3"); pb_(sc,t,two-.1,X-2.2,12.2,.5,("2 PLANES",),"2B6BF3",4.0,1.2); pb_(sc,t,hlf-.35,X-2.2,5.7,1.,("£21.37",),"16A34A",4.0,1.6)
        if t>otr-.4: train(sc,T(X+3.5,8.2,-1)@S(P(t,otr-.25)),.27); pb_(sc,t,otr-.1,X+2.4,12.2,.5,("1 TRAIN",),"C2410C",4.0,1.2); pb_(sc,t,otr,X+2.4,5.7,1.,("£47",),"DC2626",4.0,1.6)
    if t<b("q")-.1: D_(sc,T(X-3.0,0,2.6)@RY(.3),"shock" if t>p12-.2 else "smirk",UP if t>p12-.2 else dict(la=(.5,.1,1.),ra=(2.2,.2,.3)))
    else: D_(sc,T(X+.0,0,3.0)@S(.8),"happy",CHEER(t))
def bill(sc,t):
    X=R; room(sc,X,"F472B6","8A6B45",28,20)
    if t<b("s")-.1:
        m=T(X+1.0,8.0,-2.0)@S(P(t,b("r")+.1)); sc.bx(6.6,9.4,.2,m,"FFFFFF",.04); plate(sc,m@T(0,3.9,.14),5.6,1.1,("THE BILL",),"FFFFFF","14161F",.4)
        for ls,y,t0 in((("PLANES",),2.5,rp),(("BUSES + TRAINS",),1.1,rb),(("SAUSAGE",),-.3,rs)): t>t0-.1 and plate(sc,m@T(-.3,y,.16)@S(P(t,t0-.1)),4.8,1.05,ls,"FFFFFF","2B6BF3",.4); t>t0+.05 and (sc.bx(.25,.6,.1,m@T(2.55,y-.05,.18)@RZ(.6),"16A34A",.02),sc.bx(.25,1.0,.1,m@T(2.9,y+.08,.18)@RZ(-.5),"16A34A",.02))
        pb_(sc,t,r44-.1,X+1.0,5.6,-1.4,("£44.07",),"16A34A",6.2,2.1); D_(sc,T(X-3.2,0,2.4)@RY(.5),"smirk" if t<r44 else "happy",dict(la=(.5,.1,1.),ra=(1.9+.3*sin(t*14),.1,.5)) if t<r44 else CHEER(t)); 
        if rs-.3<t<r44+.2: saus(sc,T(X-3.0,8.6,2.2)@RX(.5)@S(P(t,rs-.15)),.8)
    elif t<sav-.3:
        aero(sc,T(X-2.8,11.2+.1*sin(t*5),-1),.37); board(sc,T(X-2.4,8.6,-1),("£44.07",),"16A34A",4.2,1.9)
        train(sc,T(X+3.5,10.3,-1)@S(P(t,trn-.1)),.27); pb_(sc,t,f52-.15,X+2.4,8.6,-1,("£51.79",),"DC2626",4.2,1.9); D_(sc,T(X-2.0,0,2.4)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(1.7,.7,.2))); civ(sc,2,T(X+2.0,0,2.4)@RY(-.3),"flat" if t<f52 else "shock",UP if t>f52-.05 else None)
    else:
        D_(sc,T(X-.2,.5*abs(sin(t*9)),2.0),"happy",CHEER(t)); pb_(sc,t,sav-.05,X,11.2,-1,("HE SAVED",),"2B6BF3",6.6,1.7); pb_(sc,t,svn-.1,X,8.6,-.8,("£7.72",),"16A34A",7.4,2.8); conf(sc,t,svn,X,-1,50); [coin(sc,T(X-5+10*H(i),13-((t*8+13*H(i+2))%13),1.5+2*H(i+5))@RX(t*6+i),.35) for i in range(14)]
def home(sc,t):
    X=H_; hous(sc,T(X+1.6,0,-7),1.45); sc.bx(3,.1,12,T(X+1.6,.05,0),"C9CDD4",0); [sc.bx(.3,1.8,.2,T(X-9+1.0*i,.9,-2.2),"FFFFFF",.03) for i in range(8)]
    if t<b("v")-.1: D_(sc,T(X-1.8,0,2.0)@RY(.2),"happy",WV(t)); pb_(sc,t,en2-.1,X,13.2,-1,("ENGLAND, 2016",),"1E3A8A",8.6,2.0)
    elif t<b("w")-.1:
        D_(sc,T(X-2.2,0,2.0)@RY(.2),"flat",dict(la=(.2,.05,.2),ra=(.2,.05,.2))); clock(sc,T(X+2.2,6.8,1.0),t,(t-b("v"))*1.6,1.8); pb_(sc,t,t13-.1,X,12.9,-1,("13 HOURS",),"C2410C",7.6,1.9); pb_(sc,t,s60-.1,X,10.6,-.8,("= 60p AN HOUR",),"DC2626",8.0,1.8)
    else:
        g=t>dfn-.12; D_(sc,T(X-.6,(.5*abs(sin(t*9)))*g,2.4)@RY(.1),"smirk" if not g else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not g else CHEER(t)); bub(sc,t,agn-.15,X+.2,9.4,1.0,("AGAIN?",),"2B6BF3",5.4,2.0,dfn-.15); pb_(sc,t,dfn-.12,X+.2,9.8,1.,("DEFINITELY!",),"16A34A",7.4,2.2)
        if g: saus(sc,T(X+2.6,4.9+.2*sin(t*8),2.6)@RX(.4)@S(P(t,dfn)),1.0); aero(sc,T(X-13+12*(t-dfn),14.2,-14),.9)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]
    sk=[(x-17,x+17) for x in(A,T_,M,B_,D,F,P_,R)]+[(T_,T_+30)]; land(sc,100,L=900,road=False); clouds(sc,t,cx); city(sc,t,cx,20,n=44,x0=-90,skip=[s for i,s in enumerate(sk) if i not in(0,)]); trees(sc,cx,20,n=48,x0=-90,skip=sk+[(H_-5,H_+9)])
    for x,f,r in((A,airfield,12),(T_,station,24),(M,mapr,8),(B_,gate,12),(D,govt,14),(F,sky,14),(P_,planes,10),(R,bill,10),(H_,home,12)):
        if vis(x,cx,r): f(sc,t)
    return sc,add(e,add(shake(t,thi,.2,.25),add(shake(t,svn,.25,.3),shake(t,f47,.2,.25)))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("steps",.1),("steps",.9),("ding",esx),("whoosh",pln-.1),("horn",ger),("ding",w1),("pop",w2),("whoosh",b("c")),("machine",b("c")+.4),("ding",thr),("boom",thi),("whoosh",b("d")),("pop",nob),("up",pld),("whoosh",b("e")),("steps",b("e")+.3),("ding",bln),("click",gat+.2),("whoosh",b("f")),("ding",fre),("steps",gov),("whoosh",b("g")),("pop",los),("pop",spy-.15),("sad",asl-.4),("ding",nop),("squeak",sau),("pop",sau+.2),("whoosh",b("i")),("steps",b("i")+.4),("steps",apt-.2),("whoosh",fli),("ding",eng),("whoosh",b("j")),("boom",tho),("whoosh",b("k")),("bell",nrm),("horn",nrm+.5),("pop",why),("whoosh",b("m")),("machine",loo),("boom",f47),("ding",one_),("sad",noS),("whoosh",b("o")),("whoosh",fl1),("ding",p12),("whoosh",fl2),("ding",p10),("whoosh",b("q")),("pop",two),("coins",hlf),("boom",otr+.05),("whoosh",b("r")),("ding",rp),("ding",rb),("ding",rs),("coins",r44),("whoosh",b("s")),("pop",trn),("boom",f52),("whoosh",b("t")),("cheer",day_),("whoosh",sav-.25),("coins",svn),("cheer",svn+.1),("whoosh",b("u")),("ding",en2),("click",t13),("click",t13+.25),("click",t13+.5),("sad",s60),("pop",agn),("boom",dfn),("cheer",dfn+.05)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
