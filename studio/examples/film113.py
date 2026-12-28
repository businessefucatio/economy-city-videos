import sys
from kx import *
b=lambda key:st(key); END=stage.TOTAL
off=W("a","office"); fiv=W("a","five"); pen=W("a","pennies"); thr=W("b","three"); hea=W("b","heavy"); cow_=W("b","cow"); two=W("c","two"); owe=W("c","three"); tax=W("c","tax"); ip=W("d","in"); som=W("d","somebody"); mac=W("e","machine"); jam=W("e","jams"); han=W("f","hand"); h1,h2,h3=[W("f","hours",i) for i in range(3)]; mad=W("g","mad"); ski=W("g","skint"); nop=W("g","nope"); ext=W("g","extra"); buy=W("h","buy"); ele=W("h","eleven"); sma=W("h","smash"); ham=W("h","hammers"); tho=W("i","thousand"); jus=W("i","just"); ann=W("i","annoying"); qui=W("j","quick"); rin=W("k","rings"); goe=W("k","goes"); cen=W("k","centre"); hun=W("k","hundreds"); law=W("l","law"); rea=W("l","real"); ri2=W("l","rings"); nty=W("l","not"); nin=W("m","nine"); mno=W("m","no"); crt=W("n","court"); t3=W("n","three"); pho=W("n","phone"); giv=W("o","give"); lis=W("o","list"); nee=W("p","need"); poi=W("p","point"); stl=W("q","still"); tx2=W("q","tax"); in1,in2=[W("r","inconvenience",i) for i in range(2)]; thm=W("r","them"); vir=W("s","virginia"); nxt=W("t","next"); pic=W("t","pick")
O,H_,G,P_,Cc,Ct,Sc=0.,-44.,44.,88.,132.,176.,-88.
K_=[(0,)+C(-2.4,5.6,12.6,-2.3,3.5),(off,)+C(-2.0,6.0,14.0,-1.9,3.7),(fiv+.05,)+C(-1.0,7.4,17.4,-.9,4.2),(pen+.1,)+C(0,8.6,21.4,0,4.4),(b("b")-.25,)+C(0,8.6,20.8,0,4.4),(W("b","thousand"),)+C(0,8.4,18.8,0,4.7),(W("b","that's")-.15,)+C(0,8.4,18.2,0,4.7),(hea,)+C(Sc,8.0,26.0,Sc,6.8),(cow_+.2,)+C(Sc,8.0,24.0,Sc,6.8),(b("c")-.2,)+C(Sc,8.0,23.4,Sc,6.8),(b("c")+.45,)+C(G,7.0,23.0,G,5.6),(owe,)+C(G,7.0,21.6,G,5.6),(b("d")-.2,)+C(G,7.0,20.4,G,5.6),(b("d")+.4,)+C(O-.4,8.4,20.0,O-.4,7.4),(som,)+C(O+.6,8.0,17.6,O+.6,7.2),(b("e")-.2,)+C(O+.6,8.0,16.8,O+.6,7.2),(mac,)+C(O,8.2,18.4,O,7.6),(jam-.1,)+C(O,8.0,16.4,O,7.6),(b("f")-.2,)+C(O,8.0,15.6,O,7.6),(han,)+C(O,8.6,20.4,O,7.6),(h3+.3,)+C(O,8.8,18.4,O,7.8),(b("g")-.15,)+C(O,8.8,18.0,O,7.8),(mad,)+C(O-2.0,7.2,15.4,O-2.0,6.4),(nop,)+C(O-2.0,7.2,14.4,O-2.0,6.4),(ext+.2,)+C(O-1.0,7.8,18.0,O-1.0,7.0),(b("h")-.2,)+C(O-1.0,7.8,17.4,O-1.0,7.0),
(b("h")+.4,)+C(H_,7.4,20.6,H_,4.6),(W("h","wheelbarrows")+.4,)+C(H_,7.2,18.8,H_,4.6),(ele,)+C(H_,9.4,23.4,H_,7.2),(ham+.2,)+C(H_+.4,8.0,18.0,H_+.4,6.4),(b("i")-.15,)+C(H_+.4,8.0,17.4,H_+.4,6.6),(tho,)+C(H_,8.8,21.0,H_,8.0),(jus-.1,)+C(H_,8.8,20.0,H_,8.0),(ann-.4,)+C(O,8.6,21.4,O,7.4),(ann+.7,)+C(O-.4,8.0,17.4,O-.4,7.2),(b("j")-.2,)+C(O-.4,8.0,16.8,O-.4,7.2),(b("j")+.5,)+C(P_,8.2,20.2,P_,7.2),(qui+.3,)+C(P_-.6,7.8,17.4,P_-.6,7.0),(rin+.3,)+C(P_-.6,7.8,16.6,P_-.6,7.0),(W("k","but"),)+C(P_-.2,7.8,17.4,P_-.2,7.0),(cen,)+C(Cc,8.6,21.6,Cc,7.4),(hun+.2,)+C(Cc,8.6,20.2,Cc,7.8),(b("l")-.2,)+C(Cc,8.6,19.4,Cc,7.8),(b("l")+.5,)+C(P_,8.2,19.8,P_,7.4),(rea+.2,)+C(P_,8.2,18.4,P_,7.6),(ri2,)+C(P_-.8,7.6,16.2,P_-.8,6.8),(nty-.2,)+C(P_+.2,8.0,18.6,P_+.2,7.4),(b("m")-.2,)+C(P_+.2,8.0,17.8,P_+.2,7.4),(nin,)+C(P_,9.0,21.6,P_,7.8),(mno+.2,)+C(P_,9.0,20.4,P_,7.8),(b("n")-.2,)+C(P_,9.0,19.8,P_,7.8),(crt,)+C(Ct,9.4,23.0,Ct,8.4),(pho,)+C(Ct,9.2,20.4,Ct,8.5),(b("o")-.2,)+C(Ct,9.2,19.8,Ct,8.5),(giv,)+C(Ct-1.4,8.4,18.2,Ct-1.5,8.0),(lis,)+C(Ct,8.8,21.0,Ct,8.2),(b("p")-.2,)+C(Ct,8.8,20.4,Ct,8.2),(nee-.1,)+C(Ct+1.4,8.4,17.0,Ct+1.6,8.0),(poi+.1,)+C(Ct+1.0,8.6,18.4,Ct+1.2,8.4),(b("q")-.2,)+C(Ct+1.0,8.6,17.8,Ct+1.2,8.4),(stl+.2,)+C(P_,8.4,20.2,P_,7.6),(tx2+.3,)+C(P_-.4,8.0,17.6,P_-.4,7.4),(b("r")-.2,)+C(P_-.4,8.0,17.0,P_-.4,7.4),(b("r")+.5,)+C(O,8.4,21.0,O,7.6),(in1+.4,)+C(O-1.2,8.0,17.6,O-1.2,7.2),(in2,)+C(O-.4,8.2,19.0,O-.4,7.4),(b("s")-.2,)+C(O,8.4,20.0,O,7.6),(vir,)+C(O,9.0,23.4,O,8.4),(b("t")-.2,)+C(O,9.0,22.2,O,8.4),(pic,)+C(O+.9,8.0,17.6,O+.9,7.0),(END,)+C(O+.9,8.0,16.0,O+.9,6.8)]
CAM=path(K_)
CU=("C9713A","B8622E","DB8547")
def penny(sc,m,i=0,s=1.): m=m@S(s); sc.cy(.34,.09,m,CU[i%3],n=14,spec=1.3,emis=.08)
def heap(sc,m,r=.8,n=26,h=.55,sd=0,zs=1.):
    if h<.7: sc.sp(r,h,r*1.25,m,"A8562A",spec=.8); [penny(sc,m@T(r*.93*math.cos(i*2.4)*math.sqrt((i+.5)/n),h*math.sqrt(max(0,1-(i+.5)/n))+.03,r*1.2*sin(i*2.4)*math.sqrt((i+.5)/n))@RX(.7*sin(i*3+sd))@RZ(.7*sin(i*5+sd)),i,.85) for i in range(n)]; return
    sc.add(k.cyl(20,.12),m@T(0,h/2,0)@S(r,h,r*zs),"A8562A",spec=.8); n=int(n*1.5)
    for i in range(n): q=math.sqrt((i+.5)/n); a=i*2.4; penny(sc,m@T(r*q*math.cos(a),h*(1-q)+.06,r*zs*q*sin(a))@RX(.7*sin(i*3+sd)+.5*sin(a))@RZ(.7*sin(i*5+sd)-.5*math.cos(a)),i,.95)
