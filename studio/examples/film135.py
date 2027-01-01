import sys
from auto import *
from items import hous
b=lambda key:st(key); END=stage.TOTAL
Ns,Sl,Ms,Pr,Ny,Tx,Ma,Lo,Hm,Ca,Yr,Dr,Wr,Bo,Ve,Ra,Cf,Cr,Sp,Hm2=[62.*i for i in range(20)]
nin=W("a","ninety"); ten=W("a2","ten"); npw=W("a2","newspaper"); adv=W("a2","advert"); sel=W("b","selling"); hou=W("b2","house"); car_=W("b2","car"); nth=W("b2","nothing"); mes=W("c","message"); one=W("c","one"); nev=W("d","never"); big=W("e","biggest"); ame=W("e","america"); yor=W("e2","york"); tex=W("e2","texas"); mad=W("f","mad"); lov=W("f2","love"); nop=W("g","nope"); flm=W("g","film"); wif=W("g","wife")
slo=W("h","slow"); sld=W("h","slideshow"); s1=W("i","stops"); s2=W("i","starts"); s3=W("i","stops",1); rin=W("j","rings"); sin_=W("j","since"); nt=W("j","nineteen"); sor=W("k","sorry"); nta=W("k","not"); ag1=W("l","again"); ag2=W("l","again",1); fiv=W("l","five"); pst=W("m","posting"); adm=W("m","adverts"); fst=W("m","fast"); fin=W("n","fine"); snd=W("n","send",1); on_=W("n","one")
fo_=W("o","for"); bos=W("o2","boss"); cmp_=W("o2","company"); sam=W("p","same"); phr=W("p","rings"); ofc=W("p","office"); wek=W("q","week"); two=W("q","two"); new=W("q","new"); hun=W("r","hundred"); fas=W("r","faster"); rl=W("s","real"); cal=W("s","california"); t21=W("s","twenty"); tt=W("t","ten"); jst=W("t","just"); mon=W("u","money"); wel=W("u","well"); fnl=W("v","finally"); ends=W("v","ends")
CAM=autocam([(0,Ns-.6,16,5.2,1.0,.8),(b("a2")-.2,Ns,20,6.0),(npw-.3,Ns,21.5,7.0),(b("b")-.3,Sl,18,5.6),(b("b2")-.2,Sl,22.5,6.6),(nth-.1,Sl,21.5,6.4),(b("c")-.3,Ms,22,6.4),(one-.2,Ms,18,5.6),(b("d")-.2,Ms,21,6.0),(b("e")-.3,Pr,23,6.8),(ame-.12,Ny,23,6.8),(yor-.3,Ny,21,6.4),(tex-.4,Tx,21.5,6.2),
(b("f")-.18,Ma,17.5,5.4),(b("f2")-.3,Lo,18.5,5.6),(b("g")-.38,Hm,19,5.6),(W("g","wants")-.1,Hm,21.5,6.0),(b("h")-.3,Hm,22,6.4),(W("h","every")-.1,Hm+.8,19,6.6),(b("i")-.3,Hm+1.2,17,6.8),(b("j")-.3,Ca,20.5,6.0),(sin_-.3,Ca,18.5,6.0),(b("k")-.3,Ca+.3,20,6.0),(nta-.2,Ca,20.5,6.2),(b("l")-.3,Yr,19,5.8),(fiv-.3,Yr,20.5,6.4),
(b("m")-.3,Dr,22,6.0),(fst-.3,Dr,19.5,5.6),(b("n")-.3,Dr,17.5,5.4),(snd-.3,Wr,20.5,6.4),(b("o")-.3,Bo,21.5,6.0),(b("o2")-.25,Bo,18.5,5.8),(cmp_-.3,Bo,21,6.6),(b("p")-.3,Hm,20.5,5.8),(ofc-.55,Hm-.5,18,5.6),(b("q")-.3,Ve,24,6.0),(new-.3,Ve,20.5,5.4),(b("r")-.3,Ra,21.5,5.6),(fas-.2,Ra,20,5.4),
(b("s")-.3,Cf,25,7.0),(cal-.2,Cf,22,6.4),(b("t")-.3,Cr,20,6.0),(jst-.2,Cr,18.5,5.8),(b("u")-.3,Sp,18.5,5.6),(mon-.1,Sp,19.5,5.8),(b("v")-.3,Hm2,21.5,6.2),(ends-.3,Hm2,19.5,6.0)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
SIT=dict(ll=(1.45,1.4),rl=(1.45,1.4))
def old(sc,m,kind="smirk",pose=None,**q):
    h=k.person(sc,m,"F07A1A",kind,0,pose,hat="cap",hair="F3F4F6",**q); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("DAVE",),300,120,"FFFFFF","14161F"),.3); [sc.bx(.42,.15,.14,h@T(s*.26,-.2,.7)@RZ(-s*.28),"FFFFFF",.05) for s in(-1,1)]; return h
def wife(sc,m,kind="happy",pose=None): return k.person(sc,m,"A21CAF",kind,3,pose,hat="bun",hair="E5E7EB",legs="7A6A8A")
def suit(sc,i,m,kind="angry",pose=None): h=k.person(sc,m,("1E293B","1E3A8A","374151")[i%3],kind,(0,3,1)[i%3],pose,hair=("111111","8A8F99","5B2A12")[i%3],legs="1E293B"); t0=h@T(0,-.66,0); sc.bx(.6,1.1,.06,t0@T(0,-.5,.52),"FFFFFF",.01); sc.bx(.2,.95,.08,t0@T(0,-.55,.55),"DC2626",.02); return h
def head_(sc,h): sc.bx(1.6,.14,.2,h@T(0,.72,0),"14161F",.05); [sc.bx(.2,.6,.5,h@T(q*.76,.1,0),"14161F",.08) for q in(-1,1)]; sc.bx(.1,.1,.6,h@T(-.74,-.25,.4),"14161F",.02)
def npage(sc,m,s=1.,ad=None,c="DC2626",top="THE BIG PAPER"):
    """newspaper front page 6.4 x 8.4. ad = text lines of the advert box"""
    m=m@S(s); [sc.bx(6.4,8.4,.12,m@T(.1*i,-.1*i,-.12*i),"F3EFE2" if i==0 else "DDD8C8",.02) for i in range(3)]; plate(sc,m@T(0,3.55,.08),6.0,.95,(top,),"F3EFE2","14161F",.35,110); sc.bx(6.0,.07,.04,m@T(0,3.0,.08),"14161F",0)
    for j in range(3): [sc.bx(1.75-.3*((i+j)%3==2),.11,.03,m@T(-2+2*j-.1*((i+j)%3==2),2.65-.26*i,.08),"9AA0AC",0) for i in range(8 if ad else 24)]
    if ad: sc.bx(6.0,4.4,.06,m@T(0,-1.75,.08),c,.02); plate(sc,m@T(0,-1.75,.13),5.6,4.0,ad,"FFFFFF",c,.5,110)
