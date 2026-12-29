import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
sof=W("a","sofa"); sho=W("a","shopping"); rug=W("b","rug"); tel=W("b","telly"); cup=W("b","massive"); day=W("c","daylight"); nob=W("c","nobody"); gap=W("d","tiny"); btw=W("d","between"); bri=W("e","bricks"); ovr=W("e","over"); tns=W("e","tons"); bl=W("f","is"); bu=W("f","is",1); lo=W("f","is",2); lst=W("f","lost"); nop=W("g","nope"); art=W("g","artist"); wal=W("h","wall"); dor=W("h","door"); lck=W("h","lock"); ide=W("i","idea"); bhd=W("j","behind"); fla=W("j","secret"); ks=W("k","sofa"); kd=W("k","dining"); kg=W("k","games"); toi=W("l","toilet"); use=W("l","uses"); mil=W("m","mill"); arts=W("m","artists"); dev=W("n","developers"); kic=W("n","kicked"); shp=W("n","shops"); fin=W("o","fine"); trd=W("o","turned"); osh=W("o","shops"); ill=W("o","i'll"); hom=W("o","home",1); wk=W("p","week"); fou=W("q","four"); pla=W("r","planning"); bat=W("r","bathroom"); vis=W("s","visitor"); hea=W("s","hears"); wlk=W("s","walkie"); arr=W("t","arrested"); six=W("t","six"); ban=W("t","banned"); ame=W("u","america"); two=W("u","two"); som=W("v","film"); gue=W("v","guess"); yep=W("w","yep"); cin=W("w","cinema"); sam=W("w","same"); let=W("x","let"); wat=W("x","watch"); but=W("x","but"); lea=W("x","leave")
A,G,R,Q,Wl,D,M,P_,C_=0.,60.,110.,160.,280.,335.,390.,450.,505.
CAM=autocam([(0,A,18.5,6.2),(sho-.1,A,24,7.2),(b("b")-.1,A,20,6.4),(cup-.15,A,22.5,7.4),(b("c")-.1,A,23.5,7.4),(nob-.1,A,20,7.0),(b("d")-.1,G,21,6.2),(btw-.1,G,15.5,5.4),(b("e")-.1,R,20.5,6.2),(ovr-.1,R,22,7.0),
(b("f")-.38,Q,19.5,6.1),(bu+.03,Q+22,19.5,6.1),(lo-.12,Q+44,20,6.2),(b("g")-.1,Q+66,20,6.2),(b("h")-.1,Wl,21,6.6),(dor-.1,Wl,18.5,6.0),(b("i")-.1,Wl,21.5,6.6),(b("j")-.1,Wl,18.5,6.0),(fla-.1,Wl,20.5,6.6),(b("k")-.1,D,19.5,6.0),(kd-.15,D,21.5,6.4),(kg-.15,D,19,6.0),
(b("l")-.1,D,18.5,6.0),(b("l")+1.0,A,21,6.4),(b("m")-.1,M,23.5,7.6),(arts-.15,M,20,6.4),(b("n")-.1,M,22,7.2),(shp-.15,M,24,7.8),(b("o")-.1,M,17.5,5.9),(trd-.1,M,23.5,7.6),(ill-.12,A,23,7.2),(hom-.1,A,20.5,6.6),
(b("p")-.1,D,20,6.4),(b("q")-.1,D,18.5,6.2),(b("r")-.1,D,21,6.4),(bat-.2,D,18.5,6.0),(b("s")-.1,D,21,6.3),(hea-.1,D+.6,18.5,6.0),(b("t")-.1,P_,20,6.2),(six-.15,P_,18.5,6.0),(ban-.2,A,20.5,6.4),(b("u")-.1,A,25,7.8),(two+.1,A,20.5,6.6),
(b("v")-.1,C_,23,7.4),(gue-.1,C_,20,7.2),(b("w")-.1,C_,21,7.2),(sam-.1,C_,26,8.6),(b("x")-.1,A,22,6.8),(but-.1,A,20,6.4)],END)
SG=["SHOES","TOYS","HATS","PHONES","CAKES","BOOKS"]; SC_=["DB2777","2B6BF3","16A34A","8B45E0","C2410C","0E7490"]
# ---------- the shopping centre
def unit(sc,x,y,i):
    c=SC_[i%6]; sc.bx(8.6,7.6,.4,T(x,y+3.8,-7.6),"FFF3DC",.05); sc.bx(8.2,1.6,.5,T(x,y+6.7,-7.2),c,.1); plate(sc,T(x,y+6.7,-6.92),6.6,1.2,(SG[i%6],),c,"FFFFFF",.45); sc.bx(5.0,4.6,.2,T(x-1.4,y+3.0,-7.3),"9BD8F5",.04,emis=.25); sc.bx(2.2,4.8,.2,T(x+2.7,y+2.5,-7.3),"4B3A5E",.04)
    for j in range(3): q=T(x-3.1+1.7*j,y+1.3,-6.9); (sc.bx(1.0,1.0+.5*(j%2),.8,q,CC[(i+j)%5],.1) if i%2 else sc.sp(.6,.7,.5,q,CC[(i+j)%5])); 
    [sc.bx(5.2,.14,.24,T(x-1.4,y+h_,-7.15),"FFFFFF",.02) for h_ in(.7,3.0,5.3)]
