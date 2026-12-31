import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,N_,Cl,Ru,Sw,St,Wh,Tv,Me,Ch,Jo,Bn,Cr,Ca=[62.*i for i in range(14)]
tro=W("a","trousers"); hor=W("a","horse"); hr2=W("b","horse"); cw=W("b","cow"); dg=W("b","dog"); ct=W("b","cat"); wlk=W("c","walking"); clo=W("c","clothes"); dis=W("c","disgusting"); clb=W("d","club"); slo=W("d","slogan"); nud=W("e","nude"); rud=W("e","rude")
rul=W("f","rule"); six=W("f","six"); sho=W("f","shorts"); sew=W("g","sewing"); mak=W("g","make"); pet=W("g","pets"); tic=W("h","tickets"); nak=W("h","naked"); dgs=W("h","dogs"); whi=W("i","white"); sgn=W("i","sign"); prs=W("i","president's"); hrs=W("i","horses"); nk2=W("i2","naked")
plo=W("j","plot"); evb=W("j","everybody"); stp=W("j","stop"); nop=W("j","nope"); tel=W("k","telly"); dea=W("k","deadly"); fif=W("l","fifty"); mem=W("l","members"); wom=W("m","woman"); f40=W("m","forty"); won=W("n","won't"); hng=W("o","hang"); wsn=W("o","no"); f42=W("o","forty")
jok=W("p","joke"); ban=W("q","ban"); bks=W("q","books"); sng=W("q","songs"); rd2=W("q","rude"); sil=W("r","silliest"); act=W("r","acted"); wkd=W("s","worked"); big=W("s","biggest"); whl=W("t","while"); smb=W("t","somebody"); loo=W("t","looks"); hg2=W("t2","hang"); kno=W("t2","know"); cmd=W("u","comedian")
rl_=W("v","real"); ame=W("v","america"); n59=W("v","nineteen"); thr=W("w","three"); cau=W("w","caught"); hr3=W("x","horse"); stl=W("x","still")
CAM=autocam([(0,A+.5,16.8,3.8,1.6,1.2),(tro+.35,A+.4,19.5,4.5,1.4),(b("b")-.3,A+.5,17.3,4.1,1.0),(cw-.25,A+11,15,3.6,1.0),(dg-.25,A+19.5,11,2.7,.8),(W("b","even")-.05,A+26.5,10,2.4,.8),
(b("c")-.3,N_,22,5.0,1.0),(clo-.2,N_,19,4.6,1.0),(dis-.3,N_-1.6,14.5,4.6,.8),(b("d")-.3,Cl,23,6.6,1.0),(slo-.3,Cl,21,6.8,.8),(b("e")-.2,Cl,19,8.0,.4),(b("f")-.3,Ru,19,4.8,.8),(six-.3,Ru,19,4.0,.8),
(b("g")-.3,Sw,19.5,5.6,1.0),(mak-.25,Sw,17,4.8,1.0),(b("h")-.3,St,21,5.4,1.0),(W("h","walking")-.3,St+.6,17,4.0,.8),(b("i")-.3,Wh,27,8.0,.6),(W("i","with")-.2,Wh-1.4,18,5.6,.6),(prs-.3,Wh+1.2,23,5.8,.8),(b("i2")-.3,Wh+5.7,15.5,4.3,.6),
(b("j")-.3,Wh-1.4,20,5.8,.8),(stp-.3,Wh-1.4,16.5,5.6,.6),(b("k")-.3,Tv,22,7.2,1.0),(dea-.5,Tv,14,5.4,.4),(b("l")-.3,Me,24,7.0,1.4),(b("m")-.3,Ch,20,5.6,1.0),(b("n")-.2,Ch,17.5,5.4,.8),(b("o")-.25,Ch,21,6.4,.8),(wsn-.2,Ch,18.5,6.0,.6),
(b("p")-.3,Jo,22,6.0,.8),(jok-.15,Jo,19,6.2,.6),(b("q")-.3,Bn,20,5.6,1.0),(bks-.2,Bn,17.5,5.2,1.0),(b("r")-.3,Bn+18,19,5.6,.8),(act-.2,Bn+18,16,5.4,.6),(b("s")-.3,Tv,22,6.8,.8),(big-.2,Tv,20,6.8,.8),
(b("t")-.3,Cr,23,6.6,.8),(smb-.1,Cr,18.5,5.8,.8),(b("t2")-.3,Cr,15.5,5.8,.4),(b("u")-.3,Tv,17,5.6,.6),(cmd-.15,Tv,14.5,5.4,.4),(b("v")-.3,Wh,26,8.0,.6),(ame-.2,Wh,22.5,7.4,.6),(b("w")-.3,Ca,20,6.4,.6),(cau-.2,Ca,17,5.8,.4),(b("x")-.3,A+.4,18.5,4.4,1.2),(stl-.25,A+.4,17,4.1,1.0)],END)
def rod(sc,m,p,q,r=.15,c="DC2626"): p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); sc.cy(r/2,L,m@T(*((p+q)/2))@RY(math.atan2(d[0],d[2]))@RX(math.acos(max(-1,min(1,d[1]/L)))),c,n=8)
BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
def hs(sc,x,z,i,h=7): c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
def pants(sc,m,L,D,xs,zs,hy,lh,lw,col,q=1.,sw=0.,dots=True,belt="FFD23F",br=0.):
    """trousers for a four legged animal. hy = hip height, lh = leg cloth length, q 0..1 pulled up"""
    if q<=.02: return
    dy=-(1-q)*(hy-.55*lh*.5-.35); sq=.45+.55*q
    for i,x in enumerate(xs):
        for j,z in enumerate(zs): sc.bx(lw,lh*sq,lw,m@T(x,hy+dy*.9,z)@RZ(sw*(1 if (i+j)%2 else -1)*q)@T(0,-lh*sq/2,0),col,.08)
    sc.bx(L,.95*sq,D,m@T(0,hy+dy+.12,0),col,.14); sc.bx(L+.06,.2,D+.06,m@T(0,hy+dy+.12+.42*sq,0),belt,.05)
    if dots: [sc.sp(.13,.13,.05,m@T(-L*.4+L*.8*i/5,hy+dy+(.22 if i%2 else -.12),D/2+.01),"FFFFFF") for i in range(6)]
    if br and q>.9: [sc.bx(.28,.12,D+.1,m@T(x,hy+br,0),belt,.03) or [sc.bx(.28,br-.4,.1,m@T(x,hy+.5+(br-.4)/2,z*(D/2+.03)),belt,.02) for z in(-1,1)] for x in(-L*.28,L*.28)]