def barrow(sc,m,c="16A34A",full=1.,sd=0):  # wheel towards +z, handles towards -z
    sc.bx(1.7,.75,2.4,m@T(0,1.45,0),c,.16,spec=.7); sc.bx(1.9,.14,2.6,m@T(0,1.85,0),"0F7A36" if c=="16A34A" else "9AA2B2",.05); sc.cy(.5,.3,m@T(0,.5,1.3)@RZ(pi/2),"14161F",n=18); sc.cy(.22,.34,m@T(0,.5,1.3)@RZ(pi/2),"F5B700",n=12)
    [ (sc.bx(.14,.14,2.6,m@T(q*.62,1.35,-1.7)@RX(-.12),"8A5A33",.03),sc.bx(.14,1.2,.14,m@T(q*.62,.6,-.8),"9AA2B2",.03)) for q in(-1,1)]; full>.02 and heap(sc,m@T(0,1.9,0),.78,24,.62*full,sd)
def rollp(sc,m,s=1.,c="E8D9B8"): m=m@S(s); sc.cy(.4,1.7,m,c,n=16); [sc.cy(.36,.08,m@T(0,q*.86,0),CU[2],n=16) for q in(-1,1)]; sc.cy(.41,.4,m,"DC2626",n=16)
def cow(sc,m,s=1.,t=0.):
    m=m@S(s); sc.bx(3.4,1.9,1.7,m@T(0,2.2,0),"FFFFFF",.35); [sc.sp(a_,b_,.12,m@T(x,y,.84),"14161F") for a_,b_,x,y in((.6,.5,-.2,2.5),(.5,.4,.9,1.9),(.35,.3,1.2,2.8))]; [sc.bx(.42,1.4,.42,m@T(x,.7,z),"FFFFFF",.08) for x in(-1.2,1.2) for z in(-.5,.5)]; h=m@T(-1.9,3.2,.5)@RY(.3)@RZ(.06*sin(t*5))
    sc.bx(1.4,1.5,1.3,h,"FFFFFF",.3); sc.bx(1.3,.75,.8,h@T(0,-.6,.5),"F4A6B7",.25); [sc.sp(.1,.13,.06,h@T(q*.28,-.5,.92),"8A3B52") for q in(-1,1)]; [(sc.sp(.2,.24,.12,h@T(q*.38,.2,.62),"FFFFFF"),sc.sp(.12,.15,.1,h@T(q*.38,.2,.7),"0B0B10"),sc.cy(.13,.6,h@T(q*.55,.95,0)@RZ(-q*.4),"E8DCC0",.3,n=10),sc.bx(.7,.35,.2,h@T(q*.95,.45,0)@RZ(-q*.3),"14161F",.1)) for q in(-1,1)]
