import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Q1,Q2,Of,Me,Ph,Wd,Ch,Sf,En=[70.*i for i in range(10)]
pay=W("a","paying"); spa=W("a","space"); hnt=W("a2","hasn't"); car_=W("a2","car"); coi=W("b","coins"); rol=W("b","rolls"); gra=W("b","grass"); rea=W("c","real"); roa=W("c","road"); ben=W("d","bench"); tre=W("e","tree"); mov=W("f","moving"); los=W("f","lose"); bad=W("f2","bad")
mat=W("g","mates"); ter=W("g","terrified"); arr=W("g2","arrested"); spe=W("g2","speech"); war=W("h","wardens"); pas=W("h","past"); nth=W("h","nothing"); tic=W("h2","ticket"); tr2=W("h2","tree"); str_=W("i","strangers"); sit=W("i","sit"); piz=W("i","pizza"); toe=W("i","toes"); why=W("j","why")
win=W("k","window"); crs=W("k","cars"); tho=W("k2","thought"); met=W("k2","meter"); ren=W("k2","renting"); tin=W("k2","tiny"); nob=W("l","nobody"); hav=W("l","have"); cr2=W("l","car"); two=W("m","two"); prk=W("m","park"); run_=W("n","runs"); rl2=W("n","roll"); hom=W("n","home")
pho=W("o","photos"); eve=W("o","everywhere"); cop=W("o","copy"); six=W("p","six"); tou=W("p","thousand"); thi=W("p","thirty"); cty=W("q","city"); ban=W("q","ban"); sts=W("q","starts"); per=W("q","permits"); rl=W("r","real"); sf=W("r","san"); tt=W("r","two"); cnt=W("s","can't"); ang=W("s","angry"); som=W("t","somebody"); pic=W("t","picnic")
CAM=autocam([(0,A+2.4,13.4,4.6,1.0,-.8),(b("a2")-.2,A+.2,22,5.4,2.0),(b("b")-.25,A+2.4,13.8,4.9),(rol-.3,A,21,5.0,2.6),(b("c")-.2,A,18,4.6,2.0),(b("d")-.25,A+.4,20,5.2,1.8),(b("e")-.25,A-.4,23,6.6,1.6),
(b("f")-.35,Q1,21,6.2),(los-.36,Q2,21,6.0),(b("f2")-.35,A,23,6.4,1.8),(b("g")-.35,A,20,5.4),(ter-.3,A,17,5.2),(b("g2")-.25,A,20.5,5.8),(spe-.3,A-.2,17,5.2),(b("h")-.25,A,24.5,6.6,1.6),(nth-.35,A,20,5.6),(b("h2")-.25,A-2.6,16.5,5.6),
(b("i")-.2,A,21.5,5.6),(piz-.35,A+1.0,16,4.6),(toe-.5,A-.5,11.5,1.5,1.5),(b("j")-.2,A,20,5.8),(b("k")-.3,Of,20.5,6.4),(crs-.5,Of+.4,17.5,6.8),(b("k2")-.3,Me,22,6.8),(ren-.35,Me,23,7.4),(b("l")-.3,Me,20.5,6.4),
(b("m")-.3,A+.8,22,5.8),(prk-.45,A+1.1,18.5,5.2),(b("n")-.25,A,21.5,5.8,1.8),(hom-.5,A,24,6.2,1.8),(b("o")-.3,Ph,22.5,6.6),(W("o","people")-.25,Ph,24,6.6),(b("p")-.3,Wd,26,4.4,8.0),(tou-.25,Wd,36,7.0,10.0),(thi-.3,Wd,31,6.5,9.0),
(b("q")-.3,Ch,22,6.4),(sts-.25,Ch,19,5.9),(b("r")-.3,Sf,28,8.0),(tt-.3,Sf,24,7.4),(b("s")-.3,En-9.5,19,4.8),(W("s","don't")-.25,En-9.3,16,4.6),(b("t")-.3,En+.9,21.5,5.8,1.8),(pic-.3,En+1.1,18.5,5.2,1.6)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
SIT=dict(ll=(1.45,1.4),rl=(1.45,1.4)); GS=dict(ll=(1.5,.0),rl=(1.5,.0)); BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
def hs(sc,x,z,i,h=8):
    c=BR[i%6]; sc.bx(6.6,h,5,T(x,h/2,z),c,.06); sc.bx(4.8,4.8,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.8,.45,5.8,T(x+q*2.1,h+1.9,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.5,1.7,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.6,1.6)]; sc.bx(1.4,3.0,.15,T(x-1.6,1.5,z+2.55),"14532D",.04); sc.bx(1.8,1.6,.15,T(x+1.5,2.3,z+2.55),"DFF3FF",.04,emis=.1)
def groll(sc,m,r=.62,L=4.5): sc.cy(r,L,m@RX(pi/2),"3F9A3C",n=22); [sc.cy(r*(.82-.22*j),L+.04+.02*j,m@RX(pi/2),("7A4A26","58B04A")[j%2],n=18) for j in range(4)]
def grass(sc,X,g,t,z=-1.05,W_=9.0):
    """g 0..1 how far it is rolled out, from the left"""
    if g<=.01: return
    L=W_*g; sc.bx(L,.24,4.6,T(X-W_/2+L/2,.14,z),"4DB845",.05,spec=0); sc.bx(L,.1,4.7,T(X-W_/2+L/2,.05,z),"7A4A26",.02)
    for i in range(70):
        x=-W_/2+W_*H(i+.3); 
        if x<-W_/2+L-.2: sc.bx(.1,.34+.2*H(i),.1,T(X+x,.38,z-2.1+4.2*H(i+5))@RZ(.25*sin(t*3+i)),("3F9A3C","6DD05F")[i%2],0)
    if g<.99: r=.35+.75*(1-g); groll(sc,T(X-W_/2+L,.2+r,z)@RZ(-g*16),r)
def bench(sc,m): [sc.bx(4.4,.16,.42,m@T(0,1.45,-.35+.48*i),"B8763A",.04) for i in range(3)]; [sc.bx(4.4,.42,.16,m@T(0,2.15+.56*i,-.72-.08*i)@RX(-.14),"B8763A",.04) for i in range(2)]; [(sc.bx(.24,1.4,1.3,m@T(q*1.8,.7,.1),"1F2937",.05),sc.bx(.24,1.7,.2,m@T(q*1.8,2.1,-.85)@RX(-.14),"1F2937",.04)) for q in(-1,1)]
def treep(sc,m,s=1.,face=None,sw=0.):
    m=m@S(s); sc.bx(2.3,1.5,2.0,m@T(0,.75,0),"A0622D",.06); [sc.bx(2.4,.16,2.1,m@T(0,y,0),"6B3F1C",.03) for y in(.25,1.3)]; n=m@T(0,1.5,0)@RZ(sw); sc.bx(.55,2.4,.55,n@T(0,1.2,0),"7A4A26",.08)
    for i,(y,w_) in enumerate(((3.0,3.3),(4.4,2.6),(5.6,1.6))): sc.bx(w_,1.5,w_*.85,n@T(0,y,0)@RY(.25*i),("3FA34D","4DB85B","62CC6E")[i],.25)
    if face: sc.panel(1.9,2.0,n@T(0,3.5,1.55),k.face(face,"47AE53"),.15)
def meter(sc,m,t,v="2:00",c="16A34A"):
    sc.cy(.16,3.5,m@T(0,1.75,0),"6B7280",n=12,spec=1.2); sc.bx(1.35,1.5,.8,m@T(0,4.1,0),"334155",.2,spec=.9); sc.cy(.67,.8,m@T(0,4.8,0)@RX(pi/2),"334155",n=24,spec=.9); plate(sc,m@T(0,4.6,.42),1.05,.62,(v,),c,"FFFFFF",.7,160); sc.bx(.5,.1,.06,m@T(0,3.85,.42),"14161F",.01); sc.cy(.2,.12,m@T(.35,3.6,.42)@RX(pi/2),"C3CAD6",n=12,spec=1.4)
def street(sc,X,t,cars=True,W_=34,sgn=True):
    sc.bx(W_,.1,16,T(X,-.02,4.5),"464B57",0,spec=.05); sc.bx(W_,.45,7,T(X,.1,-7.0),"B9BEC9",.05); [sc.bx(.06,.02,6.8,T(X-W_/2+3.4*i,.34,-7.0),"989EAB",0) for i in range(int(W_/3.4)+1)]
    [sc.bx(.16,.04,5.0,T(X+x,.05,-1.0),"FFFFFF",0,emis=.2) for x in(-4.75,4.75)]; [sc.bx(2.0,.04,.2,T(X-W_/2+1.5+4*i,.05,8.0),"FFE9A0",0) for i in range(int(W_/4))]; [hs(sc,X-W_/2+3.3+6.8*i,-13.2,i+int(X),8) for i in range(int(W_/6.8))]
    if cars: [car(sc,T(X+x,0,-1.1)@RY(pi/2*(1 if x>0 else 1))@S(1.3),c) for x,c in((-8.9,"2563EB"),(8.9,"DC2626"))]
def bare(sc,m,c,kind,skin,pose,hair="3A2418",item=None):
    sk=k.SK[skin]; n=k.body(sc,m,c,"2C3550",sk,sk,-1,pose); h=n@T(0,.66,0); sc.bx(1.3,1.3,1.3,h,sk,.16); sc.panel(1.06,1.12,h@T(0,0,.655),k.face(kind,sk,"")); sc.bx(1.42,.42,1.42,h@T(0,.56,-.04),hair,.14); sc.bx(1.42,.9,.35,h@T(0,.2,-.57),hair,.1)
    hip=m@T(0,2.0,0); p=pose
    for s_,kk in((-1,"ll"),(1,"rl")): f=hip@T(s_*.5,0,0)@RX(-p[kk][0])@T(0,-2.05,.25); sc.bx(.8,.35,.95,f@T(0,0,.1),sk,.12); [sc.sp(.13 if j else .17,.14,.16,f@T(s_*(-.28+.17*j),0-.02*j,.62),sk) for j in range(4)]
    return h
def slice_(q,sc): m=q@T(0,-.3,.35)@RX(.4); sc.cy(.62,.14,m@RX(pi/2)@S(1,1,1),"F2B632",.05,n=3); [sc.sp(.12,.12,.1,m@T(x,y,.12),"B3261E") for x,y in((-.1,.0),(.14,.14))]
def mate(sc,i,m,kind="shock",pose=None): return k.person(sc,m,("0EA5E9","A855F7")[i],kind,(3,1)[i],pose,hair=("D9A441","14161F")[i],legs="334155")
def warden(sc,x,z,t):
    m=T(x,.06*abs(sin(t*15)),z)@RY(pi/2); sc.bx(2.6,1.3,4.6,m@T(0,1.15,0),"FFFFFF",.2,spec=.8); sc.bx(2.65,.4,4.65,m@T(0,1.1,0),"1D4ED8",.05); [sc.bx(.14,2.5,.14,m@T(a,2.9,c),"FFFFFF",.02) for a in(-1.15,1.15) for c in(-1.7,1.3)]; sc.bx(2.7,.25,3.6,m@T(0,4.2,-.2),"1D4ED8",.08); [sc.cy(.6,.4,m@T(q*1.3,.6,zz)@RZ(pi/2),"14161F",n=18) for q in(-1,1) for zz in(-1.5,1.5)]; sc.sp(.35,.3,.35,m@T(0,4.5,0),"FF8A1F",emis=1+sin(t*13))
    k.person(sc,m@T(0,.25,-.3)@S(.74)@RY(pi*.62),"1E3A8A","flat",1,dict(la=(1.2,.1,.4),ra=(1.2,.1,.4)),hat="police"); plate(sc,T(x-.1,1.15,z+1.34),3.4,.6,("TRAFFIC WARDEN",),"1D4ED8","FFFFFF",.4,110)
def parkset(sc,X,t,tree_=True,bn=True): grass(sc,X,1.,t); bn and bench(sc,T(X+1.3,.25,-2.0)); tree_ and treep(sc,T(X-3.1,.25,-2.0),1.,None,.02*sin(t*2))
def wA(sc,t):
    X=A; street(sc,X,t); D=lambda x,z,kind,pose=None,ry=0.,y=0.: dave(sc,T(X+x,y,z)@RY(ry),kind,pose)
    last=t>b("n")-.15; v="2:00" if t<b("g") else "1:20" if t<b("m")-1 else "2:00" if not last else ("0:02" if t<run_ else "0:00"); meter(sc,T(X+3.6,.3,-4.1),t,v,"16A34A" if v!="0:00" else "DC2626" if int(t*6)%2 else "7F1D1D")
    if t<b("a2")-.1 or b("b")-.2<t<rol-.12:   # paying
        a=abs(sin(t*9)); q_=.15*sin(t*18); D(1.4,-3.2,"smirk",dict(la=(2.2,.15,.6),ra=(1.35+.5*a,-.1,.3)),.75); groll(sc,T(X+.6,5.45+.05*sin(t*9),-3.5)@RY(.5),.8,3.4)
        for i in range(6): u=(t*2.1+i/6)%1; p0=np.array([2.2,3.2,-2.1]); p1=np.array([3.6,4.2,-3.3]); p=p0+(p1-p0)*u; sc.cy(.27,.1,T(X+p[0],p[1]+1.1*sin(pi*u),p[2])@RZ(t*9+i)@RX(1.2),"FFC928",emis=.3,spec=1.3,n=16)
        pb_(sc,t,pay-.1,X+2.3,8.6,-3.3,("£ £ £",) if 0 else ("PARKING",),"1D4ED8",6.0,1.5,b("a2")-.1); return
    if t<b("b")-.2:
        D(2.2,.2,"smirk",dict(la=(.5,.3,.5),ra=(2.2,.15,.6)),-.2); groll(sc,T(X+2.6,5.5,.0)@RY(.5),.8,3.4)
        on=int(t*7)%2; [sc.bx(.8,.1,.16,T(X-3.9+1.3*i,.12,z),"DC2626",0,emis=.6*on) for i in range(7) for z in(-3,1.0)]; pb_(sc,t,hnt-.15,X,11.0,-3.5,("NO CAR?!",),"DC2626",8.0,2.4); return
    if b("f2")-.5<t<b("g")-.2:
        parkset(sc,X,t); D(.2,.9,"flat",dict(la=(.9,1.,1.),ra=(.9,1.,1.))); pb_(sc,t,bad-.15,X,12.6,-3,("WORST PARKING EVER?",),"C2410C",9.0,1.9); [civ(sc,i+1,T(X-3.2+6.4*i,0,2.4)@RY((.8,-.8)[i]),"shock",UP) for i in(0,1)]; return
    if t<b("f"):   # building it
        g=E_(t,rol-.1,gra+.75); grass(sc,X,g,t)
        if t<b("d")-.15: x=-4.5+9*g-1.5; D(x if g<.97 else .2,-.2 if g<.97 else .2,"happy",dict(walk(t*13,.7),la=(1.2,.0,.2),ra=(1.2,.0,.2)) if g<.97 else dict(la=(.5,.3,.5),ra=(.5,.3,.5),ll=(.5*abs(sin(t*11)),.5*abs(sin(t*11)))),1.2 if g<.97 else 0,.2)
        if t<b("d")-.15: pb_(sc,t,rea-.15,X,9.4,-3.5,("REAL GRASS",),"16A34A",8.0,1.9,roa-.15); pb_(sc,t,roa-.1,X,9.4,-3.5,("ON A ROAD",),"DC2626",7.6,1.9); return
        u=cl((t-ben+.3)/.32); bench(sc,T(X+1.3,.25+9*(1-u)**2,-2.0)@RZ(.25*(1-u))); puff(sc,t,ben+.02,(X+1.3,.6,-.8),14,["FFFFFF","6DD05F"],6,.6,.35)
        if t>tre-.45: u=cl((t-tre+.35)/.35); treep(sc,T(X-3.1,.25+12*(1-u)**2,-2.0),1.,None,.1*sin(t*17)*max(0,1-(t-tre)*1.6)*(t>tre)); puff(sc,t,tre+.02,(X-3.1,1,-.4),20,["6DD05F","3FA34D"],8)
        D(-1.2 if t<b("e")-.1 else 1.2,.6,"smirk" if t<tre else "happy",dict(la=(.5,.1,.5),ra=(2.4,.2,.3)) if t<tre else CHEER(t),0,.25); return
    n_=E_(t,run_+.2,hom-.3) if last else 0
    if last:
        g=1-E_(t,rl2-.2,hom-.15); grass(sc,X,g,t); l=E_(t,run_+.1,rl2+.1); l<1 and (bench(sc,T(X+1.3+9*l,.25+1.6*l,-2.0)),treep(sc,T(X-3.1,.25+15*l*l,-2.0)))
        x=-4.5+9*g+1.3
        if t<rl2-.15: D(0,.7,"shock" if t>run_ else "flat",UP if t>run_ else None); [mate(sc,i,T(X-2.6+5.4*i,.25,1.0),"shock",UP if t>run_ else None) for i in(0,1)]; pb_(sc,t,run_-.1,X,10.0,-.8,("TIME'S UP!",),"DC2626",8.0,2.1,rl2-.15)
        else: w_=t>hom-.2; D(x if not w_ else -2.4-3*(t-hom+.2),.2 if not w_ else 1.6,"happy",dict(walk(t*13,.7),la=(1.2,0,.2),ra=(1.2,0,.2)),-1.2); [mate(sc,i,T(X+(.4+2.8*i)-3*max(0,t-hom+.2),0,2.4)@RY(-1.2),"happy",walk(t*12+i,.7)) for i in(0,1) if w_]; w_ and pb_(sc,t,hom-.15,X,10.4,-3,("LIKE NEW",),"16A34A",7.4,2.0)
        return
    toes=toe-.55<t<b("j")-.1
    parkset(sc,X,t)
    if b("g")-.3<t<b("h")+.0 or b("h")<=t<b("h2")-.15:
        h_=t>b("h")-.15; sh_=.05*sin(t*47)*(t>ter-.2); 
        D(0,.9,"smirk" if t<ter-.2 else "shock" if t<nth-.1 else "smirk",dict(la=(1.5,-.35,.7),ra=(1.5,-.35,.7)) if spe-.2<t<b("h")-.1 else dict(la=(.1,.05,.1),ra=(.1,.05,.1)) if h_ and t<nth-.1 else dict(la=(.5,.4,.5),ra=(.5,.4,.5)),0,.25); [mate(sc,i,T(X+(-2.9+5.8*i)+sh_*(-1)**i,.25,.5),"happy" if t<ter-.2 else "shock" if t<nth-.1 else "flat",dict(la=(1.2+.3*sin(t*8+i),.0,.4),ra=(1.2+.3*sin(t*8+i+2),.0,.4)) if t<ter-.2 else dict(la=(2.6,-.3,2.0),ra=(2.6,-.3,2.0)) if not h_ else None) for i in(0,1)]
        pb_(sc,t,mat-.15,X,10.4,-3,("2 MATES",),"2563EB",6.6,1.8,ter-.2); pb_(sc,t,ter-.15,X,9.9,-3,("TERRIFIED",),"8B45E0",7.4,1.8,b("g2")-.1)
        if arr-.35<t<b("h")-.1: [sc.sp(.6,.6,.6,T(X+q*4.0,10.2,-2.4),c,emis=2.4*((int(t*8)+(q>0))%2)+.2) for q,c in((-1,"2B6BF3"),(1,"EF2B2B"))]; pb_(sc,t,arr-.2,X,10.2,-3,("ARRESTED?",),"1E3A8A",6.6,1.9,spe-.25); pb_(sc,t,spe-.2,X,10.2,-3,("DEAR POLICE...",),"C2410C",6.8,1.6)
        if spe-.3<t<b("h")-.1: m=T(X,2.6,2.3)@RX(-.35)@S(P(t,spe-.25)); paper(sc,m,1.7,2.3,7,3)
        if h_ and t<b("h2")-.2: u=(t-b("h"))/1.75; warden(sc,X-10+20*u,5.2,t); pb_(sc,t,war-.1,X,12.4,-3,("UH OH...",),"DC2626",7.0,1.9,nth-.2); pb_(sc,t,nth-.1,X,10.0,-3,("NOTHING.",),"16A34A",7.4,2.0)
    elif t<b("i")-.15:
        treep(sc,T(X-2.6,.25,-.2),1.12,"shock" if t>tic else "flat",.05*sin(t*6)); m=T(X-2.6,1.15,1.05); plate(sc,m,2.2,.75,("NO PLATE",),"FFD23F","14161F",.5,150)
        u=E_(t,tic-.3,tic+.1); board(sc,T(X-.55+4*(1-u),8.0,1.0)@RZ(.12+.1*sin(t*7)),("PARKING","TICKET"),"FFFFFF",2.8,2.0,"DC2626"); k.person(sc,T(X+.35,.0,.6)@RY(-.5),"1E3A8A","flat",1,dict(la=(.5,.1,.5),ra=(2.3,.1,.5)),hat="police")
    elif t<b("j")-.1:
        q=E_(t,b("i")-.1,sit-.1); sd=t>sit-.1
        for i in(0,1):
            x=.3+2.0*i; 
            if sd: civ(sc,(1,4)[i],T(X+x,.25,-1.6)@RY(-.1+.2*i),"happy",dict(SIT,la=(.9,.1,.8),ra=(1.9+.25*sin(t*6+i),-.2,1.4),iry=(lambda q_:slice_(q_,sc)) if t>piz-.3 else None))
            else: civ(sc,(1,4)[i],T(X+x+6*(1-q),.25,.6),"happy",walk(t*12+i,.7))
        for i in(0,1):
            x=-2.6+3.7*i if toes else (-2.5+(0 if i==0 else 5.9)); wig=.12*sin(t*9+i*2)
            if sd: bare(sc,T(X+x,-1.35,1.0 if not toes else .2)@RY(.12-.24*i),("EC4899","F5B700")[i],"happy",(0,2)[i],dict(ll=(1.42+wig,.0),rl=(1.42-wig,.0),la=(-.5,.35,.1),ra=(-.5,.35,.1)),("7C2D12","14161F")[i])
            else: civ(sc,(2,5)[i],T(X+x-7*(1-q)*(1 if i==0 else -1),.25,1.2),"happy",walk(t*12+i,.7))
        if t>piz-.3 and not toes: m=T(X+1.3,1.0,.55); sc.bx(2.3,.2,2.0,m,"D9B98A",.03); sc.bx(2.3,2.0,.12,m@T(0,1.0,-1.0)@RX(-.2),"E8CFA4",.03); sc.cy(.85,.1,m@T(0,.15,0),"F2B632",n=22); [sc.cy(.14,.14,m@T(.5*math.cos(a),.17,.5*sin(a)),"B3261E",n=10) for a in range(5)]
        pb_(sc,t,str_-.1,X,10.6,-3,("STRANGERS!",),"DB2777",7.6,1.9,piz-.4)
    elif t<b("j")+2:
        D(0,.9,"smirk",dict(la=(.9,.5,.6),ra=(.9,.5,.6)),0,.25); [civ(sc,i+1,T(X-3.4+6.8*i,0,1.9)@RY((.6,-.6)[i]),"shock",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9))) for i in(0,1)]; bub(sc,t,why-.1,X,10.2,-1,("BUT WHY?!",),"DC2626",7.2,2.2)
    else:
        m_=T(X+1.3,.25,-1.6); h=dave(sc,m_,"smirk" if t<prk-.2 else "happy",dict(SIT,la=(2.7,.45,2.2),ra=(2.7,.45,2.2)) if t<prk-.2 else dict(SIT,**CHEER(t))); [sc.bx(.5,.34,.1,h@T(q*.3,.18,.7),"0B0B10",.08) for q in(-1,1)]; sc.bx(.2,.07,.08,h@T(0,.2,.7),"0B0B10",.01)
        [mate(sc,i,T(X+(-1.6+5.8*i),.25,-.2)@RY(.2-.4*i),"happy",(dict(la=(2.7+.2*sin(t*11),.2,.1),ra=(.2,.05,.2)) if i==0 else dict(ra=(2.7+.2*sin(t*11),.2,.1),la=(.2,.05,.2))) if t>prk-.2 else None) for i in(0,1)]; pb_(sc,t,two-.15,X+.8,10.6,-3,("2 HOURS",),"2563EB",7.0,2.0,prk-.35); pb_(sc,t,prk-.15,X+1.1,9.6,-3.3,("DAVE'S PARK",),"16A34A",7.8,1.9); conf(sc,t,prk,X,1)