def horse(sc,m,t,ph=0.,q=0.,col="DC2626",sh=0.,c="9A6231",mood="flat"):
    a=.5*sin(ph) if ph else 0.; sc.bx(3.6,1.8,1.5,m@T(0,3.2,0),c,.25); [sc.bx(.46,2.4,.46,m@T(x,2.5,z)@RZ(s*a)@T(0,-1.2,0),"7A4A24",.06) or sc.bx(.56,.35,.56,m@T(x,2.5,z)@RZ(s*a)@T(0,-2.32,0),"2B1B14",.06) for x,z,s in((-1.4,.45,1),(-1.4,-.45,-1),(1.4,.45,-1),(1.4,-.45,1))]
    n=m@T(1.8,4.3,0)@RZ(-.42+.07*sin(t*5)+sh); sc.bx(1.0,2.4,.9,n,c,.14); h=n@T(.5,1.3,0)@RZ(.35); sc.bx(1.25,1.15,1.05,h,c,.2); sc.bx(1.15,.8,.9,h@T(1.0,-.2,0),"D9A878",.2); [sc.sp(.08,.1,.06,h@T(1.45,-.1,z),"3A2418") for z in(-.42,.42)]
    [sc.bx(.28,.42,.22,n@T(-.55,-.9+.42*i,0),"3A2418",.05) for i in range(6)]; sc.bx(.5,.55,.5,h@T(-.2,.65,0),"3A2418",.12); [sc.bx(.26,.55,.2,h@T(-.35,.8,z),c,.06) for z in(-.38,.38)]
    e=.3 if mood=="shock" else .22; [(sc.sp(e,e*1.15,.1,h@T(.28,.2,z*.52),"FFFFFF"),sc.sp(.12,.15,.08,h@T(.33,.2,z*.6),"0B0B10"),sc.bx(.5,.1,.08,h@T(.28,.55,z*.55)@RZ(.3 if mood=="flat" else -.1),"3A2418",.02)) for z in(-1,1)]
    tl=m@T(-1.85,3.7,0)@RZ(-.45+.35*sin(t*7)); sc.bx(.38,2.1,.38,tl@T(0,-.95,0),"3A2418",.1); pants(sc,m,3.75,1.66,(-1.4,1.4),(-.45,.45),2.62,2.0,.74,col,q,a,br=1.55)
def cow(sc,m,t,q=0.,col="2563EB",ph=0.):
    sc.bx(3.4,1.9,1.7,m@T(0,2.2,0),"FFFFFF",.35); [sc.sp(a_,b_,.12,m@T(x,y,.84),"14161F") for a_,b_,x,y in((.6,.45,-.2,2.65),(.35,.3,1.2,2.8))]; [sc.bx(.42,1.4,.42,m@T(x,1.4,z)@RZ(.4*sin(ph+x+z*2)*(ph!=0))@T(0,-.7,0),"FFFFFF",.08) for x in(-1.2,1.2) for z in(-.5,.5)]; h=m@T(-1.9,3.3,.5)@RY(.3)@RZ(.06*sin(t*5))
    sc.bx(1.4,1.5,1.3,h,"FFFFFF",.3); sc.bx(1.3,.75,.8,h@T(0,-.6,.5),"F4A6B7",.25); [sc.sp(.1,.13,.06,h@T(z*.28,-.5,.92),"8A3B52") for z in(-1,1)]; [(sc.sp(.2,.24,.12,h@T(z*.38,.2,.62),"FFFFFF"),sc.sp(.12,.15,.1,h@T(z*.38,.2,.7),"0B0B10"),sc.cy(.13,.6,h@T(z*.55,.95,0)@RZ(-z*.4),"E8DCC0",.3,n=10),sc.bx(.7,.35,.2,h@T(z*.95,.45,0)@RZ(-z*.3),"14161F",.1)) for z in(-1,1)]
    pants(sc,m,3.5,1.9,(-1.2,1.2),(-.5,.5),1.5,1.05,.68,col,q)
def pup2(sc,m,t,s=1.,q=0.,col="F5B700",belt="DC2626"): pup(sc,m,t,s); pants(sc,m@S(s),1.9,1.14,(-.7,.7),(-.3,.3),.85,.62,.46,col,q,belt=belt)
def cat(sc,m,t,s=1.,q=0.,col="EC4899",c="6B7280"):
    m=m@S(s); sc.bx(1.7,.85,.8,m@T(0,1.05,0),c,.25); [sc.bx(.24,.75,.24,m@T(x,.37,z),c,.08) for x in(-.6,.6) for z in(-.25,.25)]; h=m@T(.95,1.85,.1)@RY(-.7); sc.bx(1.05,.95,.9,h,c,.25); [sc.cy(.22,.5,h@T(z*.32,.62,0),c,.1,n=8) for z in(-1,1)]; [(sc.sp(.17,.2,.08,h@T(z*.25,.1,.44),"BEF264"),sc.sp(.06,.16,.06,h@T(z*.25,.1,.5),"0B0B10")) for z in(-1,1)]; sc.sp(.08,.06,.06,h@T(0,-.12,.48),"F472B6"); [sc.bx(.6,.03,.03,h@T(z*.5,-.15+.1*i,.46)@RZ(z*.12*i),"FFFFFF",0) for z in(-1,1) for i in range(2)]
    [sc.sp(.13,.13,.13,m@T(-.9-.12*i+.0,1.2+.25*i,.12*sin(t*5+i*.6)),c) for i in range(6)]; pants(sc,m,1.6,.94,(-.6,.6),(-.25,.25),.85,.55,.38,col,q,belt="FFFFFF")
