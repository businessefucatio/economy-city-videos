import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
OR="F07A1A"
A,B_,C_,D,E1,Q1,Q2,Q3,G,Hh,I_,J,K1,O_,P_,V_,M_,U_,Y_,Z_=[60.*i for i in range(20)]
bar=W("a","barrels")+.12; trk_=W("b","truck")+.1; tax_=W("c","taxi")+.12; opn=W("d","open"); brk=W("d","work"); rm_=W("d","loads"); nop=W("e","nope")+.05
lrn=W("f","learning"); los=W("f2","lost"); fgt=W("f3","fight"); fil=W("g","filming"); who_=W("g","whole")+.1; two=W("h","two"); nev=W("h","never"); onc=W("h","once")
pol=W("i","policeman"); stp=W("i","stops"); fif=W("j","fifty"); cri=W("j","crime"); wsn=W("j","wasn't"); saf=W("k","safe"); stu=W("k","stuff"); mat=W("l","matter"); tik=W("l","ticket"); fin=W("m","fine"); sty=W("m","stay"); nom=W("n","no")
o1,o2,o3=W("o","barrels")+.1,W("o","trucks")+.12,W("o","taxis")+.15; hit=W("o2","hits"); bst=W("p","best"); lst=W("p","last"); prk=W("q","parked"); car_=W("q","police"); bnk=W("r","bonk")+.08
vid=W("s","video"); onl=W("s","online"); mil=W("s2","million"); may=W("t","mayor"); say=W("t","says"); oby=W("t","obey"); did=W("u","did"); prb=W("u","whole"); ny=W("v","new"); t11=W("v","twenty"); hir=W("w","hired"); flm=W("w","films"); sfe=W("w","safely"); him=W("x","him")
L3=3.6
CAM=autocam([(0,A-8.6,15.5,4.1,2.2,1.5),(bar-1.0,A-.2,19,4.2,2.6),(bar+.2,A+1.2,18.5,4.2,2.4),(b("b")-.3,B_-3.4,18,4.0,2.4),(trk_-.45,B_-.7,18.5,4.2,2.2),(b("c")-.3,C_-1.4,20,4.2,2.6),(tax_+.2,C_+.4,16.5,4.6,2.2),
(b("d")-.3,D,14.5,4.5,1.2),(W("d","his",1)-.15,D,13.5,4.0,1.2),(rm_-.3,D,22,4.6,5.5),(b("e")-.3,E1-1.4,20,4.0,3.0),(nop-.1,E1,18,4.4,2.6),(b("f")-.38,Q1,17.5,4.6),(b("f2")-.38,Q2,18,4.8),(b("f3")-.38,Q3,19,4.8),
(b("g")-.3,G-.6,18,4.4,2.4),(fil-.1,G,20,4.4,2.6),(b("h")-.3,Hh,17,2.6,9.0),(two-.1,Hh,13,2.2,11.5),(nev-.1,Hh,15.5,2.6,10.0),(b("i")-.3,I_-2.2,20,4.6,2.6),(pol-.35,I_,18,4.6,2.0),(b("j")-.3,J,20,5.4),(cri-.1,J,17.5,5.6),
(b("k")-.3,K1-1.6,19,4.4,3.0),(stu-.35,K1+1.2,22,4.6,5.0),(b("l")-.3,I_,18.5,4.5,1.8),(tik-.3,I_-.8,14.5,4.4,1.4),(b("m")-.3,D,15,4.6,1.2),(sty-.1,D,18.5,4.4,3.2),(b("n")-.1,D,13.2,4.4,1.0),(b("o")-.3,O_,23.5,4.8,3.6),(o2+.1,O_+1.2,23.5,4.8,3.4),(hit-.4,O_+2.6,20,4.4,3.0),
(b("p")-.3,P_-6.5,14,4.5,1.2),(lst-.1,P_-6.4,12,4.6,1.0),(b("q")-.1,P_-4.0,19,4.2,2.6),(car_-.5,P_+1.6,19.5,4.3,2.4),(b("r")-.25,P_+.2,19,4.4,2.4),(bnk+.35,P_+1.8,15.5,5.0,1.8),
(b("s")-.3,V_,20,5.6),(b("s2")-.1,V_,18.5,6.0),(b("t")-.3,M_,20,5.4),(say-.15,M_,17,5.4),(b("u")-.3,U_-.5,16,4.5,1.4),(prb-.15,U_,22,4.8,3.4),(b("v")-.3,Y_,24,6.4,2.0),(t11-.1,Y_,21.5,6.4,1.8),(b("w")-.3,Z_,22,6.0),(flm-.2,Z_,20,5.8),(b("x")-.25,Z_-.2,16,4.6)],END)
def rod(sc,m,p,q,r=.15,c="DC2626"): dy,dz=q[1]-p[1],q[2]-p[2]; sc.bx(r,math.hypot(dy,dz)+r*.6,r,m@T((p[0]+q[0])/2,(p[1]+q[1])/2,(p[2]+q[2])/2)@RX(math.atan2(dz,dy)),c,.03,spec=.8)
def byc(sc,m,roll=0.,c="2563EB",bent=0.):
    for z in(-1.45,1.45):
        w_=m@T(0,.98,z)@RY(bent*(z>0))@RX(roll); sc.cy(.98,.16,w_@RZ(pi/2),"14161F",n=26); sc.cy(.8,.18,w_@RZ(pi/2),"C7D6E8",n=24); [sc.bx(.2,1.6,.07,w_@RX(a),"64748B",0) for a in(0,pi/3,2*pi/3)]; sc.cy(.16,.34,w_@RZ(pi/2),"14161F",n=10)
    bb=(0,.95,-.1); se=(0,2.25,-.55); hd=(0,2.45,.95); bk=(0,.98,-1.45); fr=(0,.98,1.45)
    [rod(sc,m,p,q,.17,c) for p,q in((bb,se),(bb,hd),((0,2.1,-.5),(0,2.3,.9)),(bb,bk),(bk,(0,2.0,-.5)),(hd,fr))]; rod(sc,m,hd,(0,3.0,.85),.13,"9AA2B2"); sc.bx(1.7,.15,.15,m@T(0,3.0,.9),"14161F",.04); [sc.bx(.36,.2,.22,m@T(q*.75,3.0,.86),"14161F",.05) for q in(-1,1)]; sc.bx(.6,.2,.95,m@T(0,2.35,-.6),"14161F",.08)
    p_=m@T(0,.95,-.1)@RX(roll); [sc.bx(.12,.6,.12,p_@RX(pi*(q>0))@T(q*.3,-.3,0),"9AA2B2",.02) for q in(-1,1)]; sc.sp(.18,.18,.16,m@T(0,2.75,1.15),"FFF6C9",emis=.9)