def wQ1(sc,t):
    X=Q1; sc.bx(32,.1,12,T(X,-.02,3),"464B57",0); [hs(sc,X-10+6.8*i,-10,i+2,8) for i in range(4)]; m=T(X+2.2,0,-2.4); sc.bx(7.0,6.0,4.0,m@T(1.2,3.8,0),"F5B700",.1); sc.bx(7.1,.5,4.1,m@T(1.2,1.5,0),"C2410C",.03); plate(sc,m@T(.2,5.0,2.03),4.4,1.3,("MOVING",),"F5B700","14161F",.4); [sc.cy(.9,.5,m@T(x,.9,1.9)@RX(pi/2),"14161F",n=20) for x in(-1,3)]
    h=dave(sc,T(X-2.1,.25*abs(sin(t*9)),1.4)@RY(.5),"shock",dict(la=(2.6,-.05,.3),ra=(2.6,-.05,.3))); m=h@T(0,2.3,0)@RZ(.08*sin(t*9)); sofa(sc,m@T(0,-.6,0),"DC2626"); sc.bx(1.3,1.3,1.1,m@T(-.9,1.3,0),"C08A4E",.05); sc.sp(.7,.7,.7,m@T(.8,1.2,0),"2563EB"); pb_(sc,t,mov-.2,X,12.2,-.5,("MOVING HOUSE?",),"8B45E0",8.4,1.7)