def shopper(sc,i,x,z,t,ry,kind="flat"): civ(sc,i,T(x,.08*abs(sin(t*9+i)),z)@RY(ry),kind,dict(walk(t*9+i,.5),ily=lambda q:(sc.bx(.9,1.1,.5,q@T(0,-.7,0),CC[i%5],.04),sc.bx(.5,.3,.1,q@T(0,-.05,0),"FFFFFF",.02))))
def mall(sc,X,t,s=0.,people=True,w_=52):
    sc.bx(w_,.1,20,T(X,.0,0),"F1DDBB",0,spec=.8); [sc.bx(.16,.04,20,T(X-w_/2+((4*i-s)%w_),.07,0),"D9BE93",0) for i in range(int(w_/4))]; sc.bx(w_,20,.4,T(X,10,-8.2),"F7C98B",0)
    n=int(w_/9.0)+1; L_=n*9.0; j0=int(s//9.0)
    for i in range(n): x=X-L_/2+((9*i-s)%L_); unit(sc,x,0,i); unit(sc,x,9.0,i+3)
    sc.bx(w_,.7,2.6,T(X,8.4,-6.3),"FFFFFF",.08); sc.bx(w_,.16,.2,T(X,10.4,-5.1),"9AA2B2",.02); [sc.bx(.12,1.7,.12,T(X-w_/2+((2.6*i-s)%w_),9.5,-5.1),"9AA2B2",.02) for i in range(int(w_/2.6))]
    for i in range(int(w_/13)): x=X-w_/2+((13*i+4-s)%w_); sc.cy(.9,1.4,T(x,.7,-4.6),"FFFFFF",1.2); palm(sc,x,-4.6,5.2) if abs(x-X)<22 else None
    if people:
        for i in range(4): u=((i*9.5+4-s*1.4-t*2.6)%38)-19; shopper(sc,i+1,X+u,-2.2-.7*(i%2),t,-pi/2+.5)
def cup_(sc,m): sc.bx(4.2,6.0,1.6,m@T(0,3.0,0),"8A5A33",.08); [sc.bx(1.9,2.4,.12,m@T(q*1.0,1.5,.84),"A9713F",.05) for q in(-1,1)]; [sc.bx(1.8,2.6,.12,m@T(q*1.0,4.3,.84),"BFE8FF",.04,emis=.2) for q in(-1,1)]; [sc.sp(.13,.13,.13,m@T(q*.25,2.0,.95),GOLD) for q in(-1,1)]; [sc.cy(.4,.12,m@T(x,4.3,.92)@RX(pi/2),"FFFFFF",n=16) for x in(-1.4,-.6,.6,1.4)]; sc.bx(4.6,.35,1.9,m@T(0,6.1,0),"6B3E1F",.08)
def rugr(sc,m): sc.cy(.75,6.4,m@RZ(pi/2),"DC2626",n=20); [sc.cy(.78,.35,m@T(x,0,0)@RZ(pi/2),"FFD23F",n=20) for x in(-2.4,-1.2,0,1.2,2.4)]; [sc.cy(r,.1,m@T(q*3.22,0,0)@RZ(pi/2),c,n=16) for q in(-1,1) for r,c in((.5,"FFD23F"),(.25,"DC2626"))]
def loo(sc,m,s=1.): m=m@S(s); sc.cy(.7,1.2,m@T(0,.6,0),"FFFFFF",1.1,spec=1.); sc.cy(1.05,.6,m@T(0,1.4,.15),"FFFFFF",1.15,spec=1.); sc.cy(1.1,.14,m@T(0,1.78,.15),"E5E7EB",n=24); sc.cy(.7,.16,m@T(0,1.8,.2),"8CCBF2",n=20); sc.bx(2.2,1.7,.9,m@T(0,2.6,-1.1),"FFFFFF",.12,spec=1.); sc.bx(2.1,1.9,.16,m@T(0,2.7,-.55)@RX(-.1),"F3F4F6",.2)
def guardp(sc,m,kind="flat",pose=None): h=k.person(sc,m,"1E3A8A",kind,1,pose,hat="police",legs="111827"); sc.bx(.34,.4,.08,h@T(-.5,-1.2,.54),GOLD,.05); return h
def block(sc,m,s=1.): m=m@S(s); sc.bx(1.7,.9,.9,m@T(0,.45,0),"A3A8B0",.06); [sc.bx(.5,.06,.5,m@T(q*.4,.9,0),"5A5F6B",.02) for q in(-1,1)]
def hop_(t): return .12*abs(sin(t*9))
def noso(sc,m):
    sc.bx(5.0,4.6,.3,m,"FFFFFF",.1); sofa(sc,m@T(0,-.7,.35)@S(.72,.72,.2),"8B45E0"); 
    for i in range(24): a=i*pi/12; sc.bx(.62,.36,.2,m@T(2.05*math.cos(a),2.05*sin(a),.65)@RZ(a+pi/2),"DC2626",.03)
    sc.bx(4.0,.36,.2,m@T(0,0,.68)@RZ(-.785),"DC2626",.03)
def centre(sc,t):
    X=A
    if t<b("d"):
        s=t*4.2; stp_=nob-.1<t; mall(sc,X,t,s); y=hop_(t); dave(sc,T(X,y,1.6)@RY(.5),"smirk",dict(walk(t*9,.6),la=(2.75,.05,.35),ra=(2.75,.05,.35)))
        if t<rug-.12: sofa(sc,T(X,y+5.5,1.7)@RY(.15+.05*sin(t*9))@RZ(.05*sin(t*9))@S(1.35),"8B45E0")
        elif t<tel-.12: rugr(sc,T(X,y+6.0,1.7)@RY(.35)@RZ(.05*sin(t*9))@S(P(t,rug-.12)))
        elif t<cup-.12: telly(sc,T(X,y+5.6,1.7)@RY(.1)@RZ(.05*sin(t*9))@S(1.6*P(t,tel-.12)))
        else: cup_(sc,T(X,y+5.5,1.7)@RY(.1)@RZ(.04*sin(t*9))@S(P(t,cup-.12)))
        if t<b("b")-.05: pb_(sc,t,sho-.1,X,12.2,-3.6,("SHOPPING CENTRE",),"DC2626",9.4,2.0)
        if t>b("c")-.2:
            u=(t-b("c"))
            [guardp(sc,T(X-7.2*1+4.2+q,hop_(t+q),-.6)@RY(.5),"flat",dict(la=(.4,.1,.5),ra=(1.9+.3*sin(t*8+q),.1,1.2),iry=lambda n:sc.sp(.5,.5,.2,n@T(0,-.2,.2),"F9A8D4"))) for q in(0,)] if t>nob-.3 else None
            t>nob-.1 and bub(sc,t,nob+.1,X-2.7,8.0,.2,("MORNING!" if 0 else "...",),"14161F",2.6,1.6)
    elif b("l")<t<b("m"):
        s=t*3.6; mall(sc,X,t,s); m=T(X,hop_(t),1.7)@RY(.45); h=k.person(sc,m,"38BDF8","smirk",0,dict(walk(t*9,.55),ra=(1.5,.1,.6),iry=lambda q:roll_(sc,q@T(0,-.5,.3)@S(1.5))),legs="38BDF8"); [sc.sp(.09,.09,.06,h@T(x,yy,.53),"FFFFFF") for x,yy in((0,-1.0),(0,-1.5),(0,-2.0))]; pb_(sc,t,use-.1,X,10.6,-3.4,("TOILETS  >",),"2B6BF3",7.6,1.9)
    elif b("o")<t<b("p"):
        mall(sc,X,t,0,False); f=t>hom-.15; pb_(sc,t,ill-.1,X,12.2,-3.4,("SHOPS" if not f else "HOME",),"DC2626" if not f else "16A34A",7.4,2.3); sofa(sc,T(X-2.2,0,1.0)@RY(.2)@S(1.2*P(t,ill-.1)),"8B45E0"); 
        g=P(t,ill+.25); sc.bx(3.4,.8,5.0,T(X+3.0,.6,.4)@S(g),"FFFFFF",.15); sc.bx(3.5,.5,3.2,T(X+3.0,1.0,1.4)@S(g),"2B6BF3",.2); sc.bx(2.4,.5,1.0,T(X+3.0,1.2,-1.5)@S(g),"FDE68A",.2); sc.bx(3.6,2.4,.3,T(X+3.0,1.2,-2.2)@S(g),"8A5A33",.1)
        g=P(t,ill+.45); sc.cy(.1,5.0,T(X-5.0,2.5,-.8)@S(g),"14161F",n=8); sc.cy(1.0,1.2,T(X-5.0,5.2*g,-.8)@S(g),"FFD23F",.6,emis=.8); dave(sc,T(X-2.2,1.0,1.2),"happy",CHEER(t)); shopper(sc,2,X+7-3*(t-ill),-3.4,t,-1.0,"shock")
    elif b("t")<t<b("u"):
        mall(sc,X,t,0,False); t>ban-.4 and (guardp(sc,T(X+2.7,0,1.8)@RY(-.5),"angry",dict(la=(.4,.1,.5),ra=(1.7,-.1,.1))),dave(sc,T(X-2.4-.5*max(0,t-ban),0,1.6)@RY(.5),"sad"),pb_(sc,t,ban-.05,X,10.6,-3,("BANNED",),"DC2626",7.6,2.5))
    elif b("u")-.4<t<b("v"):
        mall(sc,X,t,0,True); sofa(sc,T(X,0,1.2)@S(1.3),"8B45E0"); dave(sc,T(X,1.1,1.3),"happy",CHEER(t)); pb_(sc,t,ame-.12,X,13.2,-3,("AMERICA, 2007",),"1E3A8A",9.6,2.5,two+.2)
        if t>two+.2: m=T(X,9.7,-1.4)@RZ(.04*sin(t*4)-.03)@S(P(t,two+.2)); sc.bx(7.0,4.8,.2,m,"F6F1E1",.04); plate(sc,m@T(0,1.75,.12),6.2,1.0,("NEWS 2007",),"F6F1E1","14161F",.4); plate(sc,m@T(0,.15,.12),6.2,1.8,("MAN LIVES IN","SHOPPING CENTRE"),"DC2626","FFFFFF",.7); [sc.bx(5.6-1.2*(i%2),.2,.05,m@T(-.1,-1.3-.4*i,.12),"9AA2B2",.01) for i in range(2)]
    elif t>b("x")-.4:
        mall(sc,X,t,0,True); q=t>but-.1
        if not q: dave(sc,T(X-5+3.0*max(0,t-b("x")+.2)*1.0,hop_(t),1.8)@RY(.8),"happy",dict(walk(t*9,.6),ra=(1.5,.1,.5),iry=lambda n:pop_(sc,n@T(0,-.6,.3)@S(.5)))); guardp(sc,T(X+3.0,0,.6)@RY(-.4),"flat",dict(la=(.4,.1,.5),ra=(2.6,.2+.2*sin(t*8),.2))); pb_(sc,t,let-.1,X,11.0,-3,("WELCOME BACK",),"16A34A",8.6,2.0)
        else:
            noso(sc,T(X,9.7,-1.6)@S(1.05*P(t,but))@RZ(.03*sin(t*4))); guardp(sc,T(X+2.9,0,1.4)@RY(-.4),"angry",dict(la=(.6,.6,1.8),ra=(1.9+.12*sin(t*12),-.1,.1))); dave(sc,T(X-2.5,0,1.6)@RY(.35),"sad" if t<lea else "smirk",dict(la=(.4,.1,.5),ra=(1.5,.1,.5),iry=lambda n:pop_(sc,n@T(0,-.6,.3)@S(.5))))
def gapw(sc,t):
    X=G; sc.bx(30,.1,20,T(X,.0,0),"6B7280",0); [sc.bx(.3,.05,7,T(X-9+4.5*i,.07,5),"FFD23F",0) for i in range(5)]; sc.bx(4,20,.4,T(X,10,-9),"1F2937",0); [sc.bx(12,20,7,T(X+q*7.15,10,-4.2),("8B93A1","7D8594")[q>0],.05) for q in(-1,1)]; [sc.bx(11.9,.12,.06,T(X+q*7.15,2.5*i,-.68),"6B7280",0) for q in(-1,1) for i in range(1,7)]
    q=E_(t,gap-.35,btw+.75); z=1.8-4.6*q; sq=t>gap-.35; m=T(X+.12*sin(t*22)*sq,0,z)@RY(.0 if not sq else pi/2*0)@S(.62 if sq else 1,1.08 if sq else 1,1); dave(sc,m,"smirk" if not sq else "shock",dict(la=(2.8,.02,.1),ra=(2.8,.02,.1)) if sq else walk(t*9,.5)); 
    pb_(sc,t,b("d")+.15,X,9.7,-.3,("DON'T TRY THIS",),"DC2626",6.0,1.5); sq and [sc.sp(.2,.2,.2,T(X+q_*(1.1+.7*((t*2+i*.3)%1)),2+1.6*i,-.3+.0),"D1D5DB") for q_ in(-1,1) for i in range(3)]
def rooms(sc,X,lit=1.): sc.bx(22,18,.5,T(X,9,-7.4),"8E97A6",.05); sc.bx(22,.3,15,T(X,0,-.6),"6B7280",.03); [sc.bx(22,.1,.06,T(X,2.2*i,-7.12),"7A8393",0) for i in range(1,8)]; [sc.bx(.1,2.1,.06,T(X-10+4*i+2*(j%2),2.2*j+1.1,-7.12),"7A8393",0) for i in range(6) for j in range(7)]
def bricks_(sc,t):
    X=R; rooms(sc,X); n=int(4+34*E_(t,b("e"),tns+.3)); 
    for i in range(n):
        r=i//9; j=i%9; yy=.15+.92*r; dr=max(0,1-(n-i)/3)*3; block(sc,T(X-3.8+1.9*(j%5) if j<5 else X-2.9+1.9*(j-5),yy+dr,-3.4+(1.0 if j>=5 else 0))@RY(.08*sin(i*3)))
    x=X+3.4*sin(t*5.0); dave(sc,T(x*0+X+2.2*sin(t*4.2),hop_(t*1.3),2.2)@RY(.8*math.cos(t*4.2)),"smirk",dict(walk(t*12,.7),la=(1.5,0,.3),ra=(1.5,0,.3))); m=T(X+2.2*sin(t*4.2),hop_(t*1.3)+2.9,3.5+0*x); [block(sc,m@T(0,.92*i,0),.95) for i in range(1)]
    pb_(sc,t,ovr-.05,X,11.8,-3,("OVER 2 TONS",),"C2410C",8.4,2.3)
def quiz(sc,t):
    X=Q; sc.bx(18,.1,18,T(X,.02,-1),"E0A050",0); sc.bx(18,18,.4,T(X,9,-7.6),"FBBF24",0); [sc.bx(.3,13,.3,T(X-6.5+6.5*i,6.5,-6.2),"6B7280",.03) for i in range(3)]; [sc.bx(14,.3,1.6,T(X,y,-6.2),"8A5A33",.03) for y in(4,8.4)]
    h=dave(sc,T(X,.25*abs(sin(t*8)),1.6),"happy",dict(la=(.5,.1,.8),ra=(2.0+.5*sin(t*14),.1,.4),iry=lambda q:(sc.cy(.14,1.6,q@T(0,-.5,0),"8A5A33",n=8),sc.bx(1.3,.6,.6,q@T(0,-1.3,0),"6B7280",.05)))); sc.sp(.95,.65,.95,h@T(0,.62,0),"FFD23F",spec=.8); sc.cy(1.15,.12,h@T(0,.6,.1),"FFD23F"); pb_(sc,t,bl-.05,X,10.0,-2,("BUILDER?",),"2B6BF3",7.0,2.0)
    Y=Q+22; sc.bx(18,.1,18,T(Y,.02,-1),"312E81",0); sc.bx(18,18,.4,T(Y,9,-7.6),"1E1B4B",0); sc.sp(1.7,1.7,.4,T(Y+3.2,12.4,-7),"FFF6D8",emis=1.); x=Y+.9*sin(t*2.6); m=T(x,.1*abs(sin(t*6)),1.4)@RY(.5*math.cos(t*2.6)); h=k.person(sc,m,"F3F4F6","smirk",0,dict(walk(t*6,.7),la=(1.2,.3,1.4),ra=(1.2,.3,1.4)),legs="14161F"); [sc.bx(2.04,.26,1.04,h@T(0,-.95-.52*i,0),"14161F",.04) for i in range(4)]; sc.bx(1.4,.42,1.36,h@T(0,.17,0),"14161F",.05); [sc.sp(.17,.17,.08,h@T(q*.27,.2,.7),"FFFFFF",emis=.4) for q in(-1,1)]; [sc.sp(.08,.08,.06,h@T(q*.27+.05*sin(t*7),.2,.77),"0B0B10") for q in(-1,1)]; sc.sp(.9,.45,.9,h@T(0,.65,0),"14161F"); s_=m@T(-1.5,3.6,-1.0); sc.sp(1.25,1.4,1.1,s_,"C9A56B"); sc.cy(.35,.5,s_@T(.1,1.4,0),"8A6B3E"); pb_(sc,t,bu-.05,Y,9.8,-2,("BURGLAR?",),"DC2626",7.0,2.0)
    Z=Q+44; sc.bx(18,.1,18,T(Z,.02,-1),"4DB85B",0); [stage.tree(sc,Z+x,z,1.1,i) for i,(x,z) in enumerate(((-6,-5),(6,-5),(-2.5,-8),(2.5,-8)))]; dave(sc,T(Z,0,.6)@RY(.5*sin(t*6)),"shock",dict(la=(1.5,.05,.5),ra=(1.5,.05,.5))); m=T(Z,3.0,2.6)@RX(-.25)@RZ(.1*sin(t*9)); [sc.bx(1.3,2.6,.08,m@T(-2.0+1.32*i,0,0)@RY(.22*(-1)**i),("FDE68A","A7F3D0","BAE6FD","FDE68A")[i],.02) for i in range(4)]; [sc.bx(.5,.12,.05,m@T(-1.6+.65*i,.7*sin(i*1.5),.12)@RZ(.6*math.cos(i*1.5)),"DC2626",.02) for i in range(6)]; pb_(sc,t,lst-.35,Z,9.9,-2,("LOST?",),"8B45E0",6.4,2.1); [plate(sc,T(Z+q*2.5,6.6+.3*sin(t*6+q),-.5),.9,1.3,("?",),"4DB85B","FFFFFF",.4) for q in(-1,1)]
    V=Q+66; room(sc,V,"0F766E","8A6B45",19); h=dave(sc,T(V-1.9,0,1.6)@RY(.6),"happy" if t>art-.1 else "flat",dict(la=(.4,.1,.5),ra=(1.7+.35*sin(t*13),.1,.2),iry=lambda q:brush(sc,q@T(0,-.3,0)@RX(pi/2+.3),"DC2626",.8))); sc.cy(1.0,.22,h@T(.15,.8,0)@RZ(-.12),"DC2626",n=22); sc.sp(.95,.35,.95,h@T(.15,.92,0),"DC2626"); sc.cy(.08,.3,h@T(.15,1.35,0),"DC2626",n=8); easel(sc,T(V+2.2,0,.2)@RY(-.3)); daub(sc,T(V+2.2,4.9,.3)@RY(-.3),4.2,3.6,3,.4+.6*E_(t,nop,art+.5),"FFD23F"); pb_(sc,t,nop,V,10.4,-3,("NOPE.",),"DC2626",6.0,2.0,art-.12); pb_(sc,t,art-.1,V,10.4,-3,("ARTIST",),"8B45E0",7.0,2.1)
def wallw(sc,t):
    X=Wl; sc.bx(24,.1,20,T(X,.0,0),"6B7280",0); [sc.bx(.3,.05,7,T(X-9+4.5*i,.07,6),"FFD23F",0) for i in range(5)]; sc.bx(26,20,.4,T(X,10,-9),"D97706",0)
    n=11; pr=n if t>dor-.05 else n*E_(t,b("h")-.1,dor-.1); opn=E_(t,fla-.2,fla+.35)
    hh=1.12*max(.1,pr-1); [sc.bx(8.6,min(hh,5.7),.5,T(X+q*5.95,min(hh,5.7)/2,-2.1),"7A8393",0) for q in(-1,1)]; hh>5.8 and sc.bx(20,hh-5.7,.5,T(X,5.7+(hh-5.7)/2,-2.1),"7A8393",0)
    for r in range(n):
        if r>pr: break
        dr=max(0,1-(pr-r))*2.5 if pr<n else 0
        for c in range(9):
            x=-8.6+2.1*c+(1.05 if r%2 else 0)
            if abs(x)<2.2 and r<5: 
                if abs(x)>1.55: sc.bx(.8,1.08,1.0,T(X+(2.05 if x>0 else -2.05),.6+1.12*r+dr,-2),"9AA1AD",.06)
                continue
            sc.bx(2.02,1.06,1.0,T(X+x,.6+1.12*r+dr,-2),("A3A8B0","959BA6","B0B5BD")[(r*2+c)%3],.06)
    if t>dor-.12:
        g=P(t,dor-.1); d=T(X-1.6,2.8,-1.7)@RY(-1.9*opn)@T(1.6,0,0)@S(g); sc.bx(3.2,5.5,.3,d,"4B5563",.06); sc.bx(2.6,1.7,.1,d@T(0,1.3,.18),"5B6675",.04); sc.bx(2.6,2.1,.1,d@T(0,-1.2,.18),"5B6675",.04)
        if t>lck-.15 and opn<.02: q=P(t,lck-.12); m=d@T(1.0,.0,.35)@S(q); sc.bx(.9,.8,.3,m,GOLD,.08,spec=1.4); sc.add(k.arc(),m@T(0,.45,0)@S(.35),"9AA2B2"); sc.bx(.14,.3,.05,m@T(0,0,.17),"14161F",.02)
    if t<b("i")-.12:
        dave(sc,T(X-2.7,hop_(t),1.6)@RY(.5+2.2*(t<dor)),"smirk",dict(la=(1.7+.4*sin(t*15),0,.3),ra=(1.7+.4*sin(t*15+2),0,.3)) if t<dor else dict(la=(.4,.1,.5),ra=(1.9,-.1,.1))); pb_(sc,t,lck-.12,X,11.3,-.6,("LOCKED",),"14161F",6.4,1.8)
    elif t<b("j")-.12:
        u=t-b("i"); [guardp(sc,T(X-4.8+3.6*u+3.4*i,hop_(t+i),1.8)@RY(1.0),"flat",dict(walk(t*9+i,.6),ra=(1.4,.1,.4),iry=lambda q:(sc.cy(.2,1.1,q@T(0,-.4,.2)@RX(1.2),"14161F",n=10),))) for i in range(2)]; [bub(sc,t,ide-.7+.15*i,X-4.8+3.6*u+3.4*i,7.4+1.7*i,1.4,("LA LA LA",) if i else ("NICE WALL",),"14161F",3.8,1.5) for i in range(2)]
    else:
        dave(sc,T(X-3.0,0,1.8)@RY(.5),"smirk",dict(la=(.4,.1,.5),ra=(1.9+.1*sin(t*9),-.1,.1)))
        if opn>.02: sofa(sc,T(X+.3,.1,-5.6)@S(.72),"8B45E0"); sc.cy(.08,3,T(X+1.3,1.6,-6.2),"14161F",n=8); sc.cy(.6,.8,T(X+1.3,3.4,-6.2),"FFF6C9",.6,emis=1.5); sc.lights+=[(X,3.4,-4.,1.4,1.1,.5,12)]; [sc.bx(.18,1.3,.1,T(X,7.2,-1.2)@RZ(a+t)@T(0,3.4,0),"FFD23F",.03,emis=.7) for a in ()]
        pb_(sc,t,fla-.1,X,10.6,-.6,("SECRET FLAT",),"DB2777",8.6,2.3)
def flat_(sc,t):
    X=D; rooms(sc,X); sc.bx(11,.12,7,T(X,.2,.2),"DC2626",.04); sc.bx(10,.14,6,T(X,.21,.2),"F59E0B",.04); [sc.bx(1.8,2.2,.14,T(X+x,yy,-7.0),"FFD23F",.03) for x,yy in ()]
    late=t>b("p")-.5; k_=lambda w_:1. if late else P(t,w_-.12)
    daub(sc,T(X-3.6,8.6,-7.0),2.6,2.2,2,1,"8A5A33"); daub(sc,T(X+3.6,8.8,-7.0),2.2,2.6,5,1,"FFD23F") if not (late) else None
    sc.cy(.09,6.0,T(X-5.0,3,-3.6),"14161F",n=8); sc.cy(1.1,1.3,T(X-5.0,6.3,-3.6),"FFF6C9",.6,emis=1.0)
    vs=t>b("s")-.4
    if not vs and t<b("r")-.12: sofa(sc,T(X-1.4,.2,-2.6)@S(1.45*k_(ks)),"8B45E0")
    if not late and t>kd-.15: m=T(X+3.0,.2,1.6)@S(k_(kd)); sc.bx(3.4,.25,2.4,m@T(0,2.3,0),"8A5A33",.06); [sc.bx(.25,2.3,.25,m@T(x,1.15,z),"6B3E1F",.03) for x in(-1.4,1.4) for z in(-.9,.9)]; pizza(sc,m@T(0,2.45,0)@S(.8)); [sc.cy(.5,.08,m@T(q*1.2,2.47,.6),"FFFFFF",n=18) for q in(-1,1)]
    if t<b("m"):
        g_=t>kg-.2; pl=dict(la=(1.1+.1*sin(t*22),-.25,.9),ra=(1.1+.1*sin(t*22+2),-.25,.9),ll=(1.45,1.4),rl=(1.45,1.4)); lo_=t>b("l")-.12; dave(sc,T(X-1.4,.35,-1.6)@S(1.02) if not lo_ else T(X-1.2,.2,1.4),"happy" if not lo_ else "shock",pl if not lo_ else dict(la=(.7,-.5,.5),ra=(.7,-.5,.5),ll=(.25*sin(t*18),0),rl=(-.25*sin(t*18),0)))
        if g_ and not lo_: sc.bx(1.3,.5,.6,T(X-1.4,3.0,.3),"14161F",.12); [sc.sp(.1,.1,.1,T(X-1.4+x,3.28,.35),c) for x,c in((-.4,"DC2626"),(.4,"22C55E"))]; m=T(X-1.0,8.9,-5.2)@S(P(t,kg-.15)); sc.bx(6.2,4.0,.4,m,"14161F",.12); sc.bx(5.8,3.6,.1,m@T(0,0,.2),"38BDF8",.03,emis=.5); sc.bx(5.8,.7,.1,m@T(0,-1.45,.26),"22A45D",.02,emis=.3); x=((t*3)%5)-2.4; sc.bx(.6,.7,.1,m@T(x,-.75+1.1*abs(sin(t*5)),.3),"F07A1A",.06,emis=.4); [sc.bx(.5,.9,.1,m@T(xx,-.7,.3),"16A34A",.03,emis=.3) for xx in(-1.4,1.2)]; [sc.cy(.22,.08,m@T(-2+i*1.0,.8,.3)@RX(pi/2),"FFD23F",n=12,emis=.6) for i in range(5)]
        lo_ and pb_(sc,t,toi-.15,X,9.8,-3,("NO TOILET!",),"DC2626",7.6,2.1)
    elif t<b("r")-.12:
        v=t>b("q")-.12; dave(sc,T(X-1.4,.35,-1.6),"happy" if v else "smirk",dict(la=(2.3,.5,1.8),ra=(2.3,.5,1.8),ll=(1.45,1.4),rl=(1.45,1.4)))
        m=T(X,9.6,-2.6); sc.bx(6.2,4.4,.35,m,"FFFFFF",.1); sc.bx(6.2,1.1,.4,m@T(0,1.75,0),"DC2626",.08); [sc.cy(.13,.6,m@T(x,2.3,.1),"9AA2B2",n=8) for x in(-2,2)]
        if not v: plate(sc,m@T(0,-.45,.2),5.6,2.6,("1 WEEK",),"FFFFFF","14161F",.5)
        else: yr=min(4,1+int(max(0,(t-b("q"))/((fou-b("q")+.1)/3)))); plate(sc,m@T(0,-.45,.2)@S(1+.12*max(0,1-((t-b("q"))%.24)/.12) if yr<4 else 1),5.6,2.6,("%d YEAR%s"%(yr,"S" if yr>1 else ""),),"FFFFFF","DC2626",.5); [sc.bx(1.2,.9,.05,T(X-5+10*H(i),13-((t-b("q"))*7+9*H(i+3))%13,-1+3*H(i+5))@RZ(t*3+i)@RX(t*4+i),"FFFFFF",.01) for i in range(12)]
    elif t<b("s")-.12:
        g=t>bat-.35
        if not g: m=T(X+.6,8.2,-3.4); sc.bx(8.4,5.6,.2,m,"1D4ED8",.05); [sc.bx(8.2,.04,.05,m@T(0,-2.4+.8*i,.12),"60A5FA",0) for i in range(7)]; [sc.bx(.04,5.4,.05,m@T(-3.6+.8*i,0,.12),"60A5FA",0) for i in range(10)]; sc.bx(1.6,.14,.06,m@T(-1.0,.6,.16),"FFFFFF",0); sc.bx(.14,2.2,.06,m@T(-1.7,-.5,.16),"FFFFFF",0); sc.cy(.9,.08,m@T(1.4,-.3,.16)@RX(pi/2),"FFFFFF",n=24); sc.cy(.72,.1,m@T(1.4,-.3,.17)@RX(pi/2),"1D4ED8",n=24); sc.bx(2.0,.9,.08,m@T(1.4,1.1,.16),"FFFFFF",.05); plate(sc,m@T(0,2.2,.15),7.0,.9,("THE BIG PLAN",),"1D4ED8","FFFFFF",.5); dave(sc,T(X-2.4,0,1.4)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(2.4+.1*sin(t*9),-.2,.1)))
        else: loo(sc,T(X+1.6,.2+.0,.4)@RY(-.35)@S(1.7*P(t,bat-.3))); dave(sc,T(X-2.4,0,1.4)@RY(.4),"happy",CHEER(t)); [sc.bx(.24,1.6,.1,T(X+1.6,4.2,-3)@RZ(a+t*.6)@T(0,4.6,0),"FFD23F",.03,emis=.7) for a in np.arange(0,2*pi,pi/7)]; pb_(sc,t,bat-.1,X,11.0,-3,("BATHROOM!",),"2B6BF3",7.6,2.0)
    else:
        sofa(sc,T(X-2.4,.2,-3.2)@S(1.25),"8B45E0"); h=t>hea-.1; sh=.12*sin(t*50) if t>wlk-.05 else 0; d=T(X+5.4,3.0,-1.6)@RY(-.75); sc.bx(3.0,6.0,.4,d@T(sh*.3,0,0),"4B5563",.06); sc.bx(2.4,2.2,.1,d@T(sh*.3,1.4,.24),"5B6675",.04); sc.sp(.2,.2,.2,d@T(-1.0,-.2,.35),GOLD)
        dave(sc,T(X-2.0,0,1.4)@RY(.4 if not h else .8),"happy" if not h else "shock",dict(la=(.4,.1,.5),ra=(1.9+.2*sin(t*8),.6,.1)) if not h else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); k.person(sc,T(X+1.7,0,.8)@RY(-.4 if not h else .7),"14B8A6","happy" if not h else "shock",3,dict(la=(.6,.1,1.6),ra=(.6,.1,1.6)) if not h else UP,hat="bun",hair="14161F",legs="7C2D12")
        pb_(sc,t,b("s")+.35,X,9.8,-3,("TA-DA!",),"DB2777",6.0,2.0,hea-.15); bub(sc,t,wlk-.1,X+2.2,10.2,-.6,("KSSSHT!",),"DC2626",5.2,2.1)
