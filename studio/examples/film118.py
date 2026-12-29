import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
two=W("a","two"); gua=W("a","bodyguards"); nob=W("a","nobody"); pho=W("b","photographers"); job=W("b","job"); cha=W("b","chase"); hel=W("c","helpers"); beh=W("c","behind"); cli=W("c","clipboards")
ric=W("d","rich"); nop=W("d","nope"); stu=W("d","student"); one=W("d","one"); dan=W("e","danger"); no2=W("e","nope"); hai=W("e","hair"); nig=W("f","night"); sun_=W("f","sunglasses"); drk=W("f","dark"); tvb=W("g","tv"); wk2=W("g","walks",1); oth=W("g","other")
f1,f2,f3=[W("h","flash",i) for i in range(3)]; few=W("i","few"); cr1=W("i","crowd"); cr2=W("i","crowd",1); rbg=W("i","really"); pto=W("j","photo"); hun=W("j","hundred"); hdl=W("x","hardly"); phs=W("x","phones"); mat=W("k","mate"); who=W("k","who"); spi=W("l","spider"); was=W("m","wasn't"); hrd=W("n","heard"); sng=W("n","song"); gt=W("o","hasn't"); so2=W("o","song")
kno=W("p","knows"); bec=W("p","because"); nb2=W("p","nobody",1); fnd=W("q","find"); lok=W("q","look"); fa1=W("q","famous"); fa2=W("q","famous",1); wor=W("r","worked"); ngt=W("r","night"); sgs=W("s","songs"); fil=W("s","films"); blk=W("s","blokes"); srs=W("s","serious"); nyc=W("t","new"); onl=W("u","online"); mil=W("u","millions"); act=W("v","actually"); fm1=W("v","famous"); fm2=W("v","famous",1); frr=W("v","for")
A,D,F,H_,S_,M,Pq,C_,U_=0.,56.,112.,168.,224.,272.,320.,368.,416.
CAM=autocam([(0,A+.2,18,5.2,1.4),(gua-.05,A,19.5,5.8),(nob-.35,A+4.6,15.5,4.4),(b("b")-.1,A-6,18.5,5.4),(job-.1,A-8.4,15,5.0),(cha-.2,A-4.5,21,6.4),(b("c")-.1,A-6.6,16,5.2),(beh-.1,A-3.4,21,6.4),(cli-.15,A-6.8,13.5,4.8),
(b("d")-.1,D,18.5,5.6),(stu-.15,D,16,5.4),(b("e")-.1,D,19,5.8),(no2-.1,D,15.5,5.4),(hai-.3,D,14,6.2),(b("f")-.1,F-14,19,6.2),(sun_-.2,F-14,13.5,5.4),(drk-.15,F-13.2,17,5.8),(b("g")-.1,F-1.0,28.5,8.6),(wk2-.1,F+1.4,24,7.8),(oth-.1,F+5,17,5.8),
(b("h")-.1,H_,16.5,5.6),(f2-.05,H_-.3,14.5,5.4),(b("i")-.1,H_,19,6.0),(cr1-.3,H_,20.5,6.6),(rbg-.1,H_,25,8.0),(b("j")-.1,H_,16.5,5.6),(W("j","he")-.1,H_,19.5,6.4),(b("x")-.1,H_,21.5,7.0),(phs-.35,H_,18,6.2),(b("k")-.1,H_+14,18.5,5.9),(who-.1,H_+14,16,5.6),
(b("l")-.1,H_+14.8,15.5,5.6),(b("m")-.1,S_,16.5,5.8),(b("n")-.1,H_+14.8,16,5.6),(b("o")-.1,M,20,6.2),(so2-.1,M,16,5.6),(b("p")-.1,H_,22,7.0),(bec-.1,H_,15.5,5.6),(b("q")-.1,Pq,19,6.4),(lok-.15,Pq,20.5,7.2),(b("r")-.1,H_,20,6.6),(ngt-.35,H_,23.5,7.8),
(b("s")-.1,C_,19,6.0),(blk-.3,C_,17.5,5.6),(W("s","and")-.05,C_,16,5.3),(srs-.05,C_,12.5,5.0),(b("t")-.1,H_,26,8.8),(b("u")-.1,U_,21.5,7.0),(mil-.2,U_,19.5,7.0),(b("v")-.1,C_+20,20,6.4),(fm1-.2,C_+20,17.5,6.2),(frr-.1,C_+20,20.5,6.6)],END)
SPD=3.4
def shades(sc,h): sc.bx(1.42,.12,.12,h@T(0,.3,.68),"14161F",.02); [sc.bx(.6,.42,.12,h@T(q*.34,.13,.72),"14161F",.1,spec=1.8) for q in(-1,1)]; [sc.bx(.2,.06,.04,h@T(q*.34-.1,.22,.8),"9CCBF0",.01,emis=.4) for q in(-1,1)]
def spikes(sc,h,s=1.):
    for i in range(11): x=-.6+.12*i; z=.28*((i%3)-1); sc.cy(.27,1.25*s*(1+.25*sin(i*2.1)),h@T(x,.72+.45*s,z)@RZ(-x*.75)@RX(z*.5),"5B2A12",.03,n=8)
def dstar(sc,m,kind="smirk",pose=None,gl=True,s=1.):
    h=k.person(sc,m,"F07A1A",kind,0,pose,hair="5B2A12"); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("DAVE",),300,120,"FFFFFF","14161F"),.3); spikes(sc,h,s); gl and shades(sc,h); return h
def bguard(sc,m,i=0,pose=None,kind="angry"): 
    m=m@S(1.12); h=k.person(sc,m,"17171C",kind,(2,0)[i%2],pose,hair=("14161F","D9A441")[i%2],legs="17171C"); shades(sc,h); q=h@T(0,-.66,0); sc.bx(.55,1.0,.06,q@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.18,.85,.08,q@T(0,-.55,.54),"DC2626",.02); sc.sp(.1,.14,.1,h@T(.7,0,.1),"FFFFFF"); return h
