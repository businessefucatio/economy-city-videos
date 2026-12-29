import sys
from auto import *
from items import hous
b=lambda key:st(key); END=stage.TOTAL
A,P_,M,Hs,Cn,R,Wd,B_=0.,70.,120.,170.,220.,280.,335.,385.
mid=W("a","middle"); fld=W("a","field"); cou=W("b","council"); shk=W("b","shopkeeper"); pay=W("c","paying"); hun=W("c","hundred"); wro=W("d","wrong"); sel=W("d","sell"); ask=W("e","ask"); nop=W("e","nope"); tn=W("f","ten"); fin=W("f","finished"); tin=W("f","tiny"); fiv=W("g","five"); sta=W("g","starts"); sto=W("g","stops"); hut_=W("h","hut"); eac=W("h","each"); wai=W("h","waits"); lst=W("i","lost"); car1=W("j","car"); two=W("j","two"); nxt=W("j","next"); tho=W("k","thousand"); tou=W("k","tourists"); why=W("l","why"); fd2=W("l","field"); crk=W("m","cracked"); mov=W("m","moving"); sht=W("m","shut"); fou=W("n","fourteen"); hou=W("n","hour"); pub=W("o","pub"); fine=W("o","fine"); bld=W("o","build"); p15=W("p","hundred"); q16=W("q","hundred"); rch=W("r","rich"); nr=W("r","nope"); frt=W("r","fortune"); cc=W("r","council"); fxd=W("r","fixed"); ear=W("r","month"); bth=W("s","bath"); t14=W("s","twenty"); ten=W("t","ten"); dwn=W("t","down"); mny=W("u","money"); lov=W("u","love"); rd=W("v","road"); fv=W("v","field"); onl=W("v","only"); pot=W("v","potholes")
HX=8.0; RL=11.5
CAM=autocam([(0,A-.2,19,5.6,1.6,1.2),(mid-.15,A-.3,27,7.6,2.4),(b("b")-.1,P_,20.5,6.2),(shk-.3,P_,17.5,5.4),(b("c")-.1,M,20,5.8),(hun-.3,M,18,5.9),(b("d")-.1,Hs,22,6.4),(sel-.3,Hs,19,5.9),(b("e")-.1,Cn,20,6.0),(nop-.3,Cn,17,5.6),
(b("f")-.1,A,19.5,5.9),(tin-.45,A,36,10.2,3),(b("g")-.1,A,30,8.6,2.2),(sta-.1,A-HX+.4,21,6.4),(sto-.15,A+HX-.4,21,6.4),(b("h")-.1,A-HX+1.5,20,6.1),(eac-.1,A+HX-1.5,20,6.1),(wai-.1,A+HX-1.7,17.5,5.6),(b("i")-.1,A,20,6.0),(lst-.1,A,17.5,5.6),
(b("j")-.1,A-HX+1.2,21,6.2),(two-.3,A-HX+1.2,17.5,5.4),(b("k")-.1,A,31,9.0,2.6),(tou-.15,A+1,20,6.2),(b("l")-.1,A,21,6.2),(fd2-.7,A,17.5,5.6),(b("m")-.1,R,22,6.6),(crk-.1,R,19,6.0),(sht-.3,R,20.5,6.2),(b("n")-.1,Wd,22,7.2),(W("n","can")-.1,Wd,19.5,7.0),
(b("o")-.1,B_,20,6.0),(fine-.15,B_-.3,16.5,5.4),(b("p")-.1,A,24,7.6,2.0),(b("q")-.1,A,21.5,7.3,1.6),(b("r")-.1,M,20,5.9),(nr-.1,M,18,5.7),(cc-.25,R,21,6.4),(ear-.3,R,19,6.2),(b("s")-.1,A,30,9.0,2.6),(t14-.2,A,25,7.8,2.0),(b("t")-.1,M,19,5.9),(dwn-.3,M,17,5.5),
(b("u")-.1,A,21,6.2),(lov-.3,A,23.5,6.9),(b("v")-.1,A,24,7.0),(fv-.2,A,19.5,5.8),(pot-.45,A,22.5,6.6)],END)
def sheep(sc,x,z,t,i=0,ry=0.,s=1.,kind="flat"):
    m=T(x,.12*abs(sin(t*5+i*2)),z)@RY(ry)@S(s); [sc.sp(.62,.55,.6,m@T(.55*math.cos(a)*(1.25),1.35+.25*sin(a*2),.45*sin(a)),"FFFFFF") for a in np.arange(0,2*pi,pi/3.5)]; sc.sp(.9,.7,.65,m@T(0,1.45,0),"FFFFFF"); [sc.bx(.2,.9,.2,m@T(q*.5,.45,z_),"1F2937",.04) for q in(-1,1) for z_ in(-.3,.3)]
    h=m@T(1.15,1.95,.25)@RY(-.9)@RZ(.08*sin(t*4+i)); sc.bx(.7,.85,.8,h,"1F2937",.2); [sc.sp(.15,.18,.1,h@T(q*.2,.12,.4),"FFFFFF",emis=.3) for q in(-1,1)]; [sc.sp(.07,.09,.06,h@T(q*.2,.12,.48),"0B0B10") for q in(-1,1)]; [sc.bx(.5,.18,.25,h@T(q*.5,.2,-.1)@RZ(-q*.4),"1F2937",.06) for q in(-1,1)]; sc.sp(.35,.25,.35,h@T(0,.5,0),"FFFFFF")
