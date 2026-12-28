import sys
from one import *
import stage
b=lambda key:st(key); END=stage.TOTAL
W=lambda a,x,n=0:w(a,x,n)
evy=W("a","every"); nev=W("a","never"); tik=W("b","ticket"); fst=W("b","first"); cal=W("c","call"); hom=W("c","home"); bak=W("d","back"); sam=W("d","same"); sit=W("p","sits"); wai=W("p","waits"); gho=W("p","goes"); d50=W("e","fifty"); d1=W("e","one"); d2=W("e","two"); los=W("f","lost"); sca=W("f","scared"); spy=W("f","spy"); pil=W("q","pilots"); cle=W("q","cleaners"); win=W("x","winter"); smm=W("x","summer"); xm=W("x","christmas"); fur=W("x","furniture")
cmp_=W("g","computer"); mov=W("g","moved"); th=W("g","three"); see=W("h","see"); psh=W("h","posh"); fre=W("i","free"); eat=W("j","eats"); mas=W("j","massive"); mv2=W("j","moves"); tom=W("j","tomorrow"); fr2=W("j","free"); nap=W("z","nap"); com=W("z","comes"); one_=W("k","one"); th3=W("k","three"); six=W("y","six"); nvr=W("r","never"); tsd=W("r","ticket"); did=W("r","did"); stp=W("l","stop"); lte=W("l","late"); can=W("m","cancels"); mon=W("m","money"); yr=W("w","year"); nth=W("w","nothing"); nws=W("n","news"); air=W("n","airline"); tnt=W("n","nothing"); whr=W("v","went")
Hm,G,D,L,F=-27.,0.,42.,80.,118.
def C(x,y,z,tx,ty,tz=-1.): return (x,y,z,tx,ty,tz)
g0=C(G-1,8.2,20.5,G-.6,8.2); hm0=C(Hm,8,20.5,Hm,7.8)
K_=[(0,)+C(G-2.6,7.4,15.,G-2.4,7.2),(evy+.5,)+C(G-1,8.2,19.5,G-.8,8.2),(nev,)+C(G,9,21.5,G+.4,9.8),(b("a")+3.15,)+C(G,9.2,21.5,G+.6,10.2),(tik,)+C(G-1.6,8.4,14.8,G-1.6,8.6),(fst+.5,)+C(G-1.6,8.4,14.0,G-1.6,8.8),(cal,)+C(G,8.6,20.8,G,8.8),(hom-.5,)+C(G-1,8.4,20.8,G-1.2,8.6),(hom+.12,)+hm0,(b("d")-.0,)+C(Hm,8,19.4,Hm,7.8),(bak+.05,)+g0,(b("d")+1.9,)+C(G-1.4,7.8,16.6,G-1.6,7.6),
(sit,)+C(G-1.8,7.4,16.4,G-1.8,7.2),(wai+.3,)+C(G-1.4,7.8,17.6,G-1.4,7.8),(gho,)+C(G-1.2,8,19.4,G-1.4,8.0),(b("e"),)+C(G-1,8.4,20.6,G-1,8.8),(d2+.4,)+C(G-1,8.4,18.4,G-1,8.8),(los,)+C(G-1.2,8.2,17.,G-1.4,8.6),(spy+.4,)+C(G-1.4,8.0,15.2,G-1.6,8.4),(pil,)+C(G-.6,8.6,23.4,G-.6,8.6),(cle+.5,)+C(G-.1,8.6,22.8,G-.1,8.6),(win,)+C(G-1,8.6,20.4,G-1,8.8),(xm+.3,)+C(G-1,8.4,19.0,G-1,8.6),(fur,)+C(G-1.8,7.2,14.4,G-1.8,6.8),(b("g")-.25,)+C(G-1.8,7.2,13.8,G-1.8,6.8),
(b("g")+.4,)+C(D,8.4,20.6,D,8.4),(cmp_+.4,)+C(D,9,18.6,D,9.8),(th,)+C(D,9.2,17.4,D,10.4),(b("h")-.3,)+C(D,9.2,16.4,D,10.4),(b("h")+.3,)+C(L-26,8.4,19.5,L-26,8.4),(see,)+C(L-25,8.4,18.8,L-25,8.6),(psh-.1,)+C(L-14.5,8.4,20.6,L-14.,8.8),(b("i")-.1,)+C(L-13.8,8.4,18.8,L-13.4,8.8),(b("i")+.6,)+C(L-1,8.6,21.4,L,8.8),(fre,)+C(L,8.8,20.4,L,9.4),(eat,)+C(L-2.,7.8,17.4,L-2.4,7.8),(mas+.4,)+C(L-1.8,7.8,16.0,L-2.2,7.8),(mv2+.1,)+C(L+.4,9,16.4,L+.4,10.2),(fr2+.2,)+C(L+.4,9,17.4,L+.4,10.0),(b("z")-.2,)+C(L+.2,8.8,18.6,L+.2,9.6),
(b("z")+.75,)+C(L+24,8,20.4,L+24,7.8),(nap+.45,)+C(L+24,8,18.4,L+24,7.8),(com+.55,)+C(L-1.4,8.4,20.6,L-1.2,8.6),(b("k"),)+C(L-.4,8.8,20.6,L,9.2),(th3+.6,)+C(L,9.2,23.4,L,9.8),(b("y")+.2,)+C(L,9.4,23.,L,10.2),(six+.6,)+C(L,9.4,21.0,L,10.4),(nvr,)+C(L-1.6,8.4,18.6,L-1.6,9.2),(did+.3,)+C(L-1.6,8.2,17.4,L-1.6,9.0),(b("l")+.6,)+C(L+1,8.4,22.4,L+1,8.4),(stp+.2,)+C(L+1,8.4,20.6,L+1,8.4),(can,)+C(L,8.2,18.,L-.2,8.6),(mon,)+C(L-.4,8.8,20.4,L-.4,9.2),(b("w"),)+C(L-.4,8.8,20.6,L-.4,9.6),(nth+.7,)+C(L-.4,8.8,18.6,L-.4,9.8),(b("n")-.2,)+C(L-.4,8.8,18.4,L-.4,9.8),
(b("n")+.55,)+C(F+30,8.8,21.6,F+30,9.6),(air,)+C(F+30,8.6,21.,F+30,9.2),(tnt+.2,)+C(F+31.8,7.8,16.6,F+32.4,7.6),(b("v")-.35,)+C(F+31.8,7.8,16.,F+32.4,7.6),(b("v")+.45,)+C(F+62,8.4,21,F+62,8.4),(whr,)+C(F+62,8,18.4,F+61.6,7.8),(END,)+C(F+61.6,7.8,16.,F+61.2,7.4)]
CAM=path(K_)
FN=F+30; FE=F+62
def plate(sc,m,w_,h_,ls,bg="FFFFFF",fg="14161F",e=.6,px=80): sc.panel(w_,h_,m,k.label(ls,int(w_*px),int(h_*px),bg,fg),e)
def tkt(sc,m,s=1.,ls=("FIRST CLASS",)):
    m=m@S(s); sc.bx(5.4,2.5,.16,m,"FFC928",.12,spec=1.3,emis=.12); sc.bx(1.2,2.52,.18,m@T(2.1,0,0),"E5383B",.08); plate(sc,m@T(-.55,.3,.1),3.9,1.2,ls,"FFC928","14161F",.7); plate(sc,m@T(-.55,-.75,.1),3.4,.5,("DAVE",),"FFC928","8A5A00",.7); [sc.bx(.12,.2,.2,m@T(1.45,-1.05+.3*i,.02),"FFFFFF",.02) for i in range(8)]
