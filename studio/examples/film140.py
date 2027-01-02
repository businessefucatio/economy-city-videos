import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Cr,Hi,P_,G,Ch,Bx,Hm,Ki,En,So=0.,60.,130.,200.,260.,320.,380.,435.,490.,550.,610.
GRN,RED,BLU,ORG,PUR="16A34A","DC2626","1E3A8A","C2410C","7C3AED"
fsh=W("a","fishing"); fld=W("a","field"); wat=W("b","water"); fis=W("b","fish"); nth=W("b","nothing"); tip=W("c","tips"); jr=W("c","jar"); lid=W("c","on"); fst=W("c","fast"); ear=W("d","early"); car_=W("d","car"); hil=W("e","hill"); thn=W("e","then"); val=W("e","valley"); fam=W("f","family")
mad=W("g","mad"); emp=W("g","empty"); nop=W("h","nope"); pri=W("h2","price"); egt=W("i","eighty"); eac=W("i","each"); no2=W("j","nothing"); ppl=W("k","people"); hun=W("k2","hundred"); wks=W("k2","weeks"); no3=W("l","nothing"); air=W("l","air"); eng=W("m","english"); cou=W("m","countryside"); sea_=W("m2","sea"); sal=W("m2","salty")
chi=W("n","china"); cit=W("n","cities"); smo=W("n","smog"); cle=W("o","clean"); pos=W("o","posh"); gif=W("p","gift"); ffn=W("p","fifteen"); e1=W("p","eight"); prb=W("q","problem"); opn=W("q","open"); sni=W("q","sniff"); gon=W("q","gone"); nev=W("r","never"); nob=W("s","nobody"); chk=W("s","checks"); mum=W("t","mum"); thy=W("t","they"); kit_=W("t","kitchen")
rea=W("u","real"); egl=W("u","england"); ty=W("u","twenty"); exc=W("v","excuse"); own=W("v","jar"); bns=W("w","beans")
CAM=autocam([(0,A+.3,17,5.6,1.4,-.8),(W('a','middle')-.3,A+.2,25,7.0,2.2),(b("b")-.25,A+.2,13.6,5.0),(nth-.3,A+.1,11.5,4.9),(b("c")-.25,A,18,5.2,1.8),(lid-.4,A+.6,13.5,4.3,1.6),(b("d")-.3,Cr,20,6.0,1.6),(W("d","he's")-.2,Cr-.3,21.5,5.8,2.0),
(b("e")-.3,Hi,22,18.4,1.0),(thn-.1,Hi+26,23,6.4,1.5),(b("f")-.35,A,23.5,6.0,1.8),(b("g")-.25,A,19,5.6),(W("g","the")-.25,A,17,4.6,2.0),(b("h")-.25,A,20.5,5.8),(nop-.2,A,16,5.4),(b("h2")-.3,P_,20,5.8),(b("i")-.25,P_,18.5,5.8),(eac-.2,P_,21.5,6.2),(b("j")-.25,P_,12.6,4.4,1.0),
(b("k")-.25,P_,22.5,6.0),(b("k2")-.2,P_,24,7.0,1.8),(b("l")-.3,G,20,6.4),(air-.25,G,18,6.6),(b("m")-.2,G+.2,17,6.0),(b("m2")-.2,G,19,6.2),(b("n")-.3,Ch,24,8.6,1.6),(W("n","some")-.2,Ch,21,7.0),(smo-.5,Ch,24,7.6),(b("o")-.25,Ch,17.5,5.6),
(b("p")-.3,Bx-.4,21,6.0),(ffn-.25,Bx-.3,20,6.4,2.6),(e1-.25,Bx,20.5,6.8),(b("q")-.3,Hm,20,6.0),(opn-.25,Hm,14.5,5.0),(b("r")-.25,Hm,19.5,6.2),(b("s")-.25,Hm,18,5.6),(b("t")-.3,Ki,20,6.0),(thy-.2,Ki,18.5,6.2),(b("u")-.3,En,24,7.2,1.8),(egl-.2,En,21.5,6.8,1.8),(b("v")-.3,So,18,5.5),(b("w")-.25,So,15.5,5.2)],END)
CHEER=lambda t,i=0:dict(la=(2.8,-.28+.14*sin(t*11+i),.1),ra=(2.8,-.28+.14*sin(t*11+i+1),.1))
FOLD=dict(la=(.9,1.,1.),ra=(.9,1.,1.)); HIPS=dict(la=(.5,.55,.9),ra=(.5,.55,.9)); THINK=dict(la=(.5,.1,.5),ra=(.5,.1,1.9))
# ---------- props
def bar(sc,m,p,q,r,c,**kw):
    p,q=np.array(p,float),np.array(q,float); d=q-p; L=float(np.linalg.norm(d)); 
    if L<.02: return
    d/=L; a=np.array([1.,0,0]) if abs(d[1])>.9 else np.array([0,1.,0]); x_=np.cross(a,d); x_/=np.linalg.norm(x_); z_=np.cross(x_,d); M=np.eye(4); M[:3,0],M[:3,1],M[:3,2],M[:3,3]=x_,d,z_,(p+q)/2; sc.cy(r,round(L,2),m@M,c,n=8,**kw)
def net(sc,m,t,sag=(0,-.25,-2.6),r=1.55,L=3.6,bagc="FFFFFF"):
    """fishing net: hoop faces +z at origin, handle goes down -y"""
    N=18; P0=[(r*math.cos(2*pi*i/N),r*sin(2*pi*i/N),0) for i in range(N)]
    for i in range(N): bar(sc,m,P0[i],P0[(i+1)%N],.11,"2563EB",spec=1.2)
    bar(sc,m,(0,-r,0),(0,-r-L,0),.13,"B07A45"); sg=np.array(sag)*(1+.06*sin(t*9))
    R=[[tuple(np.array(p)*(1-u**2*.72)+sg*u) for p in P0[::2]] for u in(0,.35,.7,1.)]
    for j in range(3):
        for i in range(len(R[0])): bar(sc,m,R[j][i],R[j+1][i],.035,bagc,emis=.3); bar(sc,m,R[j+1][i],R[j+1][(i+1)%len(R[0])],.03,bagc,emis=.3)
