import sys
from kx import *
b=lambda key:st(key); END=stage.TOTAL
egg=W("a","egg"); fot=W("a","foot"); ph1=W("a","photo"); shv=W("b","shaving"); plt=W("b","plate"); ph2=W("b","photo"); onl=W("c","online"); dlc=W("c","delicious"); isf=W("d","foot"); phn=W("e","phone"); tbl=W("e","table"); shd=W("f","shed"); fak=W("g","fake"); ten=W("g","ten"); whl=W("h","whole"); nf=W("i","food"); nc=W("i","chef"); na=W("i","address"); hpy=W("j","happy")
f1,f2,f3=[W("k","five",i) for i in range(3)]; btm=W("l","bottom"); e18=W("l","eighteen"); him=W("l","him"); n156=W("m","one"); rng=W("n","ringing"); shd2=W("n","shed"); gf=W("u","girlfriend"); no1=W("o","one",1); bst=W("o","best"); nex=W("p","exist"); opn=W("q","opens"); one_=W("q","one"); pnd=W("r","one"); mic=W("r","microwave"); srv=W("r","serves"); bln=W("v","blindfolds"); sh3=W("v","shed"); lon=W("s","london"); cb=W("t","come")
A,N,G,L,R,F=0.,34.,68.,104.,140.,176.   # studio, online wall, shed garden, list tower, night restaurant, end
K_=[(0,)+C(-.6,6.2,10.4,-.6,4.6,.5),(fot,)+C(-.4,6.4,11.4,-.4,4.8,.5),(ph1-.1,)+C(0,7.8,18.4,0,7.0),(b("b")-.25,)+C(0,7.8,17.8,0,7.0),(shv,)+C(1.2,7.0,13.4,1.4,5.6,.5),(plt+.2,)+C(1.2,7.0,12.4,1.4,5.6,.5),(ph2,)+C(0,7.8,17.6,0,7.0),(b("c")-.24,)+C(0,7.8,17.2,0,7.0),(b("c")+.4,)+C(N,9,20.6,N,9.4),(dlc,)+C(N,9,18.8,N,9.6),(b("d")-.2,)+C(N,9,18.2,N,9.6),(isf,)+C(N-1.2,8.4,11.4,N-1.8,9.2,-4),(b("e")-.24,)+C(N-1.2,8.4,10.8,N-1.8,9.2,-4),(b("e")+.35,)+C(G,8,20.5,G,7.8),(phn+.3,)+C(G-1.0,7.6,15.6,G-1.0,7.4),(tbl,)+C(G-.4,8.0,18.,G-.2,8.4),(b("f")-.1,)+C(G-.4,8.0,17.4,G-.2,8.4),(shd,)+C(G+.6,8.2,22.6,G+.8,8.0),(b("g")-.24,)+C(G+.6,8.2,21.8,G+.8,8.0),
(b("g")+.4,)+C(A-34,8,20.4,A-34,7.8),(fak,)+C(A-34,8.4,18.4,A-34,9.0),(ten+.4,)+C(A-34,8.4,17.4,A-34,9.0),(b("h")-.2,)+C(A-34,8.4,17.0,A-34,9.0),(b("h")+.5,)+C(A-35,7.6,15.6,A-35,7.6),(whl,)+C(A-34.6,8.6,19.4,A-34.6,9.6),(b("i")-.24,)+C(A-34.6,8.6,18.6,A-34.6,9.6),(b("i")+.4,)+C(N,9,20.8,N,9.4),(na+.4,)+C(N,9,19.0,N,9.6),(b("j")+.3,)+C(N,9,18.4,N,9.8),(hpy,)+C(N,8.8,16.2,N,9.0),(b("k")-.24,)+C(N,8.8,15.8,N,9.0),(b("k")+.2,)+C(N,9,20.6,N,9.4),(f3+.5,)+C(N,9,19.4,N,9.6),(b("l")-.24,)+C(N,9,19.0,N,9.6),(b("l")+.35,)+C(L,7.4,20.,L,7.0),(e18+.4,)+C(L,19,30.,L,20.),(him-.25,)+C(L+.2,16,28,L,16.),(him+.15,)+C(L+.2,7.0,14.4,L,5.6),(b("m")-.2,)+C(L+.2,7.0,14.,L,5.6),(n156+.3,)+C(L+.2,17,20,L,16.6),(b("n")-.24,)+C(L+.2,17,19.2,L,16.6),
(b("n")+.45,)+C(G-.8,8,18.6,G-.8,8.0),(rng+.4,)+C(G-.6,8,17.2,G-.6,8.2),(shd2,)+C(G+.6,8.2,21.6,G+.8,8.0),(b("u")-.1,)+C(G+.6,8.2,21.0,G+.8,8.0),(gf,)+C(G-.4,8.4,17.8,G-.2,8.8),(b("o")-.24,)+C(G-.4,8.4,17.2,G-.2,8.8),(b("o")+.6,)+C(L,20,22,L,20),(no1,)+C(L,30.4,21.5,L,30.6),(bst+.6,)+C(L,30.4,20.,L,31.0),(b("p")-.2,)+C(L,30.4,19.6,L,31.0),(b("p")+.35,)+C(G+1.6,7.6,17.4,G+2.4,7.2),(nex+.3,)+C(G+1.8,7.4,15.6,G+2.6,7.0),(b("q")-.24,)+C(G+1.8,7.4,15.2,G+2.6,7.0),(opn+.2,)+C(R,8.6,22.4,R,8.6),(b("r")-.1,)+C(R,8.6,21.4,R,8.6),(pnd,)+C(R-4.4,7.8,16.6,R-4.4,7.6),(mic+.3,)+C(R-4.4,7.4,15.4,R-4.4,7.2),(srv,)+C(R,8.4,20.4,R,8.2),(b("v")-.2,)+C(R,8.4,20.0,R,8.2),(bln,)+C(R+1.4,7.6,16.6,R+1.8,7.4),(sh3,)+C(R+.4,8.6,22.6,R+.2,8.8),(b("s")-.2,)+C(R+.4,8.6,22.2,R+.2,8.8),(lon+.3,)+C(R,9.2,22.4,R,10.0),(b("t")-.24,)+C(R,9.2,22.0,R,10.0),(b("t")+.6,)+C(R+.6,8.0,18.8,R+.8,7.8),(cb+.2,)+C(R+.6,8.2,17.6,R+.8,8.4),(END,)+C(R+.4,8.2,16.4,R+.6,8.4)]
CAM=path(K_)
def fegg(sc,m,s=1.): m=m@S(s); sc.cy(1.15,.14,m@T(0,.08,0),"FFFFFF",n=22); sc.cy(.8,.16,m@T(.7,.08,.35),"FFFFFF",n=18); sc.sp(.52,.4,.52,m@T(.1,.22,0),"FFC21A",spec=1.4)
def foot(sc,m,s=1.,t=0): m=m@S(s); sc.bx(1.5,.95,2.9,m@T(0,.5,0),"F1C39B",.4); sc.cy(.62,2.2,m@T(0,1.5,-1.0),"F1C39B",n=18); [sc.sp(.3-.03*i,.3-.03*i,.38,m@T(-.55+.3*i,.62+(.12*sin(t*7+i)),1.55-.08*i),"F1C39B") for i in range(5)]; [sc.bx(.24,.05,.2,m@T(-.55+.3*i,.88+(.12*sin(t*7+i)),1.72-.08*i),"FFE4D0",.02) for i in range(5)]
def foam(sc,m,s=1.,q=1.): m=m@S(s); [sc.sp(.62*q,.5*q,.62*q,m@T(.55*math.cos(i*1.05)*(1-.25*(i//6)),.35+.48*(i//6),.55*sin(i*1.05)*(1-.25*(i//6))),"FFFFFF") for i in range(int(13*q)+1)]
def dish(sc,m,r=1.9): sc.cy(r,.16,m@T(0,.08,0),"FFFFFF",n=30,spec=.8); sc.cy(r*.72,.2,m@T(0,.09,0),"E5EDF6",n=30)
def photo(sc,m,kind,t,s=1.):  # framed "gourmet" picture
    m=m@S(s); sc.bx(5.0,5.0,.3,m,"FFFFFF",.08); sc.bx(4.5,3.7,.1,m@T(0,.4,.14),"3B1E2B" if kind=="foot" else "16423C",.03,emis=.1); mm=m@T(0,-.2,.55)@RX(.75)
    dish(sc,mm,1.75)
    if kind=="foot": foot(sc,mm@T(-.55,.1,-.1)@RY(1.2),.62); fegg(sc,mm@T(.75,.15,.35),.6)
    elif kind=="foam": foam(sc,mm@T(0,.15,0),.85); sc.cy(.3,.16,mm@T(.3,1.35,.2),"38BDF8",n=12); sc.sp(.2,.2,.2,mm@T(-.3,1.3,.3),"DC2626")
    else: sc.bx(1.2,.5,.8,mm@T(0,.35,0),"38BDF8",.1); [sc.sp(.16,.12,.16,mm@T(math.cos(i)*1.1,.22,sin(i)*1.1),"16A34A") for i in range(6)]
def table(sc,X,z=0,h=3.4,w_=9): sc.bx(w_,.35,4,T(X,h,z),"F3F4F6",.06); [sc.bx(.35,h,.35,T(X+q,h/2,z),"9AA2B2",.04) for q in(-w_/2+.4,w_/2-.4)]
def studio(sc,t):
    X=A; room(sc,X,"3E8E9E","B98A5A",24); sc.bx(11,9,.3,T(X,8.2,-6.0),"E58FB0",.05); [ (sc.cy(.1,7,T(X+q*6.4,3.5,-1),"3B3F4A",n=8),sc.bx(1.9,1.9,.6,T(X+q*6.4,8.4,-1)@RY(-q*.5),"FFFFFF",.1,emis=1.1)) for q in(-1,1)]
    table(sc,X,.4); m=T(X-1.4,3.58,.6)
    shot1=t<b("b")-.05; bb=b("b")-.05
    if shot1:
        dish(sc,T(X-.2,3.56,.6),2.3); foot(sc,T(X-1.1,3.68,.5)@RY(.35),1.0,t); q=min(1,max(0,(t-egg+.45)/.35)); q>0 and fegg(sc,T(X+.9,3.72+4.5*(1-q)**2,1.0),.95); puff(sc,t,egg-.1,(X+.9,4.2,1),8,"FFFFFF",4)
        px,py,pz=(X-1.9,1.35,-1.6); dave(sc,T(px,py,pz)@RY(.2),"smirk" if t<ph1 else "happy",dict(la=(2.0,.3,.7),ra=(1.9,.1,.9)))
        cam3(sc,T(X-1.7,6.7,.4)@RX(.75),t,max(0,1-abs(t-ph1-.1)/.14))
    else:
        dish(sc,T(X+1.4,3.56,.6),2.3); q=E_(t,shv-.1,plt+.1); foam(sc,T(X+1.4,3.7,.6),1.15,max(.02,q)); t>plt and (sc.cy(.42,.2,T(X+1.8,5.3,.9),"38BDF8",n=14),sc.sp(.28,.28,.28,T(X+1.0,5.2,1.0),"DC2626"))
        g=t<ph2-.25; dave(sc,T(X-1.4,0 if g else 0,-1.8 if g else -1.8),"smirk" if g else "happy",dict(la=(.4,.1,.5),ra=(1.9,-.3,.4)) if g else dict(la=(1.9,.3,.8),ra=(1.9,-.3,.8)))
        if g: cm=T(X+.3,7.0+.1*sin(t*30),0)@RZ(-1.0); sc.cy(.5,2.2,cm,"2B6BF3",n=18,spec=.8); sc.cy(.52,.6,cm@T(0,.1,0),"FFFFFF",n=18); sc.cy(.25,.4,cm@T(0,1.3,0),"FFFFFF",n=12); t>shv-.1 and t<plt+.15 and [sc.sp(.22,.22,.22,T(X+.9+.5*u,6.6-2.2*u,.3+.3*u),"FFFFFF") for i in range(6) for u in[(t*4+i/6)%1]]
        else: cam3(sc,T(X-1.4,5.2,.1)@RY(.5),t,max(0,1-abs(t-ph2-.1)/.14))
        if g: pb_(sc,t,shv,X+1.4,10.6,-5.4,("SHAVING FOAM",),"2B6BF3",7.0,1.9)
def wall(sc,t):   # website
    X=N; sc.bx(15,15.5,.8,T(X,9,-6.4),"14161F",.3); sc.bx(14.2,14.7,.1,T(X,9,-5.96),"5B6FA8",.05); mode=0 if t<b("e") else 1 if t<b("j")-.05 else 2 if t<b("k")-.05 else 3
    if mode==0:
        zoom=t>b("d")-.05; photo(sc,T(X-2.6,11.4,-5.4)@S(P(t,b("c")+.1)),"foot",t,.98); photo(sc,T(X+2.6,11.4,-5.4)@S(P(t,b("c")+.25)),"foam",t,.98); 
        for i,(ls,x,y) in enumerate((("YUM!",-2.8,7.4),("DELICIOUS!",1.6,6.2),("5 STARS",-1.8,4.6))): bub(sc,t,W("c","people")+.22*i,X+x,y,-4.6,(ls,),("16A34A","DC2626","F97316")[i],4.4+.5*(i==1),1.7,b("d")-.02)
        [ (sc.sp(.3,.3,.2,m@T(-.2,.16,0),"E5383B"),sc.sp(.3,.3,.2,m@T(.2,.16,0),"E5383B"),sc.bx(.42,.42,.24,m@T(0,-.05,0)@RZ(pi/4),"E5383B",.08)) for i in range(8) for q in[((t-onl)*.8+i/8)%1] for m in[T(X-5+10*H(i),4+10*q,-3.6)] if onl<t<b("d")-.05]
        if zoom: pb_(sc,t,isf,X-1.8,14.3,-4.4,("HIS ACTUAL FOOT",),"DC2626",6.6,1.9); sc.bx(2.0,.5,.3,T(X-5.0+.25*sin(t*14),11.0,-3.6),"DC2626",.05); sc.bx(.8,.8,.3,T(X-4.0+.25*sin(t*14),11.0,-3.6)@RZ(pi/4),"DC2626",.05)
    elif mode==1:
        plate(sc,T(X,14.6,-5.85),13,2.0,("THE SHED",),"16A34A","FFFFFF",.8)
        for (ls,t0,y,c) in((("FOOD",),nf,11.4,"F97316"),(("CHEF",),nc,8.4,"8B45E0"),(("ADDRESS",),na,5.4,"2B6BF3")):
            board(sc,T(X-1.2,y,-5.4)@S(P(t,b("i")+.2)),ls,c,8.4,2.4); g=B(t,t0-.05); g>.05 and [sc.bx(3.0,.6,.4,T(X+4.9,y,-5.0)@S(min(1.1,g))@RZ(a),"DC2626",.05) for a in(-.78,.78)]
    elif mode==2:
        plate(sc,T(X,14.4,-5.85),13,2.2,("MENU",),"14161F","FFD23F",.8)
        for i,(ls,c) in enumerate(((("LOVE",),"EC4899"),(("COMFORT",),"F97316"),(("HAPPY",),"16A34A"))): board(sc,T(X,11.9-2.7*i,-5.4)@S(P(t,b("j")+.1+.15*i)*(1.12 if i==2 and t>hpy-.1 else 1)),ls,c,9.0,2.2)
        if t>hpy-.15: 0; s_=P(t,hpy-.1); sc.sp(1.3*s_,1.3*s_,.5,T(X+3.6,6.6,-3.8),"FFD23F",emis=.3); [sc.sp(.17,.24,.1,T(X+3.6+q,6.95,-3.28),"14161F") for q in(-.42,.42)]; [sc.sp(.12,.12,.1,T(X+3.6+.62*math.cos(a),6.55+.62*sin(a),-3.3),"14161F") for a in np.linspace(-2.7,-.44,9)]
    else:
        plate(sc,T(X,14.6,-5.85),13,1.8,("REVIEWS",),"16A34A","FFFFFF",.8)
        for j,t0 in enumerate((f1,f2,f3)):
            if t>t0-.12: 
                y=11.4-3.1*j; board(sc,T(X,y,-5.5)@S(P(t,t0-.12)),(" ",),"1E3A8A",11.6,2.5); [star(sc,T(X-4.2+2.1*i,y,-5.0),.85*max(.02,min(1.2,B(t,t0-.05+.07*i)))) for i in range(5)]
        for i in range(3): civ(sc,i+1,T(X-3.6+3.6*i,0,.2),"smirk",dict(la=(1.3+.35*sin(t*22+i),.1,.5),ra=(1.3-.35*sin(t*22+i),-.1,.5))); sc.bx(1.7,.14,1.0,T(X-3.6+3.6*i,3.2,1.5),"9AA2B2",.04); sc.bx(1.7,1.1,.12,T(X-3.6+3.6*i,3.7,1.95),"D1D5DB",.04)
def shed(sc,x,z,s=1.,sign=False,ln=0.): 
    m=T(x,0,z)@S(s); sc.bx(6.4,5.8,5,m@T(0,2.9,0),"8A5A33",.05); [sc.bx(.08,5.8,.1,m@T(-2.8+.8*i,2.9,2.52),"6B3E1F",0) for i in range(8)]; [sc.bx(3.9,.35,5.8,m@T(q*1.7,6.6,0)@RZ(-q*.45),"5B6B4A",.05) for q in(-1,1)]; sc.bx(6.2,1.2,4.6,m@T(0,6.0,0),"8A5A33",.05); sc.bx(2.1,4.2,.2,m@T(-1.2,2.1,2.58),"6B3E1F",.05); sc.sp(.14,.14,.14,m@T(-.45,2.2,2.75),"FFC928"); sc.bx(1.6,1.5,.15,m@T(1.6,3.4,2.56),"FFE9A8" if ln else "BFE8FF",.03,emis=1.2*ln+.1)
def fence(sc,X,w_=26,z=-8): n=int(w_/1.1); [sc.bx(.95,5+.3*(i%2),.25,T(X-w_/2+1.1*i,2.5,z),"C99556",.05) for i in range(n)]
def garden(sc,t):
    X=G; fence(sc,X); shed(sc,X+3.6,-3.4); late=t>b("n")-1; end=t>b("p")-.15
    [sc.sp(.7,.6,.7,T(X-9+2.1*i,.5,-6.6),"3FA34D") for i in range(5)]
    if end:
        pb_(sc,t,nex-.35,X+2.5,11.2,-2.0,("BEST RESTAURANT","IN LONDON"),"16A34A",8.2,3.0); dave(sc,T(X-.8,0,1.8)@RY(.4),"smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); rat(sc,T(X+4.2-1.6*(t-b("p")),.0,1.8)@RY(-1.5),1.0,True,t*9); return
    ring=t>phn-.3 and t<b("f")-.05 or t>b("n")-.2
    sh=shd-.2<t<b("g") ; dave(sc,T(X-3.6,hop(t,.3,14)*(late and t<shd2),1.8)@RY(.35),"shock" if (phn-.1<t<b("f") or late) else "smirk",UP if late and t<b("u") else dict(la=(.4,.1,.5),ra=(2.75,.1,.35)) if sh else dict(la=(.4,.1,.5),ra=(2.3,.3,1.9)))
    if sh: pb_(sc,t,shd-.1,X+3.6,10.8,-2.2,("HIS HOUSE",),"DC2626",6.4,2.3)
    if t<b("g"):
        phone(sc,T(X-1.2,8.2,1.6)@S(P(t,phn-.35)),t,.9,ring,("RING!",)) if t>phn-.4 and t<tbl-.45 else None
        bub(sc,t,tbl-.35,X+.4,10.2,1.0,("TABLE FOR 2","PLEASE!"),"DC2626",6.6,3.0,shd-.25,1)
    else:
        if t<b("u"):
            for i in range(9):
                g=B(t,b("n")+.12*i); g>.05 and phone(sc,T(X-4.0+1.45*(i%5)+.5*(i//5),8.6+3.0*(i//5),.4+.1*i)@S(min(1.05,g)),t+i,.52,True)
            pb_(sc,t,shd2-.6,X+3.6,10.0,-2.2,("STILL A SHED",),"DC2626",7.0,2.3)
        else:
            civ(sc,1,T(X+3.4,0,2.4)@RY(-.6),"flat",dict(la=(2.0,.1,1.7),ra=(2.0,-.1,1.7))); bub(sc,t,b("u")+.35,X-.1,10.9,.4,("PLEASE! MY","GIRLFRIEND WORKS","AT A HOSPITAL!"),"1D4ED8",7.0,3.7,1e9,1); t>gf+.8 and pb_(sc,t,gf+.9,X-2.6,7.4,3.2,("FULLY BOOKED",),"DC2626",5.4,1.7)
def office(sc,t):
    X=A-34; room(sc,X,"7A5FB0","8A6B45",24); sc.bx(9,3.2,2.6,T(X,1.6,.2),"8A5A33",.08); pc(sc,T(X+1.7,6.6,-.4),("FAKE","REVIEW"),"14161F"); sc.bx(.6,2.4,.5,T(X+1.7,4.2,-.5),"14161F",.05); idea=t>whl-.3
    dave(sc,T(X-2.8,.2,-1.2 if t<b("h") else 1.9)@RY(.3),"flat" if t<b("h") else "smirk",dict(la=(1.35+.35*sin(t*24),.1,.5),ra=(1.35-.35*sin(t*24),-.1,.5)) if t<b("h") else dict(la=(.4,.1,.5),ra=(2.35,.1,1.5)))
    if t<b("h")-.1:
        [star(sc,T(X-4+2*i,13.6,-5),1.0*max(.02,min(1.1,B(t,fak+.1*i)))) for i in range(5)]; [bundle(sc,T(X-3+6*H(i),4+9*q,1+H(i))@RZ(q*4+i)@S(.7)) for i in range(5) for q in[((t-ten)*.9+i/5)%1] if t>ten]; pb_(sc,t,ten,X+.2,11.0,-3.4,("£10 EACH",),"16A34A",6.4,2.4)
    else:
        if idea: mm=T(X-2.8,10.2,1.9)@S(P(t,whl-.3)*.9); sc.sp(1.0,1.1,1.0,mm,"FFD23F",emis=1.4); sc.cy(.5,.7,mm@T(0,-1.2,0),"9AA2B2",n=16)
        pb_(sc,t,W("h","reviews")-.1,X+.4,11.6,-4.4,("FAKE REVIEWS",),"8B45E0",7.6,2.2,whl-.15); pb_(sc,t,whl-.1,X+1.4,12.6,-4.2,("FAKE","RESTAURANT!"),"DC2626",7.6,3.6)
def tower_(sc,t):    # ranking tower
    X=L; n=30; sc.bx(9,.4,6,T(X,.1,-2),"C9CDD4",.05); top=no1-.2<t
    for i in range(n):
        y=1.6+1.05*i; r=n-i; sc.bx(8.0,.92,2.0,T(X,y,-3),("2B6BF3","1E3A8A")[i%2],.05); sc.bx(5.2,.24,.1,T(X+.8,y,-1.96),"9DB7F5",.02); sc.sp(.24,.24,.1,T(X-3.2,y,-1.96),"FFD23F")
    q=0 if t<b("m") else E_(t,b("m")-.1,n156+.25)*.5 if t<b("n") else .5+.5*E_(t,b("o")+.1,no1-.1); y=1.6+1.05*(n*q) if q>0 else 1.0
    lab="18,000th" if t<b("m")+.1 else "156th" if t<b("o")+.3 else "1st" if t>no1-.25 else "%dth"%max(2,int(156*(1-E_(t,b("o")+.2,no1-.2)))); hy=1.0+30.8*q
    t>him-.2 and board(sc,T(X,hy+2.7+.0,1.3)@S(P(t,him-.15)),(lab,),"16A34A" if top else "DC2626" if q==0 else "F97316",5.6,1.9)
    t>him-.2 and dave(sc,T(X,(hy+3.6 if q>0 else hy+3.6)-(.0),1.0)@S(.7),"happy" if q>0 else "flat",CHEER(t) if q>0 else None)
    if t<b("m"): pb_(sc,t,e18-.1,X,22.6,0,("18,000","RESTAURANTS"),"1E3A8A",9.6,4.2,him-.1)
    if top: [star(sc,T(X-4+2*i,38.6+.2*sin(t*5+i),0),1.0*P(t,no1+.08*i)) for i in range(5)]; conf(sc,t,no1,X,-1,10); [sc.bx(.34,.34,.06,T(X-8+16*H(i),40-((t-no1)*7+16*H(i+2))%17,1+3*H(i+4))@RZ(t*4+i)@RX(t*5+i),CC[i%5],.02) for i in range(50) if t>no1]
def night(sc,t):
    X=R; sc.bx(26,19,.4,T(X,9.5,-9.6),"26305C",.0); [sc.sp(.12,.12,.1,T(X-12+24*H(i),11+7*H(i+4),-9.3),"FFFFFF",emis=1.6) for i in range(22)]; fence(sc,X,24,-8.6); shed(sc,X+3.4,-5.2,.95,False,1.); 
    [sc.sp(.24,.28,.24,T(X-9+1.3*i,9.6-1.0*sin(pi*((i%5)/5)),-3.4),("FFD23F","EC4899","38BDF8","22C55E")[i%4],emis=1.8) for i in range(15)]; end=t>b("t")-.1; opx=t<b("r")-.1
    opx and pb_(sc,t,opn-.1,X-2.6,11.8,-3.6,("OPEN!",) if t<one_-.05 else ("ONE NIGHT","ONLY"),"EC4899",7.0,2.6 if t<one_-.05 else 3.6)
    sl=t>lon-.3 and t<b("t")-.1; sl and pb_(sc,t,lon-.15,X,14.0,-2.6,("LONDON, 2017",),"1E3A8A",9.2,2.4)
    # guests at tables
    bl=bln-.25<t<b("s")-.0
    for j,(x,z) in enumerate(((X+1.2,1.0),(X+5.6,.2))):
        sc.cy(1.5,.2,T(x,2.6,z+.9),"FFFFFF",n=24); sc.cy(.18,2.6,T(x,1.3,z+.9),"9AA2B2",n=10); 
        for i in range(2):
            px=x-1.7+3.4*i; kd="happy"; h=civ(sc,j*2+i,T(px,0,z-.2)@RY(.5-1.0*i),kd,CHEER(t+i) if end and t>cb-.2 else dict(la=(1.4,.1,.6),ra=(1.4+.4*sin(t*9+i),.1,.9)) if t>srv+.2 else dict(la=(.6,.1,.5),ra=(.6,.1,.5)))
            if bl: g=P(t,bln-.2+.08*i); sc.bx(1.42*g,.5*g,1.42*g,h@T(0,.12,0),"DC2626",.06)
        if t>srv: dish(sc,T(x,2.7,z+.9),1.1); foam(sc,T(x,2.8,z+.9),.3) if 0 else sc.sp(.6,.35,.6,T(x,3.0,z+.9),"F2B632")
    # kitchen microwave
    mw=T(X-6.0,4.7,-1.0); sc.bx(5.4,3.4,2.2,T(X-5.6,1.7,-1.0),"8A5A33",.08); sc.bx(3.6,2.3,2.0,mw,"E5E7EB",.12,spec=.8); on=mic-.1<t<srv; sc.bx(2.2,1.5,.1,mw@T(-.45,0,1.02),"FFE9A8" if on else "14161F",.05,emis=1.3*on); [sc.bx(.5,.25,.1,mw@T(1.3,.5-.4*i,1.02),"9AA2B2",.03) for i in range(3)]
    if on: m2=mw@T(-.45,-.3,1.15)@RY(t*4); sc.bx(1.2,.3,.6,m2,"DC2626",.05)
    if b("r")-.1<t<srv: [ (sc.bx(1.7,.6,1.3,T(X-6.0,6.2+.62*i,-.9)@RY(.15*sin(i*3)),("DC2626","2B6BF3","16A34A")[i%3],.05)) for i in range(4) if t>b("r")+.12*i]; pb_(sc,t,pnd-.1,X-3.4,9.8,-.8,("£1 EACH",),"16A34A",5.4,2.2,mic-.1); t>mic and pb_(sc,t,mic+.3,X-4.4,9.2,-.4,("DING!",),"F59E0B",4.6,1.9)
    dv=srv-.1<t<b("v")-.1; x=X-3.4+1.5*(b("r")-.1<t<srv)-.0 if t<srv else X-1.9+1.1*E_(t,srv,srv+.6); dave(sc,T(x,hop(t,.3,11)*dv,2.6)@RY(.35),"happy" if not(end and t>cb-.1) else "shock",dict(la=(.4,.1,.5),ra=(2.2,.1,.3)) if dv else CHEER(t) if opx else UP if end and t>cb-.1 else dict(la=(.5,.1,.5),ra=(1.7,.1,.5)))
    if dv: dish(sc,T(x+1.5,6.4,3.0),1.0); sc.sp(.6,.4,.6,T(x+1.5,6.8,3.0),"F2B632")
    if end: bub(sc,t,cb-.1,X+.8,11.0,1.0,("SAME TIME","NEXT WEEK?"),"15803D",6.6,3.0,1e9,1)
    if sh3-.2<t<b("s")-.05: pb_(sc,t,sh3-.1,X+3.4,9.4,-2.0,("DON'T LOOK",),"DC2626",6.2,2.2)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,60,L=760,road=False); clouds(sc,t,cx); sk=((A-48,A+14),(N-13,N+13),(G-14,G+14),(R-14,R+14)); city(sc,t,cx,20,n=40,x0=-90,skip=sk); trees(sc,cx,20,n=44,x0=-90,skip=sk+((L-9,L+9),))
    if vis(A-34): office(sc,t)
    if vis(A): studio(sc,t)
    if vis(N): wall(sc,t)
    if vis(G): garden(sc,t)
    if vis(L): tower_(sc,t)
    if vis(R): night(sc,t)
    return sc,add(e,add(shake(t,isf,.25,.3),add(shake(t,no1,.35,.45),shake(t,nex,.2,.25)))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=20)
ONETAKE=1; SND=dict(fx=[("pop",egg-.15),("click",ph1+.05),("ding",ph1+.1),("whoosh",shv-.1),("whoosh",shv+.25),("pop",plt),("click",ph2+.05),("ding",ph2+.1),("whoosh",b("c")),("pops",W("c","people")-.05),("cheer",dlc),("boom",isf),("horn",isf+.1),("whoosh",b("e")),("bell",phn-.2),("bell",phn+.3),("pop",tbl-.35),("boom",shd),("whoosh",b("g")),("pops",fak),("coins",ten),("ding",whl-.3),("boom",whl),("whoosh",b("i")),("crash",nf),("crash",nc),("crash",na),("pops",b("j")+.1),("ding",hpy),("whoosh",b("k")-.1),("pops",f1-.05),("pops",f2-.05),("pops",f3-.05),("coins",f3+.3),("whoosh",b("l")),("whoosh",e18-.2),("sad",him),("up",b("m")-.05),("ding",n156+.2),("whoosh",b("n")),("bell",b("n")+.2),("bell",rng-.3),("bell",rng+.2),("boom",shd2),("pop",b("u")+.3),("sad",gf+.9),("up",b("o")+.2),("boom",no1),("cheer",no1),("coins",no1+.2),("boom",nex),("squeak",nex+.3),("whoosh",b("q")),("cheer",opn),("pop",pnd-.1),("machine",mic),("ding",mic+.35),("steps",srv),("pops",bln-.2),("pop",sh3-.1),("ding",lon-.1),("pop",cb-.1),("cheer",cb+.2)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