def clerk(sc,i,m,kind="flat",pose=None): h=k.person(sc,m,("2B5D8C","7A3E8C")[i%2],kind,(0,2)[i%2],pose,hair=("5B2A12","14161F")[i%2],legs="1E2A4A",hat="bun" if i%2 else None); q=h@T(0,-.66,0); sc.panel(1.0,.42,q@T(.0,-.7,.52),k.label(("STAFF",),220,92,"FFFFFF","14161F"),.3); return h
def gov(sc,m,kind="flat",pose=None):
    h=k.person(sc,m,"1F2937",kind,0,pose,hair="8A8F99",legs="111827"); q=h@T(0,-.66,0); sc.bx(.5,1.1,.08,q@T(0,-.6,.53),"FFFFFF",.02); sc.bx(.2,.95,.1,q@T(0,-.65,.55),"DC2626",.03); return h
NOD=dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)); BC=("16A34A","DC2626","2B6BF3","F59E0B","8B45E0")
PUSH=dict(la=(.75,.05,.15),ra=(.75,.05,.15))
def push(t,on=True): d=walk(t*13,.8) if on else {}; return dict(d,**PUSH)
def fly(sc,t,t0,x,y,z,n=22,v=7.,per=None):
    if t<t0: return
    for i in range(n):
        u=(t-t0) if per is None else ((t-t0)/per+i/n)%1*per
        if u<0 or u>1.6: continue
        a=i*2.4; sp=.4+.7*H(i); yy=y+v*(1+.5*H(i+4))*u-14*u*u
        if yy>.05: penny(sc,T(x+math.cos(a)*sp*v*.42*u,yy,z+abs(sin(a))*sp*v*.4*u)@RX(u*9+i)@RZ(u*7),i,.9)