def jar(sc,m,s=1.,lid=0.,lab=None,lc="D4A017",inside=None,bow=False):
    """glass jar 2.0 wide, 2.7 tall, standing at origin. lid = how high the lid floats, None = no lid"""
    m=m@S(s); sc.cy(1.0,.14,m@T(0,.07,0),"BFE3F2",n=24,spec=1.6)
    for i in range(7): a=pi+(-1.25+.417*i); sc.bx(.46,2.1,.05,m@T(sin(a)*.97,1.15,math.cos(a)*.97)@RY(a),("D3EEF8","C3E5F3")[i%2],0,spec=1.2)
    for y,r in((.14,1.0),(2.2,1.0),(2.45,.82)): 
        for i in range(16): a=2*pi*i/16; sc.bx(r*.41,.1,.07,m@T(sin(a)*r,y,math.cos(a)*r)@RY(a),"E8F7FC",0,emis=.15,spec=1.8)
    sc.bx(.13,1.5,.04,m@T(-.72,1.25,.72)@RY(-.75),"FFFFFF",.01,emis=.6); sc.bx(.08,.9,.04,m@T(-.5,1.4,.88)@RY(-.5),"FFFFFF",.01,emis=.6); sc.bx(.08,1.5,.04,m@T(.86,1.25,.5)@RY(1.05),"FFFFFF",.01,emis=.4)
    if lid is not None: sc.cy(.92,.42,m@T(0,2.5+lid,0)@RZ(.25*min(1,lid)),lc,n=24,spec=1.3); sc.cy(.78,.05,m@T(0,2.72+lid,0)@RZ(.25*min(1,lid)),"F2C94C",n=24)
    if lab: sc.bx(1.3,.8,.05,m@T(0,.95,1.0),"FFFFFF",.02); plate(sc,m@T(0,.95,1.035),1.22,.72,lab,"FFFFFF","14161F",.5,200)
    if inside: inside(m)
    if bow: [sc.bx(.16,2.2,.06,m@T(0,1.1,1.02),"DC2626",.02)]; [sc.sp(.48,.3,.25,m@T(q*.45,3.05,.1)@RZ(q*.4),"DC2626") for q in(-1,1)]; sc.sp(.2,.2,.2,m@T(0,3.0,.2),"B91C1C")
def hill(sc,x,z,r,h,c="62BE46"): sc.sp(r,h,r*.6,T(x,-.5,z),c,spec=0)
def fence(sc,x0,x1,z): n=int((x1-x0)/2.4); [sc.bx(.25,1.7,.25,T(x0+2.4*i,.85,z),"9A6B3F",.03) for i in range(n+1)]; [sc.bx(x1-x0,.2,.14,T((x0+x1)/2,y,z),"B07A45",.03) for y in(.7,1.35)]
def sheep(sc,x,z,t,i=0,ry=0.,s=1.,y=0.):
    m=T(x,y+.12*abs(sin(t*5+i*2)),z)@RY(ry)@S(s); [sc.sp(.62,.55,.6,m@T(.69*math.cos(a),1.35+.25*sin(a*2),.45*sin(a)),"FFFFFF") for a in np.arange(0,2*pi,pi/3.5)]; sc.sp(.9,.7,.65,m@T(0,1.45,0),"FFFFFF"); [sc.bx(.2,.9,.2,m@T(q*.5,.45,z_),"1F2937",.04) for q in(-1,1) for z_ in(-.3,.3)]
    h=m@T(1.15,1.95,.25)@RY(-.9)@RZ(.08*sin(t*4+i)); sc.bx(.7,.85,.8,h,"1F2937",.2); [(sc.sp(.15,.18,.1,h@T(q*.2,.12,.4),"FFFFFF",emis=.3),sc.sp(.07,.09,.06,h@T(q*.2,.12,.48),"0B0B10"),sc.bx(.5,.18,.25,h@T(q*.5,.2,-.1)@RZ(-q*.4),"1F2937",.06)) for q in(-1,1)]; sc.sp(.35,.25,.35,h@T(0,.5,0),"FFFFFF")
def crate2(sc,m,w_=2.6,h=1.5): sc.bx(w_,h,2.2,m@T(0,h/2,0),"C08A4E",.05); [sc.bx(w_+.1,.2,2.3,m@T(0,y,0),"8A5A33",.03) for y in(.22,h-.18)]
def country(sc,X,t,n0=0,sheep_=True):
    [hill(sc,X+x,z,r,h,c) for x,z,r,h,c in((-22,-34,20,9,"6FCB50"),(12,-40,26,13,"5DB846"),(36,-32,18,8,"7AD25C"),(-48,-38,22,11,"5DB846"))]; fence(sc,X-24,X+24,-6.4); [stage.tree(sc,X+x,-10,1.15,i) for i,x in enumerate((-16,-9.5,7.5,15,22))]
    [(sc.cy(.05,.7,T(X-9+18*H(i+n0),.35,-4+8*H(i+5)),"3FA34D",n=5),sc.sp(.2,.16,.2,T(X-9+18*H(i+n0),.75,-4+8*H(i+5)),("FFD23F","FFFFFF","F472B6")[i%3])) for i in range(20)]
def swing(t,i=0,sp_=5.2): a=sin(t*sp_+i); return a
def netman(sc,f,x,z,t,i=0,y=0.,kind="happy",sp_=5.2,hop_=.3):
    """someone swooshing a net from side to side over the head"""
    a=swing(t,i,sp_); m=T(x,y+hop_*abs(sin(t*sp_+i)),z)@RY(.35*a); f(m,kind,dict(la=(2.45,-.3+.1*a,.35),ra=(2.45,-.3-.1*a,.35),ll=(.35*a,.2),rl=(-.35*a,.2))); q=m@T(1.12,4.3,.95)@RZ(-.5*a-.06)@RX(.12); net(sc,q@T(0,4.2,0)@RY(.9*a),t,(0,-.3,-2.3),1.5,3.2)