def aero(sc,m,s=1.):
    m=m@S(s); sc.cy(1.5,10,m@RZ(pi/2),"FFFFFF",n=26,spec=.8); sc.sp(1.6,1.5,1.5,m@T(5,0,0),"FFFFFF"); sc.sp(2.2,1.3,1.3,m@T(-5,.2,0),"FFFFFF"); sc.bx(.9,.5,1.8,m@T(5.5,.5,0),"14161F",.15); sc.bx(10,.35,.1,m@T(0,-.35,1.46),"E5383B",.02); [sc.bx(.42,.5,.1,m@T(-3.6+.95*i,.3,1.45),"7DD3FC",.1) for i in range(9)]; sc.bx(2.2,.3,9,m@T(-.4,-.4,1.0)@RY(-.25),"D1D5DB",.05); sc.bx(1.7,3.0,.35,m@T(-5.6,2.0,0)@RZ(.35),"E5383B",.08); [sc.cy(.62,1.5,m@T(.2,-1.2,z)@RZ(pi/2),"9AA2B2",n=16) for z in(3.0,)]
def seatrow(sc,m,n=3,c="2B6BF3"): sc.bx(2.5*n+.3,.3,.4,m@T(0,1.1,-.3),"6B7280",.05); [ (sc.bx(2.1,.5,1.9,m@T((i-(n-1)/2)*2.5,1.5,0),c,.15),sc.bx(2.1,2.4,.45,m@T((i-(n-1)/2)*2.5,2.7,-.85)@RX(-.1),c,.15)) for i in range(n)]; [sc.bx(.25,1.1,1.2,m@T(q,.55,-.2),"6B7280",.04) for q in(-2.5,2.5)]
SITP=dict(la=(.8,.0,.4),ra=(.8,.0,.4),ll=(1.5,.0),rl=(1.5,.0))
def pilot(sc,m,kind="flat",pose=None): h=k.person(sc,m,"FFFFFF",kind,1,pose,hat="police",legs="111827"); q=h@T(0,-.66,0); sc.bx(.24,1.1,.08,q@T(0,-.65,.54),"14161F",.02); return h
def gateh(sc,t):
    X=G; sc.bx(26,.3,16,T(X,0,-1),"D9E2EC",.03); [sc.bx(.12,.04,16,T(X-12+3*i,.17,-1),"BFCBD8",0) for i in range(9)]
    # window wall
    [sc.bx(.5,16,.5,T(X-12+6*i,8,-8),"94A3B8",.05) for i in range(5)]; sc.bx(26,1.0,.7,T(X,16,-8),"94A3B8",.05); sc.bx(26,2.2,.6,T(X,1.1,-8),"CBD5E1",.05); sc.bx(26,.3,.5,T(X,9.6,-8),"94A3B8",.03)
    fl=0
    # planes outside
    for t0,dur in((nev-.45,1.7),(cal-.0,1.9),(d1-.3,1.6)):
        q=(t-t0)/dur
        if 0<q<1.25: aero(sc,T(X-13+30*q*(1+.25*q),6.+9*max(0,q-.25)**1.3,-16)@RZ(.38*min(1,max(0,(q-.2)*3))),1.05)
    if not any(0<(t-t0)/d_<1.6 for t0,d_ in((nev-.45,1.7),(cal,1.9),(d1-.3,1.6))): aero(sc,T(X+3,5.6,-17),1.05)
    if not(t>b("e")-.1): board(sc,T(X+.6,13.4,-6.6)@S(1+.05*sin(t*14)*(cal<t<b("d"))),("NOW BOARDING!",) if cal-.05<t<b("d")-.1 else ("GATE 12",),"16A34A" if cal-.05<t<b("d")-.1 else "14161F",9.6,2.4)
    seatrow(sc,T(X-1.8,.1,-1.4)); 
    # season dressing
    s1=win-.1<t<smm-.12; s2=smm-.12<=t<xm-.12; s3=xm-.12<=t<b("g")+.3
    if s1: [sc.sp(.2,.2,.2,T(X-9+18*H(i),15-((t*4+15*H(i+3))%15),-3+7*H(i+5)),"FFFFFF",emis=.3) for i in range(60)]
    if s2: sc.sp(2.0,2.0,.6,T(X+2.4,13.0,-7),"FFD23F",emis=1.6); palm(sc,X+3.4,-2.8,6.4); sc.cy(3.4,.9,T(X-1.8,9.4,-.6),"E5383B",.05,n=8); sc.cy(.13,5.4,T(X-1.8,6.6,-2.6),"FFFFFF",n=8)
    if s3:
        [sc.bx(5.0-1.35*i,2.2,5.0-1.35*i,T(X+3.2,2.2+1.9*i,-2.8)@RY(.4*i),("15803D","16A34A","22C55E")[i],.35) for i in range(3)]; sc.sp(.6,.6,.6,T(X+3.2,8.0,-2.8),"FFD23F",emis=1.6); [sc.sp(.27,.27,.27,T(X+3.2+(2.4-.55*(i//4))*math.cos(i*1.57+i//4),2.3+1.5*(i//4),-2.2+(2.4-.55*(i//4))*abs(sin(i*1.57+i//4))),CC[i%5],emis=.9) for i in range(12)]
    # dave
    sitd=(b("p")-.02+.35<t<gho-.1) or b("e")-.1<t<b("g")+.4
    gone=E_(t,hom-.65,hom-.1) if t<bak-.5 else 1-E_(t,bak-.45,bak+.15) if t<b("p") else E_(t,gho,gho+.6) if t<b("e")-.1 else 0
    if t<evy+.5 and t<b("b"): q=E_(t,.0,evy+.35); x=X-7+3.6*q; mv=q<.98
    else: x=X-3.4; mv=0<gone<1
    x-=11*gone; wv=nev-.2<t<b("b"); kd="happy" if t<b("e") else "flat"
    if s1: kd="shock"
    if s2 or s3 or fur<t: kd="happy"
    if sitd: dx,dy,dz=(X-1.8,.35,-1.1)
    else: dx,dy,dz=(x,.3*abs(sin(t*13))*mv,2.2)
    ps=SITP if sitd else run(t*14) if mv and t>.5 else walk(t*11) if mv else dict(la=(.4,.1,.5),ra=(2.75,.3,.3+.4*sin(t*12))) if wv else dict(la=(.4,.1,.5),ra=(1.9,.1,.5))
    if b("f")-.1<t<b("q")-.1 and los-.2<t<sca-.15: ps=dict(SITP,la=(2.6,.3,1.3),ra=(2.6,-.3,1.3))
    if sca-.15<=t<spy-.2: ps=dict(SITP,la=(2.4,.0,1.6),ra=(2.4,.0,1.6)); kd="shock"; dx+=.08*sin(t*50)
    face_ry=.25 if not mv else (1.4 if (t<b("b") or bak-.6<t<b("p")) else -1.4)
    dave(sc,T(dx,dy,dz)@RY(face_ry if not sitd else .0),kd,ps)
    if fur-.15<t<b("g")+.3:   # turns into furniture: cushion, lamp, price tag
        g=min(1.05,B(t,fur-.1)); sc.cy(1.3*g,1.3*g,T(dx,dy+7.0,dz),"F9A8D4",.6,n=20); sc.bx(1.8*g,1.0*g,.1,T(dx+2.0,dy+5.5,dz+1.0)@RZ(-.12),"FFFFFF",.02); plate(sc,T(dx+2.0,dy+5.5,dz+1.08)@RZ(-.12)@S(max(.05,g)),1.6,.8,("£49",),"FFFFFF","DC2626",.6)
    if s1: g=min(1.05,B(t,win-.05)); sc.bx(1.7*g,.5*g,1.4*g,T(dx,dy+4.05,dz),"E5383B",.12); sc.bx(.5,1.4,.3,T(dx+.5,dy+3.4,dz+.75),"E5383B",.08)
    if s2: g=min(1.05,B(t,smm-.05)); [sc.bx(.6*g,.36*g,.12,T(dx+q,dy+4.95,dz+.72),"14161F",.05) for q in(-.36,.36)]; sc.bx(.3,.1,.1,T(dx,dy+5.0,dz+.72),"14161F",.02)
    if s3 and t<fur-.1: g=min(1.05,B(t,xm-.05)); sc.cy(.85*g,1.6*g,T(dx,dy+6.3,dz),"DC2626",.12,n=16); sc.cy(.95*g,.35,T(dx,dy+5.6,dz),"FFFFFF",n=18); sc.sp(.28,.28,.28,T(dx,dy+7.2,dz),"FFFFFF")
    # tickets
    if tik-.35<t<b("c")+.3: g=min(1.06,B(t,tik-.3)); tkt(sc,T(X-1.6,10.2+.14*sin(t*5),2.0)@RY(.25*sin(t*3))@S(g),1.15,("A TICKET",) if t<fst-.05 else ("FIRST CLASS",)); puff(sc,t,fst,(X-1.6,10,2.6),14,["FFD23F","FFFFFF"],6)
    # other passengers boarding right
    if b("c")-.4<t<b("d")-.2:
        for i in range(4): xx=X-5+3*i+5.5*(t-cal); xx<X+12 and civ(sc,i+1,T(xx,.25*abs(sin(t*12+i)),4.2)@RY(1.3),"happy",walk(t*12+i)); 
    elif t<b("b")-.2:
        for i in range(2): xx=X+1+3.4*i+4.5*max(0,t-nev); xx<X+12 and civ(sc,i+3,T(xx,.25*abs(sin(t*12+i))*(t>nev),.6)@RY(1.3),"happy",walk(t*12+i) if t>nev else None)
    if sam-.15<t<b("p")+.1: drop(sc,t,sam-.1,X+.7,9.8,0.,("SAME","EVERYTHING"),"8B45E0",4.9,2.8)
    if wai-.1<t<gho: m=T(X+1.0,9.0,-.4); sc.cy(1.7,.3,m@RX(pi/2),"FFFFFF",n=30); sc.cy(1.9,.2,m@RX(pi/2),"14161F",n=30); sc.bx(.2,1.3,.12,m@T(0,0,.22)@RZ(-t*9)@T(0,.6,0),"14161F",.02); sc.bx(.24,.9,.12,m@T(0,0,.22)@RZ(-t*1.2)@T(0,.4,0),"DC2626",.02)
    # day counter
    if b("e")-.15<t<b("f")-.1:
        n_="50" if t<d1-.05 else "100" if t<d2-.05 else "200"; t0=d50 if t<d1-.05 else d1 if t<d2-.05 else d2; s_=1+.3*max(0,1-(t-t0)/.18)*(t>t0-.05); board(sc,T(X-1,12.8,-3.4)@S(min(1.2,s_)*min(1,B(t,b("e")-.12))),("DAY "+n_,),{"50":"F59E0B","100":"F97316","200":"DC2626"}[n_],9.0,3.6)
    if b("f")-.1<=t<b("q")-.1:
        for t0,t1,ls in((los,sca-.15,("LOST?",)),(sca-.15,spy-.2,("SCARED?",)),(spy-.2,b("q")-.1,("A SPY?!",))):
            if t0-.1<=t<t1: bubble(sc,T(X-1.6,11.2,-.4)@S(max(.02,min(1.08,B(t,t0-.08)))),ls,"FFFFFF",{"L":"2B6BF3","S":"F97316","A":"DC2626"}[ls[0][0]],6.4,2.6)
        if t>spy-.2: g=min(1.05,B(t,spy-.18)); sc.cy(1.35*g,.16,T(dx,dy+5.75,dz),"3B3F4A",n=20); sc.cy(.78*g,.8*g,T(dx,dy+6.15,dz),"3B3F4A",.85,n=20); [sc.bx(.62*g,.4*g,.12,T(dx+q,dy+4.95,dz+.72),"14161F",.05) for q in(-.36,.36)]; sc.bx(3.0,2.2,.1,T(dx,dy+3.0,dz+1.6)@RX(-.2),"F3F4F6",.03); [sc.bx(2.4,.12,.05,T(dx,dy+3.6-.35*i,dz+1.72+.0*i),"9AA2B2",.01) for i in range(4)]
    if b("q")-.1<=t<b("x")-.1:
        g=min(1.03,B(t,pil-.2)); g>.02 and (pilot(sc,T(X+1.9,0,1.6)@RY(-.3)@S(g),"flat",dict(la=(1.3,.3,1.6),ra=(1.3,-.3,1.6))),pilot(sc,T(X-5.2,0,1.6)@RY(.4)@S(g),"shock",dict(la=(1.3,.3,1.6),ra=(1.3,-.3,1.6))))
        g=min(1.03,B(t,cle-.2)); 
        if g>.02: civ(sc,2,T(X+4.7,0,1.2)@RY(-.4)@S(g),"flat",dict(la=(1.3,.2,.6),ra=(1.3,-.2,.6))); sc.bx(.18,5.4,.18,T(X+3.6,2.7,2.4)@RZ(.15+.2*sin(t*8)),"8A5A33",.03); sc.bx(1.6,.5,.6,T(X+3.8+.4*sin(t*8),.3,2.5),"FFFFFF",.15)
        [plate(sc,T(X+q,10.4+.2*sin(t*6+q),1.0),1.6,1.9,("?",),"FFFFFF","DC2626",.6) if 0 else board(sc,T(X+q,9.6+.2*sin(t*6+q),1.0)@S(max(.02,min(1,B(t,t0)))),("?",),"8B45E0",1.9,2.0) for q,t0 in((1.9,pil),(-5.2,pil+.1),(4.6,cle)) if t>t0]
def homeh(sc,t,X,bed=False):
    sc.bx(18,17,.5,T(X,8.5,-7.4),"C7D6E8" if not bed else "3B4A7A",.05); sc.bx(18,.3,14,T(X,0,-.6),"C08A4E",.03)
    if not bed:
        sc.bx(4.4,8.6,.3,T(X-3.6,4.3,-7.0),"8A5A33",.08); sc.sp(.25,.25,.25,T(X-2.2,4.2,-6.7),"FFC928"); board(sc,T(X+3.4,12.4,-6.8),("HOME",),"16A34A",5.6,2.2); sofa(sc,T(X+3,0,-3)@S(1.4),"8B45E0")
        q=E_(t,hom-.2,hom+.4); dave(sc,T(X+4-6.4*q,.25*abs(sin(t*13))*(q<1),1.8)@RY(-1.2+1.4*q),"happy",run(t*14) if 0<q<1 else dict(la=(.4,.1,.5),ra=(2.7,.2,.3+.4*sin(t*11))))
    else:
        sc.sp(1.4,1.4,.3,T(X+4.6,13.6,-6.8),"FFF3C4",emis=1.4); [sc.sp(.13,.13,.1,T(X-7+14*H(i),9.5+6*H(i+4),-6.9),"FFFFFF",emis=1.5) for i in range(16)]
        sc.bx(10,1.6,5.2,T(X,1.5,.6),"8A5A33",.1); sc.bx(9.6,.9,4.9,T(X,2.6,.6),"FFFFFF",.3); sc.bx(.6,5.2,5.4,T(X-5.0,2.8,.6),"6B3E1F",.12); sc.bx(2.2,.8,3.6,T(X-3.6,3.3,.6),"E0F2FE",.35)
        h=T(X-3.2,4.4,.6); dave(sc,T(X+1.6,3.6,.6)@RZ(pi/2+.02*sin(t*4)),"flat",dict(la=(.1,.1,.1),ra=(.1,.1,.1))); sc.bx(6.2,1.5+.18*sin(t*4),5.0,T(X+1.6,3.9,.7),"2B6BF3",.45)
        [plate(sc,T(X-2.2+1.5*q*3,7+4.6*q,1.5),1.6*(.5+q),1.6*(.5+q),("Z",),"3B4A7A","FFFFFF",.8) for i in range(3) for q in[(t*.8+i/3)%1]] if 0 else [board(sc,T(X-2.4+3.6*q,6.8+4.8*q,1.6)@S(.45+.6*q),("Z",),"8B45E0",1.8,1.8) for i in range(3) for q in[(t*.8+i/3)%1]]
def deskh(sc,t):
    X=D; sc.bx(20,18,.5,T(X,9,-7.4),"E8EEF7",.05); sc.bx(20,.3,15,T(X,0,-.6),"9AA2B2",.03)
    sc.bx(10.4,7.6,.8,T(X,10.8,-5.4),"14161F",.25); sc.bx(9.8,7.0,.1,T(X,10.8,-4.96),"1E3A8A",.05,emis=.2); sc.bx(9,3.2,2.4,T(X,1.6,-1.0),"2B6BF3",.1); sc.bx(9.6,.35,2.9,T(X,3.3,-1.0),"FFFFFF",.06)
    plate(sc,T(X,13.4,-4.85),8.6,1.2,("PASSENGER: DAVE",),"1E3A8A","FFFFFF",.8); 
    n=int(300*E_(t,mov-.1,th+.75)); t>mov-.15 and plate(sc,T(X,11.6,-4.85),8.6,1.2,("FLIGHT MOVED",),"1E3A8A","FFD23F",.8); t>mov-.15 and plate(sc,T(X,9.3,-4.85),8.4,2.6,("%d TIMES"%n,) if n<300 else ("300 TIMES!",),"DC2626" if n>150 else "F97316","FFFFFF",.8)
    sh=t>mov+.3; pilot(sc,T(X-3.0,.0,1.0)@RY(.5),"shock" if sh else "flat",UP if t>th else dict(la=(.5,.1,.5),ra=(1.9,.1,.5))); k.person(sc,T(X+3.,.3,-2.6)@RY(-.2),"E5383B","shock" if sh else "flat",2,dict(la=(1.3+.3*sin(t*22),.1,.5),ra=(1.3-.3*sin(t*22),-.1,.5)) if not t>th else UP,hat="bun",hair="3A2418")
FOOD=[("lob",-6.),("pizza",-3.3),("cake",-.6),("chick",2.1),("don",4.6),("ice",6.8)]
def food(sc,nm,m,s=1.):
    m=m@S(s)
    if nm=="pizza": sc.cy(1.2,.2,m@T(0,.1,0),"D9954A",n=22); sc.cy(1.02,.24,m@T(0,.13,0),"F2B632",n=22); [sc.cy(.2,.28,m@T(.6*math.cos(a),.14,.6*sin(a)),"B3261E",n=10) for a in(0,1.3,2.6,3.9,5.1)]
    elif nm=="cake": sc.cy(1.05,.9,m@T(0,.45,0),"FFF3D6",n=22); sc.cy(1.1,.3,m@T(0,.95,0),"F472B6",n=22); [sc.sp(.17,.17,.17,m@T(.75*math.cos(i),1.2,.75*sin(i)),"DC2626") for i in range(6)]
    elif nm=="chick": sc.sp(1.05,.75,.8,m@T(0,.7,0),"C97B34",spec=.9); [(sc.cy(.2,.8,m@T(q*.9,.6,.4)@RZ(q*1.0),"C97B34",n=10),sc.sp(.2,.2,.2,m@T(q*1.3,.85,.4),"FFF7E0")) for q in(-1,1)]; sc.cy(1.3,.12,m@T(0,.06,0),"FFFFFF",n=24)
    elif nm=="don": [ (sc.cy(.62,.36,m@T(0,.2+.38*i,0),"D9954A",n=20),sc.cy(.58,.14,m@T(0,.38+.38*i,0),("F472B6","7DD3FC","FFD23F")[i%3],n=20)) for i in range(4)]
    elif nm=="ice": sc.cy(.6,1.1,m@T(0,.55,0),"BFE8FF",1.5,n=18); [sc.sp(.45,.45,.45,m@T(.3*math.cos(i*2.1),1.35+.35*(i>2),.3*sin(i*2.1)),("F9A8D4","FFF3D6","8A5A33")[i%3]) for i in range(4)]
    else: sc.sp(1.1,.42,.55,m@T(0,.5,0),"DC2626"); [sc.sp(.5,.3,.34,m@T(1.1,.5,q*.75),"DC2626") for q in(-1,1)]; sc.bx(.9,.14,.9,m@T(-1.2,.5,0)@RY(.78),"DC2626",.04); sc.cy(1.5,.1,m@T(0,.05,0),"FFFFFF",n=24)
def hallh(sc,t):   # posh door
    X=L-14; sc.bx(13,17,.6,T(X,8.5,-7.2),"3B1E5B",.05); sc.bx(30,.3,15,T(X-6,.02,-.6),"D9E2EC",.03); sc.bx(5,.12,12,T(X,.22,0),"DC2626",.05)
    sc.bx(6.8,10.2,.5,T(X,5.1,-6.8),"FFC928",.08,spec=1.3); op=E_(t,psh+.1,b("i")-.05); [sc.bx(2.9*(1-.75*op),9.4,.4,T(X+q*(1.5+1.3*op),4.8,-6.4),"6B3E1F",.06) for q in(-1,1)]; op>.02 and sc.bx(5.4*op,9.2,.1,T(X,4.8,-6.52),"FFF3C4",.02,emis=1.2); board(sc,T(X,13.2,-6.6),("VIP LOUNGE",),"14161F",10.4,2.8,"FFD23F")
    for q in(-1,1): [sc.cy(.2,3.2,T(X+q*3.4,1.6,z),"FFC928",n=12,spec=1.4) for z in(-1,3)]; sc.bx(.25,.35,4,T(X+q*3.4,2.7,1),"DC2626",.1)
    q=E_(t,b("h")+.3,psh+.5); x=X-12+8.6*q+3.4*E_(t,psh+.4,b("i")); wh=t<see
    dave(sc,T(x if t>=see else X-12+.0,.25*abs(sin(t*11))*(see<t),2.0-3.*op)@RY(1.2 if t>see else .3),"happy" if t>see else "smirk",walk(t*11) if t>see else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)))
    if t<see+.1: board(sc,T(X-12,12.0,-1.)@S(max(.02,min(1.06,B(t,b("h")+.1)))),("WHY?!",),"8B45E0",7.6,3.4)
    else: tkt(sc,T(x+.4,9.2,2.4),.62)
    g=k.person(sc,T(X+5.0,0,1.0)@RY(-.7),"14161F","happy" if t>psh else "flat",2,dict(la=(.4,.1,.3),ra=(1.5+.5*(t>psh-.2),.1,.2)),hair="111111")
def loungeh(sc,t):
    X=L; sc.bx(17,18,.6,T(X+.6,9,-7.4),"5B2A86",.05); sc.bx(17,.3,15,T(X+.6,.03,-.6),"7C2D4A",.03); [sc.bx(.4,18,.3,T(X-7.4+4*i,9,-7.0),"FFC928",.03,spec=1.2) for i in range(5)]
    chd=not(b("k")-.1<t<b("l")+.1 or t>b("w")-.1); chd and sc.cy(.1,3,T(X,17,-3),"FFC928",n=8); [sc.sp(.32,.42,.32,T(X+2.1*math.cos(i*.785),15.2+.3*(i%2),-3+1.2*sin(i*.785)),"FFF3C4",emis=1.8) for i in range(8) if chd]; chd and sc.cy(2.2,.2,T(X,15.6,-3),"FFC928",n=24,spec=1.3)
    big=E_(t,th3-.1,th3+.8) if t>b("k")-.1 else 0; back2=t>com-.3
    sc.bx(15.4,3.2,2.6,T(X+.4,1.6,-4.2),"FFFFFF",.12); sc.bx(15.8,.3,3.,T(X+.4,3.3,-4.2),"FFC928",.05,spec=1.2)
    at=eat-.1<t<b("z")
    for i,(nm,x) in enumerate(FOOD):
        q=min(1,max(0,(t-eat-.12*i)/.3)) if at and t<mv2 and i in(1,2,3,4) else 0
        if 0<q<1: food(sc,nm,T(X+x+(-3.4-x)*q,3.5+3.4*sin(pi*q)+1.4*q,-4.2+5*q)@RZ(5*q),.95*(1-.6*q))
        elif q==0 and not(at and t<mv2+.3 and i in(1,2,3,4) and t>eat+.1*i+.3): food(sc,nm,T(X+x,3.45,-4.2),.95)
    if i1t(t): drop(sc,t,fre-.15,X,12.4,-3.4,("ALL FREE!",),"16A34A",9.6,3.2); conf(sc,t,fre,X,-1,40)
    # huge dinner tower
    if big>0 and t<b("l")+.2:
        n=int(66*big)
        for i in range(n): r=0; j=i; wd=12
        for i in range(n):
            j=i; r=0; wd=11
            while j>=wd: j-=wd; r+=1; wd=max(1,wd-2)
            food(sc,FOOD[(i*5+r)%6][0],T(X+(j-(wd-1)/2)*1.55,3.6+1.55*r+5*max(0,1-(66*big-i)/3),-2.6+.4*sin(i*3)),.8)
    fat=E_(t,eat+.3,mas+.6)*(1-E_(t,b("z")-.2,b("z")+.4)) if t<com-.4 else 0
    mv=com-.1<t<com+.5; pan=b("l")-.1<t
    dvx=X-3.2 if not mv else X-3.2-7*(1-E_(t,com-.1,com+.45))
    if t>b("k")-.1 and t<b("l"): dvx=X-4.6
    kd="happy"; ps=CHEER(t) if (fre-.1<t<b("j")-.1 or th3<t<b("y")+.4 or t>mon-.1 and t<b("n")) else dict(la=(1.9+.6*sin(t*22),.1,.6),ra=(1.9-.6*sin(t*22),-.1,.6)) if eat-.1<t<mas+.3 else run(t*14) if mv else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if b("r")-.1<t<b("l")+.4 else dict(la=(.5,.1,.5),ra=(1.9,.1,.5))
    dm=T(dvx,.3*abs(sin(t*10))*(mv or t>mon and t<b("n")),2.0 if t<b("k") else 2.6)@RY(1.2 if mv else .3); dave(sc,dm,kd,ps)
    if fat>.05: sc.sp(1.05*fat+.1,1.0*fat+.1,.95*fat+.1,dm@T(0,2.95,.55),"F07A1A")
    if mv2-.3<t<b("z")-.0:
        q=E_(t,tom-.2,tom+.1); tkt(sc,T(X+.6,11.0+.12*sin(t*5),.6)@RX(6.28*q)@S(max(.02,min(1.05,B(t,mv2-.25)))),1.25,("TODAY",) if q<.5 else ("TOMORROW",)); t>fr2-.2 and drop(sc,t,fr2-.15,X+2.6,8.0,1.2,("FREE!",),"16A34A",4.6,2.0,wob=.2)
    if b("k")-.1<t<b("r")-.1:
        if t<th3-.1: tkt(sc,T(X+.6,11.4,.2)@S(max(.02,min(1.05,B(t,one_-.05)))),1.2,("1 TICKET",))
        elif t<b("y")+.1: board(sc,T(X,16.4,-1.6)@S(max(.02,min(1.06,B(t,th3-.05)))),("%d DINNERS"%int(300*big),),"F97316",10.6,2.8)
        else: board(sc,T(X,16.4,-1.6)@S(1+.12*max(0,1-abs(t-six-.1)/.2)),("£20 x 300",) if t<six-.1 else ("£6,000!",),"16A34A",9.4,2.8)
    if b("r")-.1<=t<b("l")-.05:
        drop(sc,t,nvr-.1,X-1.2,13.8,-.6,("RULES BROKEN: 0",) if t<tsd-.2 else ("CHANGE IT ANY TIME",),"16A34A" if t<tsd-.2 else "2B6BF3",9.4,2.4)
    if pan and t<b("n")+.4:
        q=E_(t,b("l")+.1,stp+.1); x=X+13-9.6*q; lost=t>mon-.15
        bs=k.person(sc,T(x,.35*abs(sin(t*13))*(q<1),1.8)@RY(-.9 if q<1 else -.45),"DC2626","angry" if not t>can else "shock",0,run(t*14) if 0<q<1 else dict(la=(.4,.1,.5),ra=(1.75+.15*sin(t*18),.1,.2)) if t<can else UP,hair="E5E7EB",legs="7F1D1D",hat="police"); [guard(sc,T(x+2.4+1.9*i,.3*abs(sin(t*13+i))*(q<1),.6-.6*i)@RY(-.8),"angry" if t<can else "shock") for i in range(2)]
        stp-.15<t<can-.35 and bubble(sc,T(X+1.7,11.4,1.0)@S(max(.02,min(1.08,B(t,stp-.1)))),("STOP!",) if t<lte-.25 else ("TOO LATE!",),"FFFFFF" if t<lte-.25 else "FFFFFF","DC2626",5.8,2.4)
        if can-.3<t<mon-.1: 
            q2=E_(t,can,can+.3); tkt(sc,T(X-.6,10.6,1.8)@S(max(.02,min(1.05,B(t,can-.25)))),1.15); q2>.01 and board(sc,T(X-.6,10.6,2.3)@RZ(.16)@S(1.7-.7*min(1,q2)),("CANCELLED",),"DC2626",6.0,1.7)
        if t>mon-.15:
            q3=E_(t,mon-.1,mon+.5); cash(sc,X-.2,3.4,q3,0,.7); t<b("w")-.05 and drop(sc,t,mon-.05,X-.4,12.6,-1.4,("FULL REFUND!",),"16A34A",10.,2.8); [bundle(sc,T(X-6+12*H(i),15-((t*9+15*H(i+2))%15),1+3*H(i+4))@RZ(t*4+i)@S(.9)) for i in range(12) if t<b("w")]
            if t>b("w")-.05: drop(sc,t,yr-.1,X-.4,14.8,-1.4,("A YEAR OF FOOD:",),"F97316",9.6,2.2); t>nth-.2 and board(sc,T(X-.4,11.4,-1.2)@S(max(.02,min(1.1,B(t,nth-.15)))),("£0",),"16A34A",6.8,3.6)
        conf(sc,t,mon,X,-1,40); conf(sc,t,nth,X,0,40)
i1t=lambda t:b("i")-.1<t<eat-.2
def newsh(sc,t):
    X=FN; sc.bx(24,.3,13,T(X,.02,-1),"C9CDD4",.03); sc.bx(13.4,8.2,.8,T(X,12.2,-6),"14161F",.3); sc.bx(12.6,7.4,.1,T(X,12.2,-5.56),"FFF7E0",.05,emis=.15); sc.bx(12.6,1.8,.14,T(X,15.0,-5.5),"DC2626",.05); plate(sc,T(X,15.0,-5.4),9.4,1.4,("IN THE NEWS",),"DC2626","FFFFFF",.7); plate(sc,T(X,12.4,-5.42),10.6,2.,("300 FREE DINNERS",),"FFF7E0","14161F",.7); plate(sc,T(X,10.1,-5.42),6,1.6,("CHINA, 2014",),"FFF7E0","2B6BF3",.7); [sc.cy(.4,8,T(X+q,4,-6),"3B3F4A",n=12) for q in(-4,4)]
    sh=t>tnt-.3; k.person(sc,T(X+2.6,.0,2.0)@RY(-.1),"DC2626","flat",0,dict(la=(1.3,.35,1.5),ra=(1.3,-.35,1.5)) if sh else dict(la=(.4,.1,.5),ra=(1.9+.2*sin(t*10),.1,.5)),hair="E5E7EB",legs="7F1D1D",hat="police"); sc.cy(.15,3.4,T(X+2.6,1.7,3.4),"9AA2B2",n=8); sc.sp(.35,.42,.35,T(X+2.6,3.6,3.4),"14161F")
    t>air-.1 and bubble(sc,T(X+3.0,8.4,2.6)@S(max(.02,min(1.06,B(t,air-.05)))),("ERM...",) if t<tnt-.2 else ("NOTHING WE","CAN DO"),"FFFFFF","DC2626",5.6,2.0 if t<tnt-.2 else 2.8)
    dave(sc,T(X-3.6,.4*abs(sin(t*9)),2.2)@RY(.2),"happy",CHEER(t)); [civ(sc,i,T(X-8+3.2*i,.5*abs(sin(t*10+i)),-1.2),"happy",CHEER(t+i)) for i in range(6)]
def endh(sc,t):
    X=FE; sc.bx(26,.3,14,T(X,0,-1),"D9E2EC",.03); [sc.bx(.5,16,.5,T(X-12+6*i,8,-8),"94A3B8",.05) for i in range(5)]; sc.bx(26,1.0,.7,T(X,16,-8),"94A3B8",.05); sc.bx(26,2.2,.6,T(X,1.1,-8),"CBD5E1",.05); board(sc,T(X,13.2,-6.8),("PLACES VISITED: 0",),"14161F",10.4,2.4,"FFD23F"); seatrow(sc,T(X-.6,.1,-1.0))
    q=(t-b("v")-.2)/2.0; q>0 and aero(sc,T(X-14+30*q,5+7*q*q,-16)@RZ(.3*min(1,q*2)),1.05)
    dm=T(X-.6,.35,-.7); dave(sc,dm,"happy",dict(la=(.8,0,.4),ra=(2.6,.2,.4+.4*sin(t*11)),ll=(1.5,0),rl=(1.5,0))); sc.sp(.85,.8,.8,dm@T(0,2.95,.55),"F07A1A")
    g=min(1,B(t,b("v")+.3)); sc.bx(2.0,2.2,1.0,T(X+4.2,1.3,1.6),"E5383B",.2); sc.bx(.9,.5,.2,T(X+4.2,2.6,1.6),"14161F",.1); food(sc,"don",T(X+4.2,2.45,1.7),.8); food(sc,"cake",T(X-5.0,.2,2.0),1.0); food(sc,"chick",T(X-5.0,1.4,2.0),.8)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,60,L=760,road=False); clouds(sc,t,cx); sk=((G-15,G+17),(Hm-13,Hm+13),(D-13,D+13),(L-34,L+34),(FN-14,FN+14),(FE-15,FE+15)); city(sc,t,cx,20,n=40,x0=-90,skip=sk); trees(sc,cx,20,n=44,x0=-90,skip=sk)
    if vis(Hm): homeh(sc,t,Hm)
    if vis(G,14): gateh(sc,t)
    if vis(D): deskh(sc,t)
    if vis(L-18,12): hallh(sc,t)
    if vis(L): loungeh(sc,t)
    if vis(L+24): homeh(sc,t,L+24,True)
    if vis(FN): newsh(sc,t)
    if vis(FE,14): endh(sc,t)
    return sc,add(e,add(shake(t,spy-.15,.2,.25),add(shake(t,th+.75,.3,.4),add(shake(t,can+.25,.3,.35),shake(t,nth,.3,.35))))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],0,0),radius=20)