def snap(sc,i,m,t,legs=None,on=True,rate=2.2):
    u=(t*rate+i*.37)%1; p=dict(la=(1.75,-.25,.55),ra=(1.75,-.25,.55)); p.update({q:v for q,v in(legs or {}).items() if q in("ll","rl","lean")}); h=k.person(sc,m,("0F766E","7C2D5B","4B5563","1D4ED8")[i%4],"happy",(i*2)%5,p,hair=HAIR[i%5],hat="cap" if i%2 else None); cam3(sc,h@T(0,.02,1.05)@S(.95),t,(1-u/.22)*1.25 if on and u<.22 else 0)
def aide(sc,i,m,t,legs=None):
    p=dict(la=(1.2,-.1,1.0),ra=(1.35+.12*sin(t*16),-.3,1.0),ily=lambda q:(sc.bx(1.5,1.9,.12,q@T(.25,-.75,.35)@RX(-.9),"8A5A33",.04),sc.bx(1.3,1.6,.14,q@T(.25,-.8,.38)@RX(-.9),"FFFFFF",.02),sc.bx(.6,.2,.2,q@T(.25,.05,.0)@RX(-.9),"9AA2B2",.03))); p.update({q:v for q,v in(legs or {}).items() if q in("ll","rl")}); h=k.person(sc,m,("DB2777","0891B2")[i%2],"flat",(1,3)[i%2],p,hat="bun" if i%2 else None,hair=("111111","D9A441")[i%2]); [sc.cy(.27,.06,h@T(q*.29,.12,.7)@RX(pi/2),"14161F",n=16) for q in(-1,1)]
def pigeon(sc,m,t,s=1.): m=m@S(s); sc.sp(.62,.5,.9,m@T(0,.8,0),"8A8F99"); hh=m@T(0,1.45,.65+.1*sin(t*11)); sc.sp(.36,.4,.36,hh,"6B7A8F"); sc.sp(.4,.3,.36,m@T(0,1.15,.5),"3FA37A",spec=1.2); sc.bx(.14,.12,.35,hh@T(0,-.03,.42),"F5B700",.03); [sc.sp(.09,.1,.06,hh@T(q*.24,.1,.26),"FFFFFF") or sc.sp(.05,.06,.05,hh@T(q*.27,.1,.31),"14161F") for q in(-1,1)]; sc.bx(.6,.12,.8,m@T(0,.85,-1.0)@RX(.2),"6B7280",.04); [sc.bx(.08,.5,.08,m@T(q*.2,.25,.1),"F97316",.02) for q in(-1,1)]
def house(sc,x,z,i): c=("F59E0B","38BDF8","F472B6","A3E635","C084FC","FB7185")[i%6]; sc.bx(6.4,8.6,5,T(x,4.3,z),c,.08); sc.bx(5.0,5.0,4.9,T(x,8.6,z)@RZ(pi/4)@S(.9),c,.02); [sc.bx(5.6,.45,5.8,T(x+q*2.0,10.4,z)@RZ(-q*.785),"7C2D12",.04) for q in(-1,1)]; sc.bx(1.4,2.8,.15,T(x-1.6,1.4,z+2.55),"5B3A1E",.04); [sc.bx(1.5,1.6,.15,T(x+dx,y,z+2.55),"DFF3FF",.04,emis=.15) for dx,y in((1.4,2.4),(-1.5,6.0),(1.4,6.0))]
def street(sc,t):
    X=A; s=t*SPD; w_=70; sc.bx(w_,.1,9.5,T(X,.0,5.6),"3B3F4A",0,spec=.05); sc.bx(w_,.3,7.4,T(X,.0,-.6),"B1B8C4",.05); [sc.bx(.08,.04,7.2,T(X-w_/2+((3.5*i-s)%w_),.16,-.6),"8E96A3",0) for i in range(20)]; [sc.bx(2.4,.05,.3,T(X-w_/2+((5*i-s)%w_),.08,6.2),"FFF3C4",0) for i in range(14)]
    for i in range(7): x=X-w_/2+((10*i-s)%w_); house(sc,x,-9.5,i); stage.tree(sc,x+5,-5.6,.75,i)
    ph=t*8.5; wl=lambda q,a=.62:walk(ph+q,a); y=lambda q:.15+.1*abs(sin(ph+q))
    dstar_=lambda m,kd,p:dave(sc,m,kd,p)
    near=t<b("b")+.6; pr=nob-.3<t<b("b")+.3
    dstar_(T(X,y(0),.6)@RY(.95),"smirk",wl(0))
    for i,(x,z) in enumerate(((2.9,.2),(-2.7,.4))):
        w0=wl(1.3*i+1); w0["la" if i==0 else "ra"]=(1.6+.15*sin(t*9),.5,.1); i==0 and w0.update(ra=(1.5,.25,.1)); bguard(sc,T(X+x,y(1.3*i),z)@RY((1.2 if i==0 else -.2)+.45*sin(t*3.5+i*2)),i,w0)
    px=X+6.3 if t<nob else X+6.3+9*E_(t,nob+.35,nob+.9); py=.15+(5*E_(t,nob+.35,nob+.9)); t<b("b")+.4 and pigeon(sc,T(px,py,1.6)@RY(-1.1),t,.9)
    pb_(sc,t,two-.1,X,9.2,-1.6,("2 BODYGUARDS",),"14161F",7.6,1.7,nob-.4); pb_(sc,t,nob-.1,X+4.9,7.6,-.8,("NOBODY",),"DC2626",4.8,1.5,b("b")-.05)
    if t>b("b")-.4:
        c=t>b("c")-.12; 
        for i in range(3):
            xx=X-7.4-2.3*i if not c else X+6.6+2.2*i; q=E_(t,pho-.6+.1*i,pho+.1+.1*i); r=run(t*15+i*1.7); xx-=(1-q)*5; near2=E_(t,cha-.1,cha+.5) if not c else 0; snap(sc,i,T(xx+1.6*near2,.15+.3*abs(sin(t*15+i)),.2+1.0*(i%2))@RY(.95 if not c else -.95),t,dict(ll=r["ll"],rl=r["rl"]))
        pb_(sc,t,job-.1,X-8.4,8.6,-1.4,("PAID TO CHASE",),"8B45E0",6.6,1.6,cha-.1) if not c else 0
        pb_(sc,t,cha-.05,X-4.5,10.4,-1.4,("COME BACK!",),"DC2626",6.6,1.7,b("c")-.1)
        if c:
            for i in range(2): q=E_(t,b("c")-.1+.1*i,hel); aide(sc,i,T(X-5.7-2.3*i-4*(1-q),y(i),.5+.6*i)@RY(.8),t,wl(i*1.4))
            pb_(sc,t,hel-.1,X-6.6,8.4,-1.4,("2 HELPERS",),"DB2777",6.0,1.6,beh-.1); pb_(sc,t,cli-.1,X-6.8,7.4,-1.4,("VERY BUSY",),"DB2777",5.0,1.4)