D_=lambda sc:(lambda m,kd,p:dave(sc,m,kd,p)); N_=lambda sc:(lambda m,kd,p:nan(sc,m,kd,p)); C__=lambda sc,i:(lambda m,kd,p:civ(sc,i,m,kd,p))
# ---------- worlds
def wA(sc,t):
    X=A; country(sc,X,t); 
    if t<b("b")-.1:
        x=X-1.5+1.1*t; netman(sc,D_(sc),x,1.2,t,0,0,"happy",6.2,.5); [sheep(sc,X+x_,z,t,i,r) for i,(x_,z,r) in enumerate(((-5.4,-2.6,.2),(5.6,-2.2,3.4),(-9,0,.1)))]; return
    [sheep(sc,X+x_,z,t,i,r) for i,(x_,z,r) in enumerate(((-6.8,-2.9,.2),(7.0,-2.4,3.4)))]
    if t<b("c")-.12:
        near=E_(t,nth-.3,nth+.1); dave(sc,T(X-.1,0,1.0)@RY(.12*sin(t*3)),"flat" if t<nth-.1 else "shock",dict(la=(1.9,-.3,.9),ra=(1.9,-.3,.9))); net(sc,T(X,4.75,2.6)@RZ(.05*sin(t*5)),t,(0,-1.5,1.0),1.75,2.6)
        pb_(sc,t,wat-.15,X-.2,9.3,-2,("NO WATER",),"2563EB",6.0,1.7,fis-.15); pb_(sc,t,fis-.1,X,9.3,-2,("NO FISH",),ORG,6.0,1.7,nth-.15); pb_(sc,t,nth-.05,X,8.3,-2,("NOTHING!",),RED,5.2,1.5)
    elif t<b("d")-.1:
        crate2(sc,T(X+1.4,0,1.2)); u=E_(t,tip-.3,tip+.2); on=E_(t,lid-.28,lid); jar(sc,T(X+1.4,1.5,1.2)@S(1+.1*max(0,1-abs(t-lid)*6)),1.0,None if t<lid-.3 else 3.2*(1-on)**1.5)
        dn=t>lid-.35; h=dave(sc,T(X-1.3 if not dn else X-1.0,0,.9)@RY(.7 if not dn else .8),"smirk" if not dn else "angry" if t<fst else "happy",dict(la=(2.0,-.2,.6),ra=(2.0,-.2,.6)) if not dn else dict(la=(1.5-.3*on,-.35,.25),ra=(1.5-.3*on,-.35,.25)))
        if not dn: net(sc,T(X+1.3,6.6,1.2)@RZ(-.3-1.3*u)@RX(0)@T(0,1.0,0)@RY(0),t,(0,-.1,-2.2),1.4,3.0); [sc.sp(.13,.13,.13,T(X+1.4+.5*sin(i*2+t*3),6.4-2.6*((t*1.4+i/7)%1),1.4),"E0F7FF",emis=.8) for i in range(7) if t>tip-.05]
        pb_(sc,t,lid,X+.6,8.4,-1.5,("QUICK!",),RED,5.2,1.6); puff(sc,t,lid,(X+1.4,4.2,1.8),12,["FFFFFF","FFD23F"],6)
    elif b("f")-.5<t<b("g")-.15:
        for j,(f,x,z,i) in enumerate(((D_(sc),-.2,2.0,0),(N_(sc),-4.7,.2,1.3),(C__(sc,1),4.5,.2,2.2),(C__(sc,3),-9.4,-1.4,3.1),(C__(sc,4),9.3,-1.4,.7))): netman(sc,f,X+x,z,t,i*.35)
        pb_(sc,t,fam-.1,X,14.2,-4,("FAMILY BUSINESS",),PUR,9.4,1.9)
    elif t<b("h")-.12:
        v=t>W("g","the")-.15; [jar(sc,T(X-3.5+2.35*i,1.5+(.12*abs(sin(t*8+i)) if v else 0),1.7),.85,0.) for i in range(4)]; sc.bx(10,1.5,2.2,T(X,.75,1.7),"C08A4E",.05); sc.bx(10.1,.2,2.3,T(X,1.4,1.7),"8A5A33",.03)
        if not v: dave(sc,T(X,1.0,-.9),"happy",CHEER(t)); [civ(sc,i+1,T(X-3.5+7*i,1.0,-.9)@RY((.8,-.8)[i]),"shock",dict(la=(.4,.1,.4),ra=(2.5,.25,1.5+.5*sin(t*12)))) for i in(0,1)]; pb_(sc,t,mad-.1,X,10.0,-3,("MAD?",),RED,5.6,2.0)
        else: dave(sc,T(X,1.0,-.9),"smirk",FOLD); pb_(sc,t,emp-.15,X,8.9,-3,("ALL EMPTY",),RED,7.6,1.8)
    else:
        dave(sc,T(X,0,1.2)@RY(0 if t>nop-.1 else .3*sin(t*9)),"flat" if t<nop-.1 else "smirk",THINK if t<nop-.1 else FOLD); pb_(sc,t,b("h")-.05,X,10.6,-3,("STOP?",),BLU,6.4,2.0,nop-.1); pb_(sc,t,nop-.05,X,9.6,-3,("NOPE.",),RED,6.6,2.2); net(sc,T(X+3.4,5.1,.4)@RZ(-.12),t,(0,-.3,-1.8),1.4,2.4)