def field(sc,X,w_=44):
    [stage.tree(sc,X-16+8*i,-12-2*(i%2),1.25,i) for i in range(6)]; sc.bx(7.4,7,6,T(X-9,3.5,-16),"B3261E",.05); sc.bx(5.4,5.4,5.9,T(X-9,7,-16)@RZ(pi/4),"B3261E",.03); [sc.bx(6.3,.5,6.8,T(X-9+q*2.3,9.0,-16)@RZ(-q*.785),"F4F4F5",.04) for q in(-1,1)]; sc.bx(2.8,3.6,.15,T(X-9,1.9,-12.9),"F4F4F5",.03); sc.bx(2.3,3.1,.2,T(X-9,1.8,-12.85),"8C1D18",.03)
    [sc.bx(.35,2.2,.35,T(X-w_/2+3.2*i,1.1,-6.5),"A9713F",.05) for i in range(int(w_/3.2)+1)]; [sc.bx(w_,.3,.18,T(X,y,-6.3),"C08A50",.03) for y in(.9,1.7)]; [sc.bx(.12,.35,.12,T(X-w_/2+w_*H(i),.15,-5+9*H(i+4)),"3F9E46",0) for i in range(40)]
def boss(sc,m,kind="flat",pose=None): h=k.person(sc,m,"27344F",kind,0,pose,hair="14161F",legs="1B2438"); q=h@T(0,-.66,0); sc.bx(.62,1.1,.08,q@T(0,-.55,.5),"FFFFFF",.02); sc.bx(.22,.95,.1,q@T(0,-.6,.54),"DC2626",.03); [sc.bx(.5,.38,.08,h@T(z*.31,.18,.69),"14161F",.1) or sc.bx(.36,.25,.1,h@T(z*.31,.18,.7),"E5F2FF",.08) or sc.sp(.08,.1,.05,h@T(z*.31,.18,.76),"0B0B10") for z in(-1,1)]; sc.bx(.16,.07,.08,h@T(0,.2,.7),"14161F",.02); return h
def wA(sc,t):
    X=A+4; field(sc,X+4,62)
    if t<b("c")+.4:
        q=.12+.88*E_(t,.35,tro+.25); q=q if t>tro+.25 else q*(.93+.07*sin(t*22)); sh=.08*sin(t*13)*(t<tro+.3)
        horse(sc,T(A+1.1,.06*abs(sin(t*12))*(t<tro+.3),-1.2)@RZ(.03*sin(t*11)*(t<tro+.3)),t,0,q,"DC2626",sh,mood="shock" if t<b("b")-.3 else "flat")
        g=t>tro+.3; dave(sc,T(A-2.5,0,.9)@RY(.95 if not g else .3),"happy" if g else "angry",dict(la=(1.0+1.0*q+.15*sin(t*22),.0,.3),ra=(1.0+1.0*q+.15*sin(t*22+1),.0,.3),lean=.25) if not g else dict(la=(.5,.1,1.),ra=(2.7+.15*sin(t*9),.15,.1)))
        cow(sc,T(A+11,0,-1),t,E_(t,cw-.25,cw+.1)); pup2(sc,T(A+19.3,0,0),t,1.25,E_(t,dg-.2,dg+.12)); cat(sc,T(A+26.3,0,0),t,1.3,E_(t,ct-.3,ct))
        for t0,x,y in((cw+.05,A+11,3),(dg+.05,A+19.5,1.8),(ct-.02,A+26.4,1.8),(tro+.2,A+1,3)): puff(sc,t,t0,(x,y,1.5),12,["FFFFFF","FFD23F"],5,.6,.3)
    else:
        q=1-E_(t,hr3+.1,stl); horse(sc,T(A+.9,0,-1.2),t,0,max(.12,q),"DC2626",0,mood="flat"); v=t>stl-.1; dave(sc,T(A-2.4,0,1.1)@RY(.5),"smirk" if not v else "shock",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not v else UP); pb_(sc,t,stl-.05,A+.4,8.6,-1.5,("STILL NAKED",),"DC2626",7.0,1.8); cat(sc,T(A+3.9,0,1.6)@RY(pi*.9),t,.9)
def wN(sc,t):
    X=N_; field(sc,X); u=(t-b("c"))
    horse(sc,T(X-7.5+3.0*u,0,-2.6),t,t*8,0); cow(sc,T(X+8.6-2.0*u,0,-.4),t,0,ph=t*8); pup2(sc,T(X+1.0+.7*u,0,2.0),t,.95); cat(sc,T(X+5.0-.3*u,0,2.8)@RY(pi*.8),t,.95)
    v=t>dis-.25; dave(sc,T(X-3.0,0,2.4)@RY(.4 if not v else .1),"shock" if not v else "sad",dict(la=(2.55,-.45,1.3),ra=(2.55,-.45,1.3)) if t>clo-.2 else UP); pb_(sc,t,W("c","with")-.05,X,9.6,-2,("NO CLOTHES ON!",),"C2410C",7.6,1.7,dis-.2); pb_(sc,t,dis-.15,X-1.6,8.8,0,("DISGUSTING!",),"DC2626",6.2,1.7)
def crowdb(sc,X,t,n=5,z=5.6,kind="happy",y=-1.4):   # backs of heads in front
    [civ(sc,i+1,T(X-4.6+9.2*i/(n-1),y+.1*abs(sin(t*7+i)),z)@RY(pi),kind,CHEER(t,i) if i%2 else None) for i in range(n)]
def wC(sc,t):
    X=Cl; room(sc,X,"14532D","6B4A2F",32,24); sc.bx(15,1.6,6,T(X,.8,-3.6),"8A5A33",.05); sc.bx(15.4,.25,6.3,T(X,1.65,-3.6),"A9713F",.04); [sc.bx(1.6,18,.6,T(X+q*7.4,9,-5),"B3261E",.15) for q in(-1,1)]; r=E_(t,b("e")-.35,b("e")+.05)
    m=T(X,11.0,-4.4); sc.bx(9.4,5.4,.3,m,"FFD23F",.08); plate(sc,m@T(0,1.25,.2),8.8,2.3,("A NUDE HORSE",) if t>nud-.35 else ("",),"1E3A8A","FFFFFF",.6); plate(sc,m@T(0,-1.25,.2),8.8,2.3,("IS A RUDE HORSE",) if t>rud-.45 else ("",),"1E3A8A","FFD23F",.6)
    if r<1: [sc.bx(4.8*(1-r)+.05,5.8,.3,m@T(q*(2.4+2.3*r),0,.55),"B3261E",.1) for q in(-1,1)]
    dave(sc,T(X-2.6,1.7,-1.6)@RY(.3),"happy",dict(la=(.5,.1,1.),ra=(2.5+.12*sin(t*9),.25,.1))); horse(sc,T(X+2.2,1.7,-2.4)@S(.72),t,0,1,"7C3AED"); crowdb(sc,X,t); pb_(sc,t,clb-.15,X,8.0+1.6,-1,("THE CLUB",),"C2410C",6.0,1.7,slo-.1)