def mill(sc,t):
    X=M; sc.bx(44,.1,30,T(X,.0,-4),"62BE46",0); sc.bx(44,.12,6,T(X,.02,4.2),"B1B8C4",.03); v=E_(t,shp-.35,shp+.05); o=t>b("o")-.2
    if v<1:
        k_=1-v; m=T(X,-11*v,-7); sc.bx(15,11,5,m@T(0,5.5,0),"B5533C",.05); [sc.bx(3.6,.3,5.2,m@T(-6+4*i,11.2,0)@RZ(.2),"6B4A3A",.03) for i in range(4)]; [(sc.bx(2.1,2.2,.15,m@T(-5.4+3.6*i,y,2.55),"FFE08A",.04,emis=.35),sc.bx(.14,2.2,.2,m@T(-5.4+3.6*i,y,2.6),"FFFFFF",0),sc.bx(2.1,.14,.2,m@T(-5.4+3.6*i,y,2.6),"FFFFFF",0)) for i in range(4) for y in(4.6,8.4)]; sc.bx(2.6,3.0,.2,m@T(0,1.5,2.6),"4B2E1E",.04); sc.cy(1.0,15,m@T(5.6,8,-1.2),"8F3F2E",.8,n=18); [sc.sp(.7+.4*j,.6+.3*j,.7,m@T(5.6+.6*j+.3*sin(t+j),16.2+1.3*j,-1.2),"F3F4F6") for j in range(3)]
        t<b("n") and pb_(sc,t,mil-.15,X,13.2,-3.8,("THE OLD MILL",),"7C2D12",8.8,2.1)
    if v>0:
        m=T(X,-11*(1-v),-7)
        for i in range(3): c=SC_[i]; x=-6.0+6*i; sc.bx(5.8,9.4,5,m@T(x,4.7,0),"FFF3DC",.05); sc.bx(5.8,2.0,.5,m@T(x,7.4,2.7),c,.08); plate(sc,m@T(x,7.4,2.97),4.8,1.4,(("SHOP","SHOP","SHOP")[i],),c,"FFFFFF",.45); sc.bx(3.2,4.4,.2,m@T(x-.9,2.9,2.6),"9BD8F5",.04,emis=.25); sc.bx(1.5,4.2,.2,m@T(x+1.9,2.2,2.6),"4B3A5E",.04)
    if t<dev-.1:
        for i in range(4): x=(-4.2,-1.6,1.6,4.2)[i]; easel(sc,T(X+x,0,-1.4-.0*i)@S(.62)); daub(sc,T(X+x,3.1,-1.3),2.3,2.0,i+3,.3+.7*E_(t,b("m"),b("n")),CC[i]) 
        dave(sc,T(X-.2,0,1.9),"happy",dict(la=(.4,.1,.5),ra=(1.9+.3*sin(t*12),.1,.2),iry=lambda q:brush(sc,q@T(0,-.3,0)@RX(pi/2+.3),"2B6BF3",.8))); [civ(sc,i+1,T(X+x,.1*abs(sin(t*8+i)),1.2)@RY(-.1*x),"happy",dict(la=(.4,.1,.5),ra=(1.8+.35*sin(t*11+i),.1,.2),iry=lambda q:brush(sc,q@T(0,-.3,0)@RX(pi/2+.3),CC[i],.8))) for i,x in enumerate((-3.0,2.8))]; pb_(sc,t,arts-.1,X,9.2,-3.6,("ARTISTS",),"8B45E0",6.4,1.7)
    elif not o:
        kk=max(0,t-kic); [k.person(sc,T(X+3.0+2.2*i,0,1.4-1.0*i)@RY(-.7),"1F2937","angry",i,dict(la=(.4,.1,.5),ra=(1.7,-.1,.1)),hair="14161F",legs="111827") for i in range(2)]
        for i in range(3): m=T(X-1.0-2.0*i-7*kk,.0+5*sin(min(pi,kk*2.6)) if kk<1.2 else 0,1.8-.7*i)@RZ(-kk*6); kk<1.1 and (dave(sc,m,"shock",UP) if i==0 else civ(sc,i,m,"shock",UP))
        pb_(sc,t,kic-.1,X,11.6,-3.4,("OUT!",),"DC2626",6.0,2.3,shp-.3); pb_(sc,t,shp-.1,X,12.0,-3.4,("MORE SHOPS",),"16A34A",8.6,2.1)
    else:
        dave(sc,T(X,0,2.0),"flat" if t<fin-.1 else "smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)),yaw=.2*sin(t*5)); f=t>osh-.15; pb_(sc,t,fin-.1,X,10.6,-1,("FINE.",),"14161F",5.2,1.8,trd-.12); pb_(sc,t,trd-.1,X,12.2,-3.4,("OUR HOME" if not f else "SHOPS",),"16A34A" if not f else "DC2626",7.6,2.3)
def police(sc,t):
    X=P_; room(sc,X,"475569","6B7280",22); [sc.bx(.3,12,.3,T(X-9+1.5*i,6,-6.6),"94A3B8",.05) for i in range(13)]; [sc.bx(20,.35,.35,T(X,y,-6.5),"94A3B8",.05) for y in(3,10)]; [sc.bx(1.6,.6,.8,T(X+q*2.2,13.4,-4),c if int(t*7)%2==(q>0) else "334155",.15,emis=1.4 if int(t*7)%2==(q>0) else 0) for q,c in((-1,"2B6BF3"),(1,"EF2B2B"))]
    if t<ban: 
        a=t<arr+.05; dave(sc,T(X,0,1.8),"sad" if not a else "shock",dict(la=(1.0,-.45,.5),ra=(1.0,-.45,.5)) if not a else UP); not a and sc.bx(1.3,.3,.3,T(X,2.75,2.9),"9AA2B2",.08,spec=1.5); [guardp(sc,T(X+q*3.0,0,.9)@RY(-q*.5),"angry",dict(la=(1.1,.3 if q<0 else -.2,.2),ra=(1.1,.3 if q>0 else -.2,.2))) for q in(-1,1)]; pb_(sc,t,arr-.1,X,10.4,-3,("ARRESTED",),"DC2626",7.8,2.1,six-.2)
        if t>six-.25: pb_(sc,t,six-.12,X,10.2,-3,("6 MONTHS","PROBATION"),"C2410C",7.8,3.2)
def cine(sc,t):
    X=C_; v=t>sam-.15; sc.bx(28,.2,24,T(X,-.05,0),"4C0519",0); sc.bx(30,20,.4,T(X,10,-9.4),"7F1D1D",0); [sc.bx(1.6,16,1.2,T(X+q*7.0,8,-8),"DC2626",.4) for q in(-1,1)]; m=T(X,8.6,-7.4); sc.bx(11.6,8.2,.4,m,"14161F",.1); sc.bx(11,7.6,.2,m@T(0,0,.2),"BAE6FD",.03,emis=.55)
    f=m@T(-1.2*0,-3.7,.7); [sc.bx(10.8,.1,.05,m@T(0,-2.4+1.5*i,.32),"8FC7E6",0) for i in range(4)]; sc.bx(10.8,.5,.3,m@T(0,-3.5,.4),"B45309",.03); sofa(sc,f@T(-.4,.4,.1)@S(1.25,1.25,.5),"8B45E0"); dave(sc,f@T(-.4,1.1,.6)@S(1.0,1.0,.5),"happy",CHEER(t)); telly(sc,f@T(3.9,.4,.2)@S(.8)); 
    if t<gue-.1: pb_(sc,t,som-.1,X,14.2,-5.6,("THE FILM",),"14161F",7.2,2.0)
    for r in range(2):
        for i in range(6): x=X-6.5+2.6*i+(1.0 if r else 0); z=1.6+2.6*r; sc.bx(2.1,2.0,.6,T(x,1.0-.5*r,z+.7),"DC2626",.25); civ(sc,(i+r*2)%6,T(x,-1.5-.5*r+.12*abs(sin(t*9+i)),z)@RY(pi),"happy")
    if gue-.1<t<b("w")-.1: pb_(sc,t,gue,X,12.6,-4.5,("GUESS WHERE",),"8B45E0",8.2,2.1)
    if t>b("w")-.1:
        pb_(sc,t,cin-.1,X,12.8,-4.4,("CINEMA",),"DC2626",7.0,2.1,sam-.2); v and (pb_(sc,t,sam-.1,X,15.6,-4.4,("SAME SHOPPING","CENTRE!"),"16A34A",10.4,4.2),conf(sc,t,sam,X,2))
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,250,L=1300,road=False); clouds(sc,t,cx)
    for x,f,r in((A,centre,12),(G,gapw,8),(R,bricks_,8),(Q+33,quiz,48),(Wl,wallw,10),(D,flat_,8),(M,mill,14),(P_,police,8),(C_,cine,10)):
        if abs(x-cx)<12+r: f(sc,t)
    sh=(0,0,0)
    for q in(cup,tns,nop,kic,sam,arr,ban): sh=add(sh,shake(t,q,.2,.3))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 28)