def dorm(sc,t):
    X=D; room(sc,X,"0E7490","8A6B45",26); plate(sc,T(X-4.0,9.6,-7.1),3.4,4.4,("ROCK","BAND"),"F59E0B","14161F",.2) if 0 else None
    sc.bx(5.4,1.0,2.6,T(X+1.2,.7,-3.2),"8B45E0",.2); sc.bx(5.4,.5,2.4,T(X+1.2,1.4,-3.2),"E9D5FF",.2); sc.bx(1.6,.5,1.8,T(X-.6,1.8,-3.2),"FFFFFF",.2); [sc.bx(1.8,.32,1.3,T(X-3.6+.1*sin(i*3),.2+.33*i,-1.2)@RY(.25*sin(i*2)),CC[i%5],.04) for i in range(8)]
    e=t>b("e")-.1; hh=t>hai-.12
    if not e:
        wal=dict(la=(1.3,-.1,.9),ra=(1.3,-.1,.9)); h=dave(sc,T(X-.2,0,1.4)@RY(.1*sin(t*3)),"flat" if t<stu else "happy",wal if t<stu-.1 else dict(la=(.4,.1,.5),ra=(2.7,.2,.2),iry=lambda q:sc.bx(1.5,2.0,.5,q@T(0,-.3,0),"DC2626",.05)))
        if t<stu-.1: sc.bx(1.7,1.0,.1,T(X-.2,3.3,3.2)@RX(-.3),"8A5A33",.04); sc.bx(1.7,1.0,.1,T(X-.2,2.6,3.4)@RX(.6),"6B3E1F",.04); [sc.sp(.09,.07,.09,T(X-.2+.8*sin(t*6+i*3),4.2+.5*sin(t*5+i*2),3.4),"14161F") for i in range(2)]
        pb_(sc,t,ric-.1,X,9.0,-1.8,("RICH?",),"16A34A",5.6,2.0,nop-.05); pb_(sc,t,nop-.05,X,9.0,-1.8,("NOPE",),"DC2626",5.6,2.0,stu-.15); pb_(sc,t,stu-.1,X,8.9,-1.8,("STUDENT",) if t<one-.35 else ("STUDENT, 21",),"2B6BF3",7.0,1.9)
    else:
        q=E_(t,b("e")-.1,dan); 
        for i,s in enumerate((-1,1)): calm=t>no2-.05; bguard(sc,T(X+s*(2.9+5*(1-q)),.35*abs(sin(t*11+i))*(not calm),1.0)@RY(-s*.3+(.9*s*sin(t*7) if not calm else 0)),i,dict(la=(1.6,.1,1.3),ra=(1.5,.1,1.5)) if not calm else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
        pb_(sc,t,dan-.1,X,9.0,-1.8,("DANGER?",),"DC2626",6.6,2.0,no2-.05); pb_(sc,t,no2-.05,X,9.0,-1.8,("NOPE",),"16A34A",5.6,2.0,hai-.25)
        if not hh: dave(sc,T(X,0,1.8),"shock" if t<no2 else "smirk",UP if t<no2 else None)
        else:
            u=t-hai+.12; g=back_(u/.35); dstar(sc,T(X,0,1.8),"shock",dict(la=(1.5,1.1,.9),ra=(1.5,1.1,.9)),False,max(.1,1.15*g)); cp=T(X+3.0*u,6.4+9*u-9*u*u,2.0)@RZ(-6*u); sc.bx(1.4,.42,1.4,cp,"F07A1A",.14); sc.bx(1.2,.1,.6,cp@T(0,-.16,.9),"F07A1A",.04); pb_(sc,t,hai-.02,X,9.4,-1.8,("BOING!",),"F59E0B" if 0 else "C2410C",6.0,1.9)
def lamp(sc,x,z,h=9.): sc.cy(.2,h,T(x,h/2,z),"3B3F4A",n=10); sc.bx(1.9,.25,.5,T(x+.8,h,z),"3B3F4A",.05); sc.sp(.42,.3,.42,T(x+1.5,h-.25,z),"FFE9A8",emis=1.6)
def night_ground(sc,X,w_=30): sc.bx(w_,.3,10,T(X,.0,.6),"7C869A",.05); sc.bx(w_,.1,8,T(X,.0,9.6),"2B2F3A",0); [sc.bx(.08,.04,10,T(X-w_/2+3*i,.17,.6),"626B7D",0) for i in range(int(w_/3))]
def tvst(sc,t):
    X=F; night_ground(sc,X-4,54); Y=X-14
    if t<b("g")+.3:
        [stage.tower(sc,Y-10+7*i,-13-2*(i%2),6.4,9.5+3.5*H(i),("6B7FB0","8A6FA8","5B8AA0","9A7A8A")[i%4],i,True) for i in range(4)]; sc.sp(2.6,2.6,2.6,T(Y+2.9,18.6,-20),"FFF6D8",emis=1.6); [star(sc,T(Y-5+10*H(i),13.5+6*H(i+4),-18),.3+.12*sin(t*4+i)) for i in range(7)]; lamp(sc,Y+4.0,.8,8.)
        g=E_(t,sun_-.15,sun_+.2); bonk=t>drk+.12; wx=Y-1.6+ (3.6*E_(t,drk-.35,drk+.12)); p=dict(la=(.4,.1,.5),ra=(2.2,-.25,1.7)) if t<sun_+.5 else walk(t*9,.6) if not bonk else UP
        h=dstar(sc,T(wx-.4*(E_(t,drk+.12,drk+.4)),0,1.0)@RY(.15 if t<drk-.35 else .8),"smirk" if not bonk else "shock",p,g>.95); g<=.95 and t>sun_-.35 and shades(sc,h@T(0,1.6*(1-g)+.0,.5*(1-g)))
        pb_(sc,t,nig-.15,Y,10.0,-1.8,("FRIDAY NIGHT",),"1E3A8A",7.4,1.8,sun_-.2); pb_(sc,t,drk+.1,Y+.9,8.6,-1.0,("BONK!",),"DC2626",5.0,1.8); bonk and [star(sc,T(Y+1.8+1.5*math.cos(t*7+i*2.1),6.9+.2*sin(t*5),1.0+1.0*sin(t*7+i*2.1)),.4) for i in range(3)]
        return
    sc.bx(15,15,7,T(X,7.5,-5.4),"4C5B8C",.1); [sc.bx(1.9,1.5,.12,T(X-5.4+2.7*i,8.2+2.4*j,-1.86),"FFE08A" if (i*3+j*5)%4 else "2A3350",.03,emis=.7 if (i*3+j*5)%4 else 0) for i in range(5) for j in range(3)]; board(sc,T(X,15.8,-2.4),("TV STUDIOS",),"DC2626",10.0,2.4); telly(sc,T(X,16.8,-3)@S(1.6)) if 0 else None
    for q,ls in((-1,"IN"),(1,"OUT")): sc.bx(3.2,5.4,.3,T(X+q*4.6,2.7,-1.8),"FFE9A8",.03,emis=.7); sc.bx(3.8,.5,1.8,T(X+q*4.6,5.7,-1.2),"DC2626",.08); board(sc,T(X+q*4.6,6.8,-1.2),(ls,),"16A34A" if q<0 else "2B6BF3",2.4,1.1)
    t0,t1=b("g")-.1,W("g","building"); 
    if t<t1+.1: q=E_(t,t0,t1-.05); z=2.6-4.6*E_(t,t1-.35,t1+.05); dstar(sc,T(X-9.4+4.8*q,.15+.1*abs(sin(t*11)),z)@RY(1.2 if t<t1-.3 else 2.9),"smirk",walk(t*11,.7))
    elif t>oth-.45: q=E_(t,oth-.4,oth+.2); dstar(sc,T(X+4.6+.5*E_(t,oth+.1,b("h")),.15+.1*abs(sin(t*9)),-2.0+4.4*q),"smirk",walk(t*9,.7))
    if t>oth-.1: [bguard(sc,T(X+4.8+q*(2.4),.15,1.2),i,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))) for i,q in enumerate((-1,1))]