def wR(sc,t):
    X=Ru; room(sc,X,"6D28D9","C08A4E",30,22); z=1.8; sc.bx(8.6,1.0,1.8,T(X,1.6,z),"FFD23F",.05); [sc.bx(.08,.5 if i%2 else .75,.05,T(X-4+.667*i,1.75,z+.92),"14161F",0) for i in range(13)]; [plate(sc,T(X-4+1.333*i,1.3,z+.94),.5,.42,(str(i),),"FFD23F","14161F",.4,150) for i in range(7)]; sc.bx(9,1.1,3.2,T(X,.55,1.0),"8A5A33",.05)
    # very long sausage dog
    q=E_(t,sho-.15,sho+.12); m=T(X-.4,2.1,.2)@S(1.25); c="A85F2C"; sc.bx(5.0,.95,1.0,m@T(0,1.05,0),c,.3); [sc.bx(.36,.7,.36,m@T(x,.35,z*.3),c,.1) for x in(-2,2) for z in(-1,1)]; h=m@T(2.6,1.95,0)@RZ(.06*sin(t*6)); sc.bx(1.1,1.0,1.0,h,c,.25); sc.bx(.8,.42,.5,h@T(.75,-.2,0),"D9A878",.15); sc.sp(.15,.13,.17,h@T(1.15,-.08,0),"14161F"); [sc.sp(.14,.17,.1,h@T(.35,.2,z*.48),"0B0B10") for z in(-1,1)]; [sc.bx(.38,.95,.2,h@T(-.2,-.05,z*.6),"6B3A18",.1) for z in(-1,1)]; sc.bx(.2,.9,.2,m@T(-2.6,1.6,0)@RZ(.6)@RX(.6*sin(t*16)),c,.08)
    pants(sc,m,4.9,1.14,(-2,2),(-.3,.3),.85,.62,.5,"16A34A",q); puff(sc,t,sho,(X,3.6,2),14,"FFFFFF",6,.6,.3)
    v=t>six-.2; dave(sc,T(X-3.0,0,-2.6)@RY(.2),"flat" if not v else "smirk",dict(la=(.5,.1,1.9),ra=(2.2,.1,.3))); pb_(sc,t,rul-.15,X,9.6,-2,("THE RULE",),"1E3A8A",6.4,1.8,six-.2); pb_(sc,t,six-.15,X,8.9,-2,("OVER 6 INCHES?",),"DC2626",7.4,1.7,sho-.12); pb_(sc,t,sho-.08,X,8.9,-2,("SHORTS!",),"16A34A",6.4,1.9)
def tshape(sc,m,c="2563EB",s=1.): m=m@S(s); sc.bx(2.4,.7,.06,m@T(0,1.0,0),c,.02); [sc.bx(1.02,2.4,.06,m@T(q*.69,-.4,0)@RZ(q*.06),c,.02) for q in(-1,1)]; [sc.bx(.3,.05,.03,m@T(-1.0+.4*i,.75,.05),"FFFFFF",0) for i in range(6)]
def wS(sc,t):
    X=Sw; room(sc,X,"0E7490","8A6B45",28,22); sc.bx(9.4,.4,3,T(X,2.6,.6),"C08A4E",.05); [sc.bx(.4,2.5,2.4,T(X+q*4.2,1.25,.6),"8A5A33",.04) for q in(-1,1)]
    m=T(X+2.0,2.8,.6); sc.bx(3.4,.5,1.3,m@T(0,.25,0),"14161F",.1); sc.bx(.8,2.2,1.0,m@T(1.2,1.4,0),"14161F",.15); sc.bx(3.2,.8,.9,m@T(0,2.5,0),"14161F",.2,spec=1.2); sc.bx(.6,1.1,.7,m@T(-1.3,1.8,0),"14161F",.1); sc.cy(.05,.9,m@T(-1.3,.95+.2*abs(sin(t*22)),0),"E5E7EB",n=8); sc.cy(.6,.25,m@T(1.75,2.4,0)@RZ(pi/2)@RY(t*9),"FFC928",n=16); sc.cy(.2,.5,m@T(.6,3.1,0),"DC2626",n=12)
    sc.bx(2.8,.12,1.3,m@T(-1.6-.4*sin(t*2),.55,.1),"DC2626",.03)
    dave(sc,T(X-2.4,.6,-1.4)@RY(.35),"happy",dict(la=(1.35+.1*sin(t*20),.0,.3),ra=(1.35+.1*sin(t*20+1),-.1,.3))); g=t>mak-.15
    p=T(X,9.4,-3.4)@S(P(t,sew-.15)); 
    if t>sew-.3: sc.bx(8.6,4.6,.15,p,"FDF3D0",.03); [tshape(sc,p@T(-2.7+2.7*i,-.1,.15),("2563EB","DC2626","16A34A")[i],(1.15,.9,.62)[i]) for i in range(3)]; plate(sc,p@T(0,1.85,.12),6.6,.7,("HORSE    DOG    CAT",),"FDF3D0","14161F",.4)
    if g:
        for i in range(5): u=((t-mak)*1.0+i*.2)%1; i<(t-mak+.15)*8 and (sc.bx(1.7,1.1,.1,T(X-2+10*u,3.8+5*sin(pi*u*.8),2.6)@RZ(t*3+i),"FFFFFF",.03),tshape(sc,T(X-2+10*u,3.8+5*sin(pi*u*.8),2.7)@RZ(t*3+i),CC[i],.3))
    if t>pet-.4: pup2(sc,T(X-.8,2.8,1.5)@S(P(t,pet-.3)),t,.9,1,"EC4899","FFD23F")