ONETAKE=1; SND=dict(fx=[("steps",.1),("whoosh",nev-.1),("up",nev+.2),("pop",tik-.25),("ding",fst),("coins",fst+.05),("ding",cal),("whoosh",cal+.4),("steps",hom-.35),("whoosh",b("d")),("pop",sam-.1),("pop",sit+.1),("click",wai),("click",wai+.25),("steps",gho),("boom",d50-.05),("boom",d1-.05),("boom",d2-.05),("pop",los-.05),("sad",sca),("boom",spy-.15),("pop",pil),("pop",cle),("whoosh",win-.05),("ding",smm),("ding",xm),("coins",xm+.05),("pop",fur-.05),("whoosh",b("g")-.1),("machine",cmp_-.3),("up",mov),("crash",th+.6),("boom",th+.75),("whoosh",b("h")-.1),("pop",b("h")+.15),("steps",see+.1),("ding",psh),("whoosh",b("i")),("cheer",fre-.05),("ding",fre)]+[("pop",eat+.12*i+.25) for i in range(1,5)]+[("boom",mas+.3),("flip",tom-.1),("ding",fr2),("whoosh",b("z")),("sad",nap),("steps",com-.1),("pop",one_),("pops",th3),("pops",th3+.4),("boom",th3+.8),("ding",b("y")+.2),("coins",six),("ding",nvr),("pop",tsd-.15),("steps",b("l")+.1),("horn",stp),("sad",lte),("boom",can+.2),("coins",mon-.05),("cheer",mon),("coins",mon+.5),("pop",yr-.1),("boom",nth-.1),("cheer",nth),("whoosh",b("n")-.05),("ding",nws),("pop",air),("sad",tnt),("whoosh",b("v")-.2),("up",b("v")+.5),("ding",whr)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