ONETAKE=1; SND=dict(fx=[("steps",.1),("crowd",.3),("squeak",sof),("ding",sho),("pop",rug-.1),("steps",rug),("pop",tel-.1),("steps",tel+.1),("boom",cup),("squeak",cup+.3),("whoosh",b("c")),("steps",day),("squeak",nob),("whoosh",b("d")),("pop",b("d")+.2),("squeak",gap),("squeak",btw),("squeak",btw+.3),("whoosh",b("e")),("crash",bri),("boom",ovr),("crash",tns),("whoosh",bl-.1),("pop",bl),("machine",bl+.2),("whoosh",bu-.1),("steps",bu+.1),("pop",bu),("whoosh",lo-.1),("sad",lst),("boom",nop),("ding",art),("whoosh",b("h")),("crash",wal-.3),("boom",dor),("click",lck),("ding",lck+.05),("whoosh",b("i")),("steps",b("i")+.1),("steps",ide),("whoosh",b("j")),("squeak",fla-.2),("cheer",fla+.1),("whoosh",b("k")),("pop",ks),("pop",kd),("machine",kg),("up",kg+.2),("whoosh",b("l")),("sad",toi),("steps",use-.2),("ding",use),("whoosh",b("m")),("pop",mil),("cheer",arts),("whoosh",b("n")),("boom",kic),("down",kic+.1),("crash",shp-.3),("coins",shp),("whoosh",b("o")),("boom",fin),("pop",trd),("flip",osh-.15),("whoosh",ill-.1),("pops",ill),("flip",hom-.15),("whoosh",b("p")),("ding",wk),("whoosh",b("q")),("flip",b("q")+.1),("bell",fou),("whoosh",b("r")),("pop",pla),("ding",bat),("cheer",bat),("whoosh",b("s")),("ding",b("s")+.4),("machine",wlk-.1),("horn",wlk),("boom",hea),("whoosh",b("t")),("bell",arr),("boom",arr),("boom",six),("whoosh",ban-.2),("boom",ban),("sad",ban+.3),("whoosh",b("u")),("ding",ame),("flip",two+.1),("whoosh",b("v")),("ding",som),("pop",gue),("crowd",yep),("ding",cin),("boom",sam),("cheer",sam),("whoosh",b("x")),("cheer",let),("horn",but),("boom",but),("sad",lea+.4)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print(round(END,1)); stage.main()