def wT(sc,t):
    X=St; sc.bx(40,.1,9,T(X,.05,1.6),"B9BEC9",0); sc.bx(40,.1,5,T(X,.04,8.6),"464B57",0); [hs(sc,X-15+7.5*i,-9,i,7.5) for i in range(5)]; [sc.cy(.14,7,T(X+q*8,3.5,-3),"33404F",n=8) or sc.sp(.5,.5,.5,T(X+q*8,7.2,-3),"FFF6C9",emis=.6) for q in(-1,1)]
    q=E_(t,b("h")-.2,b("h")+.6); s_=E_(t,tic-.1,tic+.5); nan(sc,T(X+3.6-1.0*q,.1*abs(sin(t*9))*(q<1),0)@RY(-.7),"flat" if t<tic else "shock",walk(t*8,.6*(q<1)) if t<tic else UP); pup2(sc,T(X+2.6-1.4*q,.1,2.6)@RY(pi*.92),t,1.15); rod(sc,T(0,0,0),(X+2.0,3.9 if t>tic else 2.7,.8),(X+1.2,1.8,2.6),.1,"DC2626")
    dave(sc,T(X-3.2,0,.6)@RY(.7),"angry",dict(la=(.5,.1,1.9),ra=(1.1+.7*s_,-.1,.2)))
    if t>tic-.15: m=T(X-1.0,5.0+.0*s_,2.2)@RZ(.06*sin(t*7))@S(P(t,tic-.1)); sc.bx(2.7,2.0,.1,m,"FFF3B0",.03); plate(sc,m@T(0,.5,.07),2.4,.8,("TICKET",),"DC2626","FFFFFF",.5,120); [sc.bx(2.0-.5*i,.12,.04,m@T(-.1-.25*i,-.2-.35*i,.07),"9AA2B2",0) for i in range(2)]
    pb_(sc,t,b("h")+.2,X,10.6,-2,("THE CLUB PATROL",),"1E3A8A",8.0,1.7,tic-.1); pb_(sc,t,nak-.15,X+.6,8.6,-1,("NAKED DOG!",),"DC2626",7.0,1.8)
def flagus(sc,m,t): [sc.bx(3.2,.24,.06,m@T(1.6,.9-.24*i,.1*sin(t*5)),"DC2626" if i%2==0 else "FFFFFF",0) for i in range(8)]; sc.bx(1.4,.98,.1,m@T(.7,.55,.1*sin(t*5)),"1E3A8A",0)
def wW(sc,t):
    X=Wh; Z=-12; w="F4F4F2"; sc.bx(22,8,7,T(X,4,Z),"DDE0E4",.05); [sc.bx(1.5,2.2,.15,T(X+x,y,Z+3.55),"5F7FA8",.03) for x in(-9.4,-6.9,6.9,9.4) for y in(2.4,5.8)]; sc.bx(22.6,.6,7.5,T(X,8.2,Z),w,.05); sc.bx(10.5,1.0,4,T(X,8.6,Z+4),w,.05); [sc.cy(.5,7.4,T(X-4.4+2.2*i,4.4,Z+5.4),"FFFFFF",.92) for i in range(5)]; sc.bx(10.8,.7,5,T(X,.35,Z+4),w,.04)
    [sc.bx(10-1.7*i,.5,3.6,T(X,9.3+.46*i,Z+4),w,.03) for i in range(6)]; sc.bx(2.2,3.8,.2,T(X,2.6,Z+3.6),"6B4A2F",.03); sc.cy(.1,4.4,T(X,14,Z),"9AA2B2",n=8); flagus(sc,T(X,15.2,Z),t)
    [sc.cy(.09,3.0,T(X-12+.8*i,1.5,-3.6),"14161F",n=6) for i in range(31)]; [sc.bx(24.6,.14,.14,T(X,y,-3.6),"14161F",.02) for y in(.6,2.6)]; [sc.sp(1.7,1.7,1.7,T(X+q*11,1.4,-6),"2F8F46",spec=0) for q in(-1,1)]
    v=t>b("v")-.4; j=b("j")-.3<t<b("v")-.4; n=t>nop-.12 and not v; y=.18*abs(sin(t*6))
    hx=X-2.6; dave(sc,T(hx,y,1.4)@RY(.15),"angry" if not(v or j) else "happy" if v else "smirk",dict(la=(.6,.1,1.0),ra=(2.75,.1,.1)) if not v else dict(la=(2.7,.3+.2*sin(t*10),.1),ra=(2.75,.1,.1))); px=hx+1.65; sc.cy(.09,3.6,T(px,5.6+y,1.9),"8A5A33",n=8); m=T(px+.2,8.0+y,2.0)@RZ(.05*sin(t*6)); sc.bx(4.6,2.6,.16,m,"FFFFFF",.05); plate(sc,m@T(0,0,.1),4.3,2.3,("HORSES","NEED","TROUSERS"),"FFD23F","14161F",.3,110)
    if not j: horse(sc,T(X+4.9,0,-.9)@S(.95),t,0,1 if v else 0,"2563EB",c="B9BEC9",mood="flat"); pb_(sc,t,b("i2")-.0,X+5.7,8.0,-1.6,("NAKED!",),"DC2626",4.6,1.6,b("j")-.3)
    else:
        [civ(sc,i+2,T(X+1.6+2.1*i,.0,.2+.8*(i%2))@RY(-.6),"happy" if t>evb-.1 else "shock",dict(la=(.7,.4,1.2),ra=(2.35,-.05+.2*sin(t*12+i),1.6))) for i in range(2)]; civ(sc,5,T(X-6.0,0,.4)@RY(.7),"shock",dict(la=(2.35,-.05+.2*sin(t*12),1.6),ra=(.5,.2,1.)))
        pb_(sc,t,plo-.25,X-1.4,11.3,-1.5,("LOST THE PLOT?",),"8B45E0",7.6,1.7,nop-.1); pb_(sc,t,nop-.08,X-1.4,11.1,-1.0,("NOPE.",),"DC2626",6.0,2.0)
    pb_(sc,t,whi-.1,X,16.4,-1,("THE WHITE HOUSE",),"1E3A8A",9.0,2.0,W("i","with")-.1)
    if v: pb_(sc,t,rl_-.15,X,15.6,-1,("REAL STORY",),"16A34A",8.6,2.0,ame-.1); pb_(sc,t,ame-.08,X,13.6,-1,("AMERICA, 1959",),"C2410C",8.4,1.9)
