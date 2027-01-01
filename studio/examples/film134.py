import sys
from auto import *
import skia
b=lambda key:st(key); END=stage.TOTAL
H0,Be_,Lv,Lt,Ph,Gl,Ot,Ct,Ca,Nm=0.,-62.,-124.,62.,124.,186.,248.,310.,372.,434.
pnt=W("a","painting"); sam=W("b","same"); sm2=W("b","same",1); hou=W("b","house"); fen=W("c","fence"); roa=W("c","road"); slo=W("d","slow"); sho=W("d","shout"); win=W("d","window"); art=W("o","artist"); fou=W("o","four"); day=W("o","days"); bet=W("e","bet"); lov=W("e2","love"); rea=W("e2","really"); nop=W("f","nope"); exa=W("f","exactly"); tol=W("f","told")
yea=W("g","years"); nob=W("g","nobody"); let=W("h","letter"); cty=W("h","city"); wnt=W("i","want"); ibo=W("i","boat"); hid=W("j","hide"); jfe=W("j","fence"); six=W("j","six"); hun=W("j2","hundred"); fur=W("k","furious"); rin=W("k","rings"); ang=W("k","angry"); bad=W("l","bad"); ri2=W("l","rings"); sor=W("l","sorry")
bui=W("m","builds"); si2=W("m","six"); ask=W("m","asked"); nev=W("n","never"); loo=W("n","look"); nb2=W("p","nobody"); pbo=W("p","boat"); onl=W("q","only"); qbo=W("q","boat"); wor=W("r","world"); oth=W("r2","other"); too=W("r2","too"); cit=W("s","city"); pa2=W("s","paint"); no2=W("t","nope"); man=W("t","man"); rou=W("t","round"); hig=W("t2","high"); fiv=W("t2","five")
rl=W("u","real"); cal=W("u","california"); t24=W("u","twenty"); kno=W("v","know"); cld=W("v","called"); mig=W("w","might"); wel=W("w","well")
# start, x, distance, look y, height above look, x offset
CAM=autocam([(0,H0,21.5,2.6,17.5,4.0),(pnt-.1,H0,20,2.9,8.0,2.0),(b("b")-.3,H0,22,3.6,1.0),(hou-.25,H0,24.5,4.6,.6),(b("c")-.3,H0,23.5,3.6,.9),(fen-.3,H0+.6,19,3.4,1.0),(b("d")-.3,H0,27,2.6,2.0),(b("o")-.3,H0,21,3.8,1.2),(fou-.2,H0,23,4.2,1.2),
(b("e")-.38,Be_,19,4.8),(b("e2")-.38,Lv,20.5,5.4),(lov-.2,Lv,17.5,5.0),(b("f")-.38,H0,20,3.9,1.2),(exa-.1,H0,17.5,4.2,1.0),(b("g")-.3,H0,23,4.0,1.6),(nob-.2,H0,21,3.6,1.4),(b("h")-.2,H0,22,4.0,1.4),(cty-.25,H0+.6,18,4.4,1.),
(b("i")-.3,Lt,20.5,6.4),(ibo-.3,Lt,18.5,6.2),(b("j")-.2,Lt+20,20,4.4,2.6),(six-.2,Lt+20,18,4.2,1.6),(b("j2")-.3,Lt+20,20.5,5.2),(b("k")-.3,Ph,18,4.9),(rin-.2,Ph,20.5,5.6),(ang-.3,Ph,18.5,5.4),(b("l")-.3,Ph,17.5,4.9),(ri2-.2,Ph,20.5,5.6),
(b("m")-.3,H0,23,4.2,1.6),(si2-.2,H0,20.5,3.9,1.2),(b("n")-.3,H0,22.5,4.4,1.2),(loo-.3,H0,20,4.6,1.0),(b("p")-.3,H0,21,4.0,1.0),(b("q")-.2,H0,19.5,3.8,1.0),(qbo-.25,H0,23.5,4.0,1.0),(b("r")-.3,Gl,22,6.8),(wor-.2,Gl,20,6.6),(b("r2")-.3,Ot,23,5.2),(W("r2","want")-.1,Ot,20.5,5.0),
(b("s")-.3,Ct,21,6.0),(W("s","do",1)-.2,Ct,19.5,6.4),(b("t")-.38,H0,21.5,4.0,1.2),(rou-.3,H0,19.5,3.9,1.),(b("t2")-.3,H0,17,4.0,.8),(hig-.2,H0,14.5,4.6,.6),(b("u")-.3,Ca,26,6.6),(cal-.2,Ca,22.5,6.0),(b("v")-.3,Nm,22,3.6,1.6),(cld-.2,Nm,19,3.0,1.2),(b("w")-.15,Nm,18.5,2.8,1.0)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
def boat(sc,m,name=None,trail=True,c="1D4ED8"):
    """small cabin boat along x, bow to +x, about 7.6 long and 4.2 tall on its trailer"""
    sc.bx(5.4,1.5,2.4,m@T(-.6,1.9,0),"FFFFFF",.3,spec=.8); [sc.bx(1.2,1.5-.28*i,2.1-.55*i,m@T(2.3+.62*i,2.02+.1*i,0),"FFFFFF",.28,spec=.8) for i in range(3)]; sc.bx(5.5,.42,2.46,m@T(-.55,2.2,0),c,.05,spec=.8); [sc.bx(1.15,.42,2.16-.55*i,m@T(2.3+.62*i,2.22+.05*i,0),c,.05) for i in range(3)]
    sc.bx(2.3,1.25,1.9,m@T(.5,3.2,0),"FFFFFF",.14); sc.bx(1.8,.62,1.96,m@T(.45,3.35,0),"7FC4E8",.05,spec=1.6); sc.bx(2.8,.2,2.2,m@T(.3,3.95,0),c,.06); sc.cy(.05,1.1,m@T(-.6,4.4,-.6),"374151",n=8)
    sc.bx(.75,1.2,.7,m@T(-3.5,2.5,0),"1F2937",.15); sc.bx(.3,1.3,.3,m@T(-3.55,1.4,0),"374151",.05); [sc.cy(.05,.8,m@T(1.8+.6*i,3.0,.75-.2*i),"D7DCE3",n=8) for i in range(3)]; sc.bx(1.6,.09,.09,m@T(2.4,3.38,.55)@RY(.3),"D7DCE3",.02)
    if trail: sc.bx(7.2,.2,.3,m@T(.3,.95,0),"6B7280",.03); [(sc.cy(.62,.4,m@T(-1.0,.62,z)@RX(pi/2),"14161F",n=20),sc.cy(.3,.44,m@T(-1.0,.62,z)@RX(pi/2),"D7DCE3",n=14)) for z in(-1.3,1.3)]; sc.bx(.2,.9,.2,m@T(3.6,.45,0),"6B7280",.03)
def place(sc,X):
    """house, driveway, garden: what stands behind the fence"""
    sc.bx(13,8.2,5,T(X,4.1,-13),"C2603F",.06); [sc.bx(13.04,.05,.06,T(X,.9+.8*i,-10.48),"9E4A2E",0) for i in range(9)]; sc.bx(14.4,.5,7,T(X,8.3,-13),"F3F4F6",.05); [sc.bx(14.2-2.4*i,.95,6.2-1.3*i,T(X,8.95+.9*i,-13),"4B3A4A",.05) for i in range(4)]; sc.bx(1.3,2.6,1.3,T(X+4.2,12.2,-13),"9E4A2E",.05)
    for x in(-4.5,4.5): sc.bx(2.7,2.7,.2,T(X+x,5.0,-10.4),"FFFFFF",.04); sc.bx(2.2,2.2,.24,T(X+x,5.0,-10.38),"BFE8FF",.03,emis=.15,spec=1.4); sc.bx(.14,2.2,.28,T(X+x,5.0,-10.36),"FFFFFF",0); sc.bx(2.9,.5,.7,T(X+x,3.4,-10.2),"16A34A",.15)
    sc.bx(2.3,4.9,.2,T(X,2.5,-10.4),"FFFFFF",.04); sc.bx(1.9,4.6,.26,T(X,2.3,-10.38),"F2B632",.04); sc.sp(.14,.14,.14,T(X+.6,2.3,-10.15),"14161F")
    sc.bx(9.0,.1,17,T(X,.03,-1.9),"B4BAC6",0,spec=.1); [sc.bx(9.0,.03,.08,T(X,.09,z),"8D95A5",0) for z in(-8,-4,3.6)]; [stage.tree(sc,X+x,z,s,i) for i,(x,z,s) in enumerate(((-8.3,-8,1.25),(8.3,-8.5,1.3),(-11.5,-11,1.4),(11.6,-11,1.4)))]
RW,RH=10.,5.0
@k.functools.lru_cache(None)
def ptex(lines=True):
    """a real picture of the real house and boat, seen through the fence: put on the fence as the painting"""
    sc=k.Scene(); land(sc,0,L=600,road=False,g="6CBF52"); place(sc,0.); boat(sc,T(0,0,-3.6)); ey=4.6; d=23.; hv=5.; w_=1500
    im=k.render(sc,(0,ey,d),(0,ey,0),math.degrees(2*math.atan(hv/d)),dict(k.DAY,fog=.002,sun=(.25,.5,.83)),W=w_,H=w_,focus=(0,2,-4),radius=23); y0=int((hv-(RH-ey))/(2*hv)*w_); im=im[y0:y0+int(RH/(2*hv)*w_)].copy(); h_=im.shape[0]
    if lines:
        for i in range(1,10): x=int(w_*i/10); im[:,x-2:x+2]=(im[:,x-2:x+2]*.62).astype(np.uint8)
    return k.add_tex(im)
def fence(sc,X,g=1.,p=1.,t=0.,sides=True,z=0.,drop_=None):
    """g: how many planks are up 0..1. p: how much is painted 0..1"""
    for i in range(10):
        q=cl(g*10-i)
        if q>.02: h=RH*back_(q); sc.bx(.97,max(.1,h),.24,T(X-4.5+i,h/2,z-.02),("C99556","D3A166")[i%2],.02)
    if g>=1: [sc.bx(.35,5.5,.45,T(X+q*5.15,2.75,z),"8A5A33",.04) for q in(-1,1)]
    if g>=1 and sides: [sc.bx(.2,RH,7.4,T(X+q*5.15,RH/2,z-3.9),"B98246",.02) for q in(-1,1)]
    if p>0:
        sc.panel(RW,RH,T(X,RH/2,z+.125),ptex(),.16)
        n=p*10
        for i in range(10):
            r=1-cl(n-i)
            if r>.02: sc.bx(.97*r,RH-.02,.06,T(X-4.5+i+.485*(1-r),RH/2,z+.13),("C99556","D3A166")[i%2],0)
def suit(sc,i,m,kind="angry",pose=None): h=k.person(sc,m,("1E293B","1E3A8A","374151")[i%3],kind,(0,3,1)[i%3],pose,hair=("111111","8A8F99","5B2A12")[i%3],legs="1E293B"); t0=h@T(0,-.66,0); sc.bx(.6,1.1,.06,t0@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.2,.95,.08,t0@T(0,-.55,.55),"DC2626",.02); return h
def neigh(sc,m,kind="happy",pose=None):
    h=k.person(sc,m,"0D9488",kind,1,pose,hair="111111",legs="44403C"); sc.cy(.95,.22,h@T(.1,.8,0)@RZ(-.12),"DC2626",.9,n=24); sc.sp(.14,.16,.14,h@T(.1,.98,0),"DC2626"); [sc.sp(.13,.13,.05,h@T(0,-.66,0)@T(-.6+.4*i,-.6-.35*(i%3),.53),CC[i%5]) for i in range(4)]; return h
def postie(sc,m,kind="flat",pose=None): return k.person(sc,m,"2563EB",kind,3,pose,hat="cap",legs="1E3A8A")
BRU=lambda sc,c="1D4ED8":(lambda q:brush(sc,q@T(0,-.3,.5)@RX(1.35),c,.8))
def env_(sc,m,s=1.,txt=None): m=m@S(s); sc.bx(4.6,3.0,.22,m,"FFFDF5",.05); [sc.bx(2.75,.1,.06,m@T(q*1.13,.62,.13)@RZ(q*.62),"B7BCC8",.01) for q in(-1,1)]; sc.cy(.45,.1,m@T(0,-.1,.14)@RX(pi/2),"DC2626",n=20); txt and plate(sc,m@T(0,-.95,.14),3.6,.8,txt,"FFFDF5","1E3A8A",.5,130)
def toy(sc,m,s=.4,c="1D4ED8"): boat(sc,m@S(s)@T(0,-1.5,0),None,False,c)
def roadcar(sc,x,z,t,c,i):
    m=T(x,.05*abs(sin(t*20)),z)@RY(pi/2); car(sc,m,c); sc.bx(2.3,.2,2.6,m@T(0,3.35,-.3),c,.08); [sc.bx(.14,1.4,.14,m@T(q*1.05,2.7,w),c,.02) for q in(-1,1) for w in(-1.5,.9)]; civ(sc,i,T(x-.2,.25,z+.35)@RY(.15),"shock",dict(la=(2.6,-.1,.3),ra=(1.4,.3,.8)))
def home(sc,t):
    X=H0; place(sc,X); sc.bx(140,.08,7.5,T(X,.03,10.4),"464B57",0); sc.bx(140,.16,1.3,T(X,.04,6.2),"CDD2DB",.04); [sc.bx(2.2,.03,.28,T(X-30+5*i,.09,10.4),"FFF3C4",0) for i in range(13)]; boat(sc,T(X,0,-3.6 if t>b('b')-.3 else -5.9))
    if t<b("b")-.12:
        pb_(sc,t,W('a','boat')-.1,X-1.2,6.6,-5.9,('REAL BOAT',),'16A34A',4.6,1.2,pnt-.05); pb_(sc,t,pnt-.0,X-1.4,5.9,.4,('PAINTED BOAT',),'1D4ED8',5.6,1.3)
        fence(sc,X,1,.93+.07*E_(t,.9,1.6)); u=t*9; dave(sc,T(X+3.1,0,1.9)@RY(pi-.45 if t<pnt+.1 else pi-.45-(pi-.6)*E_(t,pnt+.1,pnt+.4)),"happy",dict(la=(.5,.3,.6),ra=(2.1+.5*sin(t*14),.1,.2),iry=BRU(sc)) if t<pnt+.1 else dict(la=(.5,.1,1.9),ra=(2.2,.5,.1),iry=BRU(sc)))
        puff(sc,t,int(t/.45)*.45+.1,(X+3.3,4.3,1.2),6,["1D4ED8","FFFFFF"],4,.35,.2); [sc.cy(.42,.6,T(X+1.3-.95*i,.35,2.3),CC[i],n=16) for i in range(3)]
    elif t<b("c")-.12:
        fence(sc,X); pb_(sc,t,sam-.1,X,2.6,1.6,("SAME BOAT",),"1D4ED8",5.6,1.3,sm2-.15); pb_(sc,t,sm2-.1,X,1.0,1.6,("SAME DRIVEWAY",),"4B5563",6.4,1.2,hou-.35)
        dave(sc,T(X-4.0+.3*sin(t*2),0,2.4)@RY(.35),"smirk",dict(la=(.4,.1,.5),ra=(1.75+.12*sin(t*10),.45,.1)))
        if t>hou-.3: [sc.bx(w_,h_,.1,T(X+x,y,.3),"FFD23F",.02,emis=.9) for x,y,w_,h_ in((0,4.95,10,.16),(0,.12,10,.16),(-4.95,2.5,.16,5),(4.95,2.5,.16,5))]; pb_(sc,t,hou-.15,X,11.9,-2,("EVEN THE HOUSE!",),"C2410C",9.2,2.0)
    elif t<b("d")-.12:
        fence(sc,X); t0=fen-.06; q=E_(t,b("c")-.3,t0); z=6.8-5.5*q; h=t-t0
        if h<0: postie(sc,T(X+1.2,.12*abs(sin(t*12)),z)@RY(pi),"happy",dict(walk(t*13,.8)))
        else: f=E_(h,.0,.35); postie(sc,T(X+1.2,.25*f,1.3+1.1*f)@RY(pi)@RX(-.5*f)@RY(pi*E_(h,.25,.5)),"shock",dict(la=(1.9,.4,.5),ra=(1.9,.4,.5))); [star(sc,T(X+1.2+1.5*math.cos(t*6+a),6.4,2.4+1.0*sin(t*6+a)),.32) for a in np.arange(0,2*pi,pi/2)]
        if h>=-.02: pb_(sc,t,t0,X+.6,8.4,-.6,("BONK!",),"DC2626",6.0,2.0); puff(sc,t,t0,(X+1.2,4.2,.8),12,["FFD23F","FFFFFF"],6)
    elif t<b("o")-.12:
        fence(sc,X); x1=X-13+10.2*E_(t,b("d")-.2,slo+.2); x2=X+13-9.8*E_(t,b("d")+.0,slo+.45); roadcar(sc,x1,8.6,t,"F2B632",2); roadcar(sc,x2,8.6,t,"DC2626",4)
        bub(sc,t,sho-.15,X-2.6,8.0,3.0,("NICE BOAT!",),"1D4ED8",5.4,1.7); bub(sc,t,win-.25,X+2.5,10.3,3.0,("WHAT FENCE?",),"DC2626",5.6,1.7,tail=1)
    elif t<b("e")+.2:
        p=.1+.9*E_(t,b("o")-.2,day+.1); fence(sc,X,1,p); xx=X-5+10*min(.93,p)+.5; neigh(sc,T(xx,0,1.9)@RY(.35 if t<art+.25 else pi-.6),"happy",dict(la=(.5,.3,1.4),ra=(2.1+.6*sin(t*17),.1,.2),iry=BRU(sc,CC[int(t*5)%5])))
        xx<X+2.6 or True; dave(sc,T(X-3.9,0,2.7)@RY(.5),"happy",dict(la=(.4,.1,.5),ra=(1.7+.3*sin(t*5),.0,1.0),iry=lambda q:sc.cy(.34,.7,q@T(0,-.1,.25),"FFFFFF",n=16)))
        pb_(sc,t,art-.25,X,9.0,-1,("THE NEIGHBOUR",),"0D9488",8.2,1.9,fou-.2); n=1+min(3,int(4*cl((t-fou+.15)/(day-fou+.3)))); pb_(sc,t,fou-.15,X,9.0,-1,("DAY %d"%n,),"8B45E0",6.0,2.2)
    elif t<b("g")-.12:
        fence(sc,X); sa=t>exa-.1; dave(sc,T(X,0,2.6),"flat" if not sa else "smirk",dict(la=(.9,1.,1.),ra=(.9,1.,1.)) if not sa else dict(la=(.1,.05,.1),ra=(1.9,.55,2.1)),yaw=.35*sin((t-nop)*16)*(not sa)); pb_(sc,t,nop-.1,X,8.6,-1,("NOPE.",),"DC2626",7.0,2.4,exa-.1); pb_(sc,t,exa-.08,X,8.5,-1,("JUST FOLLOWING","ORDERS"),"1E3A8A",7.6,2.8)
    elif t<b("h")-.12:
        g=t-b("g"); dave(sc,T(X+2.9,0,.9)@RY(-.3),"happy",dict(la=(.5,.1,.5),ra=(2.7,-.1+.35*sin(t*9),.2))); x=X-8+4.2*(g+.3); civ(sc,1,T(x,0,3.0)@RY(1.3),"flat",walk(t*9),hat="bun"); pup(sc,T(x-2.4,.2*abs(sin(t*12)),3.2),t,.75); civ(sc,4,T(X+8.5-3.9*(g+.1),0,4.2)@RY(-1.3),"flat",walk(t*8+2))
        pb_(sc,t,yea-.25,X,9.4,-1,("PARKED FOR YEARS",),"1D4ED8",9.0,1.9,nob-.1); pb_(sc,t,nob-.08,X,8.6,-1,("NOBODY CARED",),"16A34A",8.4,2.0)
    elif t<b("i")+.3:
        q=E_(t,b("h")-.2,let-.1); dave(sc,T(X+2.6,0,2.0)@RY(-.45),"flat" if t<cty-.1 else "shock",dict(la=(.5,.1,.5),ra=(.5,.1,.5)) if t<let else dict(la=(1.9,-.1,.5),ra=(1.9,-.1,.5))); postie(sc,T(X-8.5+6.0*q,.1*abs(sin(t*10))*(q<1),2.0)@RY(1.1 if q<1 else .6),"flat",dict(walk(t*10*(q<1),.6),la=(1.5,-.1,.3),ra=(1.5,-.1,.3)))
        g=E_(t,let-.1,let+.25); env_(sc,T(lp((X-7.0+6.0*q,0,0),(X+.6,0,0),g)[0],3.6+4.4*g,3.3-1.3*g)@RZ(.08*sin(t*7)),.62+.55*g,("FROM THE CITY",))
    elif t<b("n")-.12:
        g=E_(t,b("m")-.1,si2-.1); g=.02+.98*g; fence(sc,X,g if g<.99 else 1,0); x=X-5+10*min(.86,g); dn=t>si2-.1
        dave(sc,T(x if not dn else X-3.2,0,1.8)@RY(-.6 if not dn else .25),"flat" if not dn else "smirk",dict(la=(1.2,.1,.4),ra=(1.8+.8*sin(t*19),0,.3),iry=lambda q:(sc.cy(.12,1.7,q@T(0,-.2,.3)@RX(1.4),"8A5A33",n=8),sc.bx(.5,1.15,.5,q@T(0,-.1,1.15),"6B7280",.05,spec=1))) if not dn else dict(la=(.4,.1,.5),ra=(2.2,.3,.1) if t>ask-.3 else (.4,.1,.5)))
        if dn: m=T(X+3.6,2.5,1.2); sc.bx(.9,5.0*P(t,si2-.05),.15,m,"FFD23F",.03); [sc.bx(.5,.07,.18,m@T(-.15,-2.1+.42*i,0),"14161F",0) for i in range(11)]; pb_(sc,t,si2,X,8.6,-1,("6 FEET TALL",),"16A34A",8.0,2.0,W("m","just")-.05); pb_(sc,t,W("m","just")-.03,X,8.6,-1,("JUST LIKE THEY ASKED",),"16A34A",9.0,1.7)
    elif t<b("p")-.12:
        fence(sc,X,1,0); idea=t>loo-.25; dave(sc,T(X-.2,hop(t,.35,9)*idea,2.2),"flat" if not idea else "happy",dict(la=(.5,.1,1.9),ra=(2.2,-.35,2.0)) if not idea else dict(la=(.5,.3,.6),ra=(2.9,.1,.1)),nod=0)
        if not idea: [plate(sc,T(X+x,y+.12*sin(t*5+x),.6)@RZ(r),1.5,1.9,("?",),"1E3A8A","FFFFFF",.6) for x,y,r in((-3.3,3.4,.15),(3.1,3.0,-.12),(2.2,6.2,.1),(-2.3,6.4,-.1))]; pb_(sc,t,nev-.2,X,10.0,-2,("IT DIDN'T SAY...",),"4B5563",8.4,1.8)
        else: bulb(sc,T(X-.2,5.6+.1*sin(t*9),2.2)@S(P(t,loo-.2)),1.,1.1); [sc.bx(.16,1.0,.16,T(X-.2,8.6,2.0)@RZ(a+t)@T(0,2.5,0),"FFD23F",.02,emis=1.) for a in np.arange(0,2*pi,pi/4)]
    elif t<b("r")+.3:
        f=max(0,t-qbo+.18); fence(sc,X); 
        if f<.7: 
            for i in range(10): sc.bx(1.04,5.5,.1,T(X-4.68+1.04*i,2.75-22*f*f,.55+.16*sin(i*1.3+t*5)),("F8FAFC","DCE3EC")[i%2],.04)
        q=t>onl-.1; dave(sc,T(X+3.6,0,2.4)@RY(-.3),"smirk" if f<=0 else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if f<=0 else dict(la=(.5,.1,.6),ra=(2.1,-.55,.1))); suit(sc,1,T(X-3.5,0,2.4)@RY(.35),"smirk" if f<=0 else "shock",dict(la=(.5,.1,.5),ra=(2.5,.1,.1)) if f<=0 else UP)
        pb_(sc,t,nb2-.15,X,8.8,-1,("NO BOAT HERE",),"16A34A",8.4,2.0,qbo-.2); pb_(sc,t,qbo-.1,X,8.8,-1,("...BOAT!",),"DC2626",7.6,2.3); conf(sc,t,qbo,X,1)
    else:
        fence(sc,X); q=E_(t,man-.1,W("t","house")); hi_=t>hig-.25; sl_=t>fiv-.05; x=X-8.8+7.0*q
        if t<man-.1: pb_(sc,t,no2-.1,X,8.6,-1,("NOPE.",),"DC2626",7.0,2.4)
        pb_(sc,t,man-.05,X,8.9,-1,("THE MAN IN CHARGE",),"1E293B",9.0,1.8,b("t2")-.1)
        up=E_(t,hig-.2,hig+.1); lean_=E_(t,hig,fiv); suit(sc,0,T(x,.1*abs(sin(t*10))*(0<q<1),2.0)@RY(.95-.25*up),"angry" if t<hig-.15 else "happy",walk(t*10,.7) if q<1 else dict(la=(.4,.1,.5),ra=(.4+2.1*up+.0*lean_,-.0,.3*(1-up))))
        dave(sc,T(X+1.8,0,2.0)@RY(-.95+.25*up),"shock" if t<hig else "happy",dict(la=(.9*(1-up)+2.5*up,.9*(1-up),.9*(1-up)+.3*up),ra=(.9*(1-up)+.4*up,.9*(1-up)+.1,.9*(1-up)+.4*up)) )
        if sl_: [star(sc,T(X+2.2*math.cos(a)*(1+.6*(t-fiv)),6.3+1.6*sin(a),1.6)@RZ(t*2+a),.3) for a in np.arange(0,2*pi,pi/3)]; puff(sc,t,fiv-.02,(X,5.6,3.0),18,["FFD23F","FFFFFF"],8)
        pb_(sc,t,fiv-.05,X,8.8,-.5,("HIGH FIVE!",),"16A34A",6.6,1.9); conf(sc,t,fiv,X,1)
def betw(sc,t):
    X=Be_; room(sc,X,"7C2D92","4B2A55",30,22); sc.cy(3.2,.3,T(X,2.5,1.6),"15803D",n=30); sc.cy(3.4,.24,T(X,2.38,1.6),"6B3E1F",n=30); sc.cy(.5,2.4,T(X,1.2,1.6),"6B3E1F"); dave(sc,T(X-2.5,.5,-.3)@RY(.4),"shock",dict(la=(2.3,-.2,1.6),ra=(2.3,-.2,1.6))); civ(sc,1,T(X+2.5,.5+hop(t,.25,11),-.3)@RY(-.4),"happy",CHEER(t)); [card(sc,T(X-1.2+.8*i,2.9+(.0),2.4+.3*(i%2))@RX(-1.1)@RZ(.2*(i-1)),x_,c,.55) for i,(x_,c) in enumerate((("A","DC2626"),("K","14161F"),("7","DC2626"),("2","14161F")))]; pb_(sc,t,bet-.25,X,9.6,-2,("LOST A BET?",),"DC2626",7.8,2.0)
def lovw(sc,t):
    X=Lv; room(sc,X,"DB2777","7A1F4B",32,24); [toy(sc,T(X-6.5+4.3*i,11.2+.3*sin(t*4+i)-(i%2)*1.6,-4.5)@RY(.3*sin(t*2+i)),.45,CC[i%5]) for i in range(4)]
    h=dave(sc,T(X,hop(t,.25,8),1.2)@RY(.2*sin(t*4)),"happy",dict(la=(1.55,-.35,.9),ra=(1.55,-.35,.9))); toy(sc,h@T(0,1.15,0),.3,"DC2626"); toy(sc,T(X,2.5+hop(t,.25,8),2.9)@RZ(.15*sin(t*7)),.42)
    [toy(sc,T(X+q*3.5,.9,1.0)@RY(q*.4),.42,c) for q,c in((-1,"16A34A"),(1,"F2B632"))]; [(sc.sp(.3*s,.3*s,.15,T(X+(-1 if i%2 else 1)*(1.9+2.6*H(i))+q*.22*s,5+5*((t*.5+H(i+4))%1),2.0),"FF3B6B",emis=.4),sc.bx(.4*s,.4*s,.14,T(X+(-1 if i%2 else 1)*(1.9+2.6*H(i)),5-.2*s+5*((t*.5+H(i+4))%1),2.0)@RZ(pi/4),"FF3B6B",.03,emis=.4)) for i in range(9) for q in(-1,1) for s in(1.1,) if t>rea]
def letw(sc,t):
    X=Lt; room(sc,X,"0F766E","374151",26,24); q=P(t,b("i")-.25); m=T(X,8.6,-2.4)@RZ(-.03+.015*sin(t*6))@S(q); sc.bx(8.4,7.4,.2,m,"FFFDF5",.05); plate(sc,m@T(0,2.6,.12),7.4,1.3,("DEAR DAVE,",),"FFFDF5","14161F",.5); t>wnt-.25 and plate(sc,m@T(0,.8,.12),7.6,1.5,("WE DON'T WANT",),"FFFDF5","1E3A8A",.5); t>ibo-.35 and plate(sc,m@T(0,-.9,.12),7.6,1.5,("TO SEE YOUR BOAT",),"FFFDF5","DC2626",.5); plate(sc,m@T(1.8,-2.8,.12),3.4,1.0,("THE CITY",),"FFFDF5","4B5563",.5); sc.cy(.75,.12,m@T(-2.7,-2.7,.12)@RX(pi/2),"DC2626",n=24)
    dave(sc,T(X,0,1.4)@RY(pi*0),"shock",UP)
def hidw(sc,t):
    X=Lt+20; room(sc,X,"1D4ED8","64748B",26,24); g=E_(t,jfe-.25,jfe+.1); pay=t>b("j2")-.12
    if not pay:
        boat(sc,T(X,.3,-1.4)@S(.95)); 
        for i in range(8): q=cl(g*8-i); q>.02 and sc.bx(.98,5.0*q,.2,T(X-3.5+i,2.5*q+.1,1.2),("C99556","D3A166")[i%2],.02)
        pb_(sc,t,hid-.15,X,9.4,-3,("HIDE IT!",),"DC2626",7.0,2.2,six-.15)
        if t>six-.2: m=T(X-3.0,2.6,1.8)@S(1,P(t,six-.2),1); sc.bx(.9,5.0,.15,m,"FFD23F",.03); [sc.bx(.5,.07,.18,m@T(-.15,-2.1+.42*i,0),"14161F",0) for i in range(11)]; pb_(sc,t,six-.1,X,8.6,-1,("6 FEET TALL",),"1E293B",7.8,2.0)
    else:
        suit(sc,1,T(X-2.2,0,1.0)@RY(.35),"angry",dict(la=(.5,.1,1.9),ra=(1.7+.1*sin(t*10),-.1,.1))); dave(sc,T(X+2.4,0,1.0)@RY(-.35),"sad" if t>hun-.2 else "flat",dict(la=(2.8,-.28,.1),ra=(2.8,-.28,.1)) if t>hun else dict(la=(.9,1.,1.),ra=(.9,1.,1.))); pb_(sc,t,hun-.15,X,9.6,-2,("OR PAY $100",),"DC2626",8.0,2.2); [sc.add(k.box(1.3,.1,.7,.02),T(X+2.4-5*((t*1.2+i/5)%1),4.6+1.6*sin(pi*((t*1.2+i/5)%1)),2.2)@RZ(t*3+i),"4FBF70") for i in range(5) if t>hun-.1]
def phow(sc,t):
    X=Ph; s_=t>b("l")-.12; room(sc,X,"B91C1C" if not s_ else "4F6BC8","4A2530" if not s_ else "334155",30,24); call=(t>rin-.1) if not s_ else (t>ri2-.1); k_=("angry" if not s_ else "sad" if t<ri2 else "flat"); sh_=.12*sin(t*45) if (not s_ and t>fur-.1) else 0
    dave(sc,T(X-(2.1 if call else 0)+sh_,0,1.4)@RY(.25 if call else 0),k_,(dict(la=(1.3+.8*abs(sin(t*15)),.3,1.),ra=(2.3,-.28,2.0),iry=lambda q:sc.bx(.55,1.3,.3,q@T(0,-.1,.1),"14161F",.08)) if call else dict(la=(.6,.5,1.8),ra=(.6,.5,1.8)) if not s_ else dict(la=(.1,.05,.1),ra=(.1,.05,.1),lean=.15)),nod=.0 if call else .2*s_)
    if not s_ and t>fur-.15: [sc.sp(.35+.5*((t*1.6+i/6)%1),.3+.4*((t*1.6+i/6)%1),.3,T(X-(2.1 if call else 0)+(-1 if i%2 else 1)*(1.0+1.5*((t*1.6+i/6)%1)),5.0+1.8*((t*1.6+i/6)%1),1.0),"FFFFFF",emis=.3) for i in range(6)]; pb_(sc,t,fur-.1,X,9.0,-2,("FURIOUS!",),"7F1D1D",7.2,2.0,rin-.15)
    if call:
        sc.bx(3.2,2.9,2.0,T(X+2.5,1.45,.4),"6B3E1F",.05); m=T(X+2.5,3.6,.6)@RZ(.04*sin(t*40)); sc.bx(2.9,1.2,1.7,m,"1F2937",.12); sc.bx(.7,1.0,.3,m@T(-.9,.2,.8),"374151",.05); u=int(t*5)%2; sc.sp(.2,.2,.12,m@T(1.0,.25,.88),"EF2B2B" if u else "5B1A1A",emis=2.*u); plate(sc,m@T(.1,-.25,.87),1.5,.45,("CITY HALL",),"1F2937","FFFFFF",.6,160)
        if not s_: bub(sc,t,ang-.6,X,9.4,-.5,("GRRR! @#&%!!",),"DC2626",7.4,2.3)
        else: bub(sc,t,sor-.3,X,9.4,-.5,("SORRY...",),"1D4ED8",6.4,2.1)
def phn(sc,m,s=1.): m=m@S(s); sc.bx(3.9,2.3,.25,m,"14161F",.15); sc.panel(3.6,1.8,m@T(0,0,.14),ptex(False),.5)
def glow(sc,t):
    X=Gl; room(sc,X,"1E1B4B","312E81",34,26); [sc.sp(.09,.09,.05,T(X-9+18*H(i),5+13*H(i+3),-7),"FFFFFF",emis=1.5) for i in range(40)]; g=T(X,8.6,-3.4)@RY(t*1.2); sc.sp(2.9,2.9,2.9,g,"2F8FE8",spec=.7); [sc.sp(r,r*.8,.5,g@RY(a)@RX(-l_)@T(0,0,2.62),"4DB85B") for r,a,l_ in((1.1,0,.4),(.9,.9,-.4),(1.2,2.0,.5),(1.0,3.1,-.2),(.9,4.1,.5),(1.1,5.2,-.3))]
    for i in range(5): a=t*1.5+i*2*pi/5; z=3.4*sin(a); phn(sc,T(X+4.1*math.cos(a),8.6+.9*math.cos(a+1),-3.2+z*1.1)@RZ(.1*sin(t*4+i)),.62)
    [civ(sc,(1,3,4)[i],T(X-3.1+3.1*i,hop(t+i*.3,.4,9),1.6)@RY(.2*(1-i)),"shock" if i==1 else "happy",CHEER(t,i)) for i in range(3)]; pb_(sc,t,wor-.2,X,13.6,-2,("ALL OVER THE WORLD",),"DC2626",9.0,1.8)
def othw(sc,t):
    X=Ot; sc.bx(60,.1,7,T(X,.05,2),"B9BEC9",0); HZ=("2B7FC4","DC6B2F","C0427A","D9A21B"); [ (sc.bx(6.4,7,5,T(X-11+7.4*i,3.5,-9),HZ[i],.06),sc.bx(4.6,4.6,4.9,T(X-11+7.4*i,7,-9)@RZ(pi/4),HZ[i],.02),[sc.bx(5.5,.45,5.8,T(X-11+7.4*i+q*2.0,8.8,-9)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)],[sc.bx(1.4,1.6,.15,T(X-11+7.4*i+q*1.6,4.6,-6.45),"DFF3FF",.04,emis=.1) for q in(-1,1)]) for i in range(4)]
    neigh(sc,T(X-3.6,0,2.2)@RY(.7),"shock" if t>too-.2 else "happy",dict(la=(.5,.3,.6),ra=(1.9+.3*sin(t*9),.3,.2),iry=BRU(sc)))
    for i in range(4): m=T(X-.9+2.1*i,hop(t+i*.17,.45,10),1.9-.25*i); civ(sc,(1,3,4,2)[i],m@RY(-.55),"happy",dict(la=(2.9,.05,.1),ra=(2.9,.05,.1))); toy(sc,m@T(0,6.3,0)@RY(.3*sin(t*5+i)),.3,CC[(0,2,3,4)[i]])
    pb_(sc,t,oth-.15,X,10.6,-1,("OTHER BOAT OWNERS",),"1D4ED8",9.0,1.8,too-.25); pb_(sc,t,too-.2,X,10.6,-1,("ME TOO!",),"16A34A",7.4,2.2)
def cityw(sc,t):
    X=Ct; room(sc,X,"475AA8","6B4A2F",28,24); m=T(X,10.2,-5.2); sc.bx(9.2,5.0,.3,m,"8A5A33",.08); sc.panel(8.6,4.3,m@T(0,0,.17),ptex(False),.45); o=t>W("s","do",1)-.15
    if not o: [suit(sc,i,T(X-3+3*i,1.1,-.6)@RY(.3*(1-i)),("flat","angry","flat")[i],dict(la=(.5,.1,1.9),ra=(2.2,-.35,2.0)) if i!=1 else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))) for i in range(3)]; sc.bx(9.4,2.9,2.0,T(X,1.45,1.6),"6B3E1F",.08); [plate(sc,T(X-3+3*i,6.9+.15*sin(t*6+i),.2)@S(P(t,cit+.08*i)),1.1,1.4,("?",),"DC2626","FFFFFF",.6) for i in range(3)]
    else:
        u=E_(t,pa2-.2,W("s","it")+.15); y=6.3+2.2*sin(t*7); w_=max(.1,6.2*u); sc.bx(w_,4.35,.1,m@T(-4.3+w_/2,0,.22),"F8FAFC",.01); x=X-4.3+w_; r=T(x,y+2.6,-4.5); sc.cy(.5,2.0,r@RZ(0),"F8FAFC",n=18); sc.cy(.1,4.4,r@T(.5,-2.6,.4),"4B5563",n=8)
        suit(sc,0,T(x+.9,1.2,-2.6)@RY(pi-.3),"flat",dict(la=(2.3+.3*sin(t*7),-.1,.3),ra=(2.3+.3*sin(t*7),-.1,.3))); dave(sc,T(X-3.0,0,1.8)@RY(.35),"shock",dict(la=(2.3,-.25,1.6),ra=(2.3,-.25,1.6))); pb_(sc,t,pa2-.2,X,14.2,-3,("PAINT OVER IT?",),"DC2626",8.8,1.8)