def fans(sc,X,t,n,t0s,mode=0,z0=-2.4,skipc=()):
    """rows of fans behind him on steps"""
    for i in range(n):
        r=0; c=i
        while c>=6: c-=6; r+=1
        g=P(t,t0s(i)); 
        if t<t0s(i)-.08: continue
        x=X-6.0+2.4*c+(r%2)*1.0-.3; y=.15+1.25*r; z=z0-2.0*r; r and c==0 and sc.bx(17,y,2.0,T(X,y/2,z),"4B5569",.03)
        ps=CHEER(t,i) if mode==0 else dict(la=(.4,.1,.5),ra=(2.2+.1*sin(t*7+i),.0,.5),iry=lambda q:ph_(sc,q@T(0,-.2,.2)@RX(.4),t,i)) if mode==1 else dict(la=(1.2,-.4,1.3),ra=(2.05,-.35,1.45)) if mode==2 else None
        civ(sc,i+1,T(x,y+.35*abs(sin(t*9+i*1.7))*(mode==0),z)@S(g),"happy" if mode<2 else "flat",ps)
        mode==2 and i%2==0 and board(sc,T(x,y+6.2+.15*sin(t*5+i),z+.6),("?",),"8B45E0",1.3,1.3)
def ph_(sc,m,t,i): sc.bx(.75,1.4,.14,m,"14161F",.08); sc.bx(.63,1.2,.06,m@T(0,0,-.08),"38BDF8",.02,emis=.5); u=(t*1.7+i*.41)%1; u<.15 and sc.sp(.45,.45,.2,m@T(0,.5,.12),"FFFFFF",emis=2.2)
def bgn(sc,X,t):
    night_ground(sc,X+7,46); [stage.tower(sc,X-16+7.4*i,-19-3*(i%2),6.8,20+9*H(i+2),("6B7FB0","8A6FA8","5B8AA0","9A7A8A","7A86C0")[i%5],i,True) for i in range(7)]; [lamp(sc,X+x,-4.6 if x<9 else -5.5,10) for x in(-8.4,20.5)]