def telly(sc,m,t,mode="play",tf=0.):
    """big telly with a little film in it. mode play | stop | end"""
    sc.bx(8.0,5.4,.5,m,"14161F",.18); sc.bx(7.4,4.8,.1,m@T(0,0,.24),"F59E0B",.02,emis=.35); sc.sp(1.0,1.0,.06,m@T(1.7,.9,.3),"FFF1B8",emis=.9); sc.bx(7.4,1.3,.12,m@T(0,-1.75,.26),"166534",.02,emis=.15); u=tf
    for i in range(4): x=((i*2.3-u*1.6)%9.2)-4.6; abs(x)<3.3 and (sc.bx(.16,1.0,.06,m@T(x,-.7,.3),"5B3A1E",.01),sc.sp(.42,.55,.06,m@T(x,-.05,.3),"15803D"))
    for i,(c,hc) in enumerate((("DC2626","3A2418"),("2563EB","D9A441"))):
        x=-1.9+1.9*i+.25*sin(u*3+i*2); q=m@T(x,-1.95+.3*abs(sin(u*8+i)),.42)@S(.36); ph=u*9+i; k.person(sc,q,c,"happy" if i==0 else "shock",i*3,run(ph),hair=hc)
    if mode=="stop":
        sc.bx(7.4,4.8,.05,m@T(0,0,1.05),"1F2937",.02) if 0 else None
        for i in range(8): a=-t*5+i*pi/4; sc.sp(.27-.025*i,.27-.025*i,.14,m@T(1.15*math.cos(a),.5+1.15*sin(a),1.15),"14161F",spec=.1)
    if mode=="end": plate(sc,m@T(0,.3,1.0),6.0,2.2,("THE END",),"14161F","FFFFFF",.8)
def hphone(sc,m,t,ring=False): # old house phone with dial
    m=m@T(0,.18*abs(sin(t*24))*ring,0)@RZ(.08*sin(t*45)*ring); sc.bx(1.9,.8,1.5,m@T(0,.4,0),"DC2626",.18,spec=.9); sc.cy(.5,.1,m@T(0,.5,.76)@RX(pi/2),"FFFFFF",n=20); sc.cy(.2,.14,m@T(0,.5,.78)@RX(pi/2),"DC2626",n=14); sc.bx(2.3,.35,.5,m@T(0,1.05,0),"B91C1C",.14,spec=.9); [sc.bx(.55,.45,.6,m@T(q*.95,.92,0),"B91C1C",.14) for q in(-1,1)]
    if ring: [sc.sp(.12,.5,.12,m@T(q*(1.7+.4*j),1.5,0)@RZ(-q*.5),"FFD23F",emis=1.) for q in(-1,1) for j in range(2) if (int(t*9)+j)%2]