def wQ2(sc,t):
    X=Q2; sc.bx(44,.1,40,T(X,-.02,-8),"5B6270",0); [sc.bx(.15,.03,4,T(X-12+3.6*i,.06,z),"FFFFFF",0) for i in range(8) for z in(-9,-16)]; [car(sc,T(X-10.2+3.6*i,0,-9-7*j)@S(1.1),CC[(i*2+j)%5]) for i in range(7) for j in range(2) if i!=3]
    dave(sc,T(X,0,1.0)@RY(.5*sin(t*6)),"sad",dict(la=(2.6,-.3,2.0),ra=(2.3,.5,.3))); pb_(sc,t,los-.25,X,10.6,-2,("LOST HIS CAR?",),"2563EB",8.4,1.8); [sc.panel(1,1.2,T(X+q*2.2,7.4+.3*sin(t*5+q),0),k.label(("?",),100,120,"5B6270","FFD23F"),.5) if 0 else None for q in(-1,1)]
def wOf(sc,t):
    X=Of; room(sc,X,"0F766E","6B4A2F",32,26); w_,h_=9.0,6.4; sc.bx(w_+.7,h_+.7,.3,T(X+.4,8.6,-7.1),"FFFFFF",.05); sc.bx(w_,h_,.1,T(X+.4,8.6,-6.93),"8FD3F7",.02,emis=.2); z=-6.6
    [sc.bx(1.35,1.5+1.1*H(i+2),.1,T(X-3.5+1.45*i+.4,8.3+.6*H(i+2),-6.86),BR[i%6],.02) for i in range(6)]; sc.bx(w_,1.3,.1,T(X+.4,6.05,-6.84),"464B57",0); sc.bx(w_,.45,.12,T(X+.4,6.95,-6.83),"B9BEC9",0); [sc.bx(.05,.5,.1,T(X+.4-4.2+2.1*i,6.45,-6.76),"FFFFFF",0) for i in range(5)]
    for i in range(4):   # cars come, stop, go
        u=((t*.62+i*.25)%1); u2=u*2.6-.8 if u<.3 else -.02 if u<.55 else (u-.55)*2.6; x=-3.15+2.1*i+u2*9; abs(x)<4.0 and (lambda m:(sc.bx(1.5,.42,.3,m,CC[i],.1,spec=1),sc.bx(.85,.36,.28,m@T(-.05,.34,0),"BFE8FF",.08),[sc.cy(.19,.34,m@T(q*.45,-.2,0)@RX(pi/2),"14161F",n=14) for q in(-1,1)]))(T(X+.4+x,6.5,-6.45))
    sc.bx(.2,h_,.3,T(X+.4,8.6,-6.15),"FFFFFF",.03); sc.bx(w_,.25,.5,T(X+.4,5.25,-6.5),"FFFFFF",.05)
    sc.bx(4.4,2.3,1.9,T(X+2.6,1.15,.0),"8A5A33",.06); sc.bx(1.9,1.3,.2,T(X+2.9,3.2,-.1)@RY(-.2),"14161F",.06); dave(sc,T(X-2.0,0,.6)@RY(.55+.35*sin(t*2.2)),"flat" if t<crs-.1 else "smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t>crs else dict(la=(.5,.3,.5),ra=(1.4,-.1,1.6))); pb_(sc,t,crs-.1,X+.2,13.3,-3.4,("IN. OUT. IN. OUT.",),"C2410C",8.0,1.5)
def wMe(sc,t):
    X=Me; room(sc,X,"6D28D9","3B2F4A",32,28); l_=t>b("l")-.15
    if t<ren-.2:
        m=T(X+1.7,0,-1.6)@S(2.0); meter(sc,m,t,"2:00" if t>met+.1 else "0:00","16A34A" if t>met+.1 else "DC2626"); dave(sc,T(X-2.3,0,1.2)@RY(.55),"flat" if t<tho else "smirk",dict(la=(.5,.1,.5),ra=(.5,.1,1.9)) if t<met-.25 else dict(la=(.5,.1,.5),ra=(2.2,.0,.2)))
        u=cl((t-met+.3)/.45); t>met-.3 and u<1 and sc.cy(.5,.16,T(X-.9+2.4*u,5.2+3.2*u+1.6*sin(pi*u),1.4-1.6*u)@RZ(t*9)@RX(1.3),"FFC928",emis=.3,n=22,spec=1.3); t>tho-.2 and t<met and bub(sc,t,tho-.1,X-2.0,9.6,0,("HANG ON...",),"6D28D9",5.0,1.7)
    elif not l_:
        m=T(X,8.0,-2.6)@RX(-.12); sc.bx(8.9,9.0,.4,m,"5A6270",.08)
        for i in range(6):
            for j in range(6):
                if (i,j)!=(3,3): h=.25+.9*H(i*6+j); sc.bx(1.15,1.15,h,m@T(-3.6+1.44*i,-3.6+1.44*j,.2+h/2),("94A3B8","CBD5E1","A78BFA","FDBA74")[(i*3+j)%4],.05)
        x,y=-3.6+1.44*3,-3.6+1.44*3; g=P(t,tin-.1); sc.bx(.95*g,.55*g,.5,m@T(x,y,.5),"22C55E",.03,emis=.5+.5*sin(t*10)); [sc.bx(1.5*g,.14,.1,m@T(x,y+q*.55,.95),"FFFFFF",0,emis=.6) for q in(-1,1)]; [sc.bx(.14,1.2*g,.1,m@T(x+q*.72,y,.95),"FFFFFF",0,emis=.6) for q in(-1,1)]
        pb_(sc,t,ren-.1,X,13.6,-1.6,("RENTED BY DAVE",),"16A34A",8.2,1.5); dave(sc,T(X-3.2,0,2.6)@RY(.4),"happy",dict(la=(.5,.1,.5),ra=(2.5,.1,.2)))
    else:
        m=T(X+1.7,7.4,-2.4); sc.bx(5.6,7.6,.3,m,"FFFFFF",.06); plate(sc,m@T(0,3.0,.18),5.2,1.1,("THE RULES",),"1D4ED8","FFFFFF",.4); plate(sc,m@T(0,1.4,.18),4.9,.9,("1. PAY THE METER",),"FFFFFF","14161F",.4); plate(sc,m@T(0,.3,.18),4.9,.9,("2. 2 HOURS MAX",),"FFFFFF","14161F",.4)
        q=t>cr2-.15; g=P(t,hav-.1) if t>hav-.15 else 0; g and plate(sc,m@T(0,-1.9,.2)@S(g)@RZ(-.06),4.8,2.2,("IT DOESN'T","SAY CAR!"),"DC2626","FFFFFF",.5); dave(sc,T(X-2.7,0,1.4)@RY(.35),"smirk" if not q else "happy",dict(la=(.9,1.,1.),ra=(.9,1.,1.)) if not q else dict(la=(.9,1.,1.),ra=(2.3,.1,.2)))
@k.functools.lru_cache(None)
def ptex():
    """a real photo of the real little park"""
    sc=k.Scene(); land(sc,0,L=600,road=False); street(sc,0.,1.); parkset(sc,0.,1.); [civ(sc,(1,4)[i],T(.3+2.0*i,.25,-1.6),"happy",dict(SIT,la=(.9,.1,.8),ra=(2.5,.2,.4))) for i in(0,1)]; dave(sc,T(-1.2,.25,.9),"happy",dict(la=(2.6,.3,.1),ra=(2.6,.3,.1)))
    im=k.render(sc,(0,6.2,21),(0,4.2,-1),35,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),W=760,H=1000,focus=(0,2,-1),radius=23); return k.add_tex(im)
