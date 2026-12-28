import sys
from kx import *
from items import guitar
b=lambda key:st(key); END=stage.TOTAL
alb=W("a","album"); nmu=W("a","music"); noth=W("a","nothing"); sil=W("a","silence"); ten=W("b","ten"); al_=W("b","silent"); bnd=W("w","band"); ply=W("w","play"); nam=W("c","names"); z1=W("c","z"); z2=W("c","z",1); las=W("d","last"); t10=W("d","ten"); put=W("e","online"); rea=W("e","real"); ask=W("f","asks"); aln=W("f","night"); slp=W("f","asleep"); mic_=W("g","microphone"); jok=W("g","joke"); plg=W("g","plug"); nop=W("h","nope"); mos=W("h","most"); act=W("i","actually"); bed_=W("j","bed"); prs=W("j","press"); hea=W("j","nothing"); nx=W("k","next"); agn=W("k","again"); fiv=W("l","five"); nt2=W("l","nothing"); see=W("m","see"); tin=W("m","tiny"); evr=W("m","every"); thr=W("n","thirty"); t31=W("o","thirty"); les=W("p","less"); hun=W("p","hundreds"); slm=W("q","silence"); tw=W("q","twenty"); dwn=W("r","down"); cle=W("r","clever"); rul=W("r","rules"); pai=W("s","paid"); spe=W("t","spend"); tou=W("t","tour"); wb=W("t","band"); fre=W("t","free"); ame=W("u","america"); ths=W("v","time"); mus=W("v","music")
A,L_,P_,B_,C_,N_,S_=0.,40.,80.,120.,160.,200.,320.
BU,W1=280.,240.
h=lambda key:b(key)-.22
n=lambda key:b(key)+.38
K_=[(0,)+C(A-.5,6.2,15.4,A-.1,6.1),(alb,)+C(A,6.,14.6,A,5.9),(noth-.1,)+C(A,6.6,17.6,A,6.1),(sil,)+C(A,6.2,15.0,A,5.9),(h("b"),)+C(A,6.2,14.4,A,5.9),
(n("b"),)+C(L_,8,21.5,L_,7.0),(h("w"),)+C(L_,8,20.,L_,7.2),(n("w"),)+C(A,7,21,A,6.),(bnd+.3,)+C(A,7,19.4,A,6.),(h("c"),)+C(A,7,18.4,A,6.),(n("c"),)+C(L_,8,20.5,L_,7.0),(z1,)+C(L_-.4,8.6,16.6,L_-.4,7.8),(z2+.1,)+C(L_-.4,8.4,15.8,L_-.4,7.6),(h("d"),)+C(L_-.4,8.4,15.4,L_-.4,7.6),(t10,)+C(L_,7.4,18,L_,6.4),(h("e"),)+C(L_,7.4,17.4,L_,6.4),
(n("e"),)+C(P_,8,21.5,P_,6.8),(rea,)+C(P_,7.6,18.6,P_,7.),(h("f"),)+C(P_,7.6,18.,P_,7.),(n("f"),)+C(B_,8,20.5,B_,6.2),(aln,)+C(B_,8,18.6,B_,6.2),(h("g"),)+C(B_,7.8,17.2,B_,6.),
(n("g")-.1,)+C(A,6.2,17.4,A,5.7),(plg,)+C(A,6.,15.6,A,5.5),(b("h")-.3,)+C(A,6.,15.2,A,5.5),(b("h")+.1,)+C(A,6.2,16.6,A,5.9),(mos+.4,)+C(A,6.4,18.8,A,6.4),(h("i"),)+C(A,6.4,18.,A,6.4),
(n("i"),)+C(C_,10,23,C_,6.6),(act+.2,)+C(C_,10,21,C_,6.4),(h("j"),)+C(C_,10,20.5,C_,6.4),(n("j")-.1,)+C(B_,8,19.8,B_,6.0),(prs,)+C(B_-.5,7.2,15.4,B_-.5,5.4),(hea,)+C(B_-.5,7.2,14.4,B_-.5,5.4),(h("k"),)+C(B_-.5,7.2,14.0,B_-.5,5.4),(n("k"),)+C(C_,10,20,C_,6.4),(agn+.1,)+C(C_,11,23.4,C_,6.8),(h("l"),)+C(C_,11,23.,C_,6.8),
(n("l"),)+C(N_,8,20.6,N_,6.6),(nt2,)+C(N_,7.6,18.,N_,6.6),(h("m"),)+C(N_,7.6,17.4,N_,6.6),(n("m"),)+C(P_,8,20.5,P_,6.8),(evr,)+C(P_,7.4,18.,P_,6.6),(h("n"),)+C(P_,7.4,17.2,P_,6.6),(n("n"),)+C(W1,7.6,19.6,W1,6.6),(thr+.3,)+C(W1,7.6,17.4,W1,6.8),(h("o"),)+C(W1,7.6,17.,W1,6.8),
(n("o"),)+C(L_,8,21,L_,7.0),(t31+.3,)+C(L_,8.,17.4,L_,7.2),(h("p"),)+C(L_,8,16.8,L_,7.2),(n("p"),)+C(B_+.2,7.6,18.4,B_+.2,6.2),(hun-.5,)+C(B_+.2,7.6,17.,B_+.2,6.2),(h("q"),)+C(B_+.2,8,18.6,B_+.2,6.6),
(n("q"),)+C(N_,7.6,20.6,N_,6.6),(tw+.4,)+C(N_,7.6,18.4,N_,6.6),(h("r"),)+C(N_,7.6,17.8,N_,6.6),(n("r"),)+C(P_,7.8,20.4,P_,6.8),(dwn,)+C(P_,7.4,18.6,P_,6.6),(rul,)+C(P_,7.4,17.4,P_,6.4),(h("s"),)+C(P_,7.4,17.,P_,6.4),(b("s")+.35,)+C(N_,7.6,20.,N_,6.4),(h("t"),)+C(N_,7.4,17.6,N_,6.2),
(b("t")+.4,)+C(BU,7.4,20.6,BU,6.2),(tou+.2,)+C(BU,7.2,18.8,BU,6.2),(wb+.1,)+C(BU,7.2,18.,BU,6.2),(wb+.65,)+C(S_,8.6,23,S_,7.0),(h("u"),)+C(S_,8.4,20.4,S_,7.0),(n("u"),)+C(S_,8.4,20.,S_,7.2),(h("v"),)+C(S_,8.2,18.6,S_,7.2),(ths,)+C(S_,7.8,16.4,S_,6.8),(mus,)+C(S_,8.4,19.6,S_,7.0),(END,)+C(S_,8.8,22.6,S_,7.2)]
CAM=path(K_)
def vis(x,cx,r=10): return abs(x-cx)<13+r
def mic(sc,x,z,y=4.3): sc.cy(.09,y,T(x,y/2,z),"9AA2B2",n=10); sc.cy(.8,.12,T(x,.08,z),"14161F",n=18); sc.sp(.36,.42,.36,T(x,y+.2,z),"3B3F4A",spec=1.4); sc.cy(.3,.2,T(x,y-.15,z),"FFC928",n=14)
def cans(sc,hm): [sc.cy(.42,.3,hm@T(q*.78,0,0)@RZ(pi/2),"14161F",n=16) for q in(-1,1)]; sc.bx(1.75,.2,.35,hm@T(0,.98,0),"14161F",.08)
def drums(sc,m,t,play): 
    sc.cy(1.5,1.3,m@T(0,1.6,.4)@RX(pi/2),"DC2626",n=26); sc.cy(1.38,1.34,m@T(0,1.6,.42)@RX(pi/2),"FFFFFF",n=26); [sc.cy(.7,.7,m@T(q*.85,3.1,.1)@RX(.25),"DC2626",n=20) for q in(-1,1)]; [(sc.cy(1.0,.07,m@T(q*2.2,4.2+.08*sin(t*30)*play,0)@RZ(q*.15),"FFD23F",n=24,spec=1.5),sc.cy(.06,4.1,m@T(q*2.2,2.1,0),"9AA2B2",n=8)) for q in(-1,1)]