HAND=lambda sc:(lambda q:(sc.bx(.35,1.5,.4,q@T(0,-.1,.15),"B91C1C",.12),[sc.bx(.5,.45,.55,q@T(0,-.1+d,.3),"B91C1C",.12) for d in(-.6,.6)]))
def lroom(sc,X,c="0F766E"): room(sc,X,c,"7A4B2A",32,24); sc.bx(13,.06,7,T(X,.2,2.2),"E8B04A",.02); sc.bx(.25,5.6,.25,T(X-6.0,2.8,-4),"8A5A33",.03); sc.cy(1.3,1.4,T(X-6.0,6.2,-4),"FFE9A8",.6,n=20,emis=.6)
def flyer(sc,m,i,s=1.): m=m@S(s); c=("DC2626","2563EB","16A34A","C2410C")[i%4]; sc.bx(2.6,1.9,.08,m,"FFFFFF",.02); plate(sc,m@T(0,0,.06),2.4,1.7,("FAST","INTERNET!"),c,"FFFFFF",.35,110); sc.panel(2.4,1.7,m@RY(pi)@T(0,0,.06),k.label(("FAST","INTERNET!"),264,187,c,"FFFFFF"),.35)
def wNs(sc,t):
    X=Ns; room(sc,X,"1D4ED8","4B5563",32,26); big_=t>npw-.35
    sc.bx(10.2,2.7,2.0,T(X,1.35,-.2),"6B3E1F",.08); sc.bx(10.6,.25,2.4,T(X,2.75,-.2),"8A5A33",.05)
    suit(sc,2,T(X+2.9,.8,-2.2)@RY(-.25),"flat" if t<.9 else "shock",dict(la=(.5,.1,.5),ra=(.5,.1,.5)) if t<.9 else UP)
    n=min(26,int(5+t*13)); [bundle(sc,T(X+.4+1.55*(i%4)-.8*((i//4)%2)*.5,3.2+.63*(i//4),-.2)@RY(.1*sin(i*5))) for i in range(min(n,16))]
    for i in range(4): u=(t*2.6+i/4)%1; t<npw-.3 and bundle(sc,T(X-2.4+4.2*u,4.3+2.6*sin(pi*u),1.0-1.0*u)@RZ(-5*u))
    old(sc,T(X-2.5,hop(t,.12,13),2.0)@RY(.95 if t<npw-.3 else .1),"smirk" if t<ten else "happy",dict(la=(.7+.6*abs(sin(t*9)),.15,.5),ra=(1.1+1.1*abs(sin(t*9+1.5)),.35,.3)) if not big_ else CHEER(t))
    pb_(sc,t,nin-.2,X-.6,9.2,-1,("90 YEARS OLD",),"8B45E0",7.0,1.7,ten-.25); pb_(sc,t,ten-.2,X,10.6,-1.6,("$10,000",),"16A34A",8.0,2.4,npw-.3)
    if big_: q=slam(t,npw-.1); npage(sc,T(X+.2,10.2+9*(1-q),-2.2)@RZ(.04*sin(t*5)),.98,("ADVERT","$10,000"))
def wSl(sc,t):
    X=Sl; room(sc,X,"C2410C","5B4636",32,24); n=t>nth-.15
    hs=dict(la=(.9,1.,1.),ra=(.9,1.,1.)); old(sc,T(X,0,1.6),"flat" if not n else "smirk",hs if int(t*3)%2 or n else dict(la=(.5,.3,.5),ra=(.5,.3,.5)),yaw=.4*sin(t*12)*(not n))
    pb_(sc,t,sel-.3,X,9.0,-1.5,("FOR SALE?",),"16A34A",7.2,2.1,b("b2")-.05)
    if t>hou-.3: m=T(X-2.5,6.9,-1.2)@S(P(t,hou-.25)*.52); hous(sc,m@RY(.25)); t>hou+.1 and [sc.bx(8.0*P(t,hou+.1),.9,.3,m@T(0,3.2,3.2)@RZ(a),"DC2626",.05) for a in(.75,-.75)]
    if t>car_-.2: m=T(X+2.6,7.6,-1.2)@S(P(t,car_-.2)*.7); car(sc,m@RY(.9),"2563EB"); t>car_+.12 and [sc.bx(5.8*P(t,car_+.1),.66,.3,m@T(0,1.4,3.0)@RZ(a),"DC2626",.05) for a in(.75,-.75)]
    pb_(sc,t,nth-.05,X,12.6,-1.5,("NOTHING!",),"DC2626",7.4,1.9)
def wMs(sc,t):
    X=Ms; room(sc,X,"312E81","1E1B4B",32,26); dk="0F1020"; d=t>b("d")-.12; x=0 if not d else 2.2
    sc.cy(2.3,.5,T(X+x,.25,-.6),"FFD23F",n=32,spec=.9); m=T(X+x,.5,-.6); h=k.body(sc,m,dk,dk,dk,dk,-1,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); hh=h@T(0,.66,0); sc.bx(1.35,1.35,1.35,hh,dk,.16); sc.bx(1.42,.42,1.42,hh@T(0,.56,0),dk,.14); plate(sc,hh@T(0,0,.72),1.1,1.15,("?",),dk,"FFD23F",.9,200)
    sc.add(k.cyl(24,.16),T(X+x,7.4,-.6)@S(2.2,14,2.2),"4B4A9A",emis=.35) if 0 else None
    [sc.bx(.25,1.5,.2,T(X+x+3.1*math.cos(a+t),4.0+3.1*sin(a+t),-1.8)@RZ(a+t+pi/2),"FFD23F",.03,emis=.7) for a in np.arange(0,2*pi,pi/6)]
    if not d: pb_(sc,t,mes-.2,X,11.2,-1.5,("A MESSAGE FOR...",),"8B45E0",8.8,1.9,one-.2); pb_(sc,t,one-.15,X,9.9,-1.5,("ONE MAN",),"DC2626",7.2,2.1)
    else: old(sc,T(X-2.6,0,1.0)@RY(.5),"flat",dict(la=(.5,.1,1.9),ra=(2.2,-.35,2.0))); pb_(sc,t,nev-.1,X,10.2,-1.5,("NEVER MET HIM",),"C2410C",8.4,1.9)
def wPr(sc,t):
    X=Pr; room(sc,X,"0E7490","374151",34,28); [sc.cy(1.1,9,T(X,y,-5.4)@RZ(pi/2)@RY(t*7),("9AA2B2","C3CAD6")[j%2],n=12,spec=1.2) for j,y in enumerate((10.2,12.8))]; sc.bx(1.2,15,2.6,T(X-5.6,7.5,-5.4),"374151",.1); sc.bx(1.2,15,2.6,T(X+5.6,7.5,-5.4),"374151",.1)
    for i in range(4): u=((t*.75+i/4)%1); npage(sc,T(X+.2*sin(i*3),11.4-9.5*u,-3.4+3.2*u)@RX(-.35-.8*u),.5,("ADVERT",))
    for s_ in(-1,1): [sc.bx(3.0,.34,2.2,T(X+s_*3.3+.15*sin(i*3),.3+.36*i,1.2),("F3EFE2","DDD8C8")[i%2],.02) for i in range(int(4+9*cl((t-b("e"))/1.6)))]
    old(sc,T(X,0,2.4),"happy",CHEER(t)); pb_(sc,t,big-.15,X,10.6,-1,("ONE OF THE BIGGEST",),"DC2626",8.8,1.8)
def wNy(sc,t):
    X=Ny; sc.bx(60,.1,16,T(X,.05,1),"9AA2B2",0); [stage.tower(sc,X-13+5.2*i,-10-3*(i%2),4.6,(13,18,15,21,14,17)[i],("B45309","1E40AF","7C2D12","334155","9F1239","3F6212")[i],i) for i in range(6)]; taxi(sc,T(X-8+6*(t-ame+.3),0,-2.4)@RY(pi/2))
    for i in range(3): m=T(X-3.0+3.0*i,hop(t+i*.2,.15,7),2.0); h=civ(sc,(1,3,4)[i],m,"shock",dict(la=(1.6,-.1,.5),ra=(1.6,-.1,.5))); npage(sc,m@T(0,3.0,1.9)@RX(-.15),.3,("ADVERT",))
    pb_(sc,t,yor-.3,X,10.6,0,("NEW YORK",),"1E3A8A",7.8,2.1)
def cact(sc,x,z,s=1.): m=T(x,0,z)@S(s); sc.cy(.55,5,m@T(0,2.5,0),"2F8F46",n=14); sc.sp(.55,.5,.55,m@T(0,5,0),"2F8F46"); [(sc.cy(.35,1.3,m@T(q*.9,y,0)@RZ(pi/2),"2F8F46",n=12),sc.cy(.35,1.6,m@T(q*1.5,y+.7,0),"2F8F46",n=12),sc.sp(.35,.35,.35,m@T(q*1.5,y+1.5,0),"2F8F46")) for q,y in((-1,2.2),(1,2.9))]
def wTx(sc,t):
    X=Tx; sc.bx(60,.1,44,T(X,.05,-14),"E39A4F",0,spec=0); [sc.bx(w_,h_,5,T(X+x,h_/2,-22),"B4532A",.3) for x,w_,h_ in((-9,8,9),(0,5,6),(9,9,11))]; cact(sc,X-5.0,-3,1.2); cact(sc,X+5.2,-4,1.5)
    for i,q in enumerate((-1.7,1.7)): m=T(X+q,hop(t+i*.3,.2,8),1.8); k.person(sc,m,("B91C1C","1D4ED8")[i],"shock",(0,1)[i],dict(la=(1.6,-.1,.5),ra=(1.6,-.1,.5)),hat="cowboy",extra="stache",legs="1E3A8A"); npage(sc,m@T(0,3.0,1.9)@RX(-.15),.3,("ADVERT",))
    pb_(sc,t,tex-.25,X,10.4,-1,("TEXAS",),"B91C1C",7.0,2.3)
def wMa(sc,t):
    X=Ma; room(sc,X,"7C3AED","4B2A75",32,24); h=old(sc,T(X,hop(t,.5,10),1.2)@RY(.5*sin(t*9)),"shock",dict(la=(2.6,.5+.3*sin(t*17),.3),ra=(2.6,.5-.3*sin(t*17),.3))); sc.cy(.95,.9,h@T(0,.95,0),"9AA2B2",1.05,n=24,spec=2.); sc.bx(1.8,.2,.3,h@T(1.7,.8,0),"14161F",.06)
    [sc.bx(.45,.45,.45,T(X+3.2*math.cos(t*4+i*pi/3),6.6+.9*sin(t*4+i*pi/3),1.0)@RZ(t*6+i)@RY(t*5),CC[i%5],.08) for i in range(6)]; pb_(sc,t,mad-.3,X,10.4,-1.5,("GONE MAD?",),"DC2626",7.2,2.0)
def heart(sc,m,s): m=m@S(s); [sc.sp(.5,.5,.3,m@T(q*.36,.2,0),"FF3B6B",emis=.4) for q in(-1,1)]; sc.bx(.68,.68,.3,m@T(0,-.02,0)@RZ(pi/4),"FF3B6B",.04,emis=.4)
def wLo(sc,t):
    X=Lo; room(sc,X,"0E7490","1E3A5F",32,24); old(sc,T(X,hop(t,.25,6),1.4)@RZ(.06*sin(t*6)),"happy",dict(la=(1.9,-.45,1.9),ra=(1.5,.2,.9),iry=lambda q:(sc.cy(.07,2.0,q@T(0,.5,.2),"15803D",n=8),sc.sp(.4,.4,.4,q@T(0,1.6,.2),"DC2626",spec=.9)))); [heart(sc,T(X+(-1 if i%2 else 1)*(1.9+2.8*H(i)),1.5+11*((t*.35+H(i+3))%1),-2.6),.8+.5*H(i+1)) for i in range(12)]; pb_(sc,t,lov-.3,X,10.2,-1.5,("IN LOVE?",),"9D174D",7.0,2.0)
def sofa2(sc,X,t,kind,k2,ps=None,pw=None):
    sofa(sc,T(X-.2,0,1.2)@S(1.75,1.25,1.3),"B91C1C"); old(sc,T(X-1.75,-.15,2.6)@RY(.12),kind,ps or dict(SIT,la=(.9,.1,.9),ra=(.9,.1,.9))); wife(sc,T(X+1.35,-.15,2.6)@RY(-.12),k2,pw or dict(SIT,la=(.9,.1,.9),ra=(.9,.1,.9))); pop_(sc,T(X-.2,1.9,3.2),.5,"POP") 
def wHm(sc,t):
    X=Hm
    if t>b("p")-1.:
        lroom(sc,X,"1D4ED8"); rg=t<phr+.55; sc.bx(3.0,2.5,2.0,T(X+2.3,1.25,1.4),"6B3E1F",.06); hphone(sc,T(X+2.3,2.5,1.4)@S(1.15),t,rg)
        u=E_(t,phr+.2,phr+.6); old(sc,T(X-3.2+1.2*u,hop(t,.3,12)*(t<phr+.6),1.6)@RY(.6-.3*u),"flat" if t<phr-.1 else "shock",dict(la=(.5,.3,.5),ra=(.5,.3,.5)) if t<phr+.5 else dict(la=(.9,.6,.9),ra=(2.3,-.28,2.0),iry=HAND(sc)))
        pb_(sc,t,sam-.2,X,10.4,-1.5,("THE SAME DAY",),"C2410C",8.0,1.9,phr-.15); pb_(sc,t,phr-.1,X,10.2,-1.5,("RING RING!",),"DC2626",7.6,2.1,ofc-.45); bub(sc,t,ofc-.4,X-.2,10.0,-.5,("THE BOSS'S OFFICE",),"1E3A8A",7.6,2.0,tail=1); return
    lroom(sc,X); n_=t<W("g","wants")-.1; run_=t<b("h")+.2 or (b("h")<t<b("i")-.1 and ((t-b("h"))*1.6)%1<.3) or s2-.08<t<s3-.05
    tf=t if t<b("h") else b("h")+.35*int((t-b("h"))*1.6) if t<b("i")-.1 else 40+(0 if t<s2-.08 else min(t,s3-.05)-s2)
    if n_: old(sc,T(X,0,2.0),"flat",dict(la=(.9,1.,1.),ra=(.9,1.,1.)),yaw=.4*sin((t-nop)*15)); pb_(sc,t,nop-.1,X,9.4,-1.5,("NOPE.",),"DC2626",7.0,2.4); return
    st_=not(t<b("h")+.2 or s2-.08<t<s3-.05); telly(sc,T(X,9.2,-4.2),t,"stop" if st_ else "play",tf)
    an=t>b("i")-.1; kd=("happy" if not st_ else "flat") if not an else ("angry" if st_ else "happy"); pz=dict(SIT,la=(2.8,-.28,.1),ra=(2.8,-.28,.1)) if an and not st_ or (flm<t<b("h")) else None; sofa2(sc,X,t,kd,"happy" if not st_ else "sad" if an else "flat",pz)
    pb_(sc,t,slo-.1,X,13.7,-3.4,("SO SLOW",),"C2410C",6.6,1.7,sld-.2); pb_(sc,t,sld-.15,X+.8,13.7,-3.4,("A SLIDESHOW",),"8B45E0",7.6,1.7,b("i")-.1)
    for a,z,tx,c in((s1-.05,s2-.08,"STOP","DC2626"),(s2-.06,s3-.05,"GO!","16A34A"),(s3-.03,1e9,"STOP","DC2626")): pb_(sc,t,a,X+1.2,13.2,-3.0,(tx,),c,5.2,1.8,z)
def wCa(sc,t):
    X=Ca; [(sc.bx(10.4,22,.5,T(X+q*5.2,11,-7.4),("0F766E","C2410C")[i],.05),sc.bx(10.4,.3,15,T(X+q*5.2,0,-.6),("7A4B2A","4B5563")[i],.03)) for i,q in enumerate((-1,1))]; sc.bx(.5,20,9,T(X,10,-3.0),"FFFFFF",.05); no_=t>sor-.15
    old(sc,T(X-2.6,0,1.4)@RY(.35),"happy" if not no_ else "shock" if t<nta+.4 else "sad",dict(la=(.8+.35*sin(t*6),.4,1.0) if not no_ else (.9,1.,1.),ra=(2.3,-.28,2.0),iry=HAND(sc)))
    sc.bx(4.4,2.6,1.6,T(X+2.8,1.3,2.6),"2563EB",.06); h=civ(sc,4,T(X+2.7,1.0+.05*sin(t*9),.6)@RY(-.3),"happy" if not no_ else "sad" if t<nta else "flat",dict(la=(.9+.4*sin(t*9),.3,1.0),ra=(.9+.4*sin(t*8+2),.3,1.0)) if t<nta-.1 else dict(la=(.9,1.,1.),ra=(.9,1.,1.))); head_(sc,h)
    pb_(sc,t,rin-.1,X,11.6,2.0,("RING RING!",),"DC2626",7.4,1.9,sin_-.2); pb_(sc,t,sin_-.15,X,11.2,2.0,("CUSTOMER","SINCE 1960"),"1E3A8A",7.4,3.0,b("k")-.1)
    bub(sc,t,sor-.2,X+1.6,9.9,1.6,("SORRY!",),"DC2626",5.0,1.9,W("k","fast")-.1,tail=1); pb_(sc,t,W("k","fast")-.1,X,11.2,2.0,("FAST INTERNET",),"16A34A",7.8,1.7,nta-.1); pb_(sc,t,nta-.05,X,11.2,2.0,("NOT AVAILABLE",),"DC2626",8.0,2.0)
def wYr(sc,t):
    X=Yr; room(sc,X,"4338CA","3B2F4A",32,24); n=1+min(4,int(5*cl((t-b("l")+.1)/(fiv-b("l")+.45)))); m=T(X+2.3,7.2,-2.0)@RZ(.05*sin(t*12)); sc.bx(4.4,4.8,.4,m,"FFFFFF",.1); sc.bx(4.4,1.3,.46,m@T(0,1.8,0),"DC2626",.08); plate(sc,m@T(0,1.8,.25),3.8,1.0,("YEAR",),"DC2626","FFFFFF",.5); plate(sc,m@T(0,-.6,.22),3.4,3.0,(str(n),),"FFFFFF","14161F",.5)
    for i in range(3): u=(t*1.3+i/3)%1; sc.bx(2.4,2.4,.05,T(X+3.6+2.5*u,5.0-4.6*u,-1.4+2*u)@S(.6)@RZ(2.5*u)@RX(2*u),"FFFFFF",.01)
    old(sc,T(X-2.2,0,1.6)@RY(.3),"flat" if t<ag2 else "angry",dict(la=(.5,.3,.5),ra=(2.3,-.28,2.0),iry=HAND(sc))); pb_(sc,t,ag1-.2,X,11.6,-1.5,("AGAIN",),"C2410C",5.8,1.7,ag2-.2); pb_(sc,t,ag2-.15,X,11.6,-1.5,("AND AGAIN",),"C2410C",7.2,1.8,fiv-.25); pb_(sc,t,fiv-.2,X,11.6,-1.5,("5 YEARS!",),"DC2626",7.4,2.1)
def wDr(sc,t):
    X=Dr; room(sc,X,"15803D","6B4A2F",32,24); sc.bx(4.6,8.4,.3,T(X+2.4,4.2,-7.0),"FFFFFF",.05); sc.bx(3.9,7.9,.4,T(X+2.4,4.0,-6.95),"B91C1C",.05); sc.bx(1.6,.5,.2,T(X+2.4,4.6,-6.65),"FFD23F",.05); [sc.bx(1.4,2.2,.1,T(X+2.4+q*.95,2.0,-6.72),"991B1B",.03) for q in(-1,1)]
    bur=t>b("n")-.12; f=1. if bur else E_(t,b("m")-.1,fst+.3)
    [flyer(sc,T(X-5+10*H(i),.3+2.7*H(i+7)*max(0,1-abs(-5+10*H(i))/6.5)*f,-1.5+4.5*H(i+3))@RY(6*H(i+5))@RX(-1.1+.5*H(i+8)),i,.72) for i in range(int(6+50*f))]
    if not bur:
        for i in range(9): u=(t*1.35+i/9)%1; flyer(sc,T(X+2.4-(1+5.5*H(i))*u,4.6+2.6*sin(pi*u)-3.2*u,-6.3+8.2*u)@RY(7*u+i)@RX(5*u),i,.75)
        old(sc,T(X-2.3,.0,1.0)@RY(.6),"shock",dict(la=(2.3,.2,.6+.3*sin(t*12)),ra=(2.3,.2,.6+.3*sin(t*12+2)))); pb_(sc,t,adm-.2,X,11.6,-3,("MORE ADVERTS!",),"C2410C",8.4,1.9,fst-.2); pb_(sc,t,fst-.15,X,11.4,-3,("\"FAST INTERNET\"",),"2563EB",8.4,1.9)
    else:
        g=t>W("n","you")-.1; h=old(sc,T(X,.9,1.0),"angry" if not g else "smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); flyer(sc,h@T(.1,.95,.1)@RX(-1.2)@RZ(.3),1,.6); pb_(sc,t,fin-.15,X,9.9,-1.5,("FINE.",),"DC2626",6.4,2.2)
def wWr(sc,t):
    X=Wr; room(sc,X,"C2410C","5B4636",32,26); u=E_(t,snd-.3,on_+.3); npage(sc,T(X+.6,8.6,-3.0)@RZ(-.03),1.05,("DEAR BOSS,","MY INTERNET","IS RUBBISH","LOVE, DAVE") if u>.5 else ("DEAR BOSS,",),"1D4ED8"); a=t*13
    m=T(X+.6-2+4*((t*1.6)%1),6.4+.3*sin(a),-1.9)@RZ(-.5+.1*sin(a)); sc.cy(.22,3.4,m@T(0,1.8,0),"FFD23F",n=10); sc.cy(.22,.5,m@T(0,-.1,0)@RX(pi),"14161F",.1,n=10); old(sc,T(X-2.5,0,1.6)@RY(.5),"happy",dict(la=(.5,.1,.5),ra=(2.3+.3*sin(a),.0,.3)))
def wBo(sc,t):
    X=Bo; r=t>b("o2")-.15; room(sc,X,"312E81" if not r else "1E3A8A","1E1B4B" if not r else "4B3A2F",32,26)
    if r: [sc.bx(3.2,7,.2,T(X+x,9.6,-7.0),"8FD3F7",.04,emis=.25) for x in(-5.4,0,5.4)]; [stage.tower(sc,X+x,-6.6,1.6,h,"334155",i) for i,(x,h) in enumerate(())]
    sc.bx(9.4,2.7,2.2,T(X,1.35,1.6),"6B3E1F",.08); sc.bx(9.8,.3,2.6,T(X,2.8,1.6),"8A5A33",.05); sc.bx(3.0,5.6,.6,T(X,4.2,-2.2),"7F1D1D",.25)
    if not r: dk="0F1020"; h=k.body(sc,T(X,1.1,-.6),dk,dk,dk,dk,-1,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))); hh=h@T(0,.66,0); sc.bx(1.35,1.35,1.35,hh,dk,.16); sc.bx(1.42,.42,1.42,hh@T(0,.56,0),dk,.14); plate(sc,hh@T(0,0,.72),1.1,1.15,("?",),dk,"FFD23F",.9,200); pb_(sc,t,fo_-.4,X,10.6,-1.5,("WHO IS HE?",),"8B45E0",7.6,2.0)
    else:
        puff(sc,t,b("o2")-.14,(X,4.5,.6),22,["FFD23F","FFFFFF"],8); suit(sc,0,T(X,1.1,-.6),"flat" if t<cmp_-.3 else "shock",dict(la=(1.5,.25,.5),ra=(1.5,.25,.5)) if t<cmp_-.2 else UP); npage(sc,T(X+2.6,4.7,1.9)@RZ(-.1)@RX(-.2),.42,("DEAR","BOSS,"),"1D4ED8"); sc.bx(2.6,.6,.3,T(X-2.6,3.25,2.6),"FFD23F",.05); plate(sc,T(X-2.6,3.25,2.77),2.3,.5,("THE BOSS",),"FFD23F","14161F",.5,160)
        pb_(sc,t,bos-.2,X,11.0,-1.5,("THE BIG BOSS",),"DC2626",8.2,2.2)
def wVe(sc,t):
    X=Ve; sc.bx(60,.1,8,T(X,.05,4.2),"464B57",0); sc.bx(60,.2,2.2,T(X,.06,-.8),"CDD2DB",.03); hous(sc,T(X+2.6,0,-9),1.75); [stage.tree(sc,X+x,-9,1.3,i) for i,x in enumerate((-6.5,-11,10.5))]
    q=E_(t,b("q")-.3,wek+.1); vx=X-13+8.6*q; m=T(vx,hop(t,.07,20)*(q<1),1.0); sc.bx(6.0,4.0,3.0,m@T(0,2.5,0),"2563EB",.2,spec=.8); sc.bx(1.8,2.6,2.9,m@T(3.5,1.8,0),"2563EB",.25,spec=.8); sc.bx(1.0,1.1,2.95,m@T(3.75,2.5,0),"BFE8FF",.08,spec=1.5); [sc.cy(.75,.5,m@T(x,.75,1.45)@RX(pi/2),"14161F",n=20) for x in(-1.8,3.0)]; plate(sc,m@T(-.1,2.9,1.53),4.8,1.3,("INTERNET",),"2563EB","FFFFFF",.5)
    g=E_(t,two-.1,two+.4); nw=t>new-.25
    for i in(0,1): x=X+.2+2.0*i-3.4*(1-g); g>0 and k.person(sc,T(x,hop(t+i*.1,.15,10)*(g<1),3.0+.5*i)@RY(.6 if not nw else -.0),"F5D90A","happy",(1,3)[i],dict(walk(t*10,.6)) if not nw else dict(la=(1.1,.0,.5),ra=(1.1,.0,.5)) if i==0 else dict(la=(.4,.1,.5),ra=(1.5,-.5,1.0)),hat="cap",legs="1E3A8A")
    old(sc,T(X+4.2,0,1.2)@RY(-.6),"flat" if not nw else "happy",dict(la=(.5,.3,.5),ra=(.5,.3,.5)) if not nw else CHEER(t,2))
    if nw: bx_=T(X+.2,2.9,5.0)@S(P(t,new-.2)); sc.bx(2.0,.9,1.0,bx_,"FFFFFF",.12); [sc.sp(.13,.13,.08,bx_@T(-.6+.4*i,-.1,.52),"22C55E" if int(t*9+i)%2 else "14532D",emis=1.5) for i in range(4)]; [sc.cy(.07,1.3,bx_@T(q*.75,1.0,0)@RZ(-q*.15),"14161F",n=8) for q in(-1,1)]
    pb_(sc,t,wek-.3,X,11.4,-2,("1 WEEK LATER",),"8B45E0",8.6,2.0,new-.3); pb_(sc,t,new-.25,X,11.2,-2,("NEW INTERNET!",),"16A34A",8.8,2.1)
def wRa(sc,t):
    X=Ra; sc.bx(60,.12,13,T(X,.05,.6),"C2410C",0); [sc.bx(60,.03,.16,T(X,.13,z),"FFFFFF",0) for z in(-5.4,-2.2,1.6,6.4)]; [sc.bx(60,1.1,.8,T(X,1.0+1.3*j,-9-1.4*j),("1E3A8A","2563EB")[j%2],.03) for j in range(4)]; [sc.bx(.9,1.0,.7,T(X-13+1.5*i+.7*(j%2),2.1+1.3*j+.25*abs(sin(t*8+i*2+j)),-8.8-1.4*j),CC[(i*3+j)%5],.1) for i in range(18) for j in range(4)]
    x=X-2.2+.25*(t-b("r")); m=T(x,0,3.8); sc.sp(1.7,.45,.7,m@T(.3,.45,0),"C9A56B"); sc.cy(1.15,.9,m@T(-.3,1.5,0)@RX(pi/2),"8A5A33",n=26); [sc.cy(r,.95,m@T(-.3+.06*i,1.5,0)@RX(pi/2),c,n=22) for i,(r,c) in enumerate(((.85,"B98246"),(.52,"8A5A33"),(.25,"B98246")))]; [(sc.cy(.08,.9,m@T(1.7,1.1,z)@RZ(-.2),"C9A56B",n=8),sc.sp(.2,.2,.2,m@T(1.8,1.6,z),"FFFFFF"),sc.sp(.1,.1,.1,m@T(1.95,1.62,z+.06),"14161F")) for z in(-.25,.25)]; plate(sc,m@T(-.2,3.5,.2),3.2,1.1,("OLD: 3",),"4B5563","FFFFFF",.5)
    for j in range(3):
        u=((t-b("r")+.1)*1.15+j/3.)%1; rx=X-15+30*u; r=T(rx,2.9,-.6)@RZ(-pi/2); j==0 and None
    u=((t-hun+.38)*1.0); rx=X-11+22*min(1.3,max(0,u)) if t<hun+.5 else X+11; u2=((t-hun-.2)*1.3)%1; rx=X-10+20*u2 if t>hun-.2 else X-20
    r=T(rx,2.9,-.8)@RZ(-pi/2); sc.cy(.85,3.6,r,"FFFFFF",n=20,spec=.9); sc.cy(.85,1.5,r@T(0,2.5,0),"DC2626",.05,n=20); [sc.bx(.25,1.5,1.3,r@RY(a)@T(0,-1.4,1.0),"DC2626",.05) for a in np.arange(0,2*pi,pi/2)]; [sc.sp(.7-.1*i,.6,.7-.1*i,r@T(.2*sin(t*40+i),-2.3-.7*i,0),("FFD23F","FF8A1F","FF4B1F")[i%3],emis=1.3) for i in range(5)]; plate(sc,T(rx,4.7,-.6),3.8,1.1,("NEW: 300+",),"16A34A","FFFFFF",.5)
    pb_(sc,t,hun-.2,X,10.8,-2,("100x FASTER",),"16A34A",8.6,2.3)
def wCf(sc,t):
    X=Cf; sc.bx(60,.1,9,T(X,.05,3.4),"464B57",0); [sc.bx(2.2,.03,.28,T(X-20+5*i,.12,3.4),"FFF3C4",0) for i in range(9)]; [sc.sp(rx,h_,9,T(X+x,-1,-40),c,spec=0) for x,rx,h_,c in((-16,17,13,"8FA65A"),(6,20,16,"A3B567"),(28,16,12,"8FA65A"))]; [palm(sc,X+x,-3.5,9+(i%2)) for i,x in enumerate((-6.2,-2.2,2.2,6.2))]; [hous(sc,T(X+x,0,-14),1.3) for x in(-10,0,10)]; sc.sp(3.4,3.4,.3,T(X+7,20,-60)@S(1.5),"FFE08A",emis=1.6)
    x=X-3.6+3.0*(t-b("s")+.2); m=T(x,0,3.6)@RY(pi/2); car(sc,m,"DC2626"); old(sc,T(x-.3,.25,3.6)@RY(.4),"happy",dict(la=(2.8,-.2,.2),ra=(1.3,.1,.6)))
    pb_(sc,t,rl-.15,X,13.0,-2,("REAL STORY",),"16A34A",8.4,2.0,cal-.1); pb_(sc,t,cal-.08,X,12.4,-2,("CALIFORNIA",),"C2410C",9.0,2.2,t21-.05); pb_(sc,t,t21-.03,X,12.4,-2,("2021",),"1E3A8A",7.0,2.6)
def wCr(sc,t):
    X=Cr; room(sc,X,"B91C1C","5B2A2A",32,24); j_=t>jst-.1; [civ(sc,(1,3,4,2)[i],T(X+x,hop(t+i*.2,.3,9),z)@RY(-x*.06),"shock" if i%2==0 or not j_ else "angry",UP if not j_ else dict(la=(.9,1.,1.),ra=(.9,1.,1.))) for i,(x,z) in enumerate(((-3.0,1.6),(0,2.0),(3.0,1.6)))]; [civ(sc,i+2,T(X+x,.9,-1.6),"shock",dict(la=(2.3,-.2,1.6),ra=(2.3,-.2,1.6)) if j_ else UP) for i,x in enumerate((-1.6,1.6))]
    bub(sc,t,tt-.15,X,10.2,-.5,("$10,000?!",),"DC2626",7.2,2.3,jst-.1); bub(sc,t,jst-.05,X,10.2,-.5,("FOR INTERNET?!",),"DC2626",8.0,2.1)
def wSp(sc,t):
    X=Sp; room(sc,X,"6D28D9","3B2A5A",32,24); sc.bx(4.0,3.6,1.0,T(X,2.6,-.4),"B45309",.3); sc.bx(4.0,1.4,3.0,T(X,.9,.8),"B45309",.25); [sc.bx(.9,2.2,3.0,T(X+q*2.1,1.3,.8),"92400E",.25) for q in(-1,1)]; old(sc,T(X,.35,1.6),"smirk",dict(SIT,la=(.9,.5,.8),ra=(2.2+.1*sin(t*5),-.1,.3) if t>mon-.2 else (.9,.5,.8)))
    for i in range(14): u=(t*.45+H(i))%1; x=-4.6+9.2*H(i+3); abs(x)>1.5 and sc.bx(1.3,.06,.7,T(X+x,13-13*u,-1+3*H(i+5))@RX(t*3+i)@RZ(t*2+i),"4FBF70",.02)
    pb_(sc,t,mon-.15,X,9.9,-1.5,("MONEY WELL SPENT",),"16A34A",8.8,2.0)
def wHm2(sc,t):
    X=Hm2; lroom(sc,X); e=t>ends-.2; telly(sc,T(X,9.2,-4.2),t,"end" if e else "play",t); sofa2(sc,X,t,"happy","happy",dict(SIT,la=(2.8,-.28+.1*sin(t*11),.1),ra=(2.8,-.28-.1*sin(t*11),.1)) if e else None,dict(SIT,la=(2.8,-.28-.1*sin(t*11),.1),ra=(2.8,-.28+.1*sin(t*11),.1)) if e else None); e and conf(sc,t,ends,X,2)
WS=[(Ns,wNs),(Sl,wSl),(Ms,wMs),(Pr,wPr),(Ny,wNy),(Tx,wTx),(Ma,wMa),(Lo,wLo),(Hm,wHm),(Ca,wCa),(Yr,wYr),(Dr,wDr),(Wr,wWr),(Bo,wBo),(Ve,wVe),(Ra,wRa),(Cf,wCf),(Cr,wCr),(Sp,wSp),(Hm2,wHm2)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,580,L=1800,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]
    for x,f in WS:
        if abs(x-cx)<(36 if f in(wNy,wTx,wCf,wVe,wRa) else 27): f(sc,t)
    for i in range(-3,150):
        x=i*9.
        if abs(x-cx)<26 and not any(abs(x-w[0])<(31 if w[1] in(wNy,wTx,wCf,wVe,wRa) else 18) for w in WS): stage.tree(sc,x,-6-3*(i%2),1.2,i)
    sh=(0,0,0)
    for q in(npw,nth,nop,nta,fin,bos,tt,hun): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("coins",.02),("flip",.3),("pop",nin),("coins",1.0),("ding",ten),("coins",ten+.1),("boom",npw),("crash",npw+.05),("pop",sel),("pop",hou-.1),("horn",hou+.15),("pop",car_-.05),("horn",car_+.15),("boom",nth),("pop",mes),("boom",one),("pop",nev),("machine",b("e")),("machine",big),("ding",ame),("horn",yor-.2),("pop",yor),("pop",tex),("boom",mad),("squeak",mad-.2),("up",lov-.2),("ding",lov),("boom",nop),("pop",flm),("ding",wif),("down",slo),("click",W("h","every")),("click",W("h","looks")),("click",sld),("boom",s1),("up",s2),("boom",s3),("sad",s3+.1),("bell",rin),("pop",sin_),("ding",nt),("sad",sor),("pop",W("k","fast")),("boom",nta),("bell",ag1),("bell",ag2),("flip",ag1+.2),("boom",fiv),("pops",pst-.2),("pops",adm),("pops",fst),("boom",fin),("ding",snd),("squeak",snd+.2),("squeak",on_),("pop",fo_),("flip",bos-.2),("boom",bos),("crash",cmp_),("pop",sam),("bell",phr-.1),("bell",phr+.35),("click",phr+.6),("pop",ofc),("horn",wek),("steps",two),("ding",new),("cheer",new+.1),("squeak",b("r")+.1),("up",hun-.2),("boom",hun),("whoosh",hun+.3),("cheer",fas),("ding",rl),("horn",cal-.2),("pop",cal),("ding",t21),("crowd",W("t","said")),("boom",tt),("pop",jst),("ding",mon),("coins",wel),("pop",fnl),("boom",ends),("cheer",ends+.1),("coins",ends+.4)]+[("whoosh",b(x)-.2) for x in("b","c","e","f","f2","g","h","j","l","m","o","p","q","r","s","t","u","v")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