def wPh(sc,t):
    X=Ph; c_=t>W("o","people")-.25; sc.bx(50,40,.5,T(X,14,-9),"1E1B4B",0); sc.bx(50,.2,20,T(X,-.1,0),"312E81",0)
    def ph(m,i,q):
        if q<.08: return
        m=m@S(max(.05,q)); sc.bx(3.9,6.6,.35,m,"14161F",.3); sc.panel(3.5,4.6,m@T(0,.55,.19),ptex(),.45); sc.bx(.5,.5,.1,m@T(-1.1,-2.4,.2)@RZ(pi/4),"EF2B5B",.06,emis=.4); [sc.cy(.25,.1,m@T(-1.1+r*.18,-2.22,.2)@RX(pi/2),"EF2B5B",n=14,emis=.4) for r in(-1,1)]; plate(sc,m@T(.5,-2.35,.19),1.9,.7,("{:,}".format(int(900+(t-b("o"))*(3000+900*i))),),"14161F","FFFFFF",.5,120)
    if not c_:
        ph(T(X,7.2,-.5)@RZ(.04*sin(t*3)),0,P(t,b("o")-.25)*1.25); [ph(T(X+x,y,-3.5)@RZ(.12*sin(t*3+i)),i+1,P(t,eve-.15+.09*i)*.62) for i,(x,y) in enumerate(((-4.1,11.6),(4.1,11.4),(-4.3,5.4),(4.3,5.2),(0,14.2)))]
    else:
        ph(T(X,10.4,-4),0,.95)
        for i in range(4): x=-4.3+2.87*i; y=.4*abs(sin(t*8+i)); civ(sc,i+1,T(X+x,y,1.4-.8*(i%2)),"happy",dict(la=(2.7,.05,.3),ra=(2.7,.05,.3))); g=P(t,cop-.35+.1*i); i%2==0 and groll(sc,T(X+x,y+5.9,1.2)@RY(pi/2)@S(g),.7,2.2); i%2 and treep(sc,T(X+x,y+5.0,.6),.5*g)