def keys(sc,m): sc.bx(4.2,.35,1.5,m@T(0,2.9,0),"14161F",.06); sc.bx(3.9,.1,1.0,m@T(0,3.1,.2),"FFFFFF",.02); [sc.bx(.14,.12,.6,m@T(-1.7+.38*i,3.17,.0),"14161F",.01) for i in range(10)]; [sc.bx(.16,3.2,.16,m@T(0,1.5,0)@RZ(a),"9AA2B2",.02) for a in(.6,-.6)]
def band(sc,X,z,t,play):  # guitarist, drummer (behind)
    a=lambda i:.5*sin(t*22+i)*play
    drums(sc,T(X+.2,.3,z-3.0),t,play); civ(sc,3,T(X+.2,1.4,z-4.6),"happy" if play else "flat",dict(la=(1.6+a(0),.2,.6),ra=(1.6-a(0),-.2,.6)))
    gm=T(X+3.7,.4*abs(sin(t*9))*play,z); civ(sc,1,gm@RY(-.25),"happy" if play else "flat",dict(la=(1.0,.6,.8),ra=(1.2+a(1),-.4,1.0))); guitar(sc,gm@RY(-.25)@T(.2,2.0,1.15)@RZ(-1.05)@S(1.15))
def notes(sc,t,X,z,n_=9):
    for i in range(n_): q=(t*.7+H(i))%1; m=T(X-5+10*H(i+3)+.4*sin(t*4+i),4+7*q,z+2*H(i+5))@RZ(.25*sin(t*6+i))@S(.55*min(1,q*6)+.02); c=CC[i%5]; sc.sp(.5,.4,.25,m,c,emis=.4); sc.bx(.16,2.0,.16,m@T(.4,1.0,0),c,.02,emis=.4); sc.bx(.9,.3,.16,m@T(.8,1.85,0)@RZ(-.4),c,.02,emis=.4)