def roller(sc,m,t,sp_=1.):
    r=t*1.0*sp_; sc.cy(1.35,2.9,m@T(2.6,1.35,0)@RZ(-r)@RX(pi/2),"9AA6B8",n=28,spec=1.2); [sc.bx(2.72,.22,3.0,m@T(2.6,1.35,0)@RZ(-r+a),"6B7280",.02) for a in(0,)]; sc.bx(3.2,.35,.25,m@T(1.5,1.5,1.62),"14161F",.05); sc.bx(3.2,.35,.25,m@T(1.5,1.5,-1.62),"14161F",.05)
    sc.bx(4.2,1.5,2.6,m@T(-1.1,1.75,0),"F5B700",.18,spec=.9); sc.bx(1.6,1.0,2.2,m@T(.4,2.8,0),"F5B700",.15,spec=.9); [(sc.cy(1.05,.7,m@T(-2.0,1.05,q*1.45)@RX(pi/2),"14161F",n=22),sc.cy(.5,.76,m@T(-2.0,1.05,q*1.45)@RX(pi/2),"F5B700",n=14)) for q in(-1,1)]
    sc.bx(.5,1.9,2.2,m@T(-3.0,3.3,0),"14161F",.12); sc.sp(.25,.3,.25,m@T(.0,3.5,-.7),"FF8A1F",emis=1.2+sin(t*14)); sc.cy(.14,1.6,m@T(.7,3.9,.7),"4B5563",n=8); [sc.sp(.2+.3*q,.2+.3*q,.2+.3*q,m@T(.7+1.4*q,4.7+2.0*q,.7),"D1D5DB") for q in((t*.9+i/3)%1 for i in range(3))]
def hill(sc,x,z,r,h,c="62BE46"): sc.sp(r,h,r*.6,T(x,-.5,z),c,spec=0)
def fence(sc,x0,x1,z): n=int((x1-x0)/2.4); [sc.bx(.25,1.7,.25,T(x0+2.4*i,.85,z),"9A6B3F",.03) for i in range(n+1)]; [sc.bx(x1-x0,.2,.14,T((x0+x1)/2,y,z),"B07A45",.03) for y in(.7,1.35)]
def heart(sc,m,s=1.,c="EF2B5B"): m=m@S(s); sc.bx(1.0,1.0,.4,m@RZ(pi/4),c,.08,emis=.3); [sc.cy(.5,.4,m@T(q*.355,.355,0)@RX(pi/2),c,n=20,emis=.3) for q in(-1,1)]
def booth(sc,x,z,t,on=1.):
    m=T(x,0,z)@S(max(.05,on)); sc.bx(3.4,.3,2.8,m@T(0,.15,0),"8A5A33",.04); sc.bx(3.2,2.0,2.4,m@T(0,1.2,0),"2B6BF3",.05); [sc.bx(.25,3.0,.25,m@T(q*1.45,3.2,zz),"FFFFFF",.03) for q in(-1,1) for zz in(-1.05,1.05)]; sc.bx(3.0,2.6,.1,m@T(0,3.2,-1.1),"7CC4F0",.02); sc.bx(4.0,.35,3.2,m@T(0,4.8,0),"DC2626",.08); plate(sc,m@T(0,1.2,1.22),2.6,1.2,("TOLL £2",),"FFFFFF","14161F",.5); return m
def tcar(sc,x,z,i,t,d=1,kind="happy"):
    m=T(x,.05*abs(sin(t*16+i)),z)@RY(d*pi/2); car(sc,m,CC[i%5]); civ(sc,i,m@T(0,.55,-.45)@S(.84)@RY(-d*.75),kind,dict(la=(1.3,.1,.4),ra=(1.3,.1,.4)))
def cars_(sc,X,t,v=6.5,gap=9.,z=3.6,L=46):
    n=int(L/gap); [tcar(sc,X-L/2+((i*L/n+t*v)%L),z,i,t) for i in range(n)]