def mini(sc,x,z,i,t,g):
    m=T(x,0,z)@S(max(.05,g)); sc.bx(5.0,.3,3.0,m@T(0,.15,0),("4DB845","5CC653","3FA93E")[i%3],.05); sc.bx(5.3,.2,3.3,m@T(0,.02,0),"FFFFFF",.02); c=CC[i%5]; kk=i%5
    sc.bx(.25,1.2,.25,m@T(-1.7,.9,-.6),"7A4A26",.03); sc.sp(.95,1.0,.95,m@T(-1.7,2.2,-.6),("3FA34D","62CC6E","F59E0B")[i%3])
    if kk==0: sc.cy(.1,2.4,m@T(1.2,1.4,0),"FFFFFF",n=8); sc.cy(1.5,.7,m@T(1.2,2.8,0),c,.05,n=10)
    elif kk==1: sc.bx(1.8,.3,.7,m@T(1.0,.9,-.4),"B8763A",.04); sc.bx(1.8,.6,.15,m@T(1.0,1.4,-.75),"B8763A",.03)
    elif kk==2: sc.bx(2.0,.9,1.2,m@T(1.0,.7,-.3),"38BDF8",.3)
    elif kk==3: sc.bx(1.6,1.6,1.6,m@T(1.1,.9,-.3)@RY(.5),c,.1); sc.cy(1.3,.9,m@T(1.1,2.1,-.3)@RY(.1),"FFFFFF",.05,n=4)
    else: sc.bx(2.0,.15,1.5,m@T(1.0,.4,.3),"FFFFFF",.02); [sc.bx(.5,.17,1.52,m@T(.3+.95*j,.41,.3),"DC2626",.01) for j in range(2)]
    stage.mini(sc,m@T(-.2,.3+.25*abs(sin(t*7+i)),.5)@S(.72),c,i%5,"happy",2.6+.3*sin(t*8+i))