def dk(sc,m,kind="smirk",pose=None,hurt=0,**q):
    h=k.person(sc,m,OR,kind,0,pose,hair="5B2A12",**q); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("DAVE",),300,120,"FFFFFF","14161F"),.3)
    sc.sp(.88,.6,.9,h@T(0,.78,-.06)@RX(-.1),"EF4444",spec=1.); [sc.bx(.13,.42,1.35,h@T(x,1.16,-.05),"FFFFFF",.05) for x in(-.35,0,.35)]; [sc.bx(.08,1.0,.12,h@T(q*.68,-.1,.1),"14161F",.02) for q in(-1,1)]
    if hurt>0: [sc.bx(.62,.17,.05,h@T(-.36,.2,.69)@RZ(a),"FBE3C0",.02) for a in(-.6,.6)]
    if hurt>1: [sc.bx(.5,.15,.05,h@T(.4,-.35,.69)@RZ(a),"FBE3C0",.02) for a in(-.6,.6)]
    if hurt>2: sc.bx(.95,.6,.95,t0@T(1.52,-1.3,.1),"FFFFFF",.1)
    return h
PED=lambda ph:dict(la=(1.18,.0,.12),ra=(1.18,.0,.12),ll=(.95+.42*sin(ph),1.0-.45*sin(ph)),rl=(.95-.42*sin(ph),1.0+.45*sin(ph)),lean=.12)
def ride(sc,x,z,t,kind="smirk",v=4.5,ry=pi/2,hurt=0,y=.06,tilt=0.,still=False):
    ph=0 if still else t*v*1.05; m=T(x,y,z)@RY(ry)@RZ(.05*sin(t*6)*(not still)+tilt); byc(sc,m,ph*1.0); return dk(sc,m@T(0,.42,-.45),kind,PED(ph),hurt)
def dizzy(sc,x,y,z,t): [star(sc,T(x+1.35*math.cos(t*5+a),y+.18*sin(t*7+a),z+1.0*sin(t*5+a))@RZ(t*3),.3) for a in np.arange(0,2*pi,pi/2.5)]
def air(sc,x0,y0,x1,y1,u,z,h=3.2,spin=1,hurt=0):   # flight through the air, u 0..1
    x=x0+(x1-x0)*u; y=y0+(y1-y0)*u+4*h*u*(1-u); dk(sc,T(x,y+2.4,z)@RY(pi/2*(1-.8*u))@RX(2*pi*spin*u)@T(0,-2.4,0),"shock",dict(la=(2.9,.5,.2),ra=(2.9,.5,.2),ll=(.5,.6),rl=(-.4,.5)),hurt)
SIT=dict(ll=(1.45,.1),rl=(1.45,.1),la=(.2,.5,.2),ra=(.2,.5,.2))
def crash(sc,X,t,t0,xc,x1,y1,v=4.5,kind="smirk",z=2.1,hurt=0,h=3.2,fl=.62,sit=True,end="shock"):
    """ride in, hit at xc at time t0, fly over and land sitting at x1,y1"""
    if t<t0: ride(sc,X+xc-1.9-v*(t0-t),z,t,kind,v,hurt=hurt); return
    u=t-t0; q=min(1,u/.5); byc(sc,T(X+xc-1.9-1.0*ez(q),.06+1.1*sin(pi*q),z)@RY(pi/2)@RX(.9*sin(pi*q))@RZ(1.35*ez(q))if q<1 else T(X+xc-2.9,.25,z)@RY(pi/2)@RZ(1.35),t*(4 if u<1 else 0),bent=.5)
    if u<fl: air(sc,X+xc-1.9,.4,X+x1,y1,u/fl,z,h,hurt=hurt)
    else:
        s=1-.18*max(0,1-(u-fl)*6); h_=dk(sc,T(X+x1,y1-1.55,z)@S(1,s,1),end,SIT if sit else UP,hurt+1); dizzy(sc,X+x1,y1+4.6,z,t)
    puff(sc,t,t0,(X+xc,2.4,z+1),18,["FFFFFF","FFD23F","FF8A1F"],9,.7,.5)
def bonk(sc,t,t0,x,y,z=4.0,tx="BONK!",c="DC2626",T1=.7):
    if t0-.02<t<t0+T1: g=1.35-.35*cl((t-t0)*7); x=CAM(t)[3]; z=1.5; y=CAM(t)[4]+5.9*CAM(t)[2]/19; m=T(x,y,z)@RZ(.1*sin(t*22)*(1-cl((t-t0)*2))+.06)@S(g*.82*(CAM(t)[2]/19)); [sc.bx(5.6,2.5,.2,m@T(0,0,-.2)@RZ(a),"FFD23F",.02,emis=.3) for a in(0,.4,-.4)]; board(sc,m,(tx,),c,5.6,2.0)
def tb(sc,m): sc.cy(.66,2.1,m@T(0,1.05,0),"FF6A13",.82,n=20); [sc.cy(.655-.03*i,.3,m@T(0,.65+.62*i,0),"FFFFFF",.97,n=20,emis=.15) for i in range(3)][:2]; sc.cy(.8,.2,m@T(0,.1,0),"14161F",n=20)
PYR=[(0,0,0),(1.5,0,0),(3.0,0,0),(.75,2.1,0),(2.25,2.1,0),(1.5,4.2,0),(.4,0,-1.5),(1.9,0,-1.5),(1.1,2.1,-1.4)]
def barrels(sc,x,z,t,t0):
    for i,(dx,y,dz) in enumerate(PYR):
        u=max(0,t-t0-.015*i); a=(H(i)-.25)*1.0; vx=3+6*H(i+1); vy=6+6*H(i+4); yy=y+vy*u-12*u*u; xx=x+dx+vx*u*(1 if u<1.2 else 1.2/u)
        if u>0 and yy<.65: yy=.65
        tb(sc,T(xx,yy,z+dz+(H(i+7)-.6)*3*min(u,1))@(RZ(-min(u*7,pi/2+pi*(i%2)))if u>0 else T(0,0,0)))
def truck(sc,x,z,t,c="1D4ED8",sh=0.,name="PARCELS"):
    m=T(x+sh,0,z); sc.bx(8.4,5.0,3.4,m@T(4.2,3.7,0),"F3F4F6",.08); sc.bx(8.45,.7,3.44,m@T(4.2,1.7,0),c,.03); plate(sc,m@T(2.1,4.1,1.74),3.6,1.2,(name,),"F3F4F6",c,.3); [sc.bx(.12,4.4,1.5,m@T(-.05,3.7,q*.8),"D1D5DB",.03) for q in(-1,1)]; sc.bx(.2,.3,3.2,m@T(-.1,1.0,0),"14161F",.03); [sc.bx(.14,.4,.5,m@T(-.1,1.5,q*1.3),"FF2D2D",.03,emis=.4+.8*(int(t*4)%2)) for q in(-1,1)]; sc.bx(2.6,3.6,3.2,m@T(9.9,2.6,0),c,.2); [sc.cy(.8,.5,m@T(q,.8,z_)@RX(pi/2),"14161F",n=20) for q in(1.6,3.4,9.6) for z_ in(-1.5,1.5)]; [sc.cy(.4,.54,m@T(q,.8,1.5)@RX(pi/2),"9AA2B2",n=14) for q in(1.6,3.4,9.6)]