def tcam(sc,m,t): [rod(sc,m@RY(a),(0,3.2,0),(0,0,1.3),.16,"14161F") for a in(.5,2.6,4.7)]; sc.bx(1.0,1.2,1.7,m@T(0,3.8,0),"33404F",.12); sc.cy(.45,.8,m@T(0,3.8,1.1)@RX(pi/2),"14161F",n=18); sc.cy(.34,.84,m@T(0,3.8,1.12)@RX(pi/2),"7AB8E8",n=18,spec=2); sc.sp(.2,.2,.2,m@T(0,4.6,.5),"FF2D2D",emis=2.5*(int(t*4)%2)+.2)
def wV(sc,t):
    X=Tv; s2=b("s")-.4<t<b("t")+.4; u_=t>b("u")-.4; room(sc,X,"1E40AF" if not s2 else "9F1239","2B2F38",32,24); [sc.bx(.25,20,.3,T(X-12+3*i,10,-7.0),"60A5FA" if not s2 else "FB7185",.03,emis=.4) for i in range(9)]; sc.bx(8.4,2.7,2,T(X,1.35,.4),"DC2626" if not s2 else "1E3A8A",.12); sc.bx(8.8,.3,2.4,T(X,2.8,.4),"FFFFFF",.05)
    g=u_ and t>cmd-.12; h=boss(sc,T(X+(0 if not s2 else 1.4),1.35+(.3*abs(sin(t*9)) if g else 0),-1.7),"flat" if not g else "happy",dict(la=(.9,-.1,1.2),ra=(.9+.4*abs(sin(t*5)),-.1,1.2)) if not g else CHEER(t))
    if g: sc.sp(.27,.27,.27,h@T(0,-.08,.78),"EF2B2B",spec=1.5); conf(sc,t,cmd-.1,X,0,34)
    if s2: civ(sc,4,T(X-1.9,1.35,-1.7)@RY(.4),"flat",dict(la=(.9,-.1,1.2),ra=(1.5+.2*sin(t*8),.0,.6))); pb_(sc,t,wkd-.1,X,10.6,-3,("IT WORKED!",),"16A34A",7.6,1.9,big-.2); pb_(sc,t,big-.15,X,10.8,-3,("BIGGEST NEWS",),"C2410C",8.4,1.9)
    elif not u_: pb_(sc,t,W("k","national")-.15,X,12.4,-3,("NATIONAL TELLY",),"C2410C",8.6,1.9,dea-.35); pb_(sc,t,dea-.1,X,8.9,-3,("DEADLY SERIOUS",),"14161F",6.6,1.5); plate(sc,T(X,.95,1.45),5.2,1.1,("CLUB BOSS",),"FFFFFF","14161F",.5)
    else: plate(sc,T(X,.95,1.45),5.2,1.1,("CLUB BOSS",),"FFFFFF","14161F",.5); pb_(sc,t,cmd-.1,X,9.0,-3,("A COMEDIAN!",),"DC2626",6.6,1.6)
    if not (dea-.5<t<b("l")) and not u_: [tcam(sc,T(X+q*4.6,0,5.0)@RY(pi-q*.5),t) for q in(-1,1)]
def wM(sc,t):
    X=Me; sc.bx(40,20,.5,T(X,10,-17),"7C3AED",0)
    for r in range(5):
        sc.bx(30,1.5,2.6,T(X,.75+1.5*r-.7,-1.6-2.6*r),"94A3B8" if r%2 else "CBD5E1",.03); [ (sc.bx(1.35,1.5,.9,T(x,1.7+1.5*r+.22*abs(sin(t*8+i*1.7+r)),-1.6-2.6*r),CC[(i+r*2)%5],.1),sc.bx(1.1,1.1,1.1,T(x,3.0+1.5*r+.22*abs(sin(t*8+i*1.7+r)),-1.6-2.6*r),k.SK[(i*3+r)%5],.14),sc.panel(.95,1.0,T(x,3.0+1.5*r+.22*abs(sin(t*8+i*1.7+r)),-1.03-2.6*r),k.face("happy",k.SK[(i*3+r)%5])),sc.bx(1.2,.4,1.2,T(x,3.55+1.5*r+.22*abs(sin(t*8+i*1.7+r)),-1.6-2.6*r),HAIR[(i+r)%5],.1)) for i in range(11) for x in(X-9+1.8*i,)]
    v=int(50000*E_(t,b("l")-.1,mem)); m=T(X,13.6,-4); sc.bx(8.8,2.7,.4,m,"14161F",.12); plate(sc,m@T(0,0,.25),8.2,2.2,("{:,}".format(v),),"14161F","FFD23F",.9); pb_(sc,t,mem-.1,X,11.2,-3.4,("MEMBERS",),"16A34A",5.8,1.3); horse(sc,T(X+1.4,0,2.6)@S(.7),t,0,1,"DC2626"); dave(sc,T(X-2.6,0,2.4),"happy",CHEER(t))