def wCr(sc,t):
    X=Cr; country(sc,X,t,40); r=E_(t,b("d")-.3,ear+.6); v=t>W("d","he's")-.15; sc.sp(4.4,4.4,.5,T(X-.4,3.0+6*r,-26),"FFB020",emis=.9); [sc.bx(.5,3.0,.2,T(X-.4,3+6*r,-26.3)@RZ(a+t*.4)@T(0,6.4,0),"FFD23F",.05,emis=.8) for a in np.arange(0,2*pi,pi/6)]
    if not v:
        dave(sc,T(X-.9,0,1.2)@RY(.2)@RZ(.05*sin(t*3)),"shock",dict(la=(2.9,.25,.3),ra=(2.9,.25,.3)) if t<ear+.3 else dict(la=(.5,.1,.5),ra=(2.3,-.1,2.0))); m=T(X+2.7,1.0+.12*abs(sin(t*30)),1.2)@RZ(.12*sin(t*40)); clock(sc,m@T(0,1.4,0),t,.4,1.2); [sc.sp(.45,.38,.4,m@T(q*.8,2.7,0),"DC2626",spec=1.) for q in(-1,1)]; crate2(sc,T(X+2.7,0,1.2),2.2,1.0); pb_(sc,t,ear-.15,X,10.6,-3,("SO EARLY",),ORG,7.2,1.9)
    else:
        m=T(X+1.3,.05*abs(sin(t*9)),.6)@RY(pi/2-.25)@S(1.35); car(sc,m,"2563EB"); sc.bx(2.3,.12,3.0,m@T(0,2.45,-.3),"5B6472",.03)
        for i in range(13):
            l=0 if i<6 else 1 if i<11 else 2; j=i-(0,6,11)[l]; g=P(t,car_-.35+.04*i); jar(sc,m@T(-.65+1.3*(j%2) if l<2 else 0,2.5+1.18*l,-1.45+.98*(j//2)+.25*l+(.3 if l==2 else 0))@RY(-pi/2)@S(.42*g),1.,0.)
        dave(sc,T(X-3.5,0,2.2)@RY(.5),"happy",dict(la=(.4,.3,.5),ra=(1.7+.1*sin(t*8),.1,.1))); pb_(sc,t,car_-.2,X+.2,11.4,-3,("JARS. SO MANY JARS.",),GRN,8.8,1.6)
def wHi(sc,t):
    X=Hi; Y=14.0
    for i in range(7): sc.cy(3.0+1.9*i,2.2,T(X,Y-1.1-2.1*i,-1.-.3*i),("7AD25C","6CBF52","62BE46")[i%3],.86,n=26,spec=0)
    [stage.tree(sc,X+x,z,.55,i) if 0 else None for i,(x,z) in enumerate(())]
    netman(sc,D_(sc),X-.3,-.2,t,0,Y,"happy",6.); sheep(sc,X+2.3,-.9,t,1,3.2,.8,Y-.1); pb_(sc,t,hil-.2,X,Y+12.0,-3,("TOP OF A HILL",),GRN,8.6,1.8,thn); [stage.cloud(sc,X+x+.6*t%3,Y+y,-9,.55) for x,y in((-8,1),(8.5,4))]
    V=X+26
    for q in(-1,1): [sc.sp(7.6,13-2*i,6,T(V+q*(11.2+2.4*i),-.8,-3-5*i),("5DB846","6FCB50","4FAA3C")[i],spec=0) for i in range(3)]
    hill(sc,V,-40,26,11,"7AD25C"); sc.bx(2.4,.06,14,T(V+2.6,.03,-2)@RY(.25),"5BB4E8",0,spec=1.5); [sc.bx(.6,.05,.12,T(V+2.6+.9*sin(i*3),.08,-6+10*((t*.35+i/6)%1)),"FFFFFF",0) for i in range(6)]
    netman(sc,D_(sc),V-.7,1.0,t,1,0,"happy",6.); pb_(sc,t,val-.25,V,12.6,-3,("BOTTOM OF A VALLEY",),"2563EB",9.0,1.7)
def tag(sc,m,ls,c=RED,s=1.): m=m@S(s); sc.bx(2.2,1.1,.12,m,c,.1); plate(sc,m@T(.1,0,.08),1.8,.9,ls,c,"FFFFFF",.6,140); sc.cy(.1,.14,m@T(-.95,0,0)@RX(pi/2),"FFFFFF",n=10)
def stall(sc,X,t,tags=True):
    sc.bx(9.4,2.4,2.0,T(X,1.2,0),"8A5A33",.06); sc.bx(9.8,.3,2.5,T(X,2.5,0),"C08A4E",.05); [sc.bx(.3,9.0,.3,T(X+q*4.6,4.5,-1.2),"6B4A2F",.04) for q in(-1,1)]; [sc.bx(1.26,.35,3.4,T(X-4.4+1.26*i,9.2,-.2)@RX(.28),("DC2626","FFFFFF")[i%2],.05) for i in range(8)]
def wP(sc,t):
    X=P_; jj=b("j")-.15<t<b("k")-.15; sc.bx(44,.1,26,T(X,.0,-1),"D9C7A3",0); [sc.bx(6.4,10,4,T(X-16+6.8*i,5,-13),("F59E0B","38BDF8","F472B6","84CC16","A78BFA","FB7185")[i],.06) for i in range(6)]; [sc.bx(1.4,1.6,.2,T(X-17.5+3.4*i,6.6,-10.9),"DFF3FF",.03,emis=.2) for i in range(12)]
    if jj:
        sc.cy(1.5,2.0,T(X,1.0,1.0),"6D28D9",n=28); sc.cy(1.65,.2,T(X,2.05,1.0),GOLD,n=28,spec=1.); jar(sc,T(X,2.15,1.0)@RY(.6*sin(t*2.2)),1.05,0.); sc.bx(26,16,.4,T(X,7,-4),"4C1D95",0); [sc.bx(.25,1.0,.1,T(X,3.7,-.8)@RZ(a+t*.7)@T(0,2.5,0),"FFD23F",.03,emis=.8) for a in np.arange(0,2*pi,pi/6)]; pb_(sc,t,no2-.15,X,7.6,.2,("NOTHING IN IT",),RED,5.6,1.3); return
    stall(sc,X,t); nj=5
    if t<b("k"):
        for i in range(nj):
            x=X-3.6+1.8*i; jar(sc,T(x,2.65,.3),.72,0.); g=P(t,pri-.15+.07*i) if t<eac else 1.; c_=t>eac-.15; 
            t>pri-.15+.05*i and tag(sc,T(x,3.55,1.15)@RZ(.06*sin(t*6+i)),("£80",) if t>egt-.15 else ("£ ?",),RED,.62*g*(1+(.25*max(0,1-abs(t-eac-.08*i)*6) if c_ else 0)))
        dave(sc,T(X,1.0,-1.6),"smirk",dict(la=(1.0,.3,.9),ra=(1.0,.3,.9)) if t<egt else dict(la=(.6,1.0,.9),ra=(.6,1.0,.9))); pb_(sc,t,egt-.1,X,11.0,.6,("£80",),RED,6.4,2.6,eac-.1); pb_(sc,t,eac-.05,X,11.6,.6,("£80 EACH!",),RED,8.8,2.2); return
    k2=t>b("k2")-.15; n=4
    dave(sc,T(X,1.0,-1.6),"happy",dict(la=(1.5+.5*sin(t*12),.1,.4),ra=(1.5-.5*sin(t*12),.1,.4))); [jar(sc,T(X-3.6+1.8*i,2.65,.3),.72,0.) for i in range(5) if int(t*3+i*1.7)%5]
    for i in range(6):
        x=(-4.3,-2.5,2.5,4.3,-6.6,6.6)[i]; kk=i%2==0; civ(sc,i+1,T(X+x,.35*abs(sin(t*9+i)),2.7-.3*(i%3))@RY(pi-x*.12+(0 if not kk or 1 else 0)),"happy",dict(la=(2.6,.05,.2),ra=(2.6,.05,.2),iry=(lambda q:bills(sc,q@T(0,-.2,0),2)) if kk else (lambda q:jar(sc,q@T(0,-.1,0)@RX(pi)@S(.45),1,0.)))) 
    for i in range(8): u=(t*1.2+i/8)%1; sc.bx(1.0,.1,.55,T(X-4+8*H(i),3.5+3.2*sin(pi*u),2.4-3.6*u)@RZ(t*7+i)@RY(i),"4FBF70",.02)
    pb_(sc,t,ppl-.1,X,12.2,.5,("PEOPLE BUY THEM?!",),GRN,9.0,1.8,b("k2")-.1); k2 and pb_(sc,t,b("k2")-.05,X,13.4,.5,("%d%s SOLD"%(min(100,int(1+99*E_(t,b("k2"),hun+.1))),"+" if t>hun+.1 else ""),),GRN if t>hun else BLU,9.0,2.4)
def wG(sc,t):
    X=G; country(sc,X,t,80); s=2.25; a=t>air-.12; m2=t>b("m")-.15; m3=t>b("m2")-.12; base=T(X+1.2,1.0,-1.6); sc.cy(2.9,1.0,T(X+1.2,.5,-1.6),"FFFFFF",n=34); sc.cy(3.05,.2,T(X+1.2,.98,-1.6),GOLD,n=34,spec=1.)
    def ins(m):
        if m3:
            sc.cy(.9,.5,m@T(0,.38,0),"2C8FD0",n=24,spec=1.3); [sc.bx(.34,.03,.06,m@T(-.5+.34*i+.06*sin(t*5+i),.64,.2+.25*(i%3)),"FFFFFF",0,emis=.4) for i in range(4)]; fish(sc,m@T(.5*math.cos(t*3),.75+.5*abs(sin(t*4)),.25)@RZ(.5*math.cos(t*4))@S(.2),1.,"F97316")
            g=m@T(.2*sin(t*2),1.75+.1*sin(t*5),.1)@S(.28); sc.sp(.5,.35,.9,g@RY(pi/2),"FFFFFF"); [sc.bx(1.4,.1,.5,g@T(0,.15,q*.4)@RX(q*(.5+.4*sin(t*12)))@T(0,0,q*.5)@RY(pi/2),"D1D5DB",.03) for q in(-1,1)]; sc.sp(.3,.3,.3,g@T(.85,.2,0),"FFFFFF"); sc.bx(.4,.12,.14,g@T(1.2,.15,0),"F5B700",.02)
        elif m2:
            g=P(t,b("m")-.1); n=m@T(0,.14,0)@S(max(.05,g)); sc.cy(.9,.2,n@T(0,.1,0),"62BE46",n=24,spec=0); sc.sp(.5,.4,.35,n@T(-.3,.2,-.3),"5DB846",spec=0); sc.bx(.1,.4,.1,n@T(.45,.4,-.1),"7A4A26",.02); [sc.bx(.5-.13*i,.25,.5-.13*i,n@T(.45,.65+.22*i,-.1),("3FA34D","4DB85B","62CC6E")[i],.03) for i in range(3)]
            [sheep(sc,0,0,t,i,0) if 0 else None for i in()]; q=n@T(-.25,.2,.35)@S(.26); sc.sp(.95,.75,.7,q@T(0,1.2,0),"FFFFFF"); sc.bx(.6,.7,.6,q@T(.9,1.6,.2),"1F2937",.15); [sc.bx(.18,.7,.18,q@T(dx,.35,dz),"1F2937",.03) for dx in(-.4,.4) for dz in(-.3,.3)]; [sc.sp(.2,.13,.14,n@T(-.5+.35*i+.08*sin(t+i),1.55+.06*i,0),"FFFFFF",emis=.4) for i in range(3)]; sc.sp(.17,.17,.08,n@T(.5,1.75,-.3),"FFC928",emis=1.)
        if a: [sc.sp(.06,.06,.06,m@T(.6*sin(i*2.4+t*2),.35+1.7*((t*.45+i/9)%1),.5*math.cos(i*2.4)),"FFFFFF",emis=1.1) for i in range(9)]
    jar(sc,base,s,0.,None,"D4A017",ins)
    if not m3: dave(sc,T(X-2.9,0,1.6)@RY(.45),"smirk" if t<air else "happy",dict(la=(.5,.1,.5),ra=(1.9+.1*sin(t*8),.0,.1)))
    else: dave(sc,T(X-2.9,0,1.6)@RY(.45),"shock" if t>sal-.1 else "happy",dict(la=(.4,.1,.5),ra=(1.7,-.35,2.1))); m=T(X+3.6,8.6+.3*sin(t*8),2.0)@RZ(2.5+.2*sin(t*16))@S(.9*P(t,sea_)) if t>sea_-.1 else None; m is not None and (sc.cy(.62,1.7,m,"E8F2F7",.8,n=8,spec=1.),sc.cy(.52,.6,m@T(0,1.1,0),"9AA2B2",.7,n=10,spec=1.4),plate(sc,m@T(0,0,.63)@RZ(pi),.9,.7,("SALT",),"E8F2F7","1E3A8A",.4,200)); m is not None and [sc.bx(.12,.12,.12,T(X+3.0+.5*sin(i*4),8.0-5.2*((t*1.3+i/8)%1),2.1),"FFFFFF",.01,emis=.6) for i in range(8)]
    pb_(sc,t,no3-.3,X,11.6,-1,("NOT NOTHING",),PUR,7.2,1.7,air-.15); pb_(sc,t,air-.1,X,12.0,-1,("AIR!",),"2563EB",7.0,2.7,b("m")-.1); pb_(sc,t,eng-.1,X,10.3,-.5,("FRESH AIR",),GRN,6.4,1.5,b("m2")-.1); pb_(sc,t,sal-.2,X,11.6,-.5,("A BIT SALTY",),"2563EB",7.4,1.8)
def wCh(sc,t):
    X=Ch; f=E_(t,smo-.35,smo+.5); oo=t>b("o")-.12; sc.bx(60,.1,30,T(X,.0,0),"6B7280",0); sc.bx(60,.3,7,T(X,.1,-1.5),"B9BEC9",.03)
    for i in range(11): x=X-25+5.0*i; h=12+12*H(i+3); stage.tower(sc,x,-13-5*(i%2),4.6,h,("E8B4A0","A9C7E8","F0D9A0","C9B5E8","A8DCC4")[i%5],i); i%3==1 and (sc.cy(.9,2.0,T(x,h+1,-13-5*(i%2)),"DC2626",.1,n=8))
    for q in(-1,1): m=T(X+q*6.8,0,-3.6); sc.bx(.6,9,.6,m@T(0,4.5,0),"B91C1C",.04)
    sc.bx(16,.7,1.2,T(X,9.2,-3.6),"B91C1C",.06); sc.bx(18,.4,1.8,T(X,9.8,-3.6),"1F7A4D",.08); [sc.sp(.75,.65,.75,T(X+x,8.1+.1*sin(t*3+x),-3.2),"EF2B2B",emis=.5) for x in(-4.4,-1.6,1.6,4.4)]
    if f>.01: [sc.sp((1.6+1.6*H(i))*f,(.9+.8*H(i+4))*f,1.2*f,T(X-15+30*((H(i+2)+t*.02*(1+H(i)))%1),1+13*H(i+7),-9+(4.5 if not oo else 4)*H(i+9)),("B9B4A8","C4BFB2","ADA89C")[i%3],spec=0,emis=.55) for i in range(46)]
    if not oo:
        for i in range(4):
            x=-4.6+3.05*i; h=civ(sc,i+1,T(X+x,.25,1.0-.5*(i%2)),"happy" if f<.2 else "flat",walk(t*8+i,.4) if f<.2 else dict(la=(.3,.1,.3),ra=(1.9,-.3,2.0))); f>.2 and (sc.bx(1.12,.62,.14,h@T(0,-.28,.68),"FFFFFF",.06),sc.bx(1.36,.07,1.36,h@T(0,-.12,0),"E5E7EB",.01))
        pb_(sc,t,chi-.2,X,14.6,-1,("SOLD IN CHINA",),RED,10.4,2.3,W("n","some")-.1); pb_(sc,t,smo-.2,X,13.6,-1,("SMOG",),"57534E",7.4,2.3)
    else:
        u=E_(t,cle-.3,pos); civ(sc,3,T(X-2.3,.25,1.0)@RY(.8),"happy",dict(la=(1.5,-.2,.2),ra=(1.5,-.2,.2))); civ(sc,1,T(X+2.5,.25,1.0)@RY(-.8),"shock" if t<pos else "happy",CHEER(t) if t<pos+.0 else dict(la=(1.5,-.2,.3),ra=(1.5,-.2,.3))); jar(sc,T(X-.7+1.0*u,3.0+.15*sin(t*6)+1.0*sin(pi*u),2.0),.8,0.,None,"D4A017",None,True); [star(sc,T(X+2.2*math.cos(t*1.6+i*1.26),5.0+1.7*sin(t*1.6+i*1.26),1.2),.3) for i in range(5)]; pb_(sc,t,pos-.1,X,9.9,.2,("VERY POSH",),PUR,7.4,1.8)
def wBx(sc,t):
    X=Bx; room(sc,X,"B91C1C","7F1D1D",28); [star(sc,T(X-7.5+3.75*i,13.6+.3*sin(t*3+i),-7),.6) for i in range(5)]; op=E_(t,gif,ffn-.05); m=T(X,2.2,-1.4)@RX(-.1); sc.bx(9.4,1.9,4.0,T(X,1.0,-1.0),"8A1C1C",.08)
    sc.bx(9.0,6.2,.5,m@T(0,3.1,-.4),"FFD23F",.08); sc.bx(8.5,5.7,.3,m@T(0,3.1,-.1),"7F1D1D",.04)
    for i in range(15): r,c=divmod(i,5); g=P(t,ffn-.2+.045*i) if t>ffn-.25 else 0; g and jar(sc,m@T(-3.3+1.65*c,4.25-1.85*r,.6)@S(.56*g),1,0.); 
    l=m@T(0,3.1,.9+0)@T(0,12*op,2*op)@RZ(.5*op); op<.98 and (sc.bx(9.3,6.5,1.5,l,"DC2626",.1,spec=.8),sc.bx(1.0,6.6,1.55,l,"FFD23F",.03),sc.bx(9.4,1.0,1.55,l,"FFD23F",.03),[sc.sp(1.1,.65,.5,l@T(q*1.0,.5,1.0)@RZ(q*.4),"FFD23F") for q in(-1,1)],sc.sp(.45,.45,.45,l@T(0,.3,1.2),"F59E0B"))
    dave(sc,T(X-3.5,0,3.2)@RY(.35),"smirk" if t<ffn else "happy",dict(la=(.5,.2,.5),ra=(1.9,.5,.1)) if t<ffn else dict(la=(2.6,.3,.1),ra=(1.9,.2,.1))); pb_(sc,t,ffn-.1,X,11.0,.2,("15 JARS",),PUR,6.4,1.7,e1-.15); pb_(sc,t,e1-.1,X,11.4,.2,("£888",),GRN,7.6,2.5); conf(sc,t,e1,X,1)
def wHm(sc,t):
    X=Hm; room(sc,X,"0F766E","8A6B45",28); sc.bx(3.0,3.6,.2,T(X-5.6,9,-7.1),"8CCBF2",.03,emis=.3); rr=t>b("r")-.12; ss=t>b("s")-.12
    if not rr:
        o=E_(t,opn-.1,opn+.25); g_=t>gon-.1; sn=sni-.15<t<gon; sc.bx(5.6,1.9,2.4,T(X+.2,.95,1.6),"C08A4E",.06); sc.bx(6.0,.25,2.7,T(X+.2,2.0,1.6),"8A5A33",.04); hh=civ(sc,4,T(X-.1,1.0,-.9)@RX(.12 if sn else 0),"happy" if not g_ else "sad",dict(la=(1.2,-.1,.5),ra=(1.2,-.1,.5)) if not g_ else dict(la=(.6,1.0,.9),ra=(.6,1.0,.9))); jar(sc,T(X,2.15,1.5),.85,None if o>.02 else 0.); o>.02 and sc.cy(.78,.36,T(X+2.2*o,4.4+3.2*sin(pi*min(1,o)*.8)-2.0*o,1.5)@RZ(-5*o),"D4A017",n=22,spec=1.3)
        if opn<t<gon+.5: [sc.sp(.16,.16,.16,T(X+.7*sin(i*2.4)*(1-.3*u)+2.0*sin(i)*u,4.4+5.0*u,1.3),"E0F7FF",emis=.9) for i in range(12) for u in(((t-opn)*1.0+i*.03),) if 0<u<1]
        pb_(sc,t,prb-.15,X,11.2,-1,("1 PROBLEM",),RED,7.2,1.9,opn-.15); pb_(sc,t,sni-.1,X,9.0,-1,("SNIFF",),"2563EB",4.4,1.3,gon-.12); pb_(sc,t,gon-.07,X,8.9,-1,("GONE!",),RED,5.4,1.6)
    else:
        for y in(4.6,8.3): sc.bx(10,.3,2.0,T(X,y,-5.6),"8A5A33",.04)
        for i in range(8): r,c=divmod(i,4); m=T(X-3.5+2.33*c,(4.75,8.45)[r],-5.4); jar(sc,m,.82,0.,None,"D4A017",None,i%3==0); [sc.bx(.02,.02,.02,m,"FFFFFF",0)]
        sc.bx(7.6,1.0,.12,T(X,7.25,-4.2),"FFD23F",.02); plate(sc,T(X,7.25,-4.1),7.4,.9,("DO NOT OPEN",),"FFD23F","14161F",.5)
        if not ss: [civ(sc,i+1,T(X-2.3+4.6*i,0,1.0)@RY(2.5-1.9*i*1.0 if 0 else (.5,-.5)[i]),"happy",dict(la=(.5,.1,.5),ra=(2.3,(.0,.1)[i],.2)) if i==0 else dict(ra=(.5,.1,.5),la=(2.3,.1,.2))) for i in(0,1)]; pb_(sc,t,nev-.1,X,12.5,-1,("NEVER OPENED",),PUR,8.2,1.9)
        else: u=E_(t,b("s")-.15,nob); dave(sc,T(X+.2+7*(1-u),0,1.8)@RY(-.15),"smirk",dict(la=(.4,.1,.4),ra=(1.6,-.45,2.25)) if t>nob else walk(t*9,.5)); pb_(sc,t,chk-.25,X,10.6,-1,("SHHH...",),"14161F",6.6,2.0)
def wKi(sc,t):
    X=Ki; room(sc,X,"2E8B8B","D1D5DB",28); [sc.bx(28,.06,.06,T(X,y,-7.1),"247070",0) for y in(3,5.5,8,10.5,13)]; sc.bx(20,3.2,2.4,T(X,1.6,-5.6),"F5EBD8",.06); sc.bx(20.2,.3,2.7,T(X,3.3,-5.6),"5B4636",.05); [sc.bx(2.2,2.3,.1,T(X-7.5+2.5*i,1.6,-4.35),"E3D2B0",.05) for i in range(7)]; [sc.bx(2.4,2.8,1.6,T(X+x,9.6,-6.4),"F5EBD8",.06) for x in(-5.4,-2.9,5.0)]
    sc.bx(3.0,7.6,2.6,T(X+6.6,3.8,-5),"E5E7EB",.15,spec=1.); sc.bx(.15,1.8,.2,T(X+5.5,5,-3.6),"6B7280",.03); sc.cy(.5,.9,T(X-4.6,3.9,-5.4),"9AA2B2",n=18,spec=1.4); [sc.sp(.25+.35*q,.2+.3*q,.25,T(X-4.6+.3*sin(t+q*4),4.6+2.4*q,-5.4),"FFFFFF",emis=.3) for q in((t*.5+i/4)%1 for i in range(4))]
    th=t>thy-.15; nan(sc,T(X-1.5,.0,1.2)@RY(.15),"flat" if not th else "angry",dict(la=(1.3,-.35,1.9),ra=(2.5,.25,.2)) if not th else dict(la=(.5,.55,.9),ra=(2.2,.1,1.0+.5*sin(t*13))))
    if th: dave(sc,T(X+2.5,0,1.0)@RY(-.45),"shock" if t<kit_ else "flat",dict(la=(1.3,-.2,.6),ra=(1.3,-.2,.6),iry=lambda q:0)); jar(sc,T(X+1.6,2.5,2.2),.72,None if t<kit_ else 0.)
    else: dave(sc,T(X+2.5,0,1.0)@RY(-.45),"flat",THINK)
    pb_(sc,t,W("t","swears")-.15,X,10.9,-1,("I SWEAR!",),PUR,6.8,1.8,thy-.05)
    if th: pb_(sc,t,thy,X,11.2,-1,("KITCHEN AIR",),"57534E",7.4,1.9); g=P(t,W("t","never")); t>W("t","never")-.05 and [sc.bx(8.0*g,.36,.3,T(X,11.2,-.5)@RZ(a),"DC2626",.05,emis=.2) for a in(.24,-.24)]
def wEn(sc,t):
    X=En; country(sc,X,t,20); [sheep(sc,X+x_,z,t,i,r) for i,(x_,z,r) in enumerate(((-7.2,-2.6,.2),(7.0,-2.0,3.4)))]; netman(sc,D_(sc),X,1.6,t); netman(sc,N_(sc),X-4.6,0,t,.6); netman(sc,C__(sc,1),X+4.6,0,t,1.2)
    pb_(sc,t,rea-.1,X,14.6,-3,("TRUE STORY",),GRN,9.0,2.1,egl-.1); pb_(sc,t,egl-.05,X,14.0,-3,("ENGLAND",),BLU,8.8,2.2,ty-.08); pb_(sc,t,ty-.05,X,14.0,-3,("2016",),RED,7.4,2.6)
def tinb(sc,m,s=1.): m=m@S(s); sc.cy(.62,1.5,m@T(0,.75,0),"D7DCE3",n=20,spec=1.4); sc.cy(.64,1.0,m@T(0,.75,0),"0E7490",n=20); plate(sc,m@T(0,.75,.66),.95,.5,("BEANS",),"0E7490","FFFFFF",.5,220)
def wSo(sc,t):
    X=So; room(sc,X,"6D28D9","6B4A2F",28); w_=t>b("w")-.1; bb=t>bns; sc.bx(3.4,4.0,.3,T(X-5.2,9.4,-7.0),"FFD23F",.05); daub(sc,T(X-5.2,9.4,-6.8),2.9,3.5,3)
    sc.bx(6.6,1.6,2.6,T(X-.4,.9,-.9),"DC2626",.3); sc.bx(6.6,3.4,.9,T(X-.4,2.2,-2.3),"DC2626",.3); [sc.bx(.9,2.4,2.7,T(X-.4+q*3.4,1.3,-.9),"DC2626",.3) for q in(-1,1)]
    sh_=.06*sin(t*60) if bb else 0; h=dave(sc,T(X-.4+sh_,.3,-.6),"smirk" if not w_ else "flat" if not bb else "happy",dict(la=(.8,-.05,.7),ra=(.8,-.05,.7),ll=(1.45,1.4),rl=(1.45,1.4)))
    fl=E_(t,bns+.15,bns+.9); gi=(lambda m:[sc.sp(.62*fl,.55*fl,.55*fl,m@T(.12*sin(t*6+i),.55+.55*i*fl,0),("84CC16","65A30D","A3E635")[i]) for i in range(3)]) if fl>.02 else None
    jar(sc,T(X-.4,2.05+.06*abs(sin(t*7)),1.3),.8,None if t<bns+.95 else 0.,None,"D4A017",gi)
    if w_: [tinb(sc,T(X-.4+1.75+.1*(i==2)*0+(1.2*(i%2) if i<2 else .6),1.72+(1.5 if i==2 else 0),-.2),.95) for i in range(3)]; [tinb(sc,T(X-.4-2.2,1.72,-.2)@RZ(0),.95)]
    if bb: [sc.sp(.35+.9*u,.3+.7*u,.3,T(X-2.4-3.2*u+.4*sin(i*3),1.6+2.8*u+.5*sin(i*5),.6),("A3E635","84CC16")[i%2],spec=0) for i in range(7) for u in((t-bns)*1.1-.07*i,) if 0<u<1]; pb_(sc,t,bns+.05,X,9.0,.2,("PARP!",),"4D7C0F",5.6,1.8)
    pb_(sc,t,own-.2,X,9.2,.2,("DAVE'S AIR",),GRN,6.4,1.6,b("w")-.1)
    p_=T(X+3.7,0,2.2)@RY(pi-.3) if not w_ else None; p_ is not None and pup(sc,p_,t,.85); 
def hs(sc,x,z,i,h=7): c=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
WL=[(A,wA,26),(Cr,wCr,26),(Hi+13,wHi,40),(P_,wP,24),(G,wG,26),(Ch,wCh,30),(Bx,wBx,15),(Hm,wHm,15),(Ki,wKi,15),(En,wEn,26),(So,wSo,15)]
def fill(sc,cx,t):
    for (a,_,wa),(c,_,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<4 or cx<lo-16 or cx>hi+16: continue
        L=hi-lo; n=max(1,round(L/7)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,300,L=1600,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in WL:
        if abs(x-cx)<11+r: f(sc,t)
    sh=(0,0,0)
    for q in(nth,lid,nop,egt,eac,air,gon,e1,bns): sh=add(sh,shake(t,q,.2,.33))
    env=dict(k.DAY,fog=.002,sun=(.25,.5,.83))
    if abs(cx-Ch)<16: f=E_(t,smo-.35,smo+.5); q=(.66,.64,.58); env.update(hor=lp(env["hor"],q,f),top=lp(env["top"],(.5,.49,.45),f),fog=.002+.010*f)
    if abs(cx-Cr)<20 and t<W("d","he's"): env.update(sunc=(1.35,1.0,.72),hor=(1.0,.78,.50),top=(.35,.45,.85))
    return sc,add(e,sh),g,51,env,dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 32)
ONETAKE=1; SND=dict(fx=[("whoosh",.05),("whoosh",.55),("whoosh",1.05),("whoosh",1.55),("pop",fld-.2),("sad",wat),("pop",wat-.1),("pop",fis-.05),("boom",nth),("flip",tip-.1),("whoosh",jr-.1),("boom",lid),("click",lid+.1),("bell",b("d")),("bell",ear),("machine",W("d","he's")),("pops",car_-.3),("pops",car_),("ding",hil),("whoosh",thn+.1),("ding",val),("whoosh",b("f")+.2),("whoosh",b("f")+.7),("pop",fam),("squeak",mad),("pop",mad-.05),("boom",emp),("boom",nop),("pops",pri-.1),("boom",egt),("coins",egt+.1),("boom",eac),("ding",eac+.1),("sad",no2-.1),("pop",no2),("crowd",ppl-.2),("coins",ppl+.2),("machine",b("k2")),("coins",b("k2")+.2),("ding",hun),("cheer",hun+.1),("pop",no3-.25),("boom",air),("ding",air+.1),("up",b("m")),("pop",eng),("splash",sea_),("squeak",sal),("bell",chi-.1),("ding",chi),("steps",cit),("down",smo-.2),("boom",smo),("flip",cle),("ding",pos),("up",gif-.1),("pops",ffn),("pops",ffn+.35),("boom",e1),("coins",e1+.1),("pop",prb),("pop",opn),("whoosh",opn+.1),("whoosh",sni),("sad",gon),("boom",gon),("pop",nev),("steps",nob-.3),("squeak",chk),("bell",mum-.1),("pop",W("t","swears")),("boom",W("t","never")),("crash",kit_),("ding",rea),("pop",egl),("pop",ty),("click",own),("pops",b("w")),("horn",bns+.05),("squeak",bns+.35),("click",bns+.95),("whoosh",bns+.3)]+[("whoosh",b(x)-.25) for x in("c","d","e","f","h2","j","k","l","n","p","q","t","u","v")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