def wWd(sc,t):
    X=Wd; sc.bx(110,.1,110,T(X,-.04,-26),"555C69",0); n=0
    for r in range(7):
        for c in range(-4,5):
            if abs(c)>1+.55*r+1: continue
            d=abs(c)*.06+r*.09; t0=b("p")-.15+(0 if r<1 and abs(c)<2 else (six+.25-b("p")+d*1.6)); g=P(t,t0); g>.03 and mini(sc,X+c*6.2,2-5.6*r,r*9+c+4,t,g)
    for r in range(8): sc.bx(110,.03,.16,T(X,.03,4.8-5.6*r),"FFF3C4",0)
    pb_(sc,t,six-.1,X,10.4,-4,("6 YEARS LATER",),"8B45E0",8.0,1.7,tou-.35); pb_(sc,t,tou-.2,X,16.2,-4,("NEARLY 1,000",),"16A34A",12.5,3.0,thi-.2); pb_(sc,t,thi-.15,X,15.0,-4,("35 COUNTRIES",),"DC2626",11.4,2.8)
def wCh(sc,t):
    X=Ch; room(sc,X,"94652F","6B4A2F",32,26); [sc.bx(2.4,4.2,.2,T(X+x,9.0,-7.0),"7CC4F0",.04,emis=.2) for x in(-5.4,5.4)]; sc.bx(8.8,2.6,2.0,T(X,1.3,.6),"6B3E1F",.08); sc.bx(9.2,.3,2.3,T(X,2.75,.6),"8A5A33",.05); pr=t>sts-.1; s_=abs(sin((t-per)*6.5))
    banker(sc,T(X,1.1,-1.3),"flat" if not pr else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not pr else dict(la=(.9,.2,.6),ra=(1.0+1.5*s_,.0,.3),iry=lambda q:(sc.cy(.2,.9,q@T(0,-.35,0),"6B3E1F",n=12),sc.bx(.95,.4,.95,q@T(0,-.95,0),"DC2626",.06)))); pb_(sc,t,cty-.1,X,11.8,-3,("THE CITY",),"1E3A8A",7.2,1.8,ban-.15)
    if ban-.2<t<sts-.1: pb_(sc,t,ban-.15,X,11.2,-3,("BAN THEM?",),"6B7280",8.0,2.1); g=P(t,ban+.12) if t>ban+.1 else 0; g and [sc.bx(8.4*g,.34,.3,T(X,11.2,-2.5)@RZ(a),"DC2626",.05,emis=.2) for a in(.25,-.25)]
    if pr:
        pb_(sc,t,per-.2,X,11.0,-3,("OFFICIAL PERMITS",),"16A34A",8.4,1.8); [sc.bx(1.9,.1,1.3,T(X+1.9,2.98+.1*i,1.0)@RY(.15*sin(i*3)),"FFFDF5",.01) for i in range(int(3+6*cl((t-sts)/1.3)))]; n=0
        for i in range(3): u=cl((t-sts-.25*i)*1.6); m=T(X+(-3.2,3.3,-3.0)[i],(4.3,5.6,7.0)[i]+.12*sin(t*5+i),.8+.6*u)@RZ((.12,-.1,-.08)[i])@S(max(.05,u)); civ(sc,i+1,T(X-3.0+3.0*i+.0,-.5,3.0)@RY(pi),"happy",CHEER(t,i)) if 0 else (sc.bx(2.5,1.9,.1,m,"FFFDF5",.02),plate(sc,m@T(0,.1,.07),2.2,1.2,("PARK","PERMIT"),"FFFDF5","16A34A",.4,130))