def carpet(sc,X,z0=-3,z1=9,w_=4.2): sc.bx(w_,.1,z1-z0,T(X,.2,(z0+z1)/2),"DC2626",.02)
def hot(sc,t):
    X=H_; bgn(sc,X,t); big=t>b("p")-.3; HS=dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))
    if t<b("i")+.0:
        carpet(sc,X); q=E_(t,b("h")-.2,b("i")); dstar(sc,T(X,.2+.1*abs(sin(t*8)),-2+3.6*q),"smirk",walk(t*8,.6)); [bguard(sc,T(X+s*2.5,.15+.1*abs(sin(t*8+i)),-2.4+3.2*q)@RY(s*.3),i,walk(t*8+1+i,.5)) for i,s in enumerate((-1,1))]
        for i,(x,z,r) in enumerate(((-4.6,2.4,1.9),(4.6,2.4,-1.9),(-5.0,-.6,1.4),(5.0,-.6,-1.4))): snap(sc,i,T(X+x,.15,z)@RY(r),t,None,False)
        for i,t0 in enumerate((f1,f2,f3)):
            u=(t-t0+.05)/.26
            if 0<u<1: s=2.0*(1-u)+.2; x,z=((-3.6,2.7),(3.6,2.7),(-3.9,-.3))[i]; sc.sp(s,s,s*.5,T(X+x,5.0,z+.4),"FFFFFF",emis=3); [sc.bx(.12,3.4*(1-u)+.4,.1,T(X+x,5.0,z+.8)@RZ(a),"FFF6C9",.02,emis=2.5) for a in(0,pi/4,pi/2,3*pi/4)]
            pb_(sc,t,t0-.02,X+(-1,1,0)[i]*1.2,9.4+(0,.5,.2)[i],-1.0,("FLASH!",),("2B6BF3","8B45E0","DC2626")[i],5.4,1.8,(f2,f3,1e9)[i]-.03)
        return
    if t<b("j")-.1:
        t0s=lambda i:few-.1+.12*i if i<3 else cr1-.25+.05*(i-3) if i<9 else rbg-.15+.03*(i-9); fans(sc,X,t,36,t0s,0); dstar(sc,T(X,.2,1.8)@RY(.12*sin(t*3)),"smirk" if t<rbg else "happy",dict(la=(.4,.1,.5),ra=(2.7,.3+.3*sin(t*10),.2))); [bguard(sc,T(X+s*3.3,.15,1.4)@RY(s*.2),i,HS) for i,s in enumerate((-1,1))]; return
    if t<b("x")-.1:
        fans(sc,X,t,24,lambda i:0,0); n_=int(1+299*E_(t,W("j","he")-.1,hun+.1)); j=int((t-b("j"))*3.2); sw=((t-b("j"))*3.2)%1
        dstar(sc,T(X-.9,.2,1.8)@RY(.1),"happy",dict(la=(.5,.1,1.9),ra=(.3,1.0,.6))); civ(sc,j,T(X+1.4+.0,.2+.5*abs(sin(sw*pi))*(sw<.4),1.9)@RY(-.1),"happy",dict(la=(.3,.9,.4),ra=(2.7,.3,.3)))
        snap(sc,1,T(X+4.4,.15,3.4)@RY(-2.3),t,None,True,3.2); [bguard(sc,T(X+s*4.2,.15,-.4),i,HS) for i,s in enumerate((-1,1))]
        pb_(sc,t,pto-.1,X,9.6,-1.0,("PHOTO?",),"2B6BF3",6.0,1.8,W("j","he")-.1); pb_(sc,t,W("j","he")-.05,X,9.9,-1.0,("%d PHOTOS"%n_,),"DC2626",7.6,2.1); return
    if t<b("k")+.35:
        up=t>phs-.4; fans(sc,X,t,30,lambda i:0,1 if up else 0); dstar(sc,T(X,.2,1.8)@RY(.5*sin(t*4)),"smirk",HS if t<phs-.4 else dict(la=(.5,.1,1.9),ra=(2.2,-.2,1.8))); [bguard(sc,T(X+s*3.3,.15,1.4)@RY(s*.2),i,HS) for i,s in enumerate((-1,1))]; pb_(sc,t,hdl+.1,X,11.6,-1.0,("HARDLY ANYBODY",),"8B45E0",7.6,1.9,phs-.45); return
    Y=X+14; pk=b("p")-.15
    if t<pk:
        fan_=0 if t<b("m") else 1; lv=t>b("l")-.1; sc.bx(14,8.6,.6,T(Y,4.3,-5.6),"7A4A5A",.05); board(sc,T(Y,10.0,-5.4),("ASK THE FANS",),"1E3A8A",8.4,1.7) if t<who-.1 else None
        mic=lambda q:(sc.cy(.13,1.0,q@T(0,-.1,.2)@RX(1.2),"14161F",n=10),sc.sp(.3,.3,.34,q@T(0,.1,.75),"6B7280"))
        k.person(sc,T(Y-2.0,.15,1.6)@RY(.85),"16A34A","happy" if not lv else "flat",1,dict(la=(.4,.1,.5),ra=(1.6,-.2,.5),iry=mic),hair="111111")
        dn=t>b("n")-.1; n=.4*abs(sin(t*10)) if lv else 0; civ(sc,(4,3)[fan_],T(Y+1.7,.15+n,1.6)@RY(-.4),"flat" if t<b("l")+.2 else "happy",dict(la=(1.2,-.4,1.3),ra=(2.05,-.35,1.45)) if not lv else CHEER(t) if not dn else dict(la=(2.3,.5,1.7),ra=(2.3,.5,1.7))); 
        if dn: hh=T(Y+1.7,.15+n,1.6)@RY(-.4)@T(0,4.61,0); sc.bx(1.7,.16,.35,hh@T(0,.86,0),"14161F",.05); [sc.sp(.2,.4,.4,hh@T(q*.76,.05,0),"DC2626") for q in(-1,1)]
        [civ(sc,i+3,T(Y+x,.15,-2.2),"flat" if not lv else "happy",None if not lv else CHEER(t,i)) for i,x in enumerate((-4.4,-1.6,1.2,4.0))]
        pb_(sc,t,who-.1,Y,8.6,-.6,("WHO IS HE?",),"8B45E0",7.0,1.9,b("l")-.1); bub(sc,t,spi-.6,Y+.6,8.6,.6,("HE'S IN","THAT FILM!"),"16A34A",6.4,2.7,b("m")+.4,1); bub(sc,t,hrd-.2,Y+.6,8.6,.6,("I LOVE","HIS SONG!"),"DB2777",6.0,2.7,1e9,1); return
    if t<b("q")+.4:
        a=t>bec-.15; fans(sc,X,t,24,lambda i:0,2); dstar(sc,T(X,.2,1.8),"smirk" if not a else "happy",HS if not a else dict(la=(.6,1.1,.7),ra=(.6,1.1,.7)),not a or t<nb2-.1); [bguard(sc,T(X+s*4.4,.15,.6)@RY(s*.2),i,HS) for i,s in enumerate((-1,1))]
        pb_(sc,t,kno-.2,X,12.0,-1.4,("WHO IS HE???",),"8B45E0",8.0,2.0,bec-.1); pb_(sc,t,nb2-.1,X,8.6,.2,("A NOBODY",),"DC2626",5.6,1.6); return
    ny=t>b("t")-.3; fans(sc,X,t,36 if ny else 30,lambda i:0,0); dstar(sc,T(X,.2+.5*abs(sin(t*8))*(not ny),1.8),"happy",CHEER(t) if not ny else dict(la=(.5,.1,1.9),ra=(2.7,.3+.3*sin(t*10),.2))); [bguard(sc,T(X+s*3.4,.15,1.4),i,HS if ny else CHEER(t,i),"angry" if ny else "happy") for i,s in enumerate((-1,1))]
    pb_(sc,t,wor-.1,X,10.8,-1.0,("IT WORKED!",),"16A34A",8.0,2.1,ngt-.35); pb_(sc,t,ngt-.3,X,12.4,-1.0,("1 NIGHT",),"2B6BF3",7.0,2.2,b("t")-.3); conf(sc,t,wor,X,0,44) if not ny else None
    if ny: pb_(sc,t,nyc-.2,X,14.4,-1.0,("NEW YORK, 2012",),"1E3A8A",9.6,2.3); taxi_(sc,T(X-16+15*(t-b("t")+.3),.05,5.6)@RY(pi/2))