def calw(sc,t):
    X=Ca; sc.bx(64,.3,30,T(X,.02,3),"F6DDA0",0); sc.bx(64,.5,50,T(X,-.05,-34),"1E90C8",0,spec=.8); [sc.bx(3,.08,.25,T(X-20+40*H(i)+.8*sin(t*1.6+i),.24,-10-16*H(i+7)),"CFEFFF",0,emis=.3) for i in range(24)]; sc.sp(3.4,3.4,.3,T(X-5.5,15,-50)@S(1.4),"FFE08A",emis=1.6); palm(sc,X-5.6,-3,8.5); palm(sc,X+5.9,-4,9.5)
    boat(sc,T(X+.2+1.2*sin(t*.8),-.6+.25*sin(t*3),-10.5)@RZ(.05*sin(t*3))@S(1.1),None,False); dave(sc,T(X,hop(t,.3,8),1.2),"happy",CHEER(t)); [sc.bx(.5,.1,2.2,T(X+q*3.2,.3,2.4)@RY(q*.2),c,.04) for q,c in((-1,"DC2626"),(1,"2B6BF3"))]
    pb_(sc,t,rl-.15,X,12.6,-3,("REAL STORY",),"16A34A",8.4,2.0,cal-.1); pb_(sc,t,cal-.08,X,12.6,-3,("CALIFORNIA",),"C2410C",9.0,2.2,t24-.05); pb_(sc,t,t24-.03,X,12.6,-3,("2024",),"1E3A8A",7.0,2.6)