def cab(sc,m,c,t,top="TAXI",drv=None,cop=False):
    m=m@S(1.12); car(sc,m,c); sc.bx(2.3,.95,2.5,m@T(0,2.25,-.35),"8CCBF2",.12,spec=1.4); sc.bx(2.35,.22,2.6,m@T(0,2.8,-.35),c if not cop else "FFFFFF",.08); [sc.bx(2.36,1.0,.18,m@T(0,2.3,-.35+q),c if not cop else "FFFFFF",.03) for q in(-1.2,0,1.2)]
    if not cop: sc.bx(1.5,.55,.5,m@T(0,3.15,-.35),"14161F",.06); plate(sc,m@T(-.27,3.15,-.35)@RY(-pi/2) if 0 else m@T(.77,3.15,-.35)@RY(pi/2),.5,.5,("T",),"14161F","FFD23F",.8); [sc.bx(.06,.3,.3,m@T(q*1.37,1.2,-2+.6*i),"14161F",0) for q in(-1,1) for i in range(8) if i%2]
    else:
        sc.bx(2.74,.45,5.44,m@T(0,1.15,0),"1D4ED8",.05); f=int(t*7)%2; sc.bx(.9,.38,.5,m@T(-.55,3.1,-.35),"FF2D2D",.1,emis=2.2*f+.2); sc.bx(.9,.38,.5,m@T(.55,3.1,-.35),"2B6BFF",.1,emis=2.2*(1-f)+.2); [plate(sc,m@T(q*1.4,1.15,0)@RY(q*pi/2),3.0,.55,("POLICE",),"1D4ED8","FFFFFF",.5) for q in(-1,1)]
BR=("A9452F","8A5A3C","C0673B","7B3F35","9C7A54","5F6E86")
def bld(sc,x,z,i):
    h=15+6*H(i+2); c=BR[i%6]; sc.bx(8.4,h,5,T(x,h/2,z),c,.03); sc.bx(8.8,.6,5.4,T(x,h,z),"E7D7BE",.05)
    [sc.bx(1.5,2.0,.12,T(x-2.7+2.7*q,6.4+3.4*r,z+2.53),"BFE3F7",.03,emis=.12) or sc.bx(1.8,.25,.3,T(x-2.7+2.7*q,5.3+3.4*r,z+2.6),"E7D7BE",.02) for q in range(3) for r in range(int((h-5)/3.4))]
    sh=("16A34A","DB2777","F59E0B","2563EB","7C3AED","0D9488")[i%6]; sc.bx(7.4,3.2,.2,T(x,1.9,z+2.55),"33404F",.03); [sc.bx(1.06,.14,1.5,T(x-3.7+1.06*j,3.9,z+3.2)@RX(.4),sh if j%2 else "FFFFFF",.02) for j in range(8)]