def taxi_(sc,m): car(sc,m,"FFC928"); sc.bx(1.2,.5,.7,m@T(0,2.5,-.2),"FFFFFF",.06,emis=.8)
def web(sc,t):
    X=S_; room(sc,X,"3B2F5E","4A3A2A",24); c=(X,5.0,-2.2)
    for i in range(10): a=i*pi/5+.1; sc.bx(8.4,.09,.07,T(c[0]+4.2*math.cos(a),c[1]+4.2*sin(a),c[2])@RZ(a),"FFFFFF",.01,emis=.4)
    for r in(1.7,3.0,4.3,5.6):
        for i in range(10): a=(i+.5)*pi/5+.1; sc.bx(2*r*sin(pi/10),.08,.07,T(c[0]+r*.95*math.cos(a),c[1]+r*.95*sin(a),c[2]+.02)@RZ(a+pi/2),"FFFFFF",.01,emis=.4)
    dstar(sc,T(X-.6,2.0,-1.4)@RZ(.25+.1*sin(t*14)),"shock",dict(la=(.6,1.7+.3*sin(t*17),.4),ra=(.6,1.7-.3*sin(t*17),.4),ll=(.5*sin(t*17),.3),rl=(-.5*sin(t*17),.3)),False)
    s=T(X+3.0,8.6+.3*sin(t*4),0)@S(P(t,b("m"))); sc.cy(.04,9,s@T(0,5,0),"FFFFFF",n=6); sc.sp(.95,.85,.85,s,"6D28D9"); sc.sp(.65,.6,.6,s@T(0,-.5,.7),"7C3AED"); [(sc.sp(.24,.28,.12,s@T(q*.28,-.35,1.2),"FFFFFF"),sc.sp(.12,.15,.08,s@T(q*.28-.06,-.4,1.3),"14161F")) for q in(-1,1)]; [sc.bx(1.4,.14,.14,s@T(q*1.2,-.1+.35*j,.1)@RZ(q*(.5-.35*j+.1*sin(t*9+j))),"4C1D95",.04) for q in(-1,1) for j in(-1,0,1)]
    pb_(sc,t,was-.1,X,11.6,-.8,("NOPE!",),"DC2626",5.6,2.0)
def gig(sc,t):
    X=M; sc.bx(26,1.0,14,T(X,.5,-1),"8A5A33",.05,spec=.8); sc.bx(26,20,.5,T(X,10,-8),"3B1D5E",.05); [sc.bx(1.3,17,.8,T(X+q*(5.6+1.25*i),8.5,-3.4-.2*(i%2)),"DC2626" if i%2 else "B91C1C",.3) for q in(-1,1) for i in range(5)]; sc.bx(24,2.4,.9,T(X,15.2,-3),"DC2626",.3); sc.cy(3.6,.08,T(X,1.04,.6),"FFF0B8",n=36,emis=.5)
    sc.cy(.09,3.6,T(X+.9,2.8,2.0),"9AA2B2",n=8); sc.cy(.6,.12,T(X+.9,1.1,2.0),"14161F",n=20); sc.sp(.3,.36,.3,T(X+.9,4.9,2.0),"14161F"); dstar(sc,T(X-.6,1.0,.8)@RY(.2)@RZ(.03*sin(t*30)),"shock",dict(la=(.5,.7,1.3),ra=(2.5,.1,2.0)))
    pb_(sc,t,gt,X,10.4,-1.6,("ERR...",),"8B45E0",5.4,1.9,so2-.05); pb_(sc,t,so2-.02,X,10.4,-1.6,("0 SONGS",),"DC2626",6.8,1.9)