def studio(sc,t):
    X=A; room(sc,X,"6D28D9","5B3A5E",26,18); [sc.bx(1.9,1.9,.35,T(X-8+2.3*(i%8),2.2+2.3*(i//8)+0,-7.0),("7C3AED","5B21B6")[(i+i//8)%2],.25) for i in range(56) if not(-3.6<-8+2.3*(i%8)<4.4 and i//8>2)]
    on=int(t*2.5)%2; lt=t<b("b")+.2; hh=t>b("h")-.3; mid=b("w")-.4<t<b("c")+.1
    sc.bx(6.0,1.9,.3,T(X,12.6 if not hh else 14.2,-5.6),"14161F",.12); plate(sc,T(X+.7,12.6 if not hh else 14.2,-5.42),3.6,1.5,("REC",),"14161F","FFFFFF",.7); sc.sp(.5,.5,.2,T(X-1.9,12.6 if not hh else 14.2,-5.4),"FF2D2D" if on else "5A1616",emis=1.4*on)
    if not hh:  # flat sound wave
        sc.bx(7.6,2.6,.3,T(X,9.9,-5.6),"0B2A1C",.1); sc.bx(7.0,.14,.1,T(X,9.9,-5.4),"22C55E",0,emis=1.); u=(t*.6)%1; sc.sp(.24,.24,.15,T(X-3.5+7*u,9.9,-5.3),"BBF7D0",emis=1.6)
    band(sc,X,-1.2,t,1. if ply-.1<t<b("c")+.1 else 0.); 
    if ply-.1<t<b("c")+.1: notes(sc,t,X,0)
    if lt:
        tip=E_(t,0,alb-.1); x=X-2.0+1.6*tip; hd=dave(sc,T(x,.25*abs(sin(t*9))*(tip<1),2.0)@RY(.9*(tip<1)+.05),"smirk",dict(la=(.7+.5*sin(t*9),.5,1.2),ra=(2.15,-.32,1.35)) if tip<1 else dict(la=(.4,.1,.5),ra=(2.05,-.45,1.5))); cans(sc,hd); mic(sc,X+1.5,3.0)
        bub(sc,t,.12,X-.3,8.1,2.4,("SHHH!",),"8B45E0",4.0,1.5,noth-.15); pb_(sc,t,noth-.1,X,8.0,1.0,("0 MUSIC",),"DC2626",5.6,1.7)
    elif mid: hd=dave(sc,T(X-2.8,0,1.6)@RY(.3),"smirk" if t<ply else "happy",dict(la=(1.2+.5*sin(t*20)*(t>ply),.2,1.0),ra=(1.2-.5*sin(t*20)*(t>ply),-.2,1.0))); keys(sc,T(X-2.6,0,3.0)@RY(.2)); cans(sc,hd); pb_(sc,t,bnd-.15,X,7.3,2.2,("REAL BAND",),"2B6BF3",5.4,1.5,ply-.1)
    elif not hh:
        hd=dave(sc,T(X-.8,0,2.0)@RY(.2),"smirk" if t<plg-.3 else "shock",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<plg-.3 else UP); cans(sc,hd); mic(sc,X+1.5,3.0)
        for ls,t0,t1 in((("BROKEN?",),mic_,jok-.3),(("A JOKE?",),jok-.2,plg-.45),(("PLUGGED IN?",),plg-.35,1e9)): bub(sc,t,t0-.1,X-.2,9.0,2.0,ls,"DC2626",6.0,2.1,t1)
        if t>plg-.5: pm=T(X-2.9,6.6+.15*sin(t*6),2.4)@RZ(.2*sin(t*5))@S(1.7*P(t,plg-.4)); sc.bx(.8,.7,.6,pm,"14161F",.12); [sc.bx(.1,.5,.12,pm@T(q*.2,.55,0),"FFD23F",.02) for q in(-1,1)]; [sc.sp(.11,.13,.11,pm@T(.12*sin(i*.6+t*4),-.4-.17*i,0),"14161F") for i in range(20)]
    else:
        hd=dave(sc,T(X-.4,.35*abs(sin(t*9))*(t>mos),2.0),"happy",CHEER(t)); cans(sc,hd); g=P(t,mos-.2); t>mos-.3 and (sc.cy(2.6,.2,T(X-.2,10.6,-1.0)@RX(pi/2)@S(g),"14161F",n=36,spec=1.5),sc.cy(1.0,.24,T(X-.2,10.6,-1.0)@RX(pi/2)@S(g),"FFC928",n=26),board(sc,T(X,8.0,.6)@S(g),("MOST SILENT","ALBUM EVER"),"DC2626",7.0,2.6)); conf(sc,t,mos,X,0,40)
def wall(sc,t):
    X=L_; room(sc,X,"0EA5A4","3B5B63",26,20)
    if t<b("w")+.1:
        for i in range(10):
            g=P(t,ten-.1+.07*i); 
            if t>ten-.18+.07*i: x=X-3.3+3.3*(i%3) if i<9 else X; y=12.6-2.75*(i//3); m=T(x,y,-4)@S(g); sc.cy(1.2,.16,m@RX(pi/2),"14161F",n=30,spec=1.6); sc.cy(.48,.2,m@RX(pi/2),CC[i%5],n=20); sc.sp(.1,.1,.1,m@T(.3*math.cos(t*5+i),.3*sin(t*5+i),.15),"FFFFFF")
        pb_(sc,t,al_-.15,X,9.9,-1.6,("ALL SILENT",),"DC2626",7.4,2.2); dave(sc,T(X-2.6,0,1.8)@RY(.3),"happy",dict(la=(.4,.1,.5),ra=(2.3+.2*sin(t*9),.2,.2)))
    else:
        o=t>b("o")-.4; m=T(X,9.0,-4.2); sc.bx(9.2,11.6,.3,m,"14161F",.1); plate(sc,m@T(0,4.95,.2),8.4,1.2,("THE SONGS",),"8B45E0","FFFFFF",.7)
        for i in range(10):
            t0=b("d")+.05*i if i>1 else (z1 if i==0 else z2)-.1
            if o or t>t0:
                y=3.75-.92*i if 1 else 0; hot=(i==0 and z1-.1<t<z2-.2) or (i==1 and z2-.2<t<b("d")) or (i==9 and t>t10-.1 and not o); wd=.6*(i+1)+.3; plate(sc,m@T(-3.9+wd/2+.55,y,.2)@S(P(t,t0) if not o else 1),wd,.92,("Z"*(i+1),),"14161F","FFD23F" if hot else "FFFFFF",.8); plate(sc,m@T(-3.95,y,.2),.6,.7,(str(i+1),),"14161F","9AA2B2",.6)
                if o and t>t31-.3+.05*i: plate(sc,m@T(3.6,y,.22)@S(P(t,t31-.3+.05*i)),1.5,.76,("0:31",),"DC2626" ,"FFFFFF",.7)
        dave(sc,T(X-2.7,0,1.8)@RY(.3),"happy",dict(la=(.4,.1,.5),ra=(2.0+.2*sin(t*9),.2,.2)))
def app(sc,t):
    X=P_; room(sc,X,"F472B6","8A6B45",28,20); m=T(X,8.0,-3.6)@RZ(.015*sin(t*3)); sc.bx(7.4,12.4,.7,m,"14161F",.45); sc.bx(6.7,11.4,.1,m@T(0,0,.36),"1E293B",.1,emis=.1); plate(sc,m@T(0,4.8,.44),6.0,1.2,("MUSIC APP",),"1E293B","22C55E",.8)
    cov=m@T(0,1.6,.44); dl=E_(t,dwn-.1,dwn+.35) if t>b("r")-.4 else 0
    if dl<1: cc=cov@T(0,-9*dl*dl,.3*dl)@RZ(1.2*dl)@S(P(t,put-.35) if t<b("f") else 1); sc.bx(4.2,4.2,.16,cc,"8B45E0",.08); plate(sc,cc@T(0,0,.1),3.8,3.6,("Z Z Z",),"8B45E0","FFFFFF",.7)
    if t<b("f")+.1:
        q=E_(t,b("e")+.2,put+.3); sc.bx(5.4,.5,.12,m@T(0,-1.8,.44),"475569",.05); sc.bx(max(.1,5.4*q),.5,.16,m@T(-2.7+2.7*q,-1.8,.45),"22C55E",.05,emis=.5); pb_(sc,t,rea-.1,X,4.6,-2.4,("IT'S LIVE!",),"16A34A",6.0,1.7); dave(sc,T(X-3.2,0,1.8)@RY(.4),"happy",dict(la=(.4,.1,.5),ra=(2.2+.2*sin(t*12),.0,.3)))
    elif t<b("n")+.1:
        t>tin-.2 and pb_(sc,t,tin-.1,X+1.0,4.9,-2.4,("TINY MONEY",),"16A34A",5.0,1.4); 
        for i in range(9): u=(t*1.1+i/9)%1; t>tin and coin(sc,T(X+1.0*sin(i*2.1)+2.6*u*(1 if i%2 else -1),8.6+3*sin(pi*u)-6*u*u,-2.4+3*u)@RX(t*7+i),.34)
        sc.sp(.95,.95,.2,cov,"FFFFFF",emis=.3) ; [sc.bx(.22,.9-.16*j,.1,cov@T(-.25+.18*j,0,.2),"14161F",.01) for j in range(5)]
        dave(sc,T(X-3.0,0,2.0)@RY(.4),"smirk",dict(la=(1.6,.1,.8),ra=(1.6,-.1,.8)))
    else:
        t>dwn and plate(sc,cov@T(0,1.6,0),5.4,2.0,("GONE",),"1E293B","FF5A4F",.8); k.person(sc,T(X+2.7,0,1.8)@RY(-.4),"1E3A8A","happy" if cle-.2<t<rul-.3 else "angry" if t>=rul-.3 else "flat",1,dict(la=(.4,.1,.5),ra=(1.7+.4*sin(t*14),.1,.2)),hair="111111",legs="1E2A4A"); dave(sc,T(X-2.8,0,1.8)@RY(.4),"flat" if t<cle else "smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
        for ls,t0,t1,c in((("CLEVER!",),cle-.1,rul-.45,"16A34A"),(("BUT NO.",),rul-.35,1e9,"DC2626")): bub(sc,t,t0,X+1.4,8.0,1.4,ls,c,5.2,1.9,t1,1)
NW="27336B"
def bedp(sc,m,t,i,dv=False,s=1.):  # person asleep in bed, head to the left
    m=m@S(s); sc.bx(8.6,1.3,4.0,m@T(0,1.2,0),"8A5A33",.1); sc.bx(8.3,.8,3.8,m@T(0,2.1,0),"FFFFFF",.25); sc.bx(.5,4.2,4.2,m@T(-4.3,2.2,0),"6B3E1F",.12); sc.bx(1.9,.7,2.9,m@T(-3.0,2.75,0),"E0F2FE",.3)
    civ(sc,i,m@T(1.5,3.35,.1)@RZ(pi/2)@RY(.35),"happy",dict(la=(.1,.1,.1),ra=(.1,.1,.1))); sc.bx(6.3,2.3+.15*sin(t*3+i),3.9,m@T(1.15,3.4,.05),COL[(i+2)%6],.4)
def zz(sc,t,x,y,z,s=1.,i0=0): [board(sc,T(x+2.4*q*s,y+3.6*q*s,z)@S(s*(.35+.5*q)),("Z",),"8B45E0",1.8,1.8) for i in range(3) for q in[(t*.6+i/3+i0*.21)%1]]
def bedroom(sc,t):
    X=B_; room(sc,X,"3B4F9E","4A3A5E",28,20); sc.bx(4.6,4.6,.2,T(X-2.6,11.0,-7.0),"FFFFFF",.05); sc.bx(4.1,4.1,.2,T(X-2.6,11.0,-6.9),"0F1B4D",.03); sc.sp(1.0,1.0,.2,T(X-2.2,11.4,-6.8),"FFF3C4",emis=1.5); [sc.sp(.1,.1,.1,T(X-4.2+3.2*H(i),9.4+3.2*H(i+4),-6.75),"FFFFFF",emis=1.5) for i in range(8)]
    awake=b("i")<t<prs+.25; p=t>b("p")-.4
    if awake:
        q=E_(t,b("j"),bed_+.3); sc.bx(8.6,1.3,4.0,T(X,1.2,.4),"8A5A33",.1); sc.bx(8.3,.8,3.8,T(X,2.1,.4),"FFFFFF",.25); sc.bx(.5,4.2,4.2,T(X-4.3,2.2,.4),"6B3E1F",.12); sc.bx(1.9,.7,2.9,T(X-3.0,2.75,.4),"E0F2FE",.3); civ(sc,1,T(X-1.6,2.4+1.5*sin(pi*q)*(q<1),.2)@RY(.3),"happy",dict(la=(.4,.1,.5),ra=(1.5,.3,.3),ll=(1.5,0),rl=(1.5,0)) if q>=1 else CHEER(t)); q>=1 and sc.bx(5.6,1.1,3.9,T(X+1.4,2.9,.6),"F25BA6",.4)
    else: bedp(sc,T(X,0,.4),t,1); zz(sc,t,X-2.6,6.0,.8,1.)
    sc.bx(2.0,2.6,2.0,T(X+4.0,1.3,3.0),"6B3E1F",.08); ph=T(X+3.8,4.4,3.2)@RY(-.25); sc.bx(1.8,3.2,.25,ph,"14161F",.2); sc.bx(1.55,2.8,.1,ph@T(0,0,.1),"8B45E0",.04,emis=.35); plate(sc,ph@T(0,.55,.17),1.4,.7,("Z Z Z",),"8B45E0","FFFFFF",.8); 
    pl=not awake or t>prs; sc.sp(.34,.34,.1,ph@T(0,-.6,.18),"22C55E" if pl else "FFFFFF",emis=.8*pl)
    if t<b("g"): pb_(sc,t,ask-.1,X+.0,9.6 if 0 else 8.6,1.0,("PLEASE PLAY",) if t<aln-.25 else ("ALL NIGHT!",),"2B6BF3" if t<aln-.25 else "C2410C",6.6,1.8)
    elif p:
        n_=int(840*E_(t,hun-.7,b("q")-.4)); pb_(sc,t,les-.1,X+.2,12.4,.6,("1 PLAY: UNDER 1p" if 0 else "1 PLAY = TINY",),"C2410C",7.2,1.5,hun-.75); t>hun-.8 and pb_(sc,t,hun-.7,X+.2,10.4,1.2,("%d PLAYS"%max(1,n_),),"16A34A",7.4,2.2); [coin(sc,T(X+3.8-6*u,6.4+4*sin(pi*u*.9),3+.5*sin(i))@RX(t*7+i),.32) for i in range(7) for u in[(t*.8+i/7)%1] if t>hun-.6]
    else: pb_(sc,t,hea-.15,X+.1,8.4,1.6,("...",),"14161F",3.4,1.6)
def dorm(sc,t):
    X=C_; sc.bx(46,.2,60,T(X,0,-14),"3B3566",0); sc.bx(60,34,.4,T(X,14,-34),"1B2559",0); sc.sp(2.2,2.2,.4,T(X+4.5,19.5,-33),"FFF3C4",emis=1.6); [sc.sp(.18,.18,.1,T(X-15+30*H(i),12+13*H(i+9),-33.5),"FFFFFF",emis=1.6) for i in range(40)]
    m2=t>b("k")-.4; k_=0
    for r in range(4):
        for c in range(2 if r<1 else 3):
            x=X+(c-(.5 if r<1 else 1))*7.4*(1 if r else .9); z=3.0-6.4*r; bedp(sc,T(x,0,z)@S(.72),t,(k_*2+1)%6); r<3 and zz(sc,t,x-1.6,4.4,z+.4,.55,k_); sc.bx(.8,1.5,.14,T(x+1.6,3.9,z+1.0)@RX(-.3),"14161F",.08); sc.bx(.66,1.3,.1,T(x+1.6,3.9,z+1.08)@RX(-.3),"8B45E0",.03,emis=.7); k_+=1
    if m2: pb_(sc,t,nx-.1,X,12.2,-2,("NIGHT 2",) if t<agn-.5 else ("AND AGAIN!",),"2B6BF3",8.0,2.2)
    else: pb_(sc,t,act-.1,X,12.0,-2,("THEY DO IT!",),"16A34A",8.4,2.2)
def count(sc,t):
    X=N_; room(sc,X,"F97316" if 0 else "0369A1","4B5563",28,20)
    if t<b("m")+.1:
        q=E_(t,fiv-.1,fiv+.75); nn=int(5.5e6*q); board(sc,T(X,10.4,-3)@S(1+.1*max(0,1-abs(t-fiv-.75)/.2)),("{:,}".format(nn),),"14161F",8.4,2.8,"22C55E"); pb_(sc,t,fiv+.35,X,7.7,-2.6,("PLAYS",) if t<nt2-.15 else ("OF NOTHING",),"2B6BF3" if t<nt2-.15 else "DC2626",6.6,1.8); dave(sc,T(X-.2,.4*abs(sin(t*9)),2.0),"shock",UP); [civ(sc,i+2,T(X-3.8+7.4*i,.3*abs(sin(t*8+i)),.4),"happy",CHEER(t+i)) for i in range(2)]
    else:
        s_=t>b("s")-.4; f_=E_(t,slm,tw+.6); cash(sc,X+1.8,-1.6,f_,0,.95); dave(sc,T(X-3.0,.4*abs(sin(t*9))*(t>tw),2.0)@RY(.3),"happy",CHEER(t) if t>tw-.1 else None)
        if not s_: pb_(sc,t,tw-.1,X,10.4,-1.6,("$20,000",),"16A34A",8.2,2.8); conf(sc,t,tw,X,-1,44)
        else: pb_(sc,t,pai-.15,X,10.4,-1.6,("STILL PAID!",),"16A34A",8.2,2.4); civ(sc,1,T(X+.4,.4*abs(sin(t*9+1)),2.6)@RY(.0),"happy",CHEER(t+1)); [bundle(sc,T(X-5+10*H(i),14-((t*8+14*H(i+2))%14),1+3*H(i+4))@RZ(t*4+i)@S(.8)) for i in range(9)]
def watch(sc,t):
    X=W1; sc.bx(40,.1,26,T(X,.0,-2),"FDE68A",0); m=T(X,8.8,-2.4); sc.cy(3.6,.8,m@RX(pi/2),"DC2626",n=40,spec=1.); sc.cy(3.15,.9,m@RX(pi/2),"FFFFFF",n=40,emis=.15); sc.cy(.6,1.0,m@T(0,4.0,0),"9AA2B2",n=16); sc.cy(.9,.4,m@T(0,4.6,0),"DC2626",n=18); q=E_(t,b("n")+.2,thr+.15); [sc.bx(.16,.5,.1,m@RZ(-i*pi/6)@T(0,2.75,.48),"14161F",.01) for i in range(12)]; sc.bx(.24,2.6,.12,m@T(0,0,.55)@RZ(-pi*q)@T(0,1.2,0),"DC2626",.03); sc.sp(.35,.35,.2,m@T(0,0,.55),"14161F")
    pb_(sc,t,thr-.1,X,8.2,-.9,("30 SECONDS",),"16A34A",7.4,2.0); dave(sc,T(X-2.8,0,2.2)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(2.1+.1*sin(t*9),.1,.2))); civ(sc,1,T(X+2.8,0,2.0)@RY(-.3),"flat",dict(la=(.4,.1,.5),ra=(1.7,.7,.4)))
def busw(sc,t):
    X=BU; sc.bx(44,.1,9,T(X,.0,1.0),"3B3F4A",0); [sc.bx(2,.05,.25,T(X-20+4*i-(t*14)%4,.08,4.6),"FFF3C4",0) for i in range(12)]; m=T(X+.2-6*(1-E_(t,b("t"),b("t")+.7)),.12*abs(sin(t*14)),-1.0); sc.bx(12,5.4,4.0,m@T(-1.4,3.7,0),"DC2626",.35,spec=.8); [sc.bx(1.7,1.6,.12,m@T(-6.2+2.1*i,5.0,2.0),"BFE8FF",.1,spec=1.) for i in range(5)]; [sc.cy(.95,.6,m@T(x,1.0,1.9)@RX(pi/2)@RY(0),"14161F",n=20) for x in(-5,2.4)]; [sc.cy(.45,.66,m@T(x,1.0,1.92)@RX(pi/2),"DDE2EA",n=14) for x in(-5,2.4)]; sc.bx(.2,2.6,3.6,m@T(4.62,4.6,0),"BFE8FF",.08); plate(sc,m@T(-1.4,2.8,2.06),7.0,1.4,("THE BAND",),"DC2626","FFFFFF",.5)
    for i in range(3): hm=m@T(-4.1+2.1*i*1.0,5.0,2.1); sc.bx(.9,.9,.2,hm@T(0,-.1,0),"F1C39B",.12); sc.panel(.76,.8,hm@T(0,-.1,.12),k.face("happy",k.SK[0]),.2); sc.bx(1.0,.3,.3,hm@T(0,.4,.02),("F07A1A","37C6E8","A3E635")[i],.08)
    pb_(sc,t,tou-.1,X,10.4,-1.,("ON TOUR!",),"2B6BF3",8.0,2.2)
def gig(sc,t):
    X=S_; sc.bx(44,.1,40,T(X,0,-4),"2E2A55",0); sc.bx(17,2.0,8,T(X,1.0,-5),"14161F",.08); sc.bx(17,.3,.2,T(X,1.9,-.95),"FFC928",.03,emis=.6); sc.bx(19,17,.5,T(X,8.5,-10),"4C1D95",.05); [sc.bx(.6,15,.6,T(X+q*7.6,7.5,-1.6),"9AA2B2",.05) for q in(-1,1)]; sc.bx(16,.7,.7,T(X,14.8,-1.6),"9AA2B2",.05)
    go=t>ths-.1
    for i in range(6): x=X-6+2.4*i; c=CC[i%5]; sc.cy(.45,.8,T(x,14.1,-1.6)@RX(.5),"14161F",n=14); go and (sc.sp(.36,.36,.3,T(x,13.7,-1.4),c,emis=2.5),sc.bx(.28,9.5,.12,T(x,14,-3.2)@RZ(.45*sin(t*3+i))@T(0,-4.8,0),c,.02,emis=.9))
    band(sc,X,-3.6+0,t,1. if go else 0.) if 0 else None
    a=1. if go else 0.; drums(sc,T(X+.2,2.0,-6.6),t,a); civ(sc,3,T(X+.2,3.2,-8.2),"happy",dict(la=(1.6+.5*sin(t*22)*a,.2,.6),ra=(1.6-.5*sin(t*22)*a,-.2,.6))); gm=T(X+3.7,2.0+.5*abs(sin(t*9))*a,-3.4)@RY(-.25); civ(sc,1,gm,"happy",dict(la=(1.0,.6,.8),ra=(1.2+.4*sin(t*24)*a,-.4,1.0))); guitar(sc,gm@T(.2,2.0,1.15)@RZ(-1.05)@S(1.15)); hd=dave(sc,T(X-3.3,2.0+.4*abs(sin(t*9+1))*a,-4.0)@RY(.3),"happy",dict(la=(1.3+.5*sin(t*20)*a,.2,1.0),ra=(1.3-.5*sin(t*20)*a,-.2,1.0))); keys(sc,T(X-3.1,2.0,-2.6)@RY(.2)); go and notes(sc,t,X,-2.4,11)
    for i in range(11): civ(sc,i,T(X-6+1.25*i+(i%2)*.2,-1.9+(.5*abs(sin(t*10+i)) if go or t<b("u") else .15*abs(sin(t*6+i))),3.6+1.5*(i%2))@RY(pi)@S(.8),"happy",CHEER(t*1.0+i))
    if not go: pb_(sc,t,fre-.1,X,11.4,-1.2,("FREE ENTRY",),"16A34A",8.4,2.2,ame-.2); pb_(sc,t,ame-.12,X,11.4,-1.2,("AMERICA, 2014",),"1E3A8A",8.8,2.1)
    else: pb_(sc,t,mus-.15,X,11.6,-1.2,("ACTUAL MUSIC!",),"DC2626",8.8,2.0); conf(sc,t,mus,X,-1,44)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]
    sk=[(x-17,x+17) for x in(A,L_,P_,B_,C_,N_,S_)]; land(sc,100,L=900,road=False); clouds(sc,t,cx) if not vis(C_,cx,6) else None; city(sc,t,cx,20,n=56,x0=-90,skip=sk); trees(sc,cx,20,n=60,x0=-90,skip=sk+[(W1-13,W1+13),(BU-14,BU+14)])
    for x,f,r in((A,studio,10),(L_,wall,10),(P_,app,10),(B_,bedroom,10),(C_,dorm,16),(N_,count,10),(W1,watch,-4),(BU,busw,-4),(S_,gig,14)):
        if vis(x,cx,r): f(sc,t)
    return sc,add(e,add(shake(t,fiv+.75,.25,.3),add(shake(t,mus,.25,.35),shake(t,tw,.25,.3)))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("steps",.08),("squeak",.5),("click",alb),("down",noth),("whoosh",b("b"))]+[("pop",ten+.07*i) for i in range(0,10,2)]+[("boom",al_-.1),("whoosh",b("w")),("ding",bnd),("machine",ply),("cheer",ply),("whoosh",b("c")),("ding",z1),("ding",z2),("pops",b("d")),("boom",t10),("whoosh",b("e")),("up",put-.3),("ding",rea),("whoosh",b("f")),("pop",ask),("pop",aln-.2),("sad",slp),("whoosh",b("g")),("squeak",mic_),("pop",jok-.2),("pop",plg-.3),("ding",nop),("boom",mos),("cheer",mos+.05),("whoosh",b("i")),("ding",act),("whoosh",b("j")),("pop",bed_),("click",prs),("down",hea),("whoosh",b("k")),("pop",nx),("pop",agn-.4),("whoosh",b("l")),("up",fiv),("boom",fiv+.75),("sad",nt2),("whoosh",b("m")),("click",evr-.4),("coins",tin),("coins",evr),("whoosh",b("n")),("click",b("n")+.4),("click",b("n")+.65),("click",b("n")+.9),("bell",thr),("whoosh",b("o")),("pops",t31-.3),("whoosh",b("p")),("pop",les),("coins",hun-.3),("up",hun),("coins",hun+.5),("whoosh",b("q")),("coins",tw),("cheer",tw),("whoosh",b("r")),("down",dwn-.1),("crash",dwn+.35),("ding",cle),("boom",rul-.3),("whoosh",b("s")),("coins",pai),("cheer",pai),("whoosh",b("t")),("horn",tou),("whoosh",wb+.3),("cheer",fre),("ding",ame),("whoosh",b("v")),("click",ths),("machine",ths+.1),("boom",mus),("cheer",mus),("crash",mus+.25)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