def nyst(sc,X,t,cars=True,w_=58,glow=0.,stuff=True):
    sc.bx(w_,.1,15,T(X,0,2),"464B57",0,spec=.05); sc.bx(w_,.12,3.2,T(X,0,2.1),"1F7A55",0,spec=.05); [sc.bx(w_,.15,.24+.12*glow,T(X,.0+.03,z),"FFFFFF",0,emis=.25+1.2*glow) for z in(.4,3.8)]; [sc.bx(2.2,.13,.25,T(X-w_/2+5.8*i,0,-2.5+0),"FFF3C4",0) for i in range(int(w_/5.8)+1)] if 0 else 0
    [plate(sc,T(X-18+12*i,.09,2.1)@RX(-pi/2),5.6,2.0,("BIKE LANE",),"1F7A55","FFFFFF",.3) for i in range(4)]
    [sc.bx(w_,.4,2.6,T(X,.1,z),"B9BEC9",.05) for z in(-6.8,)]; n0=int(X/60)*3; [bld(sc,X-25.5+8.5*i,-11.2,i+n0) for i in range(7)]
    for i in range(3): x=X-17+17*i; sc.cy(.13,8.4,T(x,4.2,-6),"374151",n=8); sc.bx(.25,.2,2.2,T(x,8.4,-5),"374151",.03); sc.bx(.55,1.5,.5,T(x,7.4,-4.1),"F5B700",.06); [sc.sp(.17,.17,.1,T(x,7.85-.45*j,-3.82),("FF3B30","FFD23F","22C55E")[j],emis=1.2 if j==int(t*.7+i)%3 else .1) for j in range(3)]
    if cars:
        for i in range(4): x=X-26+((t*(7.5+.0*i)+i*13.5+3)%54); (cab(sc,T(x,.02,-2.3)@RY(pi/2),"FFC400",t) if i%2==0 else car(sc,T(x,.02,-2.3)@RY(pi/2),("DC2626","0EA5E9")[i//2]))
def peds(sc,X,t,kind="shock"): [civ(sc,i+1,T(X-5.6+3.7*i,.3,-6.4),kind,UP if (i+int(t*3))%2 else None) for i in range(4)]
def cop(sc,m,kind="flat",pose=None): h=k.person(sc,m,"1E3A8A",kind,3,pose,hat="police",legs="16244F"); sc.sp(.17,.2,.08,h@T(-.5,-1.15,.54),"FFD23F",spec=1.5); return h
def wA(sc,t): X=A; nyst(sc,X,t); peds(sc,X,t); barrels(sc,X,2.1,t,bar); crash(sc,X,t,bar,-.3,3.6,1.6,v=4.0,h=4.2); bonk(sc,t,bar,X-.4,9.0)
def wB(sc,t):
    X=B_; nyst(sc,X,t); peds(sc,X-3,t); sh=.5*max(0,1-(t-trk_)*3)*(t>trk_); truck(sc,X+.4,2.1,t,sh=sh); v=5.6; u=t-trk_
    if u<0: ride(sc,X-1.6-v*(trk_-t),2.1,t,"smirk",v,hurt=1)
    else:
        byc(sc,T(X-2.2-1.2*ez(u/.4),.15,2.6)@RY(pi/2)@RZ(1.35*ez(u/.4)),0,bent=.6); s_=cl((u-.45)/.4)
        if u<.45: dk(sc,T(X-.55,1.6-.2*u,2.1)@RY(pi/2)@S(1,1,.55),"shock",dict(la=(2.6,.9,.1),ra=(2.6,.9,.1),ll=(.2,.2),rl=(-.2,.2)),1)
        else: dk(sc,T(X-.55-1.6*ez(s_),1.5*(1-s_)-1.5*s_,2.1+1.4*s_)@RY(pi/2*(1-s_)),"shock",SIT,2); s_>.7 and dizzy(sc,X-2.15,4.6,3.5,t)
        puff(sc,t,trk_,(X-.4,3.4,3),16,["FFFFFF","FFD23F"],8)
    bonk(sc,t,trk_,X-2.2,9.0,tx="BONK!")
def wC(sc,t):
    X=C_; nyst(sc,X,t,False); peds(sc,X-1,t); q=.35*max(0,1-(t-tax_)*3)*(t>tax_)*sin(t*40); cab(sc,T(X+2.6,.02+abs(q),2.1)@RY(pi/2),"FFC400",t); crash(sc,X,t,tax_,-.5,2.3,4.85,v=5.6,h=2.6,hurt=2,fl=.55); t<tax_+.4 and civ(sc,3,T(X+5.0,.05,-.6),"flat",None); t>tax_+.4 and civ(sc,3,T(X+5.0,.05,-.6)@RY(-.7),"angry",dict(la=(.3,.1,.3),ra=(2.7,.1+.2*sin(t*14),.3))); bonk(sc,t,tax_,X-1.6,9.6)
    pb_(sc,t,tax_+.62,X+.4,11.6,-1,("DON'T TRY THIS",),"14161F",7.4,1.6)
def wD(sc,t):
    X=D; nyst(sc,X,t)
    if t<b("e")+.3:
        r_=t>rm_-.2; h=ride(sc,X-.2,2.1,t,"happy",0,.35,hurt=2,still=True); s=1.0
        pb_(sc,t,opn-.15,X,8.6,-1,("EYES: FINE",),"16A34A",6.0,1.6,W("d","his",1)-.08); pb_(sc,t,brk-.15,X,7.9,-1,("BRAKES: FINE",),"16A34A",6.0,1.5,rm_-.2)
        if r_: g=P(t,rm_); [(sc.bx(3.4,.12,.8,T(X+q_*1.0+1.2*((t*1.6)%1),.14,z),"FFD23F",.03,emis=.5),sc.bx(1.2,.12,1.2,T(X+1.9+q_*1.0+1.2*((t*1.6)%1),.14,z)@RY(pi/4),"FFD23F",.03,emis=.5)) for z,q_ in((6.6,0),(-1.6,1))] if g>0 else 0; pb_(sc,t,rm_-.05,X,10.4,-2,("LOADS OF ROOM",),"C2410C",8.6,1.9)
    else:
        go_=t>sty-.12 and t<b("n")-.1; n_=t>b("n")-.1; h=ride(sc,X,2.1,t,"angry" if not go_ else "smirk",7 if go_ or n_ else 0,.3 if not go_ else pi/2-.35,hurt=0,still=not(go_ or n_)); pb_(sc,t,fin-.12,X,8.9,-1,("FINE!",),"DC2626",5.4,1.8,sty-.1); pb_(sc,t,sty-.05,X,9.8,-1.5,("STAYING IN IT",),"16A34A",8.0,1.8,b("n")-.05); pb_(sc,t,nom-.02,X,8.2,-1,("NO MATTER WHAT",),"14161F",5.8,1.3)
        if go_ or n_: [sc.bx(3.2,.1,.1,T(X+9-((t*26+7*i)%18),1.2+5.6*H(i),.2+4*H(i+3)),"FFFFFF",0,emis=.8) for i in range(9)]
def bag(sc,m,s=1.): m=m@S(s); sc.sp(1.0,.95,.95,m@T(0,.85,0),"2A2F3A",spec=1.); sc.sp(.32,.4,.3,m@T(0,1.85,0),"2A2F3A",spec=1.); sc.bx(.5,.12,.4,m@T(0,1.65,0),"F5B700",.03)
def bags(sc,x,z,t,t0):
    for i in range(10): u=max(0,t-t0-.02*i); y=[0,0,0,0,1.5,1.5,1.5,0,0,2.9][i]; dx=[0,1.6,3.2,4.6,.8,2.4,3.9,.7,2.4,1.7][i]; yy=max(0,y+(5+6*H(i))*u-12*u*u) if u>0 else y; bag(sc,T(x+dx+(1+4*H(i+2))*min(u,.9),yy,z+(-1.4 if i in(7,8) else 0)+(H(i+5)-.5)*3*min(u,.9))@RZ(-u*4 if yy>.05 and u>0 else 0),.95)
def wE(sc,t): X=E1; nyst(sc,X,t); peds(sc,X,t,"shock"); bags(sc,X+.2,2.1,t,nop); crash(sc,X,t,nop,-.2,3.4,1.9,v=6.2,h=3.4,hurt=2); pb_(sc,t,b("e"),X-1.4,9.6,-1,("GO ROUND?",),"1E3A8A",7.0,1.9,nop-.1); bonk(sc,t,nop,X-.2,9.4,tx="NOPE.",T1=2)
def q1(sc,t):
    X=Q1; sc.bx(40,.2,24,T(X,0,0),"5DBB4A",0,spec=0); sc.bx(40,18,.5,T(X,9,-8),"0EA5E9",0); [sc.sp(3.4,2.4,1,T(X-8+8*i,1,-7),"3FA34D",spec=0) for i in range(3)]
    m=T(X+.3+.5*sin(t*2),.05,2.0)@RY(1.0)@RZ(.1*sin(t*7)); byc(sc,m,t*3,"EC4899"); [(sc.cy(.42,.16,m@T(q*.85,.42,-1.45)@RZ(pi/2),"14161F",n=16),sc.bx(.7,.1,.1,m@T(q*.45,.7,-1.45)@RZ(-q*.5),"9AA2B2",.02)) for q in(-1,1)]; h=dk(sc,m@T(0,.42,-.45),"happy",PED(t*3)); plate(sc,m@T(.0,2.1,1.5),1.2,1.2,("L",),"FFFFFF","DC2626",.6,150); nan(sc,T(X-2.9,.05,.4)@RY(.7),"happy",CHEER(t)); pb_(sc,t,lrn-.15,X,9.0,-1,("LEARNER?",),"8B45E0",6.4,1.9)
def q2(sc,t):
    X=Q2; sc.bx(40,.2,24,T(X,0,0),"C98F4E",0,spec=0); sc.bx(40,18,.5,T(X,9,-8),"0F766E",0); sc.cy(.2,9,T(X+2.9,4.5,-1.5),"6B4A2F",n=10); [sc.bx(3.0,.9,.2,T(X+2.9+(.5 if i%2 else -.5),8.4-1.25*i,-1.3)@RY(.3*(-1)**i)@RZ(.08*(-1)**i),("DC2626","F5B700","2563EB","16A34A")[i],.05) for i in range(4)]; [plate(sc,T(X+2.9+(.5 if i%2 else -.5),8.4-1.25*i,-1.17)@RY(.3*(-1)**i)@RZ(.08*(-1)**i),2.6,.7,(("LEFT","RIGHT","UP?","BACK")[i],),("DC2626","C2410C","2563EB","16A34A")[i],"FFFFFF",.5) for i in range(4)]
    byc(sc,T(X-3.0,.05,.4)@RY(1.2)@RZ(.12),0); dk(sc,T(X-.2,.05,2.2)@RY(.2*sin(t*6)),"shock",dict(la=(1.35,-.1,.7),ra=(1.35,-.1,.7))); m=T(X-.2,2.9,3.9)@RX(-.45)@RZ(pi+.04*sin(t*20)); sc.bx(3.2,1.7,.06,m,"FDF6DC",.02); [sc.bx(.12,1.6,.03,m@T(x,0,.05),"DC2626",0) for x in(-1,.2)]; [sc.bx(3.0,.12,.03,m@T(0,y,.05),"2563EB",0) for y in(-.4,.4)]; [board(sc,T(X-1.7+1.5*i,7.0+.4*(i%2)+.15*sin(t*7+i),2)@S(P(t,los-.1+.07*i)),("?",),"8B45E0",1.2,1.3) for i in range(3) if t>los-.15]
def q3(sc,t):
    X=Q3; sc.bx(40,18,.5,T(X,9,-8),"4C1D95",0); sc.bx(40,.2,24,T(X,0,0),"1E1B4B",0); sc.bx(11,1.3,8.5,T(X,.6,-.2),"DBE4F0",.05); [sc.bx(11,.16,.16,T(X,1.3+1.2*j,-4.2),("DC2626","FFFFFF","2563EB")[j-1],.03) for j in(1,2,3)]; [sc.bx(.5,4.6,.5,T(X+q*5.2,3.4,-4.2),"FFD23F",.06) for q in(-1,1)]
    p=abs(sin(t*9)); h=dk(sc,T(X-2.1+.3*sin(t*9),1.3,1.2)@RY(1.1),"angry",dict(la=(1.5+.2*p,-.1,1.0-1.0*p),ra=(1.5,.0,1.7*p),ily=lambda q:sc.sp(.52,.52,.55,q,"DC2626"),iry=lambda q:sc.sp(.52,.52,.55,q,"DC2626")),2)
    m=T(X+2.4-.2*sin(t*9),1.35+.15*p,1.2)@RY(-1.25)@RX(-.3-.12*p); byc(sc,m,t*3); [sc.sp(.5,.5,.5,m@T(q*.9,3.1,1.1),"16A34A") for q in(-1,1)]; [(sc.sp(.22,.26,.1,m@T(q*.28,2.75,1.35),"FFFFFF"),sc.sp(.1,.13,.08,m@T(q*.25,2.72,1.44),"14161F"),sc.bx(.5,.1,.1,m@T(q*.3,3.05,1.38)@RZ(-q*.45*-1),"14161F",.02)) for q in(-1,1)]; pb_(sc,t,fgt-.2,X,10.4,-2,("ROUND ONE!",),"DC2626",7.6,1.9)
def tcam(sc,m,t): [rod(sc,m@RY(a),(0,3.2,0),(0,0,1.3),.16,"14161F") for a in(.5,2.6,4.7)]; sc.bx(1.0,1.2,1.7,m@T(0,3.8,0),"33404F",.12); sc.cy(.45,.8,m@T(0,3.8,1.1)@RX(pi/2),"14161F",n=18); sc.cy(.34,.84,m@T(0,3.8,1.12)@RX(pi/2),"7AB8E8",n=18,spec=2); sc.bx(.1,.8,1.2,m@T(.95,3.9,-.2)@RY(.5),"14161F",.05); sc.sp(.2,.2,.2,m@T(0,4.6,.5),"FF2D2D",emis=2.5*(int(t*4)%2)+.2)
def wG(sc,t):
    X=G; nyst(sc,X,t); bags(sc,X+1.2,2.1,t,who_); tcam(sc,T(X-4.6,.05,5.2)@RY(2.4),t); tcam(sc,T(X+4.2,.05,-1.2)@RY(-.7),t); crash(sc,X,t,who_,.8,3.6,1.9,v=4.4,h=3.2,hurt=2); r=int(t*3)%2; pb_(sc,t,fil-.1,X,10.2,-1.5,("REC",),"DC2626",5.4,1.9); t>fil and r and sc.sp(.4,.4,.2,T(X-2.0,10.2,-1.2),"FFFFFF",emis=2)
def wH(sc,t):
    X=Hh; g=cl((t-two+.15)*5)*(.7+.3*sin(t*14)); s=t*9; sc.bx(58,.1,18,T(X,0,2),"464B57",0,spec=.05); sc.bx(58,.12,3.6,T(X,0,2.1),"1F7A55",0,spec=.05); [sc.bx(58,.2,.32+.22*g,T(X,.03,z),"FFFFFF",0,emis=.25+.9*g) for z in(.2,4.0)]; [plate(sc,T(X-22+((11*i-s)%44),.09,2.1)@RX(-pi/2),5.6,2.0,("BIKE LANE",),"1F7A55","FFFFFF",.3) for i in range(4)]; [sc.bx(2.4,.13,.26,T(X-26+((6*i-s)%54),.0,z),"FFF3C4",0) for i in range(9) for z in(-2.9,7.1)]
    [(sc.bx(58,.5,3,T(X,.1,-9),"B9BEC9",.05) if i==0 else None,sc.bx(58,.3,30,T(X,.05,-25),"5DBB4A",0,spec=0) if i==0 else None,stage.tree(sc,X-18+6*i,-12.5-2*(i%2),1.1,i)) for i in range(7)]; [car(sc,T(X-24+((t*(3+1.5*i)*(-1)**i+17*i)%48),.02,-5.4 if i%2 else 9.2)@RY(pi/2*(-1)**i),CC[i]) for i in range(4)]; ride(sc,X,2.1+1.0*sin(t*4.2),t,"smirk",9,pi/2+.35*math.cos(t*4.2)*-1,hurt=2)
    if t>nev-.1: [(sc.bx(1.4,.12,.36,T(X-3+3*i+0,.3,z)@RY(a),"DC2626",.02,emis=.4)) for i in range(3) for z in(-1.6,5.8) for a in(pi/4,-pi/4)]
    m=lambda t0,ls,c,w_: board(sc,T(X,6.2,-2.4)@RX(-.62)@S(P(t,t0)),ls,c,w_,1.6); two-.1<t<nev-.1 and m(two-.1,("TWO WHITE LINES",),"1E3A8A",6.6); t>=nev-.1 and m(nev-.1,("NEVER" if t<onc-.1 else "NOT ONCE",),"DC2626",5.4)
def rainy(sc,X,t): [sc.bx(.07,1.0,.07,T(X-9+18*H(i),15-((t*26+15*H(i+3))%15),-3+10*H(i+7))@RZ(.12),"BFE3F7",0,emis=.5) for i in range(90)]
def wI(sc,t):
    X=I_; nyst(sc,X,t); rainy(sc,X,t); second=t>b("l")-.5; q=E_(t,b("i")-.2,stp+.05) if not second else 1; x=X-9+7.6*q
    moving=q<.98; m=ride(sc,x,5.4,t,"happy" if t<stp-.1 else "shock" if not second else ("shock" if t>tik else "flat"),6 if moving else 0,pi/2-.9*(1-moving) if 1 else 0,still=not moving)
    if not second:
        t>pol-.35 and cop(sc,T(X+2.6,.05,4.6-1.0+1.0*P(t,pol-.3))@RY(-.9),"angry",dict(la=(.3,.1,.3),ra=(1.75,.1,.1))); pb_(sc,t,W("i","weeks")-.2,X-2.2,10.2,-1.5,("A FEW WEEKS BEFORE",),"1E3A8A",8.6,1.6,pol-.35); bub(sc,t,stp-.15,X+1.6,8.8,2,("STOP!",),"DC2626",4.6,1.8,tail=1)
    else:
        cop(sc,T(X+2.2,.05,4.8)@RY(-.9),"flat" if t<tik else "happy",dict(la=(.3,.1,.3),ra=(1.5,.0,.5) if t<tik else (.8,.1,.4))); u=cl((t-tik+.25)/.25); p0=np.array([X+1.0,4.2,5.6]); p1=np.array([X-.95,4.75,6.35]); p=p0+(p1-p0)*ez(u); mm=T(*p)@RY(.55)@RZ(.1+.05*sin(t*9)); sc.bx(1.5,1.9,.06,mm,"FFF36B",.01); plate(sc,mm@T(0,.35,.05),1.3,.7,("$50",),"FFF36B","DC2626",.6,150); [sc.bx(1.1,.08,.03,mm@T(0,-.2-.22*i,.05),"8A7A2A",0) for i in range(3)]; pb_(sc,t,mat-.1,X,8.8,-1,("BUT...",),"8B45E0",5.0,1.7,tik-.15); bonk(sc,t,tik+.02,X-.8,8.4,1,"SLAP!",T1=2)
def wJ(sc,t):
    X=J; room(sc,X,"B45309","5B3A1E",30,24); m=T(X,8.4,-3)@RZ(.03*sin(t*3)); g=P(t,b("j")-.1); m=m@S(g); sc.bx(7.8,8.6,.3,m,"FFF36B",.06); plate(sc,m@T(0,3.4,.18),7.2,1.3,("TICKET",),"DC2626","FFFFFF",.4); fif-.15<t and plate(sc,m@T(0,1.4,.18)@S(P(t,fif-.1)),6.6,3.0,("$50",),"FFF36B","14161F",.5); [sc.bx(5.8,.14,.04,m@T(0,-.3-.45*i,.18),"C9B93A",0) for i in range(2)]
    t>wsn-.15 and board(sc,m@T(0,-1.9,.4)@S(P(t,wsn-.1))@RZ(.06),("NOT IN THE","BIKE LANE"),"DC2626",7.0,2.7)
    dk(sc,T(X-2.9,0,1.6)@RY(.4),"shock",UP if t<cri else dict(la=(.6,.7,.9),ra=(.6,.7,.9))); cop(sc,T(X+2.9,0,1.6)@RY(-.4),"flat",dict(la=(1.3,-.3,1.2),ra=(1.4+.2*sin(t*18),-.3,1.2)))
def wK(sc,t):
    X=K1; nyst(sc,X,t); dk(sc,T(X-3.4,.05,5.4)@RY(.9),"shock" if t<stu else "angry",dict(la=(.4,.1,.5),ra=(1.55+.12*sin(t*13),.1,.1))); cop(sc,T(X-5.6,.05,4.0)@RY(1.0),"flat",dict(la=(1.35,-.35,1.3),ra=(1.35,-.35,1.3)))
    f=lambda i:8*(1-ez((t-stu+.35-.09*i)*4)) if t<stu+1.5 else 0
    sf=t>saf-.6; truck(sc,X+5.4,2.1,t); barrels(sc,X+1.4,2.1,0,9) if t>stu-.4 else tb(sc,T(X+1.4,0,2.1)); t>stu-.3 and [bag(sc,T(X-.4+.9*i,f(i),2.6-.5*i),.9) for i in range(2)]; t>stu-.2 and sofa(sc,T(X-1.6,f(3)+.05,.9)@S(.7)@RY(.3),"8B45E0"); pb_(sc,t,W("k","always")-.1,X-1.6,9.4,-1,("NOT SAFE!",),"DC2626",7.0,1.8,stu-.15); pb_(sc,t,stu-.05,X+1.0,10.6,-1,("LOOK AT IT!",),"C2410C",8.0,1.9)
def wO(sc,t):
    X=O_; nyst(sc,X,t); peds(sc,X+1,t); barrels(sc,X-5.6,2.1,t,o1); truck(sc,X-1.4,-.0+2.1,t) if 0 else None
    # truck seen from its cab side: short van
    m=T(X+.4,.0,2.1); j=.25*max(0,1-(t-o2)*3)*(t>o2); sc.bx(4.2,4.0,3.0,m@T(0,2.8+j,0),"F3F4F6",.1); sc.bx(4.24,.6,3.04,m@T(0,1.3+j,0),"1D4ED8",.03); plate(sc,m@T(0,3.4+j,1.55),3.6,1.2,("PARCELS",),"F3F4F6","1D4ED8",.3); [sc.cy(.7,.4,m@T(q,.7,1.4)@RX(pi/2),"14161F",n=18) for q in(-1.3,1.3)]
    cab(sc,T(X+6.2,.02+.2*max(0,1-(t-o3)*3)*(t>o3),2.1)@RY(pi/2),"FFC400",t)
    pts=[(o1,-6.4,1.0),(o2,-.2,5.2),(o3,5.0,3.4),(hit,4.7,1.0)]
    if t<o1: ride(sc,X-7.6-6*(o1-t),2.1,t,"smirk",6,hurt=2)
    else:
        i=max(i for i in range(4) if t>=pts[i][0]); 
        if i<3: a,c=pts[i],pts[i+1]; air(sc,X+a[1],a[2],X+c[1],c[2],cl((t-a[0])/(c[0]-a[0])),2.1,2.6 if i else 3.4,1,2)
        if i==3 or (i==2 and t>hit-.02): dk(sc,T(X+4.6,-1.4+3.45,2.1) if 0 else T(X+4.7,3.35-1.55,2.1),"happy",dict(SIT,ra=(2.8,.1,.2)),3)
        byc(sc,T(X-7.6,.2,2.6)@RY(pi/2)@RZ(1.35),0,bent=.5)
    bonk(sc,t,o1,X-4.6,9.6,1,T1=.5); bonk(sc,t,o2,X+.2,10.6,1,T1=.5); bonk(sc,t,o3,X+3.6,8.8,1,T1=.6); pb_(sc,t,hit-.15,X+2.5,10.4,-1,("HE HITS IT",),"DC2626",7.8,2.0)
def wP(sc,t):
    X=P_; nyst(sc,X,t); gone=t>bnk; j=.35*max(0,1-(t-bnk)*3)*gone*abs(sin(t*30)); cab(sc,T(X+3.4,.02+j,2.1)@RY(pi/2),"F3F4F6",t,cop=True)
    if t<b("r")-.35: ride(sc,X-6.6,2.1,t,"smirk",0,.75 if t<b("q")-.1 else pi/2-.35,hurt=3,still=True); pb_(sc,t,bst-.1,X-6.5,8.7,-1,("THE BIG ONE",),"8B45E0",5.8,1.6,b("q")-.05)
    else:
        if not gone: ride(sc,X+.4-1.9-6.2*(bnk-t)*1.3,2.1,t,"happy",8,hurt=3)
        else: crash(sc,X,t,bnk,.4,3.0,5.15,h=3.4,hurt=3,fl=.6,end="happy")
    cop(sc,T(X+5.9,.05,5.4)@RY(-.7),"flat" if not gone else "shock",dict(la=(.3,.1,.3),ra=(1.6,-.2,1.6),iry=lambda q:(sc.cy(.28,.7,q@T(0,-.1,.35)@RX(1.4),"FFFFFF",n=14),sc.cy(.3,.3,q@T(0,-.1,.35)@RX(1.4),"8A5A33",n=14))) if not gone else UP)
    if gone: [sc.sp(.2,.12,.2,T(X+5.9+2.2*(H(i)-.5)*(t-bnk)*2,5+4*(t-bnk)-9*(t-bnk)**2+H(i+2),5.6),"6B3E1F") for i in range(7)]
    pb_(sc,t,prk-.1,X-3.6,9.6,-1.5,("WHO PARKED THERE?",),"1E3A8A",8.2,1.6,car_-.45); pb_(sc,t,car_-.1,X+1.8,10.0,-1.5,("OH NO.",),"DC2626",6.6,2.0,bnk-.1); bonk(sc,t,bnk,X+1.0,10.6,2,T1=.55)
def wV(sc,t):
    X=V_; room(sc,X,"7C2D5B","6B4A2F",30,24); m=T(X,8.6,-4); sc.bx(9.2,6.6,.5,m,"14161F",.2); s=m@T(0,0,.3); sc.bx(8.6,5.9,.1,s,"5AA9E6",.02,emis=.15); sc.bx(8.6,1.7,.14,s@T(0,-2.1,0),"464B57",0); sc.bx(8.6,.5,.16,s@T(0,-1.9,0),"1F7A55",0)
    u=(t*1.1)%1.5; x=-3.4+min(u,.7)/.7*3.0; mm=s@T(x,-1.75,.5)@S(.42)
    if u<.7: byc(sc,mm@RY(pi/2),t*8); dk(sc,mm@RY(pi/2)@T(0,.42,-.45),"happy",PED(t*8))
    else: q=(u-.7)/.8; byc(sc,mm@RY(pi/2)@RZ(1.2),0); dk(sc,s@T(-.4+3.4*q,-.6+5*q*(1-q)*1.3-.8*q,.6)@S(.42)@RZ(-6*q)@T(0,-2.4,0),"shock",UP)
    [tb(sc,s@T(.4+.65*i,-1.75,.5)@S(.42)) for i in range(2)]; sc.bx(8.6,.25,.12,s@T(0,-3.0,.05),"DC2626",.02)
    n=t>b("s2")-.1; c=int(1e6*E_(t,b("s2"),mil+.15)); pb_(sc,t,onl-.2,X,13.2,-3,("VIDEO ONLINE",),"DC2626",8.0,1.7,b("s2")-.1); n and board(sc,T(X,13.4,-2.8),("{:,} VIEWS".format(max(c,1)),),"DC2626" if t<mil else "16A34A",9.0,2.0)
    dk(sc,T(X-3.1,0,1.6)@RY(.6),"happy",dict(la=(.4,.1,.5),ra=(1.6,.1,.5+.5*sin(t*12))) if not n else CHEER(t),3); sc.bx(2.6,2.6,1.6,T(X-1.0,1.3,1.6),"8A5A33",.06) if 0 else None
    if n: [civ(sc,i,T(X-.4+1.9*i,0,1.2+.3*(i%2))@RY(-.2),"shock" if i%2 else "happy",CHEER(t,i)) for i in range(3)]; [star(sc,T(X-5+10*H(i),((t*4+15*H(i+2))%15),-2.6)@RZ(t+i),.35,"FF5A7A") for i in range(8)]
def wM(sc,t):
    X=M_; room(sc,X,"1E40AF","7B5B3A",30,24); [sc.bx(1.3,15,.5,T(X+q*4.9,7.5,-6.6),"B91C1C",.1) for q in(-1,1)]; sc.bx(3.8,2.8,1.8,T(X,1.4,1.2),"7A4A26",.08); sc.bx(4.2,.3,2.2,T(X,2.95,1.2),"5B3418",.04); sc.sp(.75,.75,.1,T(X,1.6,2.15),"FFD23F",spec=1.4)
    h=k.person(sc,T(X,1.3,-.6),"1F2937","flat" if t<say-.1 else "angry" if (t*4)%1<.5 else "flat",0,dict(la=(1.2,.1,.8),ra=(2.6+.25*sin(t*11),.15,.2)) if t>say else dict(la=(1.2,.1,.8),ra=(1.2,.1,.8)),hair="C9CDD4",legs="1F2937"); t0=h@T(0,-.66,0); sc.bx(.7,1.2,.06,t0@T(0,-.55,.52),"FFFFFF",.01); sc.bx(.22,1.05,.08,t0@T(0,-.6,.55),"2563EB",.02)
    [sc.cy(.06,1.0,T(X+q,3.5,1.6)@RX(-.4),"14161F",n=8) or sc.sp(.2,.26,.2,T(X+q,4.0,1.4),"33404F") for q in(-.7,0,.7)]; sc.bx(1.7,.6,.1,T(X,2.3,2.15),"FFFFFF",.02) if 0 else None
    for i,q in enumerate((-3.6,3.6)): civ(sc,i+3,T(X+q,0,3.0)@RY(pi-q*.12),"happy",dict(la=(.4,.1,.5),ra=(1.9,-.1,.2),iry=lambda q_:(sc.cy(.09,.8,q_@T(0,-.2,.1),"14161F",n=8),sc.sp(.24,.28,.24,q_@T(0,-.7,.1),"DC2626"))))
    pb_(sc,t,may-.15,X,11.6,-3,("THE MAYOR",),"1E3A8A" if 0 else "C2410C",7.4,1.9,say-.15); bub(sc,t,say,X+.2,10.6,-1,("YOU HAVE TO","OBEY THE LAWS"),"14161F",7.6,3.0)
def wU(sc,t):
    X=U_; nyst(sc,X,t); wide=t>prb-.2; dk(sc,T(X-.5,.05,2.4),"shock" if t<did else "angry",dict(la=(.7,.9+.15*sin(t*9),.9),ra=(.7,.9+.15*sin(t*9),.9)),3); bub(sc,t,did-.1,X-.4,8.9,1,("I DID!",),"DC2626",5.0,1.9,prb-.15); pb_(sc,t,prb-.05,X,10.8,-1.5,("THAT'S THE PROBLEM",),"DC2626",8.6,1.7)
    if wide: truck(sc,X+3.6,2.1,t); [bag(sc,T(X-5.4+1.5*i,0,2.2+.5*(i%2)),1) for i in range(2)]; [tb(sc,T(X+1.9+.0*i,2.1*i,2.1)) for i in range(2)]; byc(sc,T(X-2.8,.2,4.6)@RY(1.2)@RZ(1.35),0,bent=.6)
def wY(sc,t):
    X=Y_; sc.bx(60,.4,50,T(X,-.3,-22),"2C7FB8",0,spec=.6); [stage.tower(sc,X-15+5*i+1.5*H(i),-20-4*H(i+3),4.4,(9+11*H(i+1)),("7C8DA6","B07B5A","8E6E9C","5E86A8","C49A5A","6F8F7A","A8605A")[i],i) for i in range(7)]; ex=X+1.0; [sc.bx(w_,h_,w_,T(ex,y,-15),"B8BECB",.05) for w_,h_,y in((4,13,6.5),(3,5,15),(1.9,2.6,18.6))]; sc.cy(.2,4,T(ex,21.6,-15),"9AA2B2",.2,n=8); [sc.bx(.35,12,.1,T(ex-1.4+.7*j,6.8,-12.95),"6B7A90",0) for j in range(5)]
    sc.bx(60,.5,9,T(X,.0,2.4),"464B57",0); sc.bx(60,.56,3.2,T(X,0,2.1),"1F7A55",0); [sc.bx(60,.6,.26,T(X,.0,z),"FFFFFF",0,emis=.3) for z in(.4,3.8)]; ride(sc,X-7+4.6*(t-b("v")),2.1,t,"happy",6,hurt=3,y=.3); [cab(sc,T(X+9-3.8*(t-b("v"))+7*i,.28,-.9)@RY(-pi/2)@S(.9),"FFC400",t) for i in range(2)]
    pb_(sc,t,b("v")+.1,X,13.4,-3,("REAL STORY",),"16A34A",8.4,2.0,ny-.12); pb_(sc,t,ny-.1,X,13.4,-3,("NEW YORK",) if t<t11-.08 else ("NEW YORK, 2011",),"1E3A8A",9.4,2.2)
def wZ(sc,t):
    X=Z_; room(sc,X,"0F766E","4B3A2A",32,26); m=T(X,10.2,-5.4); sc.bx(10,6.6,.4,m,"14161F",.1); sc.bx(9.4,6.0,.1,m@T(0,0,.2),"BFE3F7",.02,emis=.1); plate(sc,m@T(0,2.1,.3),9.0,1.4,("RIDE NICELY!",),"16A34A","FFFFFF",.5); s=t>him-.28; mm=m@T(0,-2.6,.8)@S(.62); not s and byc(sc,mm@RY(.9),t*4,"16A34A"); not s and civ(sc,2,mm@RY(.9)@T(0,.42,-.45),"happy",PED(t*4))
    s=t>him-.28; q=E_(t,b("x")-.1,him+.1); c=T(X-.2,0,1.4)@RY(pi*(1-q)); [rod(sc,c@RY(a),(0,1.9,.9),(0,0,.9),.18,"14161F") for a in(.8,2.35,3.9,5.5)]; sc.bx(2.7,.22,2.0,c@T(0,1.75,0),"14161F",.05); sc.bx(2.9,1.5,.18,c@T(0,3.6,-.95),"14161F",.05); plate(sc,c@T(0,3.6,-1.06)@RY(pi),2.6,1.1,("DIRECTOR",),"14161F","FFFFFF",.5,150); [sc.bx(.16,2.2,.16,c@T(x,2.8,-.95),"8A5A33",.03) for x in(-1.4,1.4)]
    dk(sc,c@T(0,.0,.15),"happy" ,dict(SIT,ll=(1.45,1.4),rl=(1.45,1.4),la=(.6,.1,.8),ra=(2.75+.2*sin(t*14),.25,.2) if s else (.5,.1,.8)),3); [cam3(sc,T(X+3.8,4.6,1.2)@RY(2.6)@S(1.2),t)]; [rod(sc,T(X+3.8,0,1.2)@RY(a),(0,4.0,0),(0,0,1.2),.15,"14161F") for a in(.5,2.6,4.7)]
    civ(sc,4,T(X-3.9,0,1.8)@RY(.8),"happy" if not s else "shock",dict(la=(1.3,-.2,.7),ra=(1.3,-.2,.7))); from_=T(X-2.9,2.7,2.7)@RY(.5)@S(.62); sc.bx(3.0,2.0,.15,from_,"14161F",.04); sc.bx(3.0,.4,.2,from_@T(-1.5,1.05,0)@RZ(.35*abs(sin(t*3)))@T(1.5,.2,0),"FFFFFF",.03)
    pb_(sc,t,hir-.15,X,14.6,-4.6,("HIRED BY THE CITY",),"1E3A8A",9.2,1.7,b("x")-.2); pb_(sc,t,him-.05,X-.1,9.0,-4.4,("YEP. HIM.",),"DC2626",7.6,2.4); conf(sc,t,him,X,0)
WL=[(A,29),(B_,29),(C_,29),(D,29),(E1,29),(Q1,20),(Q2,20),(Q3,20),(G,29),(Hh,29),(I_,29),(J,15),(K1,29),(O_,29),(P_,29),(V_,15),(M_,15),(U_,29),(Y_,30),(Z_,16)]
def fill(sc,cx):   # street between the worlds, so camera moves never cross empty space
    for (a,wa),(c,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<4 or cx<lo-16 or cx>hi+16: continue
        m=(lo+hi)/2; L=hi-lo; sc.bx(L,.1,15,T(m,0,2),"464B57",0,spec=.05); sc.bx(L,.12,3.2,T(m,0,2.1),"1F7A55",0); [sc.bx(L,.15,.24,T(m,.03,z),"FFFFFF",0,emis=.25) for z in(.4,3.8)]; sc.bx(L,.4,2.6,T(m,.1,-6.8),"B9BEC9",.05); n=max(1,round(L/8.5)); [bld(sc,lo+L*(i+.5)/n,-11.4,i+int(lo)) for i in range(n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,560,L=1500,road=False,g="7C8290"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,34+6*H(i),-84,1.8) for i in range(7)]
    fill(sc,cx)
    for x,f in((A,wA),(B_,wB),(C_,wC),(D,wD),(E1,wE),(Q1,q1),(Q2,q2),(Q3,q3),(G,wG),(Hh,wH),(I_,wI),(J,wJ),(K1,wK),(O_,wO),(P_,wP),(V_,wV),(M_,wM),(U_,wU),(Y_,wY),(Z_,wZ)):
        if abs(x-cx)<(36 if f in(wA,wB,wC,wD,wE,wG,wH,wI,wK,wO,wP,wU,wY) else 26): f(sc,t)
    sh=(0,0,0)
    for q in(bar,trk_,tax_,nop,who_,o1,o2,o3,bnk,tik): sh=add(sh,shake(t,q,.28,.35))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-6),0),radius=22 if e[2]<28 else 30)
CR=[("squeak",x-.7) for x in(bar,trk_,tax_,nop,who_,bnk)]+[("crash",x) for x in(bar,trk_,tax_,nop,who_,o1,o3,bnk)]+[("boom",x) for x in(bar,trk_,tax_,nop,o2,bnk,tik)]
ONETAKE=1; SND=dict(fx=CR+[("whoosh",.05),("bell",.5),("whoosh",b(x)) if 0 else ("horn",tax_+.45)]+[("whoosh",b(x)) for x in "bcdeghijklmopqstuvw"]+[("ding",opn),("ding",brk),("pop",rm_),("pop",lrn),("whoosh",b("f2")-.3),("sad",los),("whoosh",b("f3")-.3),("bell",fgt),("boom",fgt+.2),("pop",fil),("ding",two),("boom",nev),("pop",onc),("horn",pol-.2),("squeak",stp-.2),("boom",stp),("ding",fif),("pop",cri),("boom",wsn),("pop",saf),("crash",stu+.1),("pops",stu),("sad",mat),("boom",fin),("whoosh",sty),("whoosh",nom),("cheer",hit),("pop",bst),("up",lst-.2),("pop",prk),("horn",car_-.2),("bell",car_+.1),("cheer",bnk+.4),("click",vid),("ding",onl),("up",b("s2")+.2),("cheer",mil),("ding",mil),("click",may),("pop",say),("boom",oby),("pop",did),("sad",prb),("ding",ny),("horn",t11),("pop",hir),("machine",flm),("ding",sfe),("whoosh",b("x")-.1),("cheer",him),("ding",him)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