def plan(sc,t):
    X=Pq; room(sc,X,"C2410C","6B4A2F",26,18); m=T(X,8.7,-5.6); sc.bx(9.4,8.4,.4,m,"8A5A33",.08); sc.bx(8.8,7.8,.3,m@T(0,0,.12),"14532D",.04); 
    pb_(sc,t,b("q")+.1,X,8.6,-5.0,("MY BIG IDEA",),"14532D",7.6,2.0,lok-.15); pb_(sc,t,lok-.1,X,11.0,-5.0,("LOOK FAMOUS",),"2B6BF3",7.8,1.8); t>fa1+.2 and [sc.bx(1.6,.26,.2,T(X,9.35-.5*j,-5.0),"FFFFFF",.03) for j in range(2)]; pb_(sc,t,fa2-.45,X,7.4,-5.0,("BE FAMOUS?",),"16A34A",7.8,1.8)
    h=dave(sc,T(X-2.6,0,1.6)@RY(.35),"smirk",dict(la=(.4,.1,.5),ra=(2.3+.12*sin(t*9),.1,.2),iry=lambda q:sc.bx(.12,2.4,.12,q@T(0,-1.2,.1),"FFD23F",.02))); [aide(sc,i,T(X+2.0+2.1*i,0,.8-.4*i)@RY(-.3),t) for i in range(2)]
def red(sc,t):
    X=C_; sc.bx(20,.2,24,T(X,.0,-1),"8E96A3",0); sc.bx(20,18,.5,T(X,9,-7.6),"6D28D9",.05); [star(sc,T(X-8+4*i,12.8-.0*i,-7.0),.8) for i in range(5)]; carpet(sc,X,-7,11,5.0)
    if t<blk-.35:
        for i,(t0,q) in enumerate(((sgs,-1),(fil,1))):
            if t>t0-.4:
                g=P(t,t0-.35); m=T(X+q*2.4,5.6,.4)@S(g); (sc.sp(1.2,1.1,.4,m@T(0,-1.0,0),"F59E0B",spec=1),sc.sp(.9,.8,.38,m@T(0,.4,0),"F59E0B",spec=1),sc.sp(.35,.35,.1,m@T(0,-.4,.4),"5B2A12"),sc.bx(.3,2.8,.2,m@T(0,2.2,.1),"5B3A1E",.04),sc.bx(.6,.7,.2,m@T(0,3.7,.1),"5B3A1E",.06)) if q<0 else clapb(sc,m@T(0,-1.6,0)@S(1.15),.5+.5*sin(t*9)); t>t0-.02 and [sc.bx(5.0*P(t,t0),.6,.35,m@T(0,.3,.9)@RZ(a),"DC2626",.05) for a in(-.7,.7)]
        dstar(sc,T(X,.2,-2.2),"flat",dict(la=(.6,1.1,.7),ra=(.6,1.1,.7))); return
    if t<W("s","and")-.12: [snap(sc,i,T(X-3.6+2.4*i,.2+.12*abs(sin(t*9+i)),1.4-.7*(i%2)),t,None,True,3.) for i in range(4)]; pb_(sc,t,blk-.15,X,8.8,-1.6,("SOME BLOKES",),"8B45E0",7.6,1.8); return
    q=t-W("s","and"); w0=walk(t*7,.8); w0["la"],w0["ra"]=(w0["la"][0],.35,.5),(w0["ra"][0],.35,.5); dstar(sc,T(X,.2+.16*abs(sin(t*7)),-1.5+1.6*q)@RZ(.06*sin(t*7)),"angry",w0); [snap(sc,i,T(X+x,.1,.6)@RY(-1.2 if x>0 else 1.2),t,None,True,2.6) for i,x in enumerate((-4.4,4.4))]; pb_(sc,t,srs-.1,X,7.9,-2.4,("SO SERIOUS",),"14161F",4.8,1.3)
from items import clapb
def tube_(sc,t):
    X=U_; room(sc,X,"0F766E","8A6B45",28,20); m=T(X,8.6,-3.6); sc.bx(9.6,8.4,.5,m,"14161F",.3); sc.bx(8.9,6.0,.3,m@T(0,.8,.15),"5B6CA8",.03,emis=.2)
    # the video: tiny him with tiny guards
    v=m@T(0,-1.9,.6)@S(.72,.72,.3); dstar(sc,v@T(0,.1*abs(sin(t*8)),0),"smirk",walk(t*8,.6)); [bguard(sc,v@T(q*2.7,.1*abs(sin(t*8+q)),-.2),i,walk(t*8+1,.5)) for i,q in enumerate((-1,1))]; [snap(sc,i,v@T(q*5.0,0,-.2)@RY(-q*1.0),t) for i,q in enumerate((-1,1))]
    sc.bx(8.6,.3,.1,m@T(0,-2.6,.3),"4B5563",.02); pq=min(1,(t-b("u"))/3.2); pq>.02 and sc.bx(8.6*pq,.3,.12,m@T(-4.3+4.3*pq,-2.6,.32),"DC2626",.02)
    n_=int(10**(6.0*E_(t,onl-.1,mil+.35))) ; tx=f"{n_:,} VIEWS" if t<mil+.35 else "MILLIONS OF VIEWS"; t>onl-.3 and plate(sc,m@T(0,-3.45,.32),8.6,1.2,(tx,),"14161F","FFD23F",.8); pb_(sc,t,mil+.3,X,14.2,-2.6,("WOW!",),"DC2626",5.0,1.9)
    civ(sc,2,T(X-3.0,0,2.0)@RY(2.5),"happy",CHEER(t)) if t>mil else None; dave(sc,T(X+2.9,0,2.0)@RY(-.4),"shock" if t>mil else "smirk",UP if t>mil else dict(la=(.4,.1,.5),ra=(2.2,.1,.3)))