def wQ(sc,t):
    X=Ch; room(sc,X,"B45309","5B3A1E",30,22); v=t>b("n")-.1; o=t>b("o")-.15; q=E_(t,b("m")-.1,b("m")+.6); p=E_(t,won-.1,won+.35); x=X+4.6-2.2*q+.0*p
    k.person(sc,T(x+.5,.1*abs(sin(t*9))*(q<1),0)@RY(-.4),"BE185D","happy" if not v else "shock",0,dict(la=(1.7,.0,.2),ra=(1.7,.0,.2)) if not v else UP,hat="bun",hair="D1D5DB",legs="831843"); dave(sc,T(X-3.0,0,.2)@RY(.45 if not o else .1),"shock" if not v else "smirk",UP if t>f40 and not v else dict(la=(.5,.1,.8),ra=(.5,.1,.8)) if not v else dict(la=(1.7,.1,.1),ra=(1.7,-.1,.1)) if not o else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
    m=T(X+1.4-1.6*q+2.2*p*(1),3.55-.2*p,2.8)@RZ(-.05+.2*p)@S(.76); g=1.; sc.bx(5.0,2.4,.12,m,"D1FAE5",.03); plate(sc,m@T(-.0,.1,.08),4.4,1.3,("$40,000",),"D1FAE5","166534",.5); sc.bx(1.8,.06,.03,m@T(1.2,-.85,.08),"14161F",0); sc.bx(1.6,.14,.03,m@T(-1.4,.92,.08),"6B7280",0)
    pb_(sc,t,f40-.15,X,10.0,-3,("$40,000!",),"16A34A",7.4,2.0,won-.15); pb_(sc,t,won-.12,X,9.6,-3,("NO THANKS",),"DC2626",7.0,1.9,b("o")-.1); bub(sc,t,hng-.05,X-.6,11.2,-1,("HANG ON...",),"8B45E0",6.4,1.9,wsn-.35); pb_(sc,t,wsn-.2,X,10.6,-3,("WHO SAYS NO?!",),"DC2626",8.0,2.0)
    if o: [bills(sc,T(X-4.5+9*H(i),13-((t*4+13*H(i+2))%13),-3+2*H(i+5))@RY(t*3+i)@RX(t*2+i)) for i in range(12)]
def wJ(sc,t):
    X=Jo; room(sc,X,"312E81","6B3E1F",32,24); sc.bx(16,1.2,7,T(X,.6,-2.6),"A9713F",.05); r=E_(t,jok-.45,jok); g=t>jok-.1
    stage_=[letters(sc,"JOKE",T(X,7.4,-4.4),.36,.55,.9,t,jok-.42,"FFD23F")] if t>jok-.45 else 0
    [sc.sp(.3,.3,.3,T(X-5.2+10.4*i/9,13.4 if j else 6.4,-4.6),"FFF3B0" if (i+int(t*6))%2 else "F59E0B",emis=2. if (i+int(t*6))%2 else .4) for i in range(10) for j in range(2)] if g else 0
    if r<1: [sc.bx(5.6*(1-r)+.4,14,.5,T(X+q*(2.8+3.4*r),7.6,-2.6),"B3261E",.15) for q in(-1,1)]; [sc.bx(.3,14,.6,T(X+q*(.7+1.3*j)*(1-r*.0)+q*3.2*r,7.6,-2.55),"8C1D18",.1) for q in(-1,1) for j in range(4)] if r<.05 else 0
    dave(sc,T(X-2.8,1.2,.2)@RY(.25),"smirk" if not g else "happy",dict(la=(.5,.1,1.),ra=(1.6,.6,.2)) if not g else CHEER(t)); horse(sc,T(X+2.0,1.2,-.6)@S(.75),t,0,1,"DC2626") if g else 0; conf(sc,t,jok,X,-1,44)
def grump(sc,m,kind="angry",pose=None): h=k.person(sc,m,"57534E",kind,3,pose,hair="C9CDD4",legs="292524"); sc.bx(1.2,.3,.2,h@T(0,-.28,.68),"C9CDD4",.06); return h
def wB(sc,t):
    X=Bn; room(sc,X,"9A3412","4B3A2A",26,22); sc.bx(9,2.4,2.2,T(X,1.2,1.2),"6B3E1F",.06); sc.bx(9.4,.3,2.6,T(X,2.5,1.2),"8A5A33",.05); hit=abs(sin(t*6.5)); grump(sc,T(X,1.0,-1.0),"angry",dict(la=(.8,.1,1.2),ra=(1.1+1.0*hit,-.05,.4),iry=lambda q:(sc.cy(.13,.8,q@T(0,-.2,.2),"8A5A33",n=8),sc.bx(.9,.4,.7,q@T(0,-.7,.2),"DC2626",.06))))
    for i in range(3):
        if t>bks-.35+.13*i: sc.bx(1.9,.5,1.5,T(X-3.0,2.9+.52*i,1.4)@RY(.2*sin(i*3)),("2563EB","16A34A","8B45E0")[i],.05); plate(sc,T(X-3.0,2.9+.52*i,2.2)@RY(.2*sin(i*3)),1.5,.36,("BANNED",),"DC2626","FFFFFF",.6,140)
    if t>sng-.25: m=T(X+3.0,4.2,1.4)@S(P(t,sng-.2)); sc.cy(1.35,.12,m@RX(pi/2),"14161F",n=30,spec=1.4); sc.cy(.48,.16,m@RX(pi/2),"FFD23F",n=20); plate(sc,m@T(0,0,.15)@RZ(.3),2.5,.6,("BANNED",),"DC2626","FFFFFF",.6,120)
    pb_(sc,t,ban-.1,X,9.8,-2,("BAN IT!",),"DC2626",6.4,1.9,rd2-.2); pb_(sc,t,rd2-.12,X,9.8,-2,("TOO RUDE!",),"8B45E0",6.8,1.9)
def wI(sc,t):
    X=Bn+18; room(sc,X+3.4,"0F766E","6B4A2F",16.6,22); a=t>act-.2; m=T(X+1.2,8.4,-4); sc.bx(6.8,5.4,.25,m,"8A5A33",.06); sc.bx(6.3,4.9,.1,m@T(0,0,.12),"F8FAFC",.02); plate(sc,m@T(0,1.7,.2),5.8,1.0,("SILLIEST BAN",),"F8FAFC","DC2626",.5)
    horse(sc,m@T(-.3,-2.1,.7)@S(.55),t,0,0) if t>sil-.1 else 0
    if t>sil+.3: q=P(t,sil+.3); [sc.bx(3.6*q+.05,.3,.1,m@T(0,-.4,1.3)@RZ(z),"DC2626",.03) for z in(.6,-.6)]
    dave(sc,T(X-2.3,0,.6)@RY(.3 if not a else .0),"happy" if not a else "flat",dict(la=(.5,.1,1.),ra=(2.3+.15*sin(t*8),.0,.2)) if not a else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); t<act-.2 and bulb(sc,T(X-2.3,6.3,.6),1,.5*P(t,b("r")-.0)); 
    if a: pb_(sc,t,act-.1,X,12.0,-2.5,("STRAIGHT FACE",),"1E3A8A",6.8,1.5)
def wK(sc,t):
    X=Cr; room(sc,X,"1F2937","111827",32,24); f=t>loo-.15; g=t>b("t2")-.15
    for i in range(3):
        for j in range(2):
            m=T(X-3.5+3.5*i,11.4-3.0*j,-5.4); sc.bx(3.2,2.7,.4,m,"0B0F1E",.1); sc.bx(2.9,2.4,.1,m@T(0,0,.2),"2563EB",.03,emis=.4); h=m@T(0,-.1+.05*abs(sin(t*9+i)),.4); sc.bx(1.1,1.1,.4,h,k.SK[0],.12); sc.panel(.95,1.0,h@T(0,0,.22),k.face("flat",k.SK[0])); sc.bx(1.2,.35,.5,h@T(0,.55,0),"14161F",.1); sc.bx(1.6,.5,.35,m@T(0,-.95,.35),"27344F",.05); [sc.bx(.38,.26,.06,h@T(z*.24,.17,.26),"14161F",.06) or sc.bx(.26,.16,.07,h@T(z*.24,.17,.28),"E5F2FF",.05) for z in(-1,1)]
    sc.bx(10,2.2,1.8,T(X,1.1,2.4),"374151",.08); sc.bx(10.2,.2,2.0,T(X,2.3,2.4)@RX(.15),"4B5563",.04); [sc.bx(.35,.16,.35,T(X-4.4+.8*i,2.5,2.6+.0*i),CC[i%5],.04,emis=1. if (i+int(t*6))%3==0 else .2) for i in range(12)]
    [civ(sc,(3,4)[i],T(X+q*3.4,.8,.4)@RY(0 if not f else pi*.0),"flat" if not g else "shock",dict(la=(1.0+.2*sin(t*12+i),.0,.6),ra=(1.0+.2*sin(t*12+i+1),.0,.6)),nod=.25 if not g else 0) for i,q in enumerate((-1,1))]
    civ(sc,1,T(X,.8+(.25*abs(sin(t*12)) if g else 0),.4)@RY(0 if not f or g else 2.6),"flat" if not g else "shock",dict(la=(1.0,.0,.6),ra=(1.0,.0,.6)) if not f else dict(la=(.5,.1,1.),ra=(2.75,.15,.1)),nod=.3 if t<loo-.15 else 0.)
    pb_(sc,t,whl-.1,X,14.2,-3,("LIVE TELLY",),"DC2626",7.6,1.7,smb-.1); bub(sc,t,hg2-.1,X,8.9,1.0,("HANG ON...",),"8B45E0",6.0,1.7,kno-.15); bub(sc,t,kno-.12,X,9.1,1.0,("I KNOW","THAT BLOKE!"),"DC2626",6.4,2.7)
def wL(sc,t):
    X=Ca; room(sc,X,"C2410C","6B4A2F",30,22); y=1959+min(3,int(max(0,(t-b("w")+.15))/.24)); c=t>cau-.15; m=T(X,8.6,-3); sc.bx(7.6,6.4,.4,m,"FFFFFF",.1); sc.bx(7.6,1.7,.5,m@T(0,2.4,.02),"DC2626",.08); [sc.cy(.16,.9,m@T(q*2.4,3.4,.1),"33404F",n=10) for q in(-1,1)]; plate(sc,m@T(0,-.8,.24),6.8,3.6,(str(y),),"FFFFFF","14161F",.5); u=((t-b("w")+.15)%.24)/.24
    if 0<t-b("w")+.15<.96: sc.bx(6.8,3.6,.05,m@T(3*u,-.8-5*u,1.0+u)@RZ(-1.2*u),"F3F4F6",.02)
    pb_(sc,t,thr-.1,X,8.6+3.9,-2.4,("3 YEARS",),"1E3A8A",6.0,1.6)
    if c: q=P(t,cau-.1); sc.cy(3.2,.04,T(X,.32,1.6),"FFF6C9",n=30,emis=.8)
    dave(sc,T(X-(1.9 if not c else 0),0,1.6),"smirk" if not c else "shock",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not c else UP); pb_(sc,t,cau-.08,X,10.9,-2.2,("BUSTED!",),"DC2626",6.4,1.9)
WL=[(A,-8,37),(N_,-22,22),(Cl,-16,16),(Ru,-15,15),(Sw,-14,14),(St,-20,20),(Wh,-13,13),(Tv,-16,16),(Me,-20,20),(Ch,-15,15),(Jo,-16,16),(Bn,-13,23),(Cr,-16,16),(Ca,-15,15)]
def fill(sc,cx,t):
    for (a,_,wa),(c,wc,_) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c+wc
        if hi-lo<3 or cx<lo-18 or cx>hi+18: continue
        L=hi-lo; n=max(1,round(L/7.5)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]; [stage.tree(sc,lo+L*i/n,-4,1.0,i) for i in range(1,n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,400,L=1300,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in((A,wA,40),(N_,wN,24),(Cl,wC,18),(Ru,wR,18),(Sw,wS,18),(St,wT,22),(Wh,wW,18),(Tv,wV,18),(Me,wM,22),(Ch,wQ,18),(Jo,wJ,18),(Bn,wB,16),(Bn+18,wI,8),(Cr,wK,18),(Ca,wL,18)):
        if abs(x-cx)<12+r: f(sc,t)
    sh=(0,0,0)
    for q in(dis,rud,nop,wsn,jok,cmd,cau): sh=add(sh,shake(t,q,.22,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("squeak",.1),("squeak",.35),("squeak",.6),("up",tro-.2),("ding",tro+.25),("pop",cw),("pop",dg),("pop",ct),("sad",clo),("boom",dis),("pop",clb),("cheer",clb+.1),("whoosh",slo),("boom",nud),("boom",rud),("cheer",rud+.2),("ding",rul),("down",six-.1),("pop",sho),("ding",sho+.1),("machine",b("g")),("pop",sew),("pops",mak),("squeak",pet),("steps",b("h")),("flip",tic-.1),("boom",nak),("ding",whi),("steps",W("i","with")),("pop",sgn),("sad",prs),("boom",nk2),("pop",plo),("crowd",evb),("boom",nop),("bell",W("k","national")-.2),("boom",dea),("up",b("l")),("cheer",mem),("ding",wom),("coins",f40),("boom",won),("squeak",hng),("boom",wsn),("coins",f42),("machine",b("p")-.1),("crash",jok),("cheer",jok+.1),("boom",ban),("boom",bks),("boom",sng),("sad",rd2),("ding",b("r")+.1),("pop",sil),("down",act),("ding",wkd),("cheer",wkd+.1),("boom",big),("bell",whl),("click",smb),("pop",loo),("pop",hg2),("boom",kno),("crash",cmd),("cheer",cmd+.1),("ding",rl_),("pop",ame),("ding",n59),("flip",b("w")-.1),("click",b("w")+.3),("click",b("w")+.55),("ding",thr),("boom",cau),("bell",cau+.1),("pop",hr3),("down",hr3+.1),("boom",stl),("cheer",stl+.3)]+[("whoosh",b(x)-.2) for x in("c","d","f","g","h","i","j","k","l","m","o","p","q","r","s","t","u","v","w","x")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