def wSf(sc,t):
    X=Sf; sc.bx(100,.2,70,T(X,-.1,-30),"2B86C5",0,spec=.8); sc.bx(60,.5,9,T(X,.0,4),"62BE46",0); [sc.sp(rx,h_,9,T(X+x,-1,-52),c,spec=0) for x,rx,h_,c in((-26,20,13,"6FA65A"),(24,22,16,"7DB567"))]; O="D9452B"
    for q in(-1,1):
        x=X+q*6.0; [sc.bx(.9,19,.9,T(x,9.5,z),O,.05) for z in(-13,-16)]; [sc.bx(.95,.7,3.6,T(x,y,-14.5),O,.04) for y in(8.5,12.5,16,18.6)]
    sc.bx(80,.7,3.4,T(X,5.2,-14.5),O,.03); f=lambda x:(7.0+11.5*(x/6)**2 if abs(x)<6 else max(5.6,18.5-1.25*(abs(x)-6)))
    for i in range(64): x=-16+.5*i; y=f(x); y2=f(x+.5); sc.bx(math.hypot(.5,y2-y)+.06,.26,.26,T(X+x+.25,(y+y2)/2,-13)@RZ(math.atan2(y2-y,.5)),O,0); i%2==0 and sc.bx(.08,max(.1,y-5.4),.08,T(X+x,(y+5.4)/2,-13),O,0)
    [car(sc,T(X-14+((t*5+7*i)%28),5.5,-14.0)@RY(pi/2)@S(.6),CC[i]) for i in range(4)]; grass(sc,X,1.,t,2.6,8); bench(sc,T(X+1.4,.2,2.0)); treep(sc,T(X-2.9,.2,2.0),.8); dave(sc,T(X-.4,.2,3.4),"happy",CHEER(t))
    pb_(sc,t,rl-.1,X,15.4,-2,("TRUE STORY",),"16A34A",9.0,2.1,sf-.12); pb_(sc,t,sf-.08,X,15.2,-2,("SAN FRANCISCO",),"1E3A8A",10.6,2.3,tt-.1); pb_(sc,t,tt-.06,X,14.4,-2,("2005",),"DC2626",7.4,2.6)