def namw(sc,t):
    X=Nm; place(sc,X); s=1.35; m=T(X+.4,0,-.8)@S(s); boat(sc,m); f=max(0,t-mig+.12); pm=T(X-.4,2.72,-.8+1.26*s+.06)
    n=t>mig-.12; plate(sc,pm,6.6,1.15,("MIGHT AS WELL",),"FFFFFF","1D4ED8",.55,140)
    if f<.6: sc.bx(7.2,1.9,.14,pm@T(0,-16*f*f,.2+2*f)@RZ(.25*f),"DC2626",.06); f<=0 and plate(sc,pm@T(0,0,.3),5,1.5,("? ? ?",),"DC2626","FFFFFF",.6)
    dave(sc,T(X-3.0,2.9+hop(t,.3,9)*n,-1.2)@RY(.25),"smirk" if not n else "happy",dict(la=(.5,.1,.5),ra=(1.3,.35,.1)) if not n else dict(la=(.9,1.,1.),ra=(.9,1.,1.))); conf(sc,t,wel,X,1); n and [star(sc,T(X-4+8*i/5,1.1+.3*sin(t*6+i),1.9)@RZ(t*2+i),.25) for i in range(6)]
WS=[(Lv,lovw,16,16),(Be_,betw,15,15),(H0,home,24,17),(Lt,letw,13,13),(Lt+20,hidw,13,13),(Ph,phow,15,15),(Gl,glow,17,17),(Ot,othw,20,20),(Ct,cityw,14,14),(Ca,calw,26,30),(Nm,namw,20,14)]
def s_all(t,u):
    ptex(); ptex(False); sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,160,L=1400,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]
    for x,f,r,_ in WS:
        if abs(x-cx)<(10 if f in(letw,hidw) else 12)+r-6: f(sc,t)
    for i in range(-16,48):
        x=i*9.
        if abs(x-cx)<30 and not any(abs(x-w[0])<w[3]+1 for w in WS): stage.tree(sc,x,-6-3*(i%2),1.2,i)
    sh=(0,0,0)
    for q in(fen,nop,no2,fiv,hun,mig,qbo): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-3),-2),radius=23 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("squeak",.1),("squeak",.45),("squeak",.9),("boom",.03),("ding",pnt),("pop",sam),("pop",sm2),("ding",hou),("steps",roa),("crash",fen),("boom",fen),("horn",slo),("squeak",slo+.1),("pop",sho),("pop",win-.2),("squeak",art-.4),("pop",art),("squeak",fou),("squeak",fou+.3),("ding",day),("sad",bet),("pop",rea),("pops",lov-.2),("boom",nop),("ding",exa),("pop",yea),("steps",yea+.2),("pop",nob),("steps",b("h")),("pop",let),("boom",cty),("flip",wnt-.3),("boom",ibo),("pop",hid),("pops",jfe-.2),("ding",six),("boom",hun),("coins",hun+.1),("boom",fur),("bell",rin),("boom",ang),("crash",ang+.1),("sad",bad),("bell",ri2),("pop",sor),("machine",bui-.1),("pops",bui),("ding",si2),("ding",ask),("pop",nev),("ding",loo),("up",loo-.1),("pop",nb2),("whoosh",qbo-.1),("boom",qbo),("cheer",qbo+.1),("click",b("r")+.1),("click",b("r")+.4),("ding",wor),("pop",oth),("pops",W("r2","want")),("cheer",too),("pop",cit),("squeak",pa2),("squeak",pa2+.25),("boom",no2),("steps",man),("steps",rou),("crash",fiv),("ding",fiv),("cheer",fiv+.05),("ding",rl),("pop",cal),("ding",t24),("pop",kno),("whoosh",mig-.1),("boom",mig),("ding",wel),("cheer",wel+.1)]+[("whoosh",b(x)-.2) for x in("b","c","d","o","e","e2","f","g","i","j","k","l","m","p","r","r2","s","t","u","v")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