def field(sc,t):
    X=A; back=t>rd-.1; done_=t>b("f")-.3
    [hill(sc,X+x,z,r,h,c) for x,z,r,h,c in((-22,-34,20,9,"6FCB50"),(12,-40,26,13,"5DB846"),(36,-32,18,8,"7AD25C"),(-48,-38,22,11,"5DB846"))]
    fence(sc,X-24,X+24,-6.4); [stage.tree(sc,X+x,-10,1.15,i) for i,x in enumerate((-16,-9.5,7.5,15,22))]
    if not done_:
        rx=X-.8+.6*t; sc.bx(26,.16,4.6,T(rx-10.6,.02,2.6),"33363F",.03); sc.bx(30,.1,5.0,T(rx+14,.0,2.6),"9A6B3F",.03); [sc.bx(.5,.3,.5,T(rx+4.2+1.3*i,.12,1.2+2.8*H(i))@RY(i),"7C5330",.08) for i in range(12)]
        m=T(rx,.12+.05*abs(sin(t*20)),2.6); roller(sc,m,t); dave(sc,m@T(-1.5,1.5,0)@RY(.95),"happy",dict(la=(1.3+.1*sin(t*9),.1,.3),ra=(1.3-.1*sin(t*9),.1,.3)))
        [sheep(sc,X+x,z,t,i,r) for i,(x,z,r) in enumerate(((-7.6,-3.4,.2),(3.3,-3.0,3.6),(7.4,-2.2,3.4),(-3.4,-4.2,0.)))]
        pb_(sc,t,fld-.35,X-.2,11.0,-3,("JUST A FIELD",),"16A34A",8.4,2.0); return
    if back:
        [sheep(sc,X+x,z,t,i,r) for i,(x,z,r) in enumerate(((-7.0,-2.2,.2),(3.2,1.8,3.5),(7.0,-2.0,3.4),(-3.9,2.0,.1),(1.6,-3.2,0.),(-9,3,0)))]; dave(sc,T(X-.3,0,.8),"happy" if t>onl else "smirk",CHEER(t) if t>pot-.2 else dict(la=(.4,.1,.5),ra=(.5,.1,1.9)))
        [ (sc.cy(.05,.7,T(X-8+16*H(i),.35,-3+8*H(i+5)),"3FA34D",n=5),sc.sp(.2,.16,.2,T(X-8+16*H(i),.75,-3+8*H(i+5)),("FFD23F","FFFFFF","F472B6")[i%3])) for i in range(22)]
        pb_(sc,t,fv-.2,X,9.6,-3,("A FIELD. AGAIN.",),"16A34A",8.0,1.8,pot-.4); pb_(sc,t,pot-.3,X,10.2,-3,("0 POTHOLES",),"2B6BF3",8.4,2.1); return
    sc.bx(2*RL,.18,4.8,T(X,.03,3.4),"33363F",.03); [sc.bx(16,.1,3.8,T(X+q*(RL+8),.0,3.4),"B99B6B",.03) for q in(-1,1)]; [sc.bx(1.5,.04,.24,T(X-RL+1.5+3*i,.14,3.4),"FFF3C4",0) for i in range(8)]; [sc.bx(2*RL,.22,.2,T(X,.08,z),"FFFFFF",.03) for z in(1.0,5.8)]
    o1=P(t,hut_-.3); o2=P(t,eac-.2)
    if t>hut_-.4: booth(sc,X-HX,-1.1,t,o1)
    if t>eac-.3: booth(sc,X+HX,-1.1,t,o2)
    b("h")<t<b("n") and [sheep(sc,X+x,-3.8,t,i,r) for i,(x,r) in enumerate(((-2.6,.3),(3.0,3.4)))]
    if t<b("g")-.1:
        dave(sc,T(X,.1,2.4),"happy",CHEER(t)); conf(sc,t,fin,X,2); [sc.sp(.3,.3,.3,T(X+q*3.6,3.0,3.0),"DC2626") for q in(-1,1)]; [sc.cy(.1,3.0,T(X+q*3.6,1.5,3.0),"FFFFFF",n=8) for q in(-1,1)]
        if t<fin: sc.bx(7.2,.4,.06,T(X,2.5,3.1),"DC2626",.02)
        else: [sc.bx(2.4,.4,.06,T(X+q*3.0,1.6,3.1)@RZ(q*(1.2-.1*sin(t*5))),"DC2626",.02) for q in(-1,1)]
        pb_(sc,t,b("f")-.05,X,10.2,-2,("10 DAYS LATER",),"2B6BF3",8.2,2.0,tin-.35); pb_(sc,t,tin-.1,X,16.2,-2,("TINY!",),"DC2626",9.0,3.4)
    elif t<b("h")-.15:
        q=cl((t-b("g"))/(b("h")-.2-b("g"))); x=X-HX+1.4+q*(2*HX-2.8); dave(sc,T(x,.12,3.4)@RY(1.0),"smirk",walk(t*10,.75))
        pb_(sc,t,fiv-.2,X,13.2,-2,("5 MINUTES",),"2B6BF3",10,2.8,sta); pb_(sc,t,sta-.05,X-HX+.4,9.8,-1.5,("START",),"16A34A",6.0,2.1); pb_(sc,t,sto-.05,X+HX-.4,9.8,-1.5,("END",),"DC2626",5.4,2.1)
    elif t<b("i")-.12:
        s=eac-.05; x=X-HX+3.5 if t<s else X+HX-3.5; dave(sc,T(x,.12,1.8)@RY(.5 if t<s else -.35),"happy" if t<wai-.1 else "flat",UP if t<s else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t>wai-.1 else CHEER(t))
        if t>wai-.15: bub(sc,t,wai-.1,X+HX-2.2,8.4,.5,("...",),"14161F",4.0,2.0)
    elif t<b("j")-.12:
        for i in range(3): civ(sc,i+1,T(X-3.0+3.0*i,.12+.25*abs(sin(t*10+i)),3.2-.6*(i%2))@RY(.3-.3*i),"happy" if i!=1 else "shock",dict(la=(.3,.1,.3),ra=(1.7,-.2,.2)) if i==0 else dict(la=(2.9,-.5,1.8),ra=(2.9,-.5,1.8)) if i==1 else dict(la=(1.7,-.2,.2),ra=(.3,.1,.3)))
        pb_(sc,t,lst-.15,X,9.6,-2,("LOST THE PLOT",),"8B45E0",8.4,2.0)
    elif t<b("k")-.12:
        x0=X-HX+2.4; q1=E_(t,b("j")-.1,car1+.35); q2=E_(t,W("j","and",1)-.1,nxt+.2); q3=E_(t,W("j","so")-.15,nxt+.05); tcar(sc,x0-13*(1-q1)+16*q2,3.9,1,t); tcar(sc,x0-15+15*q3,3.9,2,t)
        dave(sc,T(X-HX+.2,.12,1.5)@RY(.75),"shock" if t<two-.2 else "happy",dict(la=(.4,.1,.5),ra=(1.7,.0,.1),iry=(lambda q:coin(sc,q@T(0,-.35,.1)@RX(pi/2),.42)) if t>two-.1 else None)); pb_(sc,t,two-.1,X-HX+1.2,8.9,-.5,("£2",) if t<nxt-.15 else ("£4",),"16A34A",3.8,2.0)
    elif t<b("l")-.12:
        cars_(sc,X,t); [dave(sc,T(X+q*(HX-3.0),.12,.8)@RY(.4*q),"happy",CHEER(t)) for q in((-1,))]; 
        pb_(sc,t,tho-.35,X,14.2,-3,("1,000+ CARS A DAY",),"16A34A",13.0,3.0,tou-.2)
        if t>tou-.4:
            for i in range(4): civ(sc,i+1,T(X-2.4+2.3*i,.1+.2*abs(sin(t*8+i)),-1.2-.7*(i%2)),"happy",dict(la=(1.7,-.3,.9),ra=(1.7,-.3,.9),iry=lambda q:cam3(sc,q@T(-.75,-.1,.2)@RX(1.65)@S(.62),t,.8*max(0,sin(t*9)-.75)*4)))
            pb_(sc,t,tou-.1,X+1,9.7,-3,("TOURISTS?!",),"C2410C",7.8,2.0)
    elif t<b("p")-.3:
        cars_(sc,X,t,5.); sheep(sc,X-1.9,.2,t,0,.0,1.35); sheep(sc,X+2.3,-.3,t,1,3.3,1.25); bub(sc,t,why+.05,X-.6,8.4,-1,("WHY?!",),"DC2626",6.0,2.4); 
    elif t<b("r")-.1:
        cars_(sc,X,t,10,7.7); n=int(150000*E_(t,b("p"),q16-.2)+13000*E_(t,q16-.2,W("q","three")+.2)) if t>b("q")-.3 else int(90000*E_(t,b("p")-.2,b("q")))
        m=T(X,9.0,-3); sc.bx(8.8,4.4,.5,m,"14161F",.2); plate(sc,m@T(0,1.15,.27),8.0,1.5,("NEEDS 150,000",),"DC2626" if n<150000 else "16A34A","FFFFFF",.6); plate(sc,m@T(0,-.75,.27),8.0,2.0,("{:,}".format(n),),"14161F","FFD23F",.8); [sc.bx(.4,7,.4,T(X+q*3.6,3.5,-3.2),"9AA2B2",.04) for q in(-1,1)]
        dave(sc,T(X-.3,.1,.7),"smirk" if n<150000 else "happy",dict(la=(.4,.1,.5),ra=(.5,.1,1.9)) if n<150000 else CHEER(t)); conf(sc,t,W("q","three"),X,1.5)
    elif b("s")-.4<t<b("t")+.3:
        cars_(sc,X,t); dave(sc,T(X-1.4,.1,.5),"happy",CHEER(t)); pb_(sc,t,bth-.2,X,13.0,-3,("NEAR BATH,","ENGLAND"),"1E3A8A",10.0,4.2,t14-.1); pb_(sc,t,t14-.05,X,11.4,-3,("2014",),"DC2626",7.0,3.0)
    elif t>b("u")-.4:
        dave(sc,T(X,.9,2.4),"happy",dict(la=(.4,1.1,1.0),ra=(.4,1.1,1.0)) if t<lov-.2 else UP); sc.bx(2.6,.9,2.0,T(X,.45,2.4),"8A5A33",.08)
        for i in range(8): c=i%4; x=(-4.2,-2.4,2.4,4.2)[c]; civ(sc,i,T(X+x+.4*(i//4),.1+.3*abs(sin(t*9+i)),2.2-2.2*(i//4)),"happy",CHEER(t,i))
        t>mny-.1 and [heart(sc,T(X-4.4+8.8*H(i),5.4+((t*1.6+4*H(i+2))%4.0),-1+2.4*H(i+4))@RY(.5*sin(t*3+i)),.5+.5*H(i+1)) for i in range(int(16*cl((t-mny)*1.2))+1)]
        pb_(sc,t,lov-.1,X,11.6,-3,("SO MUCH LOVE",),"DB2777",8.8,2.0)
def shop_(sc,t):
    X=P_; room(sc,X,"7C3AED","8A6B45",24); 
    for y in(5.2,8.0,10.8):
        sc.bx(11,.25,1.8,T(X,y,-6.2),"F4E1B8",.03)
        for i in range(7): x=X-4.8+1.6*i; k_=(i+int(y))%4; m=T(x,y+.12,-6.1); (sc.bx(1.0,1.2,.9,m@T(0,.6,0),CC[i%5],.06) if k_==0 else sc.cy(.45,1.3,m@T(0,.65,0),CC[(i+2)%5],n=16) if k_==1 else sc.sp(.6,.6,.6,m@T(0,.6,0),CC[(i+1)%5]) if k_==2 else crate(sc,m,.5))
    sc.bx(8.4,2.7,1.8,T(X,1.35,1.4),"22A45D",.08); sc.bx(8.8,.3,2.1,T(X,2.8,1.4),"FFFFFF",.05); sc.bx(1.8,1.3,1.2,T(X+2.6,3.55,1.4),"4B5563",.1); sc.bx(1.4,.6,.1,T(X+2.6,4.3,1.2)@RX(-.3),"22C55E",.03,emis=.6)
    dave(sc,T(X-.6,.9,-.8),"smirk" if t<shk else "happy",dict(la=(1.2,.2,.5),ra=(1.2+.6*abs(sin(t*8)),.2,.5)) if t<shk-.1 else UP); civ(sc,3,T(X-3.3,0,3.4)@RY(2.6),"happy")
    pb_(sc,t,cou-.35,X,10.0,-3.6,("COUNCIL?",),"1E3A8A",7.6,2.0,shk-.25); t>cou+.1 and t<shk-.25 and [sc.bx(7.6,.6,.4,T(X,10.0,-3.0)@S(P(t,cou+.1))@RZ(a),"DC2626",.05) for a in(-.24,.24)]; pb_(sc,t,shk-.15,X,9.4,-3.6,("SHOPKEEPER",),"C2410C",8.0,1.9)
def mixer(sc,m,t,on=True):
    sc.bx(3.4,.4,.4,m@T(0,.8,0),"14161F",.05); [sc.cy(.8,.4,m@T(q*1.5,.8,.9)@RX(pi/2),"14161F",n=20) for q in(-1,1)]; [sc.bx(.35,3.0,.35,m@T(q*1.7,2.2,0)@RZ(q*.1),"14161F",.04) for q in(-1,1)]
    d=m@T(0,3.5,.2)@RZ(.35)@RX(.35)@RY(t*4 if on else 0); sc.cy(1.7,1.7,d@T(0,-.3,0),"F97316",n=22,spec=.8); sc.cy(1.7,1.4,d@T(0,1.2,0),"F97316",.62,n=22,spec=.8); sc.cy(.95,.12,d@T(0,1.9,0),"2B2F38",n=20); [sc.bx(.16,1.9,.16,d@RY(a)@T(0,-.2,1.7),"FFD23F",.03) for a in np.arange(0,2*pi,pi/3)]
def moneyw(sc,t):
    X=M; sc.bx(28,.1,24,T(X,.02,-1),"8A6B45",0); sc.bx(28,22,.5,T(X,11,-7.6),"0F766E",.05)
    if t<b("r")-.5:
        mixer(sc,T(X+1.7,0,.6),t); dave(sc,T(X-2.4,0,1.5)@RY(.7),"flat" if t>hun else "smirk",dict(la=(1.9+.5*sin(t*9),.1,.3),ra=(1.9+.5*sin(t*9),.1,.3),iry=lambda q:bills(sc,q@T(0,-.2,.2),3)))
        for i in range(12): u=(t*1.3+i/12)%1; a=np.array([X-1.4,4.4,2.2]); c=np.array([X+1.1,5.2,1.1]); p=a+(c-a)*u; sc.bx(1.0,.1,.55,T(p[0],p[1]+2.4*sin(pi*u),p[2])@RZ(t*7+i)@RY(i),"4FBF70",.02)
        cash(sc,X-3.6,-3.4,1-.8*E_(t,b("c"),b("d")),0,.85); pb_(sc,t,hun-.2,X,10.1,-3,("£150,000",),"DC2626",8.6,2.4)
    elif t<b("t")-.5:
        f=1-E_(t,nr,frt+.3); cash(sc,X,-1.8,f,0,1.1); dave(sc,T(X,.0,2.2),"happy" if t<nr else "shock",CHEER(t) if t<nr else UP); h=P(t,rch-.2)
        t<nr and [star(sc,T(X-3.2+6.4*H(i),5.6+2.4*H(i+3),-.5)@RZ(t*2+i),.6*h) for i in range(5)]; pb_(sc,t,rch-.2,X,10.2,-3,("RICH?",),"16A34A",6.0,2.2,nr-.1); pb_(sc,t,nr-.08,X,10.2,-3,("NOPE.",),"DC2626",6.4,2.2,frt-.15); pb_(sc,t,frt-.1,X,10.2,-3,("RUNNING COSTS",),"DC2626",8.6,2.0)
        for i in range(8): u=(t*1.4+i/8)%1; t>nr and t<frt+.5 and sc.bx(1.1,.1,.6,T(X-3+6*H(i)+5*u*(1 if i%2 else -1),2+8*u,0)@RZ(t*8+i)@RX(i),"4FBF70",.02)
    else:
        pig(sc,T(X+2.0,0,.8)@RY(-.6),1.5); m=T(X-1.9,0,1.8)@RY(.25); dave(sc,m,"sad" if t>ten else "flat",dict(la=(.3,.5,.9),ra=(.3,.5,.9))); [sc.bx(.5,.6,.15,m@T(q*1.1,1.6,.25)@RZ(q*.5),"FFFFFF",.05) for q in(-1,1)]; [sc.sp(.09,.07,.09,T(X-1.9+1.2*sin(t*4+i*2),6.6+.4*sin(t*5+i),1.8),"14161F") for i in range(3)]
        pb_(sc,t,ten-.2,X,9.6,-3,("- £10,000",),"DC2626",8.4,2.3)
def housew(sc,t):
    X=Hs; sc.bx(30,.1,24,T(X,.02,-1),"62BE46",0); w_=.05*sin(t*16)*(1 if wro<t<sel+.4 else 0); hous(sc,T(X+.6,0,-2.6)@RZ(w_),1.35); [stage.tree(sc,X+q*8.5,-6,1.1,i) for i,q in enumerate((-1,1))]; sc.bx(2.0,.08,7,T(X-.2,.06,3.5),"D1D5DB",.02)
    dave(sc,T(X-2.6,0,2.8)@RY(.35),"flat" if t<sel-.2 else "shock",dict(la=(.4,.1,.5),ra=(.5,.1,1.9)) if t<sel-.2 else UP)
    t>sel-.3 and (sc.bx(.3,5.4,.3,T(X+1.9,2.7*P(t,sel-.2),2.4),"8A5A33",.03),board(sc,T(X+1.8,5.6,2.6)@S(P(t,sel-.15))@RZ(.05*sin(t*6)),("FOR SALE?",),"DC2626",4.2,1.8)); pb_(sc,t,wro-.2,X,11.2,-1,("GULP.",),"8B45E0",6.0,2.0,sel-.3)
def council(sc,t):
    X=Cn; room(sc,X,"94652F","6B4A2F",24); [sc.bx(2.4,3.6,.2,T(X+x,8.2,-7.0),"7CC4F0",.04,emis=.2) for x in(-4.4,4.4)]
    sc.bx(8.6,2.6,2.2,T(X,1.3,1.4),"6B3E1F",.08); sc.bx(9.0,.3,2.5,T(X,2.75,1.4),"8A5A33",.05); banker(sc,T(X,1.0,-1.0),"flat" if t<nop-.1 else "shock",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<nop-.1 else UP)
    m=T(X+2.9,2.9,1.6); [sc.bx(2.2,.12,1.5,m@T(0,.1+.75*j,0),"9AA2B2",.03) for j in range(2)]; [sc.bx(.1,.9,.1,m@T(q*1.0,.45,zz),"9AA2B2",.02) for q in(-1,1) for zz in(-.65,.65)]; plate(sc,m@T(0,.45,.8),1.7,.55,("EMPTY",),"FFFFFF","DC2626",.5,160); phone(sc,T(X-2.9,3.4,1.6)@RX(-1.1),t,.45,False); [sc.bx(.9,.05,.05,T(X+2.9+.8*sin(i*2),4.4+.7*H(i),1.6)@RZ(i),"E5E7EB",.01) for i in range(5)]
    pb_(sc,t,ask-.2,X,10.4,-3.4,("DID HE ASK?",),"1E3A8A",8.2,2.0,nop-.2); pb_(sc,t,nop-.12,X,9.7,-3.4,("NOPE.",),"DC2626",6.6,2.2); puff(sc,t,nop,(X,9.7,-2),12,CC,8)
def realroad(sc,t):
    X=R; fix=t>b("p"); q=0 if fix else E_(t,crk-.15,crk+.25); q2=0 if fix else E_(t,mov-.1,mov+.4)
    hill(sc,X-4,-16,22,13,"5DB846"); hill(sc,X+14,-20,18,9,"6FCB50")
    for s in(-1,1):
        m=T(X+s*((0 if fix else .05)+.55*q),(.75*q+.55*q2)*(s>0),0)@RZ(-.03*(q+q2)*(s>0)); sc.bx(14,2.2,8.4,m@T(s*7,-.95,2.4),"3B3F4A",.06); [sc.bx(1.8,.04,.28,m@T(s*(1.6+3*i),.17,2.6),"FFF3C4",0) for i in range(5)]; sc.bx(14,.3,1.2,m@T(s*7,.2,-2.2),"B1B8C4",.05)
    if not fix:
        q>0 and sc.bx(1.6,.1,8.4,T(X,.0,2.4),"1A120C",0); [sc.bx(.9*q,.12,.35,T(X-1.4+.12*((i*7)%5),.2,-1.4+.9*i)@RY(.6*(-1)**i),"14161F",.02) for i in range(9) if q>.05]
        tcar(sc,X-4.6,3.6,1,t,1,"shock" if t>crk-.1 else "flat"); civ(sc,4,T(X+2.9,.15+.7*q+.5*q2,.2)@RY(-.4),"shock",UP); pb_(sc,t,crk-.12,X,10.2,-2,("CRACKED!",),"DC2626",7.6,2.1,sht-.2)
        if t>sht-.3: g=P(t,sht-.2); [sc.bx(8.6,.8,.35,T(X,y,5.0)@S(g),"FFFFFF",.05) for y in(1.3,)]; [sc.bx(.8,.82,.4,T(X-3.6+1.45*i,1.3,5.0)@S(g)@RZ(.3),"DC2626",.03) for i in range(6)]; pb_(sc,t,sht-.12,X,10.2,-2,("ROAD SHUT",),"DC2626",8.0,2.2)
        [sc.bx(.5,.5,.5,T(X+6*H(i)-3,.4+3*((t*1.2+H(i))%1),-1.5+2*H(i+3))@RY(t*5+i),"7C5330",.06) for i in range(8) if crk<t<sht]
    else:
        [k.person(sc,T(X-2.8+2.8*i,.15+.25*abs(sin(t*9+i)),1.6),"F97316","happy",i,CHEER(t,i),hat="cap") for i in range(3)]; conf(sc,t,fxd,X,2); pb_(sc,t,cc-.1,X,10.4,-2,("REAL ROAD: FIXED",),"16A34A",8.6,1.9,ear-.2); pb_(sc,t,ear-.15,X,10.4,-2,("A MONTH EARLY!",),"DC2626",8.6,2.0)
def detour(sc,t):
    X=Wd; sc.bx(28,.1,20,T(X,.02,-1),"0EA5A4",0); sc.bx(28,22,.5,T(X,11,-7.6),"0369A1",.05); m=T(X,8.0,-3.4); sc.bx(9.0,9.4,.4,m,"8A5A33",.1); sc.bx(8.4,8.8,.1,m@T(0,0,.2),"7DBB4F",.02)
    pts=[(-3.2,-2.6),(-3.3,0),(-2.6,2.6),(-1.0,3.4),(-.2,1.6),(-1.2,.4),(.2,-.6),(1.2,1.0),(1.0,3.0),(2.6,3.2),(3.2,1.0),(2.4,-.6),(3.2,-2.6)]; f=PC(np.arange(len(pts)),np.array(pts),axis=0); q=E_(t,b("n")-.1,fou+.5)
    for i in range(70):
        if i/70<=q: x,y=f(i/70*(len(pts)-1)); sc.sp(.24,.24,.08,m@T(x,y,.3),"DC2626",emis=.3)
    sc.bx(6.2,.3,.08,m@T(0,-2.6,.28),"9AA2B2",.02); [sc.bx(1.2,.3,.1,m@T(0,-2.6,.36)@RZ(a),"DC2626",.02) for a in(-.7,.7)]; [sc.sp(.42,.42,.2,m@T(q_*3.2,-2.6,.35),"FFFFFF",emis=.3) for q_ in(-1,1)]
    u=cl((t-b("n"))/(b("o")-b("n"))); x,y=f(u*(len(pts)-1)); sc.bx(.95,.55,.35,m@T(x,y,.55),"2B6BF3",.08); sc.bx(.5,.3,.36,m@T(x,y+.35,.55),"BFE8FF",.05)
    civ(sc,2,T(X-3.1,0,1.6)@RY(.35),"flat" if t<hou-.3 else "shock",dict(la=(.4,.1,.5),ra=(2.3,.1,.3)) if t<hou-.3 else UP); pb_(sc,t,fou-.15,X+.3,12.2,-1.6,("14 MILES",),"DC2626",7.4,2.1,hou-.35); pb_(sc,t,hou-.25,X+.3,12.2,-1.6,("1 HOUR!",),"DC2626",7.2,2.1); clock(sc,T(X+2.5,3.0,1.2),t,(t*.9)%1,1.25)
def pint(sc,m,s=1.): m=m@S(s); sc.cy(.42,1.3,m@T(0,.65,0),"F5B700",1.2,n=16,emis=.15); sc.cy(.54,.3,m@T(0,1.4,0),"FFFDF5",n=16)
def pubw(sc,t):
    X=B_; room(sc,X,"8C2F1B","5B3A1E",24); [sc.bx(.5,18,.4,T(X+x,9,-7.0),"3A2415",.04) for x in(-7,7)]; sc.bx(10,.3,1.4,T(X,7.4,-6.4),"3A2415",.03); [sc.cy(.32,1.3,T(X-4.2+1.05*i,8.2,-6.4),CC[(i*3)%5],.8,n=12) for i in range(9)]; sc.lights+=[(X,9.5,2,.7,.55,.35,14)]
    sc.bx(7.6,.35,2.8,T(X,2.6,1.6),"8A5A33",.08); [sc.bx(.5,2.5,.5,T(X+q*3.0,1.25,1.6),"5B3A1E",.05) for q in(-1,1)]; [pint(sc,T(X+x,2.8,2.0),1.0) for x in(-2.7,0.9,2.9)]
    v=t>fine-.1; dave(sc,T(X-.4,1.0,-.8),"flat" if not v else "happy",dict(la=(1.0,.1,1.0),ra=(1.7,-.2,1.9)) if not v else dict(la=(1.2,.1,.6),ra=(2.9,.1,.1))); [vill(sc,i,T(X+x,1.0,-.9)@RY(-.2*x/3),"happy" if not v else "shock") for i,x in enumerate((-3.4,3.0))]
    pb_(sc,t,pub-.25,X,10.4,-3,("THE PUB",),"C2410C",6.6,2.0,fine-.2)
    if v: g=P(t,fine-.05); bulb(sc,T(X-.3,8.0,-.4)@S(.8*g)); [sc.bx(.14,.7,.14,T(X-.3,10.0,-.5)@RZ(a+t)@T(0,2.1,0)@S(g),"FFD23F",.03,emis=.8) for a in np.arange(0,2*pi,pi/4)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,190,L=1200,road=False); clouds(sc,t,cx)
    if cx>A+30: city(sc,t,cx,20,n=60,x0=40,skip=[(R-30,R+30),(Wd-16,Wd+16),(B_-16,B_+16),(M-16,M+16),(P_-16,P_+16),(Cn-16,Cn+16)])
    for x,f,r in((A,field,30),(P_,shop_,8),(M,moneyw,10),(Hs,housew,14),(Cn,council,8),(R,realroad,14),(Wd,detour,8),(B_,pubw,8)):
        if abs(x-cx)<12+r: f(sc,t)
    sh=(0,0,0)
    for q in(tin,nop,crk,sht,nr): sh=add(sh,shake(t,q,.2,.3))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("machine",.1),("machine",1.2),("pop",fld-.3),("whoosh",b("b")),("pop",cou-.3),("crash",cou+.15),("ding",shk),("whoosh",b("c")),("machine",b("c")+.3),("boom",hun),("whoosh",b("d")),("squeak",wro),("down",wro+.1),("pop",sel-.1),("whoosh",b("e")),("pop",ask-.1),("boom",nop),("whoosh",b("f")),("cheer",fin),("squeak",tin),("whoosh",tin-.4),("steps",b("g")+.2),("steps",fiv),("ding",sta),("whoosh",sto-.2),("ding",sto),("whoosh",b("h")),("boom",hut_),("whoosh",eac-.2),("boom",eac),("sad",wai),("whoosh",b("i")),("crowd",lst-.2),("whoosh",b("j")),("horn",car1),("coins",two),("horn",W("j","so")),("coins",nxt),("whoosh",b("k")),("horn",tho),("ding",tho),("whoosh",tou-.2),("click",tou+.1),("click",tou+.5),("click",tou+.9),("whoosh",b("l")),("pop",why),("squeak",fd2),("whoosh",b("m")),("crash",crk),("boom",mov),("boom",sht),("whoosh",b("n")),("up",fou-.3),("bell",hou),("whoosh",b("o")),("crowd",pub-.4),("ding",fine),("pop",bld),("whoosh",b("p")),("horn",p15),("up",b("q")),("cheer",W("q","three")),("whoosh",b("r")),("coins",rch),("boom",nr),("down",frt),("whoosh",cc-.3),("ding",fxd),("cheer",fxd+.1),("pop",ear),("whoosh",b("s")),("ding",bth),("horn",t14),("whoosh",b("t")),("sad",ten),("whoosh",b("u")),("pops",mny),("cheer",lov),("whoosh",b("v")),("pop",fv),("squeak",onl),("ding",pot),("cheer",pot+.2)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print(round(END,1)); stage.main()