def counter(sc,X): sc.bx(9.6,3.6,2.2,T(X+0,1.8,-3.2),"3F7FA6",.08); sc.bx(10.2,.35,2.7,T(X,3.75,-3.2),"F3F4F6",.06); [sc.bx(.12,2.8,.08,T(X-4+2*i,1.8,-2.06),"2B5D7C",.02) for i in range(5)]
def office(sc,t):
    X=O; room(sc,X,"D98F4E","8E9AAA",28); sc.bx(28,.3,10,T(X,0,11.8),"8E9AAA",.0); [sc.bx(.4,18,.3,T(X-12+4*i,9,-7.0),"B8713A",.03) for i in range(7)]; counter(sc,X)
    last=t>b("t")-.1
    if t<b("b")+.05: board(sc,T(-1.4,9.6,-6.5),("THE OFFICE",),"1E3A8A",7.0,1.8)
    elif b("d")-.6<t<ip-.1 or b("e")-.05<t<jam-.1 or b("r")-.5<t<in1-.15: board(sc,T(X,13.4,-6.5),("THE OFFICE",),"1E3A8A",8.2,1.9)
    ck=clerk
    if t<b("c"):   # arrival
        q=E_(t,-.55,pen-.1); x=-5.4+1.9*q; mv=t<pen-.15; bx_=x+2.7
        dave(sc,T(x,.12*abs(sin(t*13))*mv,1.5)@RY(pi/2*(1 if mv else .35)),"smirk" if t<pen else "happy",push(t,mv) if mv else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
        if t<fiv-.05:
            barrow(sc,T(bx_,.06*abs(sin(t*26)),1.5)@RY(pi/2),BC[0]); [penny(sc,T(bx_-.6-.55*i,.1+max(0,1.8-7*((t*1.7+i*.27)%1)**2),2.4+.4*H(i))@RX(t*9+i),i) for i in range(7)]
        else:
            for i in range(5):
                g=B(t,fiv-.12+.13*i,.22); y=5*(1-min(1,g)); g>0 and barrow(sc,T(-3.5+1.95*i+ (0 if i or t>pen else 0),y,3.0)@RY(.12*(2-i)),BC[i],1,i)
        pb_(sc,t,thr,0,10.4,-1.0,("300,000","PENNIES"),"C2410C",7.4,3.5)
        for i in range(2): ck(sc,i,T(X+1.0+2.6*i,.9+hop(t,.25,12)*(t>pen),-5.4),"flat" if t<fiv else "shock",NOD if t<fiv else UP)
    elif t<b("e")-.05:
        z=t>som-.2; [barrow(sc,T(-3.6+1.8*i,0,3.4+.0*i)@RY(.12*(2-i)),BC[i],1 if not(z) else .35,i) for i in(0,1,4)]; 
        pb_(sc,t,ip-.05,X-.4,11.2,-1.4,("IN PENNIES",),"C2410C",7.2,2.1,som-.1); g=E_(t,ip-.1,som); g>.05 and heap(sc,T(X+.4,3.95,-3.0),2.1*g,60,max(.71,2.6*g),0,.6); fly(sc,t,ip,X+.2,5.2,-2.4,26,7)
        dave(sc,T(X-3.0,.0,.8)@RY(.45),"smirk",dict(la=(.4,.1,.5),ra=(1.7,.1,.3)))
        for i in range(2): ck(sc,i,T(X+1.7+2.1*i,.9,-5.6),"flat" if t<som else "shock",NOD if t<som else UP)
        bub(sc,t,som-.05,X+.9,11.0,-1.2,("COUNT THEM?!",),"DC2626",7.0,2.1,1e9,1)
    elif t<b("f")-.05:
        j=t>jam-.05; r=.05*sin(t*60) if mac-.2<t<jam+.5 else 0; m=T(X+r,3.95,-2.8)@S(P(t,b("e")+.15)); sc.bx(5.4,3.6,2.2,m@T(0,1.8,0),"9AA6B8",.15,spec=.9); sc.cy(1.6,1.3,m@T(0,4.2,0),"6B7280",1.35,n=22) ; heap(sc,m@T(0,4.9,0),2.0,34,.95)
        plate(sc,m@T(-.6,2.5,1.12),3.4,1.1,("COIN COUNTER",) if not j else ("ERROR",),"14161F" if not j else "DC2626","5BE37D" if not j else "FFFFFF",.8,130); sc.bx(2.6,.5,.3,m@T(-.6,.9,1.05),"14161F",.05); [sc.sp(.2,.2,.12,m@T(1.8,2.8-.6*i,1.12),("DC2626","F5B700","22C55E")[i],emis=1.2*((int(t*9)+i)%3==0)) for i in range(3)]
        if j: [sc.sp(.35+.5*q,.35+.5*q,.4,T(X-2+4*H(i)+.4*sin(t*3+i),8.4+3.2*q,-2.6),"5A5F6B") for i in range(8) for q in[((t-jam)*.9+i/8)%1]]; fly(sc,t,jam,X,8.6,-2.2,40,9); pb_(sc,t,jam-.05,X,12.0,-1.0,("JAMMED!",),"DC2626",6.6,2.2)
        else: [penny(sc,T(X-.6+.8*sin(i),4.6-.6*((t*3+i/5)%1),-1.5+1.0*((t*3+i/5)%1))@RX(t*9+i),i) for i in range(5)]
        for i,x in enumerate((-3.6,3.6)): ck(sc,i,T(X+x,.9+hop(t,.3,13)*j,-5.2),"happy" if not j else "shock",CHEER(t) if 0 else NOD if not j else UP)
    elif t<b("g")-.05:
        cm=T(X,13.6,-5.6); sc.cy(2.1,.4,cm@RX(pi/2),"14161F",n=32); sc.cy(1.85,.46,cm@RX(pi/2),"F3F4F6",n=32); [sc.bx(.14,.4,.1,cm@RZ(a)@T(0,1.5,.26),"14161F",0) for a in np.arange(12)*pi/6]; [sc.bx(wd,ln,.1,cm@T(0,0,.3)@RZ(-a)@T(0,ln/2-.1,0),cc,.03) for ln,wd,a,cc in((1.3,.18,t*9,"14161F"),(.9,.24,t*1.6,"DC2626"))]; sc.sp(.2,.2,.12,cm@T(0,0,.32),"14161F")
        for i,x in enumerate((-2.8,0,2.8)):
            clerk(sc,i,T(X+x,1.3,-5.3)@RX(.0),"flat" if t<h2 else "sad",dict(la=(1.35+.35*sin(t*17+i),.05,.4),ra=(1.35-.35*sin(t*17+i),.05,.4)))
            n=int(3+ (t-b("f"))*4); [penny(sc,T(X+x-.9+.75*(j%3),4.0+.1*(j//3),-2.6+.1*(j%2)),j,1.05) for j in range(min(36,n*3))]
        heap(sc,T(X-4.1,3.95,-3.0),1.0,24,1.9); heap(sc,T(X+4.1,3.95,-3.0),1.0,24,2.0); heap(sc,T(X,.1,1.6),3.2,70,1.7)
        for ls,t0,t1,c in((("HOURS",),h1,h2-.06,"F59E0B"),(("AND HOURS",),h2,h3-.06,"EA580C"),(("AND HOURS!",),h3,1e9,"DC2626")): pb_(sc,t,t0-.03,X,10.2,-1.4,ls,c,6.8,1.9,t1)
    elif t<b("h")+.3:
        sofa(sc,T(X-2.0,0,1.0)@S(1.25),"8B45E0"); dave(sc,T(X-2.0,.6,1.8)@RY(.1),"happy" if t>nop-.1 else "smirk",dict(la=(2.7,.3,2.0),ra=(1.4+.2*sin(t*5),.0,1.0),ll=(1.4,1.1),rl=(1.4,1.1),iry=lambda q:sc.cy(.32,.6,q@T(0,-.1,.25)@RX(-1.2),"FFFFFF",n=16)))
        heap(sc,T(X+2.9,3.95,-3.0),1.5,40,2.2,0,.8); clerk(sc,0,T(X+2.2,.9,-5.4),"sad",dict(la=(1.35+.3*sin(t*17),.05,.4),ra=(1.35-.3*sin(t*17),.05,.4)))
        for ls,t0,t1,c in((("MAD?",),mad-.1,ski-.1,"8B45E0"),(("SKINT?",),ski-.1,nop-.08,"8B45E0"),(("NOPE!",),nop-.05,ext-.5,"16A34A")): pb_(sc,t,t0,X-2.0,9.9,.6,ls,c,5.2,2.0,t1)
        pb_(sc,t,ext-.4,X-1.0,10.2,.4,("COSTS EXTRA!",),"DC2626",7.6,2.1)
    elif t<b("j")+.4:
        heap(sc,T(X+.0,.1,1.8),3.4,80,2.3); dave(sc,T(X-.4,2.1,1.6),"happy",CHEER(t)); pb_(sc,t,ann-.1,X-.4,11.4,.4,("100% ANNOYING",),"DC2626",7.6,2.0); [ck(sc,i,T(X-3.4+6.4*i,.9,-5.4),"angry",NOD) for i in range(2)]; [fly(sc,t,ann-.1,X+q*3.1,2.5,2.6,16,7) for q in(-1,1)]
    else:
        n5=t<b("s")-.1
        if n5:
            q=E_(t,b("r")-.1,in1); mv=t<in1; x=-7+3.4*q; dave(sc,T(X+x,.12*abs(sin(t*13))*mv,1.6)@RY(pi/2 if mv else .4),"smirk",push(t) if mv else dict(la=(.5,.1,1.9),ra=(1.7+.1*sin(t*9),.1,.3))); barrow(sc,T(X+x+2.7,0,1.6)@RY(pi/2),BC[0])
            for i in range(2): ck(sc,i,T(X+.9+2.5*i,.9,-5.4),"flat" if t<in2 else "shock",NOD if t<in2 else UP)
            bub(sc,t,in1-.1,X-1.7,10.4,.2,("ANNOY ME?",),"DC2626",5.8,1.9,in2-.35); bub(sc,t,in2-.15,X-.9,10.4,.2,("I ANNOY YOU!",),"16A34A",6.8,2.0); t>thm-.1 and fly(sc,t,thm-.1,X-1,3,2,34,9)
        else:
            [barrow(sc,T(X-3.6+1.8*i,0,3.2)@RY(.12*(2-i)),BC[i],.5,i) for i in range(5) if not last or i in(0,1)]; pb_(sc,t,vir-.1,X,14.0,-3.0,("VIRGINIA, 2017",),"1E3A8A",9.4,2.4,b("t")-.12)
            dave(sc,T(X-2.4,0,1.0)@RY(.1 if not last else .5),"happy" if not last else "smirk",CHEER(t) if not last else NOD)
            heap(sc,T(X+3.7,3.95,-2.6),1.2,30,2.2,0,.8); up=t>pic+.12
            clerk(sc,1,T(X+4.2,.9,-5.4),"flat",NOD); clerk(sc,0,T(X+1.9,.9,-5.2),"happy" if up else "shock",dict(la=(.5,.1,.5),ra=(2.35,.1,1.75)) if up else dict(la=(1.3,.1,.5),ra=(1.3,.1,.5)))
            if last:
                hs=T(X+1.0,4.3,-2.6); sc.bx(1.7,.6,1.3,hs,"DC2626",.15); sc.cy(.4,.12,hs@T(0,.2,.6)@RX(1.0),"FFFFFF",n=16); hm=T(X+2.95,6.1,-4.4)@RZ(1.2) if up else hs@T(0,.65+.15*abs(sin(t*30)),0); sc.bx(1.9,.35,.45,hm,"DC2626",.15); [sc.bx(.5,.5,.5,hm@T(q*.75,-.2,0),"DC2626",.12) for q in(-1,1)]
                not up and [sc.sp(.1,.4,.1,hs@T(q*(1.3+.3*j),.7,0)@RZ(-q*.3),"FFD23F",emis=1.) for q in(-1,1) for j in range(2) if (int(t*9)+j)%2]; pb_(sc,t,nxt-.1,X+.9,11.0,-1.6,("RING RING!",),"F59E0B",6.0,1.9,pic+.05); bub(sc,t,pic+.12,X+1.2,10.6,-1.4,("HELLO?!",),"16A34A",5.4,2.0,1e9,1)
def scales(sc,t):
    X=Sc; a=.20*(1-E_(t,hea,cow_+.1))+.04*sin(t*4); sc.bx(1.0,6.0,1.0,T(X,3.0,-1),"4B5563",.08); sc.bx(4.4,.6,3,T(X,.3,-1),"4B5563",.08); bm=T(X,6.1,-1)@RZ(a); sc.bx(8.6,.4,.6,bm,"FFC928",.08,spec=1); sc.sp(.55,.55,.55,T(X,6.1,-.7),"FFC928",spec=1)
    e=bm@T(-4.0,0,0); xl,yl=e[0,3],e[1,3]; e=bm@T(4.0,0,0); xr,yr=e[0,3],e[1,3]
    [(sc.cy(1.9,.3,T(x_,y_+.1,-.6),"9AA2B2",n=26)) for x_,y_ in((xl+.5,yl),(xr-.5,yr))]; cow(sc,T(xl+.9,yl+.25,-.4)@RY(.2),.85,t); heap(sc,T(xr-.5,yr+.25,-.6),2.0,60,2.8)
    pb_(sc,t,cow_-.1,X,13.4,0,("= 1 BIG COW",),"C2410C",7.4,2.2); dave(sc,T(X,.6,1.6)@S(.8),"happy",dict(la=(.6,1.2,.6),ra=(.6,1.2,.6)))
def cars(sc,t):
    X=G; sc.bx(14,.12,11,T(X,.0,0),"3B3F4A",0); 
    for i,x in enumerate((-2.5,2.5)): g=B(t,two-.15+.16*i,.24); g>0 and car(sc,T(X+x,6*(1-min(1,g)),.8)@RY(.3-.6*i)@S(1.05),("DC2626","2B6BF3")[i]); g>0 and (sc.bx(1.4,.35,.3,T(X+x,2.55+6*(1-min(1,g)),1.6),"FFD23F",.08),[sc.sp(.45,.3,.2,T(X+x+q*.45,2.95+6*(1-min(1,g)),1.6),"FFD23F") for q in(-1,1)])
    sc.bx(3.6,2.4,2.4,T(X,1.2,-3.4),"6B7280",.08); dave(sc,T(X,2.4+hop(t,.3,10)*(t<owe),-3.4),"happy" if t<owe else "flat",CHEER(t) if t<owe else dict(la=(1.0,.9,.9),ra=(1.0,.9,.9))); m=T(X,11.0,-1.5)
    pb_(sc,t,two-.1,X,10.8,-1.5,("2 NEW CARS",),"16A34A",7.0,2.0,owe-.12); t>owe-.1 and board(sc,m@S(P(t,owe-.1)),("TAX: $3,000",),"DC2626",8.0,2.6)
def garage(sc,t):
    X=H_; room(sc,X,"6B8F71","9AA2B2",28); sc.bx(28,.3,10,T(X,0,11.8),"9AA2B2",0); [sc.bx(26,.3,.2,T(X,3+3*i,-7.0),"587A5E",.02) for i in range(5)]; sm=t>ele-.35; col=t>b("i")-.15
    if not sm:
        for i in range(5): g=B(t,buy-.35+.13*i,.22); g>0 and barrow(sc,T(X-3.6+1.8*i,5*(1-min(1,g)),1.6)@RY(.12*(2-i)),BC[i],0.)
        dave(sc,T(X,.0,-1.6),"flat",dict(la=(.5,.1,.5),ra=(1.7+.3*sin(t*12),.1,.6))); pb_(sc,t,W("h","wheelbarrows")-.1,X,10.0,-2,("5 WHEELBARROWS",),"16A34A",7.8,2.0)
    else:
        for i in range(11):
            r=0 if i<4 else 1 if i<8 else 2; c=i if i<4 else i-4 if i<8 else i-8; x=(-3.6+2.4*c,-3.2+2.2*c,-2.4+2.4*c)[r]; z=(3.2,-.6,-4.0)[r]; y=(0,1.0,2.2)[r]; r and sc.bx(2.3,y,2.0,T(X+x,y/2,z),"8A6B45",.05); hit=abs(sin(t*9+i*1.3)); pz=dict(la=(.9,.1,.3),ra=(2.7-1.5*hit,.05,.3),iry=lambda q:(sc.bx(.14,1.3,.14,q@T(0,-.5,.1),"8A5A33",.02),sc.bx(.9,.42,.42,q@T(0,-1.1,.1)@RY(pi/2),"6B7280",.05)))
            g=P(t,ele-.35+.05*i); (dave if i==1 and 0 else civ)(sc,*(((i,) )),T(X+x,y,z)@S(g),"happy" if i%3 else "angry",pz); rollp(sc,T(X+x+.3,y+.45,z+1.5)@RZ(pi/2)@RY(.3),.8)
        fly(sc,t,sma,X,2.0,3.2,44,8,1.0); [heap(sc,T(X-3+3*i,.05,5.0),1.3*B(t,sma,.4)+.02,20,.9*B(t,sma,.4)+.71) for i in range(3) if t>sma]; not col and pb_(sc,t,ele-.1,X,12.0,-2,("11 PEOPLE",) if t<sma else ("SMASH!",),"DC2626",6.8,2.0)
        t>tho-.15 and board(sc,T(X,12.0,-1.6)@S(P(t,tho-.1)),("COST: $1,000",),"DC2626",8.4,2.5)
def home(sc,t):
    X=P_; room(sc,X,"C4699A","B98A5A",28); sc.bx(28,.3,10,T(X,0,11.8),"B98A5A",0); [sc.bx(.4,18,.2,T(X-12+4*i,9,-7.0),"AD5585",.03) for i in range(7)]; stage_=0 if t<b("l")-.3 else 1 if t<b("m")-.05 else 2 if t<b("q")-.3 else 3
    hand=lambda q:(sc.bx(.5,1.1,.25,q@T(0,-.1,.25),"14161F",.08))
    ear=dict(la=(.5,.1,.5),ra=(2.3,.1,1.95),iry=hand)
    if stage_==0:
        sofa(sc,T(X-1.0,0,-1.6)@S(1.5),"2B6BF3"); dave(sc,T(X-1.0,.0,1.6)@RY(.1),"flat" if t<rin else "happy",dict(la=(.5,.1,.5),ra=(2.75,.1,.3)) if t<rin-.1 else ear); bub(sc,t,qui-.35,X-.3,10.4,.2,("1 QUICK","QUESTION?"),"2B6BF3",6.6,3.0,rin+.2); t>rin-.05 and phone(sc,T(X-.2,9.6,-.4)@S(P(t,rin+.2)),t,.9,True,("RINGING",))
    elif stage_==1:
        r2=t>ri2-.15; g=P(t,law-.1)
        if not r2:
            paper(sc,T(X+1.7,9.6,-.8)@S(g)@RZ(.04*sin(t*5)),5.4,6.0,4,2); board(sc,T(X+1.7,11.4,-.5)@S(g),("THE LAW",),"8B45E0",4.4,1.5); t>rea-.2 and board(sc,T(X+1.4,8.5,-.3)@S(P(t,rea-.15)),("REAL NUMBER",),"16A34A",6.2,1.6); dave(sc,T(X-2.4,0,1.6)@RY(.4),"smirk",dict(la=(.4,.1,.5),ra=(2.2,.1,.3)))
        else:
            dave(sc,T(X-2.0,0,1.6)@RY(.3),"happy" if t<nty-.1 else "shock",ear); t<nty-.3 and phone(sc,T(X+1.0,9.0,-.4)@S(P(t,ri2-.1)),t,.95,True,("RING!",)); clerk(sc,0,T(X+3.2,.0,-.6)@RY(-.4)@S(P(t,W("l","they")-.1)),"angry",ear) if t>W("l","they")-.15 else None; bub(sc,t,nty-.25,X+.7,10.6,.2,("NOT FOR YOU!",),"DC2626",7.2,2.2,1e9,1)
    elif stage_==2:
        for i in range(9):
            x,y=X-3.0+3.0*(i%3),14.4-3.7*(i//3); g=B(t,nin-.35+.05*i); g>.03 and phone(sc,T(x,y,-3.6)@S(min(1.05,g)),t+i,.72,t<mno-.1); n=B(t,mno-.12+.03*i,.16); n>.03 and board(sc,T(x,y,-3.1)@RZ(.15)@S(min(1.2,n)),("NO",),"DC2626",2.5,1.5)
        sc.bx(3.6,1.3,2.2,T(X,.65,2.6),"8A5A33",.08); dave(sc,T(X,1.3,2.6),"smirk" if t<mno else "angry",dict(la=(.5,.1,.5),ra=(2.75,.1,.3)) if t<mno else NOD)
    else:
        m=T(X+1.1,9.8,-1.4)@S(P(t,stl-.2)); paper(sc,m,6.0,6.6,3,1); board(sc,m@T(0,1.9,.3),("TAX BILL",),"1E3A8A",5.2,1.6); board(sc,m@T(0,-.6,.3),("$3,000",),"DC2626",5.2,2.0); dave(sc,T(X-2.4,0,1.6)@RY(.35),"flat" if t<tx2 else "smirk",dict(la=(.4,.1,.5),ra=(1.2,.0,2.1)))
        g=B(t,tx2-.05); g>.03 and (penny(sc,T(X-2.4,7.6,1.6)@RX(pi/2)@RZ(0)@S(3.0*min(1.1,g)),2),plate(sc,T(X-2.4,7.6,1.82)@S(min(1.1,g)),1.2,.9,("1¢",),CU[2],"5B2A12",.3,140))
def callc(sc,t):
    X=Cc; room(sc,X,"2F8F83","8E9AAA",26); 
    for r in range(2):
        for i in range(3):
            x=X-3.2+3.2*i; z=-4.6+4.4*r; y=1.4*(1-r); y and sc.bx(3.3,1.4,3.4,T(x,.7,z),"6B7280",.04); h=civ(sc,r*3+i,T(x,y,z),"flat" if (r+i)%2 else "happy",dict(la=(1.3+.2*sin(t*15+i),.05,.4),ra=(1.3-.2*sin(t*15+i),.05,.4))); sc.bx(1.6,.14,.3,h@T(0,.8,0),"14161F",.05); [sc.sp(.16,.28,.28,h@T(q*.72,0,0),"14161F") for q in(-1,1)]; sc.bx(.12,.12,.7,h@T(-.7,-.35,.45),"14161F",.03); sc.bx(2.6,.2,1.3,T(x,y+2.6,z+1.5),"F3F4F6",.04); sc.bx(2.5,2.6,.15,T(x,y+1.3,z+2.05),"F97316",.04)
    pb_(sc,t,cen-.3,X,10.6,-3,("CALL CENTRE",),"1E3A8A",7.6,1.9); pb_(sc,t,hun-.1,X,13.2,-3,("100s OF MILES AWAY",),"DC2626",8.8,2.0)
def judge(sc,m,kind,q): 
    h=k.person(sc,m,"14161F",kind,3,dict(la=(1.3,.1,.5),ra=(2.7-1.5*q,.1,.3),iry=lambda n:(sc.bx(.16,1.6,.16,n@T(0,-.8,.1),"8A5A33",.02),sc.cy(.32,1.0,n@T(0,-1.6,.1)@RZ(pi/2),"6B3E1F",n=14))),hair="8A8F99",legs="14161F",hat="bun"); sc.bx(.7,.9,.1,h@T(0,-1.1,.55),"FFFFFF",.05)
def court(sc,t):
    X=Ct; sc.bx(26,20,.5,T(X,10,-7.6),"7A4A5A",.05); sc.bx(26,.3,16,T(X,0,-.6),"5B3E2F",.03); [sc.bx(4.2,13,.3,T(X-10.2+5.1*i,8,-7.2),"945E70",.1) for i in range(5)]
    sc.bx(9.0,5.4,3,T(X,2.7,-5.0),"6B3E1F",.12); sc.bx(9.6,.5,3.4,T(X,5.6,-5.0),"4A2A14",.08); [sc.bx(3.4,1.4,2.4,T(X+q*3.0,.7,-.2),"4A2A14",.08) for q in(-1,1)]
    ts=(t3-.12,t3+.12,t3+.36); hit=max([E_(t,q-.1,q)-E_(t,q+.04,q+.14) for q in ts]); judge(sc,T(X,3.7,-6.0),"flat",hit); gi=t>giv-.05; nd=t>nee-.25
    dave(sc,T(X+3.0,1.4+hop(t,.3,10)*(giv<t<b("p")),-.2)@RY(-.3),"smirk" if t<giv or nd else "happy",dict(la=(.4,.1,.5),ra=(1.8+.15*sin(t*12),.1,.3)) if t<b("o") else CHEER(t) if not nd else NOD); gov(sc,T(X-3.0,1.4,-.2)@RY(.3),"smirk" if t<b("n")+1 else "flat" if not gi else "sad" if t<nee else "shock",NOD if not gi else dict(la=(1.7,.0,.2),ra=(1.7,.0,.2)))
    for i,t0 in enumerate(ts): t>t0-.1 and t<b("o")-.0 and board(sc,T(X-2.9+2.9*i,11.6,-3)@S(P(t,t0-.08)),(str(i+1),),"DC2626",2.4,2.2)
    pb_(sc,t,pho-.15,X,14.3,-3,("FOR A PHONE NUMBER",),"8B45E0",8.8,1.9,b("o"))
    if t>giv-.1 and t<nee+1.2:
        pb_(sc,t,giv-.05,X-1.4,14.2,-2.0,("THEY GIVE IN!",),"16A34A",7.6,2.0,lis-.25); q=E_(t,lis-.35,lis+.2); u=max(0,t-nee+.05); L=1.2+7.0*q; m=T(X+7*u*u+1.0*u,14.6-L/2+3*u-3*u*u,-1.2)@RZ(-1.4*u); 
        if t>lis-.4: sc.bx(5.4,L,.16,m,"FFFDF5",.04); [(sc.cy(.3,.14,m@T(-1.9,L/2-.8-.72*i,.1)@RX(pi/2),"22C55E",n=12),sc.bx(2.9,.24,.05,m@T(.2,L/2-.8-.72*i,.1),"4B5563",.01)) for i in range(10) if .8+.72*i<L-.2]
    pb_(sc,t,nee-.05,X+1.4,12.6,-.6,("DON'T NEED THEM",),"DC2626",7.2,1.9,poi-.3); pb_(sc,t,poi-.15,X+1.2,12.8,-.6,("POINT PROVED!",),"16A34A",7.6,2.1); conf(sc,t,poi-.1,X+1,0,40)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,40,L=900,road=False); clouds(sc,t,cx); sk=((-60,-30),(-15,15),(73,103),(118,146),(161,191)); city(sc,t,cx,20,n=48,x0=-150,skip=sk); trees(sc,cx,22,n=52,x0=-140,skip=sk)
    if vis(O): office(sc,t)
    if vis(Sc): scales(sc,t)
    if vis(G): cars(sc,t)
    if vis(H_): garage(sc,t)
    if vis(P_): home(sc,t)
    if vis(Cc): callc(sc,t)
    if vis(Ct): court(sc,t)
    return sc,add(e,add(shake(t,pen,.2,.3),add(shake(t,jam,.35,.45),add(shake(t,mno,.25,.3),shake(t,sma,.2,.4))))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
ONETAKE=1; SND=dict(fx=[("steps",.05),("coins",.1),("squeak",.5),("steps",.9),("coins",1.0),("pops",fiv-.1),("crash",pen-.1),("coins",pen+.05),("boom",thr),("coins",thr+.2),("whoosh",W("b","that's")-.1),("up",hea-.1),("ding",cow_),("whoosh",b("c")),("pop",two-.1),("pop",two+.08),("horn",two+.2),("boom",owe),("sad",tax),("whoosh",b("d")),("crash",ip),("coins",ip+.1),("pop",som),("squeak",som+.4),("whoosh",b("e")),("machine",mac-.35),("crash",jam),("coins",jam+.1),("sad",jam+.35),("whoosh",b("f")),("click",han),("click",han+.2),("click",han+.4),("bell",h1),("pop",h2),("pop",h3),("coins",h3+.2),("whoosh",b("g")),("pop",mad-.1),("pop",ski-.1),("ding",nop),("coins",ext-.3),("whoosh",b("h")),("pops",buy-.3),("whoosh",ele-.45),("pops",ele-.2),("crash",sma),("coins",sma+.1),("boom",ham),("crash",ham+.25),("coins",ham+.4),("boom",tho),("whoosh",ann-.7),("crash",ann-.05),("cheer",ann),("whoosh",b("j")),("pop",qui-.35),("bell",rin),("bell",rin+.45),("whoosh",goe-.1),("crowd",cen-.3),("boom",hun),("whoosh",b("l")),("flip",law),("ding",rea),("bell",ri2),("boom",nty-.1),("horn",nty),("whoosh",b("m")),("pops",nin-.3),("bell",nin),("boom",mno),("horn",mno+.05),("whoosh",b("n")),("boom",t3-.12),("boom",t3+.12),("boom",t3+.36),("pop",pho-.1),("whoosh",b("o")),("ding",giv),("cheer",giv+.05),("flip",lis-.3),("whoosh",nee),("ding",poi-.1),("cheer",poi),("whoosh",b("q")),("sad",stl),("ding",tx2),("whoosh",b("r")),("squeak",b("r")+.5),("steps",b("r")+.3),("pop",in1-.1),("pop",in2-.1),("crash",thm-.05),("coins",thm+.05),("whoosh",b("s")),("ding",vir),("bell",b("t")-.05),("bell",b("t")+.3),("pop",pic+.12),("ding",pic+.4)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
