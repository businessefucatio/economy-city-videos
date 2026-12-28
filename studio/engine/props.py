import sys
from stage import *
import stage
WHITE=["FFFFFF"]; GOLD="FFC928"
NAMES=["BAKERY","SUPERMARKET","CINEMA","TOYS","BOOKS","CAFE"]; SC=["E98A4B","3FA9E8","D9466F","8B6BE8","35B37E","F06A5D"]
def ground(sc,road=True,g="74C94F"):
    sc.bx(300,.2,200,T(20,-.12,-20),g,0,spec=0)
    if road:
        sc.bx(300,.08,8.4,T(20,0,3.2),"3B3F4A",0,spec=.05); sc.bx(300,.26,4.4,T(20,.08,-3.4),"B1B8C4",.05)
        for i in range(-14,30): sc.bx(2.2,.03,.28,T(i*5,.06,3.2),"FFF3C4",0)
def back(sc,x0=-20,x1=80,z=-30,t=0.):
    cs=["E8D8C3","C7D6E8","E3C3C0","CFE3D0","D9CBE8","F0E2B8"]
    n=0; x=x0
    while x<x1: tower(sc,x,z-6*H(n),7,17+15*H(n+3),cs[n%6],n%7); x+=8.8; n+=1
    for i in range(8): cloud(sc,x0+i*18+t*.7,34+7*H(i),-72-9*H(i+2),1.5+H(i+4))
def loaf(sc,m,s=1.):
    m=m@S(s); sc.bx(3.2,1.3,1.5,m,"D98E45",.4,spec=.3); sc.bx(3.0,.7,1.35,m@T(0,.62,0),"E8A65C",.34)
    for i in(-1,0,1): sc.bx(.18,.25,1.1,m@T(i*.85,.95,0)@RY(.35),"F6D9A8",.05)
def prop(sc,i,m,t):
    if i==0: loaf(sc,m@T(0,.8,0)@RY(.2*sin(t*2)),1.25)
    elif i==1:
        sc.bx(2.6,1.5,1.7,m@T(0,1.3,0),"D7DCE3",.12); [sc.sp(.55,.55,.55,m@T(-.8+j*.8,2.2,0),["E5383B","F5B700","22A45D"][j]) for j in range(3)]; sc.bx(1.8,.2,.2,m@T(1.7,2.2,0)@RZ(.4),"E5383B",.05); [sc.cy(.3,.3,m@T(q,.3,.6)@RX(pi/2),"1A1C22") for q in(-.9,.9)]
    elif i==2:
        sc.cy(.9,2.0,m@T(0,1.0,0)@S(1,1,1),"FFFFFF",1.25); [sc.bx(.28,2.0,.1,m@T(j*.5,1.0,1.02),"E5383B",.03) for j in(-1,0,1)]
        [sc.sp(.42,.42,.42,m@T(math.cos(j*1.1)*.75,2.2+.25*H(j)+.1*sin(t*9+j),sin(j*1.1)*.75),"FFF0B8") for j in range(9)]
    elif i==3: sc.bx(1.6,1.6,1.6,m@T(0,.9,0)@RY(.5+t*.5),"FFD23F",.12); sc.sp(.9,.9,.9,m@T(1.7,.9,0),"E5383B"); 
    elif i==4: [sc.bx(2.4,.5,1.7,m@T(0,.3+j*.52,0)@RY(j*.25),["2B6BF3","E5383B","F5B700","22A45D"][j],.05) for j in range(4)]
    else: sc.cy(.95,1.6,m@T(0,.9,0),"FFFFFF",1.1); sc.cy(.95,.1,m@T(0,1.72,0),"6B3E1F"); [sc.bx(.25,.7,.25,m@T(.2*j,2.4+.2*sin(t*4+j),0),"FFFFFF",.1,emis=.3) for j in(-1,1)]