def fin(sc,t):
    X=C_+20; sc.bx(19,.2,24,T(X,.0,-1),"8E96A3",0); sc.bx(19,18,.5,T(X,9,-7.6),"1D4ED8",.05); [star(sc,T(X-7+3.5*i,14.6+.2*sin(t*4+i),-7.0),.8) for i in range(5)]; carpet(sc,X,-7,11,5.0); sc.cy(2.3,1.3,T(X,.85,.6),"FFFFFF",n=30); sc.cy(2.4,.2,T(X,1.5,.6),GOLD,n=30,spec=1)
    f=t>fm1-.15; dstar(sc,T(X,1.6+.35*abs(sin(t*8))*f,.6),"happy",CHEER(t) if f and t<frr else dict(la=(.6,1.0,.8),ra=(.6,1.0,.8)) if t>frr else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
    pb_(sc,t,fm1-.1,X,11.2,-1.6,("FAMOUS!",),"16A34A",7.0,2.2,frr-.1); pb_(sc,t,frr-.05,X,11.2,-1.6,("FOR NOT","BEING FAMOUS"),"DC2626",8.2,3.0); conf(sc,t,fm1,X,0,44)
    for i,q in enumerate((-1,1)): lk=t>frr; bguard(sc,T(X+q*3.9,.15,1.0)@RY(q*.4 if i==0 else .1),i,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not lk or i==0 else dict(la=(.6,.3,.9),ra=(.9,.1,.2)))
    pigeon(sc,T(X+2.0+2.5*(1-E_(t,frr-.4,frr+.2)),.15,3.4)@RY(-.7),t,1.0)
DUSK=dict(sun=(.25,.6,.75),sunc=(.80,.80,1.05),amb=(.36,.38,.60),gnd=(.16,.16,.26),top=(.02,.03,.16),hor=(.14,.14,.40),fog=.002)
DAY_=dict(k.DAY,fog=.002,sun=(.25,.5,.83))
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; L_=((A,street,14),(D,dorm,10),(F-4,tvst,17),(H_+7,hot,17),(S_,web,9),(M,gig,9),(Pq,plan,9),(C_,red,7),(C_+20,fin,8),(U_,tube_,10)); ng=F-24<cx<H_+28
    if not ng: sk=[(x-20,x+20) for x,_,_ in L_[1:]]; land(sc,200,L=1200,road=False); clouds(sc,t,cx); city(sc,t,cx,20,n=70,x0=-90,skip=[(-40,40)]+sk); trees(sc,cx,20,n=74,x0=-90,skip=[(-40,40)]+sk)
    else: land(sc,140,"2F5E46",False,1200)
    for x,f,r in L_:
        if abs(x-cx)<11+r: f(sc,t)
    return sc,add(e,add(shake(t,drk+.12,.3,.3),add(shake(t,nb2,.2,.3),add(shake(t,wor,.25,.35),shake(t,hai-.05,.2,.3))))),g,51,DUSK if ng else DAY_,dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("steps",.1),("pop",two-.1),("steps",1.0),("squeak",nob-.2),("boom",nob),("flip",nob+.3),("whoosh",b("b")),("steps",pho),("click",pho),("click",pho+.3),("click",job),("pop",job-.05),("click",job+.4),("horn",cha),("click",cha+.2),("whoosh",b("c")),("ding",hel),("steps",beh),("pop",cli),("whoosh",b("d")),("pop",ric-.05),("sad",nop),("ding",stu),("whoosh",b("e")),("horn",dan),("ding",no2),("up",hai-.15),("squeak",hai),("whoosh",b("f")),("ding",nig),("pop",sun_),("steps",drk-.35),("boom",drk+.12),("bell",drk+.15),("whoosh",b("g")),("steps",b("g")+.1),("squeak",W("g","building")),("whoosh",wk2),("ding",oth),("whoosh",b("h")-.1),("click",f1),("boom",f1),("click",f2),("pop",f2),("click",f3),("boom",f3),("pops",few),("crowd",cr1-.3),("cheer",cr2-.2),("pops",rbg),("whoosh",b("j")),("click",pto),("click",pto+.3),("click",W("j","he")),("click",W("j","he")+.3),("up",W("j","about")),("ding",hun),("whoosh",b("x")),("pop",hdl+.1),("pops",phs-.2),("click",phs),("click",phs+.2),("click",phs+.35),("whoosh",b("k")),("pop",who),("whoosh",b("l")),("cheer",spi-.1),("whoosh",b("m")-.05),("squeak",was-.05),("boom",was),("whoosh",b("n")),("pop",hrd),("cheer",sng),("whoosh",b("o")),("squeak",gt),("sad",so2),("whoosh",b("p")),("pops",kno),("boom",nb2),("whoosh",b("q")),("ding",fnd),("pop",lok),("pop",fa2-.4),("whoosh",b("r")),("boom",wor),("cheer",wor),("ding",ngt),("whoosh",b("s")),("crash",sgs),("crash",fil),("click",blk),("click",blk+.25),("steps",W("s","and")),("steps",srs),("pop",srs),("whoosh",b("t")),("ding",nyc),("horn",nyc+.5),("whoosh",b("u")),("up",onl),("ding",mil+.3),("cheer",mil+.3),("whoosh",b("v")),("cheer",fm1),("ding",fm1),("boom",frr),("squeak",fm2),("squeak",fm2+.35)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