def wEn(sc,t):
    X=En; street(sc,X,t,True,50); [car(sc,T(X+x,0,-1.1)@RY(pi/2)@S(1.3),c) for x,c in((-16.6,"16A34A"),(16.6,"8B45E0"))]; meter(sc,T(X+3.9,.3,-4.5),t,"1:59"); parkset(sc,X,t)
    a=t>W("s","don't")-.2; x=-9.4+.6*E_(t,b("s")-.3,cnt); m=T(X+x,.05*abs(sin(t*18))+(.12*abs(sin(t*23)) if a else 0),4.2)@RY(pi/2)@S(1.25); car(sc,m,"FFC928"); civ(sc,2,m@T(0,.5,-.4)@S(.86)@RY(-.95),"sad" if not a else "angry",dict(la=(1.3,.1,.4),ra=(1.3,.1,.4)) if not a else dict(la=(2.6,-.05,.6+.3*sin(t*19)),ra=(2.6,-.05,.6+.3*sin(t*19+2))))
    t<b("t")-.1 and pb_(sc,t,cnt-.1,X-9.4,9.8,0,("FULL! FULL! FULL!",),"DC2626",7.6,1.6,ang-.25); a and t<b("t")-.1 and [sc.sp(.25+.4*u,.25+.3*u,.3,T(X-9.1+s_*(1.0+1.6*u),7.0+1.2*u,4),"FFFFFF",emis=.3) for s_ in(-1,1) for u in((t*1.7+.5*j)%1 for j in range(2))]
    sc.bx(3.4,.06,2.0,T(X-.3,.3,.3),"FFFFFF",.01); [sc.bx(.42,.07,2.02,T(X-1.6+.86*i,.31,.3),"DC2626",0) for i in range(4)]; m=T(X+.5,.35,.5); sc.bx(1.3,.8,.9,m@T(0,.4,0),"B8763A",.08); sc.bx(.12,.9,.12,m@T(-.55,.9,0),"8A5A33",.02); sc.bx(.12,.9,.12,m@T(.55,.9,0),"8A5A33",.02); sc.bx(1.2,.12,.12,m@T(0,1.35,0),"8A5A33",.02)
    h=dave(sc,T(X+1.3,.25,-1.6),"smirk" if t<pic-.1 else "happy",dict(SIT,la=(.9,.1,.8),ra=(2.2+.15*sin(t*7),-.05,1.1),iry=lambda q:slice_(q,sc))); mate(sc,0,T(X-1.8,.25,-.9)@RY(.2),"happy",dict(la=(2.7+.2*sin(t*9),.2,.1),ra=(.5,.1,.5))); mate(sc,1,T(X+4.3,.25,-.6)@RY(-.3),"happy",dict(ra=(2.7+.2*sin(t*9),.2,.1),la=(.4,.05,.4)))
    pb_(sc,t,pic-.1,X+1.1,10.3,-3,("PICNIC SPACE",),"16A34A",8.2,1.9); conf(sc,t,pic,X,1)
def fill(sc,cx,t):
    for (a,_,wa),(c,_,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<4 or cx<lo-16 or cx>hi+16: continue
        L=hi-lo; sc.bx(L,.1,16,T((lo+hi)/2,-.02,4.5),"464B57",0); sc.bx(L,.4,7,T((lo+hi)/2,.1,-7),"B9BEC9",.03); n=max(1,round(L/6.8)); [hs(sc,lo+L*(i+.5)/n,-13.2,i+int(lo),8) for i in range(n)]
WL=[(A,wA,17),(Q1,wQ1,16),(Q2,wQ2,22),(Of,wOf,16),(Me,wMe,16),(Ph,wPh,25),(Wd,wWd,38),(Ch,wCh,16),(Sf,wSf,34),(En,wEn,25)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,320,L=1300,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in WL:
        if abs(x-cx)<11+r and not (f is wWd and abs(x-cx)>32): f(sc,t)
    sh=(0,0,0)
    for q in(hnt,ben,tre,ter,arr,nth,why,ban+.1,tou): sh=add(sh,shake(t,q,.2,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 32)
ONETAKE=1; SND=dict(fx=[("coins",.02),("coins",.5),("click",.3),("coins",1.0),("pop",pay-.1),("boom",hnt),("sad",car_),("coins",coi-.1),("coins",coi+.35),("squeak",rol),("whoosh",rol+.1),("pop",rea),("boom",roa),("down",ben-.3),("boom",ben+.02),("down",tre-.4),("crash",tre),("pop",mov),("sad",los),("horn",bad-.1),("pop",mat),("squeak",ter),("squeak",ter+.3),("bell",arr-.1),("boom",arr),("flip",spe),("machine",b("h")),("machine",war+.3),("pop",nth),("ding",nth+.1),("flip",tic-.2),("squeak",tr2),("steps",b("i")),("steps",str_),("pop",sit),("ding",piz),("squeak",toe),("squeak",toe+.3),("boom",why),("horn",crs),("machine",win-.2),("pop",tho),("coins",met),("ding",met+.15),("up",ren-.1),("ding",tin),("pop",nob),("boom",hav),("ding",two),("cheer",prk),("bell",run_),("squeak",rl2),("whoosh",rl2+.1),("steps",hom-.1),("ding",hom),("click",pho),("click",pho+.2),("pops",eve-.1),("crowd",cop),("pop",six),("pops",six+.3),("pops",six+.7),("boom",tou),("cheer",tou+.1),("ding",thi),("pop",cty),("boom",ban+.12),("boom",per),("boom",per+.48),("ding",per+.1),("ding",rl),("bell",sf),("pop",tt),("horn",cnt),("horn",ang),("horn",ang+.25),("pop",som),("cheer",pic),("ding",pic)]+[("whoosh",b(x)-.2) for x in("a2","c","f","f2","g","h","j","k","k2","m","o","p","q","r","s","t")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