def shop(sc,i,x,z,t,own=0.,name=None,m=None,col=None,open_=0.):
    """own: 0..1 how far the gold sign has slammed on"""
    m=T(x,0,z) if m is None else m; c=col or SC[i%6]; g=own>.0
    sc.bx(8.6,8.0,6,m@T(0,4.0,0),"FBF3E4" if own<1 else "FFE9A8",.1); sc.bx(9,.6,6.4,m@T(0,8.2,0),c if own<1 else GOLD,.1); prop(sc,i%6,m@T(0,8.5,-.4),t)
    for j in range(8): sc.bx(1.08,.14,1.9,m@T(-3.78+j*1.08,4.9,3.75)@RX(.35),(c if own<1 else GOLD) if j%2 else "FFFFFF",.03)
    sc.bx(4.2,2.3,.12,m@T(-1.7,2.0,3.02),"9BD8F5",.02,emis=.22,spec=1.); sc.bx(4.5,.3,.7,m@T(-1.7,.75,3.2),"8A5A33",.05)
    d=m@T(1.6,1.75,3.05)@RY(-1.7*open_)@T(.9,0,0); sc.bx(1.8,3.4,.14,d,"6B3E1F",.04); sc.sp(.12,.12,.12,d@T(.6,0,.15),GOLD)
    if open_>0: sc.bx(1.8,3.4,.05,m@T(2.5,1.75,3.03),"2A1B12",0)
    sc.bx(8.0,1.55,.3,m@T(0,6.7,3.12),c,.08); sc.panel(7.6,1.3,m@T(0,6.7,3.28),k.label((name or NAMES[i%6],),700,120,c),.3)
    if g:
        q=min(1,own); p=m@T(0,6.7,3.45+(1-q)*9)@RZ(.0+(1-q)*.8)@S(1+(1-q)*.8); sc.bx(8.5,2.0,.35,p,GOLD,.1,emis=.12,spec=.9); sc.panel(8.0,1.65,p@T(0,0,.19),k.label(("MINE",),800,165,"14161F","FFD23F"),.45)
def baron(sc,m,kind="smirk",pose=None,**q):
    h=k.person(sc,m,"17171C",kind,3,pose,hat="top",extra="stache",legs="17171C",**q)
    t0=h@T(0,-.66,0); sc.panel(.95,.75,t0@T(0,-.95,.515),k.label(("£",),190,150,"17171C","FFD23F"),.5); sc.cy(.70,.22,h@T(0,.84,0),GOLD,emis=.1,spec=.8); return h
slam=lambda t,t0:cl((t-t0+.14)/.14)
CHEER=lambda t,i=0:dict(la=(2.8,.25+.3*sin(t*11+i),.2),ra=(2.8,.25+.3*sin(t*11+i+1),.2))
def board(sc,m,lines,bg,w=4.2,h=3.,fg="FFFFFF"): sc.bx(w,h,.35,m,"FFFFFF",.1); sc.panel(w-.35,h-.35,m@T(0,0,.19),k.label(lines,int((w-.35)*130),int((h-.35)*130),bg,fg),.35)
back_=lambda x:0 if x<=0 else stage.back(x)
def mixenv(a,b,x): return {n:(a[n]*(1-x)+b[n]*x if n=="fog" else lp(a[n],b[n],x)) for n in a}
SEP=dict(sun=(.5,.6,.55),sunc=(1.35,1.02,.66),amb=(.50,.42,.34),gnd=(.30,.22,.15),top=(.42,.36,.30),hor=(.95,.74,.48),fog=.008)
def derrick(sc,x,z,s,t):
    m=T(x,0,z)@S(s)
    for lv in range(4):
        a=2.6-lv*.55; b_=a-.55
        for sx in(-1,1):
            for sz in(-1,1): sc.bx(.26,3.1,.26,m@T(sx*(a+b_)/2,1.5+lv*3,sz*(a+b_)/2)@RZ(sx*.18)@RX(-sz*.18),"6B4A2F",.03)
        sc.bx(2*b_+.3,.22,.22,m@T(0,3+lv*3,b_),"7C5A3A",.03); sc.bx(2*b_+.3,.22,.22,m@T(0,3+lv*3,-b_),"7C5A3A",.03); [sc.bx(.22,.22,2*b_,m@T(s_*b_,3+lv*3,0),"7C5A3A",.03) for s_ in(-1,1)]
def barrel(sc,m,c): sc.cy(.95,2.2,m@T(0,1.1,0),c,n=18); [sc.cy(1.0,.16,m@T(0,y,0),"2B2F38",n=18) for y in(.35,1.1,1.85)]
def oilbase(sc,t):
    ground(sc,False,"C99A5B"); [derrick(sc,x,z,s,t) for x,z,s in((-13,-26,1.5),(-4.5,-34,1.9),(7,-30,1.7),(15,-24,1.4),(0,-46,2.2))]
    for i in range(6): cloud(sc,-40+i*17,40+6*H(i),-85,1.6)
def trainer(sc,m,c):
    sc.bx(1.0,.28,2.5,m@T(0,.14,0),"FFFFFF",.1); sc.bx(.92,.6,2.3,m@T(0,.5,0),c,.2,spec=.5); sc.bx(.9,.7,1.1,m@T(0,1.0,-.55),c,.2,spec=.5); [sc.bx(.6,.08,.14,m@T(0,.84,.1+j*.3),"FFFFFF",.02) for j in range(3)]
