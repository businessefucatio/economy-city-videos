import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Q1,Q2,Q3,Be,F,P_,G,J,Cm,H_,Tk,Ai,Kb,V,En=[62.*i for i in range(16)]
rid=W("a","rid"); own=W("a","own"); hol=W("a","holiday"); run_=W("b","run"); spy=W("b2","spy"); mar=W("b3","married"); nop=W("c","nope"); n19=W("c","nineteen"); bea=W("c","beach"); frm=W("d","form"); tha=W("d","that's"); old=W("d","old"); gon=W("d","gone"); nam=W("e","name"); sig=W("e","signature"); pas=W("e","passport"); hat_=W("g","hate"); no_=W("g","no"); fin=W("g","fine"); ear=W("h","earth"); wro=W("h","wrong")
els=W("i","else"); pla=W("i","plane"); lkd=W("i","looked"); fak=W("j","fake"); jok=W("j","joke"); act=W("k","actor"); sup=W("k","superhero"); tik=W("l","ticket"); isn=W("l","isn't"); ask=W("m","asks"); fix=W("m","fix"); yes=W("n","yes"); two=W("n","two"); prs=W("o","press"); bks=W("o","backspace"); bud=W("p","budge")
fi2=W("q","fine"); cha=W("q","change"); me_=W("q","me"); who=W("r","whole"); fre=W("r","free"); np_=W("s","passport"); hun=W("s","hundred"); chp=W("t","cheaper"); dif=W("t","different"); fx2=W("t2","fix"); sav=W("u","saved"); sev=W("u","seventeen"); rl_=W("v","real"); eng=W("v","england"); day=W("w","day"); lit=W("w","little"); fr2=W("w","free"); car=W("x","careful"); mig=W("y","might"); pp2=W("y","passport")
CAM=autocam([(0,A,18.5,5.6,1.2,1.2),(own,A,20.5,6.0,1.2),(W("a","because")-.2,A,20,5.8),(hol-.35,A,18,5.6),(b("b")-.38,Q1,20,5.6),(b("b2")-.38,Q2,17,5.6),(b("b3")-.38,Q3,19,5.8),(b("c")-.35,Be,22,5.8),(n19-.2,Be,18.5,5.0),(W("c","lie")-.3,Be,16.5,3.8,1.6),
(b("d")-.3,F,20,6.0),(tha-.2,F,17,5.4),(b("e")-.3,P_,20,6.4),(pas-.7,P_,18,6.6),(b("g")-.3,G,21,6.2),(no_-.2,G,18,5.6),(b("h")-.3,J,21,6.0),(ear-.1,J,18.5,5.6),(b("i")-.3,Cm,20,6.0),(lkd-.4,Cm,17,6.4),(b("j")-.3,Cm,17,7.2,.6),(b("k")-.3,H_,22,7.0),(sup-.4,H_,19,7.2,.4),
(b("l")-.3,Tk,21,6.4),(isn-.4,Tk,18,5.8),(b("m")-.3,Ai,21,6.0),(b("n")-.2,Ai,18.5,6.0),(b("o")-.3,Kb,22,5.6,2.4),(prs-.1,Kb,18.5,5.0,2.0),(b("p")-.3,Ai,18,5.8),(b("q")-.3,A,20,5.8),(cha-.1,A,18.5,5.6),(me_-.3,A,16.5,5.4),
(b("r")-.3,V,20,6.0),(fre-.3,V,18,5.8),(b("s")-.3,V,20.5,6.2),(b("t")-.3,V+26,21,6.0),(dif-.3,V+26,19,5.6),(b("t2")-.2,V+26,21.5,6.4),(b("u")-.3,V+26,18.5,6.0),(b("v")-.3,En,25,7.2),(eng-.2,En,21.5,6.6),(b("w")-.3,Ai,20,6.0),(lit-.2,Ai,18,5.8),(b("x")-.3,Cm,18.5,6.6),(b("y")-.3,P_,19,6.4),(pp2-.35,P_-.2,17.5,6.7,.6)],END)
def rod(sc,m,p,q,r=.15,c="DC2626"): p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); sc.cy(r/2,L,m@T(*((p+q)/2))@RY(math.atan2(d[0],d[2]))@RX(math.acos(max(-1,min(1,d[1]/L)))),c,n=8)
def hs(sc,x,z,i,h=7): c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
def fill(sc,cx,t):
    for (a,_,wa),(c,wc,_) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c+wc
        if hi-lo<3 or cx<lo-18 or cx>hi+18: continue
        L=hi-lo; n=max(1,round(L/7.5)); [hs(sc,lo+L*(i+.5)/n,-9,i+int(lo),7.5) for i in range(n)]; [stage.tree(sc,lo+L*i/n,-4,1.0,i) for i in range(1,n)]
def tcam(sc,m,t): [rod(sc,m@RY(a),(0,3.2,0),(0,0,1.3),.16,"14161F") for a in(.5,2.6,4.7)]; sc.bx(1.0,1.2,1.7,m@T(0,3.8,0),"33404F",.12); sc.cy(.45,.8,m@T(0,3.8,1.1)@RX(pi/2),"14161F",n=18); sc.cy(.34,.84,m@T(0,3.8,1.12)@RX(pi/2),"7AB8E8",n=18,spec=2); sc.sp(.2,.2,.2,m@T(0,4.6,.5),"FF2D2D",emis=2.5*(int(t*4)%2)+.2)

BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
def D(sc,m,kind="smirk",pose=None,tag="DAVE",c="F07A1A"): h=k.person(sc,m,c,kind,0,pose,hat="cap",hair="5B2A12"); q=h@T(0,-.66,0); tag and sc.panel(1.6,.6,q@T(0,-.75,.515),k.label((tag,),320,120,"FFFFFF","14161F"),.3); return h
def block(sc,m,ch,c=.42,h=.5,col="DC2626",dp=.8):
    for r,row in enumerate(stage.GL[ch]):
        for g in __import__("re").finditer("1+",row): a,e=g.span(); sc.bx((e-a)*c+.02,h+.02,dp,m@T(((a+e)/2-2.5)*c,(6.5-r)*h,0),col,0,emis=.12)
def word(sc,X,y,z,s_,col="DC2626",c=.36,h=.46,fall=None,t=0):
    n=len(s_); st_=c*5+.42
    for i,ch in enumerate(s_):
        a=0 if fall is None else min(pi/2*.96,max(0,(t-fall[i])*3.6)**1.7); block(sc,T(X+(i-(n-1)/2)*st_,y+.35*min(1,a)-(0 if fall is None else 1.5*a),z+(0 if fall is None else 1.9*a))@RX(a),ch,c,h,col)
def face_(sc,m,s=1.,kind="flat",cap="F07A1A"): m=m@S(s); sc.bx(1.3,1.3,.5,m,k.SK[0],.14); sc.panel(1.06,1.12,m@T(0,0,.26),k.face(kind,k.SK[0])); sc.bx(1.4,.42,.6,m@T(0,.62,0),cap,.12); sc.bx(1.2,.1,.4,m@T(0,.46,.35),cap,.04)
def ticket(sc,m,s=1.,nm="NOT HIM",c="DC2626"):
    m=m@S(s); sc.bx(8.0,3.6,.16,m,"FFFFFF",.1); sc.bx(8.0,.8,.18,m@T(0,1.4,.01),"2563EB",.08); plate(sc,m@T(-.9,1.4,.11),5.2,.6,("PLANE TICKET",),"2563EB","FFFFFF",.4); [sc.bx(.08,.28,.18,m@T(2.2,1.5-.5*i,.01),"9AA2B2",0) for i in range(7)]; plate(sc,m@T(-.9,-.1,.1),5.6,1.5,(nm,),"FFFFFF",c,.4); [sc.bx(.08+.07*(i%3),1.6,.03,m@T(2.6+.21*i,-.2,.1),"14161F",0) for i in range(6)]; [sc.bx(1.8,.12,.03,m@T(-2.6+2.6*i,-1.35,.1),"9AA2B2",0) for i in range(2)]
def passp(sc,m,s=1.,op=0.,nm="NEW NAME",kind="smirk"):
    m=m@S(s); sc.bx(4.4,6.0,.3,m,"7F1D2D" if op<.5 else "F8F1DC",.12)
    if op<.5: sc.cy(1.0,.1,m@T(0,.3,.18)@RX(pi/2),GOLD,n=24,spec=1.2); sc.cy(.7,.12,m@T(0,.3,.18)@RX(pi/2),"7F1D2D",n=24); star(sc,m@T(0,.3,.26),.5,GOLD); plate(sc,m@T(0,2.1,.17),3.8,.8,("PASSPORT",),"7F1D2D","FFD23F",.4)
    else: sc.bx(4.4,.7,.32,m@T(0,2.6,0),"7F1D2D",.08); plate(sc,m@T(0,2.6,.17),3.8,.55,("PASSPORT",),"7F1D2D","FFD23F",.4); sc.bx(2.3,2.3,.05,m@T(0,1.0,.15),"BFDBFE",.03); face_(sc,m@T(0,.9,.35),1.15,kind); plate(sc,m@T(0,-1.15,.17),4.0,1.2,(nm,),"F8F1DC","DC2626",.4,130); [sc.bx(3.6,.13,.04,m@T(0,-2.1-.35*i,.16),"B8A98A",0) for i in range(2)]
def wA(sc,t):
    X=A
    if t<b("b")+.3:
        room(sc,X,"1D4ED8","33415E",30,24); fl=[rid-.35,rid+.15,own-.0,own+.45]; sc.bx(9.4,2.7,1.6,T(X,1.35,-3.4),"9AA6C4",.08); sc.bx(9.8,.3,1.9,T(X,2.75,-3.4),"FFFFFF",.05); word(sc,X,2.9,-3.4,"DAVE","FFD23F",.36,.62,fl,t); i=min(3,sum(t>f-.18 for f in fl)); xx=X-3.4+2.22*min(3,(t-.1)*2.5 if t<fl[3] else 3); s_=abs(sin(t*6.6)); j=t>fl[3]+.35
        D(sc,T(min(xx,X+2.6) if not j else X-1.2,0,.2 if not j else 1.8)@RY(pi*.82 if not j else 0),"angry" if not j else "happy",dict(la=(1.2+1.6*s_,-.1,.2),ra=(1.2+1.6*s_,-.1,.2),iry=lambda q:(sc.cy(.13,2.6,q@T(-.2,-.2,.6)@RX(1.4),"8A5A33",n=8),sc.bx(1.0,1.0,1.6,q@T(-.2,-.1,1.9),"6B7280",.12))) if not j else CHEER(t),tag="DAVE" if not j else "???")
        [puff(sc,t,f+.42,(X+(n-1.5)*2.22,.8,.2),12,"FFFFFF",6,.6,.35) for n,f in enumerate(fl)]; pb_(sc,t,own-.1,X,9.8,-3,("BYE, NAME!",),"DC2626",7.4,1.9,W("a","because")-.1); 
        if t>hol-.3: g=P(t,hol-.25); pb_(sc,t,hol-.2,X,9.8,-3,("HOLIDAY!",),"16A34A",7.0,1.9); sc.sp(1.0*g,1.0*g,1.0*g,T(X+2.2,1.3+1.2*abs(sin(t*6)),2.2),"EC4899"); [sc.bx(.42,2.12*g+.05,.42,T(X+2.2,1.3+1.2*abs(sin(t*6)),2.2)@RZ(i*pi/3),CC[i],.2) for i in range(3)]
    else:
        room(sc,X,"6D28D9","4B3A66",30,24); m_=t>me_-.15; D(sc,T(X-(0 if m_ else 1.6),.4*abs(sin(t*9))*m_,.8),"flat" if t<fi2 else "smirk" if not m_ else "happy",dict(la=(.5,.1,.5),ra=(2.2,-.3,1.7)) if not m_ else dict(la=(1.6,-.5,1.5),ra=(1.6,-.5,1.5)),tag="DAVE" if not m_ else "???")
        if t<me_-.15: ticket(sc,T(X+1.9,7.8,-2)@RZ(.06*sin(t*4))@S(P(t,b("q")-.1)),.62,"WRONG NAME"); q=P(t,cha-.05) if t>cha-.1 else 0; q and [sc.bx(5.6*q,.4,.15,T(X+1.9,7.8,-1.5)@RZ(a),"DC2626",.04) for a in(.42,-.42)]
        pb_(sc,t,me_-.15,X,9.0,-2,("CHANGE ME!",),"16A34A",7.4,2.0); puff(sc,t,me_,(X,3,2),20,CC,8)
def q1(sc,t):
    X=Q1; sc.bx(40,30,.5,T(X,12,-12),"1E1B4B",0); sc.bx(40,.3,24,T(X,-.1,0),"33415E",0); [hs(sc,X-11+7.4*i,-9,i,6) for i in range(4)]; D(sc,T(X+1.6+.5*sin(t*3),.35*abs(sin(t*13)),1.6)@RY(1.1),"shock",run(t*14)); k.person(sc,T(X-2.6+.4*sin(t*3),.35*abs(sin(t*13+1)),.2)@RY(1.1),"2563A8","angry",3,run(t*14+1),hat="police",legs="16244F"); pb_(sc,t,run_-.25,X,10.4,-2,("ON THE RUN?",),"2563EB",7.6,1.8); [sc.sp(.45,.45,.45,T(X+q*3.6,8.4,-2),c,emis=2.4*((int(t*8)+(q>0))%2)+.2) for q,c in((-1,"2B6BF3"),(1,"EF2B2B"))]
def q2(sc,t):
    X=Q2; sc.bx(40,30,.5,T(X,12,-8),"111827",0); sc.bx(40,.3,24,T(X,-.1,0),"1F2937",0); [sc.bx(13,.09,.09,T(X,2.2+1.9*i,-1.8+.2*i)@RZ((-.32,.25,-.2,.3)[i]),"FF2D2D",0,emis=2.2) for i in range(4)]; h=k.person(sc,T(X+.4*sin(t*4),0,.9)@RY(.3),"14161F","smirk",0,dict(la=(1.8,-.5,1.9),ra=(1.8,-.4,2.0)),hair="5B2A12",legs="14161F"); sc.cy(1.2,.1,h@T(0,.64,0),"374151",n=20); sc.cy(.7,.7,h@T(0,.98,0),"374151",.85,n=20); [sc.bx(.52,.36,.1,h@T(q*.31,.18,.7),"0B0B10",.06) for q in(-1,1)]; sc.bx(.3,.08,.08,h@T(0,.2,.7),"0B0B10",.02); pb_(sc,t,spy-.25,X,9.4,-1,("A SPY?",),"8B45E0",6.0,1.8)
def q3(sc,t):
    X=Q3; room(sc,X,"DB2777","F2C6D8",30,22); [sc.sp(.75,.75,.75,T(X+3.6*math.cos(a),4.6+4.2*sin(a),-2.6),("FFFFFF","F9A8D4","FDE68A")[i%3]) for i,a in enumerate(np.linspace(0,pi,13))]; [sc.cy(.3,4.6,T(X+q*3.6,2.3,-2.6),"FFFFFF",n=12) for q in(-1,1)]; D(sc,T(X-1.5,0,.6)@RY(.2),"shock",UP,c="14161F",tag=None); h=k.person(sc,T(X+1.6,0,.6)@RY(-.2),"FFFFFF","happy",3,dict(la=(1.3,-.3,1.),ra=(1.3,-.3,1.)),hat="bun",hair="7C2D12",legs="FFFFFF"); sc.cy(1.5,2.4,T(X+1.6,1.2,.6),"FFFFFF",.55,n=22); [sc.sp(.3,.3,.3,T(X+1.35+.25*i,3.4+.1*(i%2),1.9),CC[i],spec=.2) for i in range(3)]; conf(sc,t,b("b3")-.5,X,0,30); pb_(sc,t,mar-.25,X,11.0,-2,("MARRIED?",),"C2410C",6.8,1.8)
def wBe(sc,t):
    X=Be; sc.bx(62,.3,30,T(X,-.05,4),"F2D79A",0,spec=0); sc.bx(62,.3,40,T(X,-.02,-31),"1E88C8",0,spec=.8); [sc.bx(5,.08,.3,T(X-20+8*i+.8*sin(t*1.5+i),.18,-12-1.6*(i%3)),"FFFFFF",0,emis=.3) for i in range(6)]; palm(sc,X+4.4,-5,8); palm(sc,X-6.2,-7,7); sc.sp(3,3,.4,T(X-6,19,-50)@S(1.5),"FFE08A",emis=1.6)
    l=t>W("c","lie")-.35; sc.bx(5.4,.35,2.0,T(X+.2,1.0,.6),"FFFFFF",.08); sc.bx(5.2,.2,1.8,T(X+.2,1.22,.6),"2B6BF3",.06); [sc.bx(.25,1.0,.25,T(X+.2+a,.5,.6+c),"FFFFFF",.03) for a in(-2.3,2.3) for c in(-.7,.7)]; sc.cy(.12,7.0,T(X+3.0,3.5,-1.0),"FFFFFF",n=8); [sc.bx(2.7,.16,1.7,T(X+3.0,7.0,-1.0)@RY(a)@RZ(-.3)@T(1.4,0,0),"DC2626" if i%2 else "FFFFFF",.04) for i,a in enumerate(np.arange(0,2*pi,pi/4))]
    if l: D(sc,T(X+1.9,1.75,.6)@RY(-.0)@RZ(pi/2*.93),"happy",dict(la=(.2,.25,.2),ra=(2.9,.2,1.0)))
    else: D(sc,T(X-1.4,0,2.8),"smirk" if t<n19-.2 else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<n19-.2 else CHEER(t))
    pb_(sc,t,nop-.1,X,10.6,-1,("NOPE.",),"DC2626",6.0,2.0,n19-.15); pb_(sc,t,n19-.1,X,9.3,-1,("HE'S 19",),"1E3A8A",6.0,1.8,W("c","lie")-.3); pb_(sc,t,bea-.2,X,7.6,-1.4,("BEACH.",),"16A34A",5.0,1.6)
def wF(sc,t):
    X=F; room(sc,X,"0F766E","6B4A2F",28,22); g=t>gon-.12; m=T(X+1.2,7.6,-2.6)@RZ(-.03); sc.bx(6.6,7.8,.2,m,"FFFDF5",.04); plate(sc,m@T(0,3.1,.12),5.8,1.0,("CHANGE MY NAME",),"FFFDF5","14161F",.4)
    for i,(a,c) in enumerate((("OLD: DAVE","6B7280"),("NEW: ???","16A34A"))): t>frm-.35+.45*i and plate(sc,m@T(0,1.4-1.7*i,.12)@S(P(t,frm-.3+.45*i)),5.6,1.2,(a,),"E8ECF4",c,.4)
    if t>tha-.1: q=1+1.2*max(0,1-(t-tha+.1)/.16); mm=m@T(.6,-2.4,.2)@RZ(.2)@S(q); sc.bx(4.2,1.5,.08,mm,"DC2626",.1); plate(sc,mm@T(0,0,.05),3.9,1.2,("DONE!",),"FFFDF5","DC2626",.4)
    if not g: a=E_(t,old-.1,gon); D(sc,T(X-2.6,.9*a,1.2)@S(1-.0*a)@RY(6*a*a),"flat" if t<old else "shock",dict(la=(.5,.1,.8),ra=(1.7+.25*sin(t*16),.1,.4),iry=lambda q:sc.cy(.09,1.4,q@RX(.8),"2563EB",n=8)) if t<old else UP)
    else: puff(sc,t,gon-.1,(X-2.6,3,1.4),30,["FFFFFF","CBD5E1"],7,.9,.6); sc.bx(1.5,.45,1.5,T(X-2.6,.25,1.2),"F07A1A",.14); sc.bx(1.3,.1,.6,T(X-2.6,.12,2.1),"F07A1A",.04)
    pb_(sc,t,gon-.05,X-1.3,3.9,1.6,("GONE!",),"8B45E0",4.6,1.5)
def wP(sc,t):
    X=P_; e_=t<b("g")+.3; room(sc,X,"C2410C" if e_ else "1D4ED8","5B3A1E",28,22)
    if e_:
        if t<sig-.3: m=T(X+.2,8.6,-2)@S(P(t,nam-.3)); sc.bx(7.6,3.2,.25,m,"FFFFFF",.12); sc.bx(7.6,1.0,.27,m@T(0,1.1,0),"DC2626",.1); plate(sc,m@T(0,1.1,.15),6.6,.8,("HELLO, I AM",),"DC2626","FFFFFF",.4); plate(sc,m@T(0,-.5,.14),6.8,1.6,("SOMEBODY ELSE",),"FFFFFF","14161F",.4)
        elif t<pas-.5:
            m=T(X+.2,8.6,-2); sc.bx(8.0,3.6,.2,m,"FFFDF5",.05); sc.bx(6.6,.06,.05,m@T(0,-.9,.12),"9AA2B2",0); n=int(44*E_(t,sig-.25,pas-.65)); pts=[(-2.8+.128*i,.1+(.9*sin(i*.62)*(1-.4*sin(i*.2)))) for i in range(n+1)]; [sc.sp(.13,.13,.06,m@T(x,y,.14),"1D4ED8") for x,y in pts]; sc.cy(.13,2.2,m@T(pts[-1][0]+.5,pts[-1][1]+.9,.6)@RZ(-.5),"14161F",n=10)
        else: passp(sc,T(X+1.2,7.7,-1.4)@RY(.25*sin(t*3))@S(P(t,pas-.4)),.95,0); [star(sc,T(X+1.2+3.4*math.cos(a+t),7.7+3.6*sin(a+t),-1),.32) for a in np.arange(0,2*pi,pi/3)]
        D(sc,T(X-2.2,0,1.6)@RY(.2),"happy",dict(la=(.5,.1,1.),ra=(2.2+.15*sin(t*8),.1,.2)),tag="???")
    else:
        o=1. if t>mig-.3 else 0.; passp(sc,T(X+1.0,7.6,-1.4)@RY(.12*sin(t*3) if o else .3*sin(t*3)),1.0,o,"BIG PANTS","shock"); D(sc,T(X-2.1,0,1.4)@RY(.3),"smirk" if not o else "shock",dict(la=(.5,.1,1.),ra=(2.1,.1,.3)) if not o else UP,tag="???"); puff(sc,t,mig-.3,(X+1,7.6,0),18,["FFFFFF","FFD23F"],8)
def wG(sc,t):
    X=G; [hs(sc,X-15+7.5*i,-9,i+2,7.5) for i in range(5)]; sc.bx(50,.1,9,T(X,.05,1.6),"B9BEC9",0); f=t>no_-.15; m=T(X,8.6 if not f else 8.9,-2.4); word(sc,X,6.0,-3.0,"DAVE","2563EB",.3,.4)
    D(sc,T(X,0,1.2),"angry" if not f else "smirk",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not f else dict(la=(.9,1.,1.),ra=(.9,1.,1.)) if t<fin-.2 else dict(la=(.4,.1,.5),ra=(1.9,.1,.6),iry=lambda q:0)); [civ(sc,i+2,T(X+q*3.3,0,.2)@RY(-q*.5),"flat",dict(la=(.5,.1,.5),ra=(2.2,-.3,1.7))) for i,q in enumerate((-1,1))]
    pb_(sc,t,hat_-.15,X,11.0,-2,("HATED IT?",),"8B45E0",7.0,1.8,no_-.12); pb_(sc,t,no_-.1,X,11.0,-2,("NO.",),"DC2626",5.4,1.9,fin-.15); pb_(sc,t,fin-.1,X,11.0,-2,("IT WAS FINE",),"16A34A",7.4,1.8)
def wJ(sc,t):
    X=J; sc.bx(34,24,.5,T(X,11,-7),"57606F",0); sc.bx(34,.3,20,T(X,0,0),"3B4252",0); [sc.bx(3.0,1.3,.1,T(X-13+3.3*i+(j%2)*1.6,1+1.6*j,-6.7),"667080",.04) for i in range(9) for j in range(9)]; word(sc,X,5.3+.12*abs(sin(t*6)),-2.0,"DAVE","FFD23F",.33,.46); sc.bx(9.6,.4,2.4,T(X,5.05,-2.2),"8A93A3",.05); [sc.cy(.17,9,T(X-4.8+1.2*i,4.5,.4),"14161F",n=10,spec=1.2) for i in range(9)]; [sc.bx(10.2,.4,.4,T(X,y,.4),"14161F",.05) for y in(.5,5.9,9)]
    D(sc,T(X-2.4,0,2.6)@RY(.4),"sad",dict(la=(1.5,.1,.3),ra=(1.5,.0,.3)),tag="???"); k.person(sc,T(X+2.6,0,2.6)@RY(-.3),"2563A8","flat",3,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)),hat="police",legs="16244F"); pb_(sc,t,ear-.2,X,10.7,.6,("WHAT DID I DO?",),"DC2626",7.6,1.6)
def wCm(sc,t):
    X=Cm; x_=t>b("x")-.5; room(sc,X,"7C3AED" if not x_ else "BE185D","6B4A2F",28,22); m=T(X+.0,8.4,-2.6); j=t>b("j")-.12; sc.bx(8.6,5.6,.4,m,"14161F",.15); sc.bx(8.0,5.0,.1,m@T(0,0,.2),"E8EEF8",.03,emis=.2); sc.bx(8.0,.8,.12,m@T(0,2.1,.2),"2563EB",.03)
    if not j:
        plate(sc,m@T(0,2.1,.3),6,.6,("BOOK A PLANE" if t<lkd-.3 else "WHAT'S HIS NAME?",),"2563EB","FFFFFF",.4)
        if t<lkd-.3: plane(sc,m@T(-3+6*((t-b("i")+.4)/2.4),-.3+.3*sin(t*4),.9),.42)
        else: face_(sc,m@T(-2.3,-.3,.5),1.5,"smirk"); plate(sc,m@T(1.4,.3,.3),4.4,1.1,("NAME:",),"E8EEF8","14161F",.3); plate(sc,m@T(1.4,-.9,.3),4.4,1.1,("?" * (1+int(t*6)%5),),"FFFFFF","DC2626",.3)
        civ(sc,5,T(X+.0,0,1.4)@RY(pi*.9 if 0 else .3),"flat",dict(la=(1.2+.1*sin(t*21),.0,.5),ra=(1.2+.1*sin(t*21+2),.0,.5)))
    else:
        nm="MR SUPERHERO" if not x_ else ("BIG PANTS" if t>car-.2 else "...")
        plate(sc,m@T(0,2.1,.3),6,.6,("HIS PROFILE" if not x_ else "PICK A NAME",),"2563EB","FFFFFF",.4); face_(sc,m@T(0,.55,.5),1.25,"happy"); plate(sc,m@T(0,-1.5,.3)@S(P(t,fak-.2) if not x_ else 1),7.0,1.3,(nm,),"FFFFFF","DC2626",.4)
        D(sc,T(X-(1.6 if x_ else 1.4),0,1.8)@RY(.2),"happy" if not x_ else "smirk",dict(la=(.8,.6,1.4),ra=(.8+.25*sin(t*16),.6,1.4)) if not x_ else dict(la=(1.2+.1*sin(t*21),.0,.5),ra=(1.2+.1*sin(t*21+2),.0,.5)),tag="DAVE" if not x_ else "???"); pb_(sc,t,fak-.2,X,12.3,-2.2,("FAKE NAME",),"C2410C",6.4,1.4,jok-.15); pb_(sc,t,jok-.12,X,12.3,-2.2,("JUST A JOKE",),"16A34A",6.8,1.4,b("k")+.3)
def wH(sc,t):
    X=H_; room(sc,X,"312E81","1E1B4B",32,26); [tcam(sc,T(X+q*4.6,0,4.6)@RY(pi-q*.5),t) for q in(-1,1)]; f=t>sup-.25; m=T(X,8.0,-3.4); sc.bx(9.0,7.6,.5,m,"5B3A1E",.3); sc.bx(8.2,6.8,.1,m@T(0,0,.25),"38BDF8",.1,emis=.25); [sc.bx(1.6,2.2+2.4*H(i),.3,m@T(-3.2+1.6*i,-3.3+(2.2+2.4*H(i))/2,.4),BR[i%5],.03) for i in range(5)]
    u=.35*sin(t*3); a=m@T(-1.6+1.0*E_(t,sup-.4,sup+.5),.4+u,1.2); h=k.person(sc,a@RZ(-1.05 if f else 0)@S(.72)@T(0,-3.0,0),"16A34A","smirk",0,dict(la=(.2,.1,.1),ra=(2.95,.05,.05),ll=(.1,.1),rl=(-.2,.3)) if f else dict(la=(.5,.7,1.6),ra=(.5,.7,1.6)),hair="14161F",legs="F5B700"); q=h@T(0,-.66,0); sc.bx(1.9,3.4,.12,q@T(0,-1.7,-.75)@RX(.25+.12*sin(t*9)),"DC2626",.05); star(sc,q@T(0,-.95,.55),.5); sc.bx(1.36,.36,.2,h@T(0,.2,.6),"DC2626",.05); [sc.sp(.12,.15,.08,h@T(z*.3,.2,.72),"FFFFFF") for z in(-1,1)]
    f and [sc.bx(1.8,.07,.05,m@T(-3.2+1.2*H(i),-1.4+3.6*H(i+3),.9+.1*i),"FFFFFF",0,emis=.6) for i in range(5)]; pb_(sc,t,act-.15,X,13.2,-3,("A TELLY ACTOR",),"1E3A8A",7.8,1.7,sup-.2); pb_(sc,t,sup-.15,X,13.2,-3,("SUPERHERO!",),"DC2626",7.4,1.8)
def wT(sc,t):
    X=Tk; room(sc,X,"0891B2","6B4A2F",28,22); v=t>isn-.25; ticket(sc,T(X,9.2,-2)@RZ(.03*sin(t*4))@S(P(t,b("l")-.2)),.98,"MR SUPERHERO"); D(sc,T(X-1.5,0,1.4)@RY(.1),"flat" if not v else "sad",dict(la=(.9,1.,1.),ra=(.9,1.,1.)))
    if v: pb_(sc,t,isn-.15,X,6.3,-.2,("NOT HIM!",),"DC2626",5.6,1.5)
    h=k.person(sc,T(X+2.2,0,.6)@RY(-.2),"16A34A","happy",0,dict(la=(.5,.7,1.6),ra=(.5,.7,1.6)),hair="14161F",legs="F5B700"); q=h@T(0,-.66,0); star(sc,q@T(0,-.95,.55),.5); sc.bx(2.2,3.2,.12,q@T(0,-1.6,-.65)@RX(.12+.08*sin(t*7)),"DC2626",.05); sc.bx(1.36,.36,.2,h@T(0,.2,.6),"DC2626",.05); [sc.sp(.12,.15,.08,h@T(z*.3,.2,.72),"FFFFFF") for z in(-1,1)]
def wAi(sc,t):
    X=Ai; room(sc,X,"0369A1","64748B",30,24); w_=t>b("w")-.5; p=b("p")-.4<t<b("q")+.3; n=t>b("n")-.1 and not w_ and not p; sc.bx(4.6,3.0,2.0,T(X+2.4,1.5,.2),"F5B700",.1); sc.bx(5.0,.3,2.4,T(X+2.4,3.1,.2),"FFFFFF",.05); plate(sc,T(X+2.4,.72,1.23),4.0,.95,("AIRLINE",),"F5B700","14161F",.4); plane(sc,T(X-3.4+1.2*sin(t*.7),13.4,-5),.55)
    k.person(sc,T(X+2.4,1.2,-1.8)@RY(-.25),"1E3A8A","happy" if not p else "flat",1,dict(la=(.9,.1,1.),ra=(.9+.3*sin(t*7),.1,1.)) if not p else dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)),hat="bun",hair="7C2D12"); D(sc,T(X-2.4,0,1.2)@RY(.6 if not n else .3),"happy" if t<two-.1 or w_ else "shock" if n else "sad",dict(la=(1.5,-.4,.8),ra=(1.5,-.4,.8)) if t<yes-.1 else CHEER(t) if t<two-.1 else UP if n else dict(la=(1.5,-.4,.8),ra=(1.5,-.4,.8)) if p else dict(la=(.5,.1,.8),ra=(2.2,.1,.4)),tag="DAVE" if not w_ else "???")
    bub(sc,t,fix-.3,X-.6,9.0,-.6,("PLEASE?",),"2563EB",5.4,1.8,yes-.15); pb_(sc,t,yes-.1,X,10.0,-3,("YES!",),"16A34A",5.6,1.9,two-.15); 
    if n: pb_(sc,t,two-.1,X,10.2,-3,("£220",),"DC2626",7.4,3.0)
    if p: pb_(sc,t,b("p")+.05,X,10.0,-3,("NO CHANGE",),"14161F",7.4,1.9)
    if w_: clock(sc,T(X-1.8,9.6,-3),t,(t-b("w"))*.45,1.9); pb_(sc,t,day-.15,X+2.2,10.4,-3,("24 HOURS",),"1E3A8A",4.4,1.3); pb_(sc,t,fr2-.2,X+2.2,8.7,-3,("FREE",),"16A34A",4.4,1.4)
def wK(sc,t):
    X=Kb; room(sc,X,"DC5A1E","4B3A2A",30,22); dn=.35*abs(sin((t-bks)*8)) if t>bks-.1 else 0; hop_=.0 if t<bks-.1 else 1.3*abs(sin((t-bks)*8)); sc.bx(13,.9,8.6,T(X,.6,.4),"1F2937",.15)
    for r in range(3):
        for i in range(7):
            x=X-5.4+1.8*i+.3*(r%2); z=3.4-2.1*r
            if r==2 and i>1 and i<6: continue
            sc.bx(1.55,.7,1.75,T(x,1.3,z),"E5E7EB",.14); sc.panel(1.0,1.0,T(x,1.66,z)@RX(-pi/2),k.label(("QWERTYUIOPASDFGHJKLZ"[(r*7+i)%20],),120,120,"E5E7EB","374151"),.2)
    m=T(X+.0,1.5-dn+.0,-1.0); sc.bx(6.6,1.0,2.2,m,"DC2626",.18); 
    D(sc,T(X,2.0-dn+hop_,-1.0),"angry" if t<bks-.1 else "happy",dict(la=(.5,.1,.8),ra=(1.9-1.0*abs(sin(t*7)),.0,.2)) if t<bks-.1 else UP); pb_(sc,t,b("o")+.3,X,10.4,-3,("BACKSPACE",),"DC2626",8.0,1.9); puff(sc,t,bks+.1,(X,2.2,0),16,"FFFFFF",7)
def wV(sc,t):
    X=V; room(sc,X,"15803D","5B4A2F",26,22); s2=t>b("s")-.2
    if not s2: m=T(X+.4,9.4,-2.4); sc.bx(8,3.4,.3,m,"FFFFFF",.1); plate(sc,m@T(0,.8,.18),7.2,1.2,("BRAND NEW NAME",),"FFFFFF","14161F",.4); t>fre-.2 and plate(sc,m@T(0,-.7,.18)@S(P(t,fre-.15)),7.0,1.6,("£0",),"16A34A","FFFFFF",.6); D(sc,T(X-.4,0,1.4),"smirk" if t<fre-.1 else "shock",dict(la=(.5,.1,1.),ra=(2.3,.1,.2)) if t<fre-.1 else UP,tag="???"); conf(sc,t,fre,X,-1)
    else: passp(sc,T(X+1.5,8.2,-2)@RY(.2*sin(t*3)),.85,0); pb_(sc,t,hun-.2,X+1.4,8.0,.2,("£103",),"C2410C",5.4,2.0); D(sc,T(X-2.4,0,1.4)@RY(.3),"smirk",dict(la=(.5,.1,1.),ra=(1.7+.3*sin(t*9),.0,.3),iry=lambda q:bills(sc,q@T(0,-.2,.2)@S(1.3),4)),tag="???")
def wS(sc,t):
    X=V+26; room(sc,X,"4338CA","3B2F4A",24.5,22); u_=t>b("u")-.2
    if not u_:
        a=.26*E_(t,b("t")-.1,chp+.2); sc.cy(.35,7.4,T(X,3.7,-2.6),"9AA2B2",n=12); sc.cy(1.6,.5,T(X,.4,-2.6),"9AA2B2",n=20); bm=T(X,7.6,-2.6)@RZ(-a); sc.bx(8.4,.35,.5,bm,GOLD,.06); L=(bm@np.array([-3.5,0,0,1]))[:3]; R=(bm@np.array([3.2,0,0,1]))[:3]
        for p,ls,c in((L,("£103",),"16A34A"),(R,("£220",),"DC2626")): sc.cy(.06,2.0,T(p[0],p[1]-1,p[2]),"E5E7EB",n=6); sc.cy(1.6,.2,T(p[0],p[1]-2.0,p[2]),GOLD,n=22); board(sc,T(p[0],p[1]-1.1,p[2]+1.0),ls,c,3.0,1.4)
        g=t>dif-.2; D(sc,T(X-1.7,0,1.6),"happy",CHEER(t) if g else dict(la=(.5,.1,1.),ra=(2.2,.1,.3)),tag="???"); ticket(sc,T(X+2.3,2.4,1.8)@RZ(.1*sin(t*5)),.42,"TICKET"); pb_(sc,t,chp-.1,X,11.4,-2,("CHEAPER!",),"16A34A",7.0,1.8,dif-.25); pb_(sc,t,dif-.2,X,11.4,-2,("NEW PERSON: £103",),"16A34A",8.2,1.6,b("t2")-.05); pb_(sc,t,b("t2"),X,11.4,-2,("FIX TICKET: £220",),"DC2626",8.2,1.6)
    else: D(sc,T(X,.4*abs(sin(t*9)),1.6),"happy",CHEER(t),tag="???"); pb_(sc,t,sav-.1,X,11.4,-2,("HE SAVED",),"1E3A8A",6.6,1.6); pb_(sc,t,W("u","hundred")-.2,X,8.6,-2,("£117",),"16A34A",7.0,2.8); conf(sc,t,sev,X,-1); [coin(sc,T(X-5+10*H(i),13-((t*8+13*H(i+2))%13),-5+1.5*H(i+5))@RX(t*6+i),.4) for i in range(14)]
def wE(sc,t):
    X=En; [hs(sc,X-15+7.5*i,-11,i,8) for i in range(5)]; sc.bx(56,.1,9,T(X,.05,1.6),"B9BEC9",0); sc.cy(.13,9.5,T(X+4.2,4.7,-3),"E5E7EB",n=8); uk(sc,T(X+2.3,8.4,-3)@RY(.12*sin(t*4))); D(sc,T(X-1.4,0,1.4)@RY(.2),"happy",dict(la=(.5,.1,1.),ra=(2.75,.3,.3+.4*sin(t*12))),tag="???"); sc.bx(1.6,2.0,1.0,T(X+.9,1.2,1.4),"DC2626",.15); sc.bx(.8,.7,.12,T(X+.9,2.5,1.4),"14161F",.04); u=(t-b("v")+.3)/2.4; plane(sc,T(X-14+28*u,16.2,-8)@RZ(.08),1.0); pb_(sc,t,rl_-.15,X,12.2,-1,("REAL STORY",),"16A34A",8.4,1.9,eng-.1); pb_(sc,t,eng-.08,X,12.2,-1,("ENGLAND, 2015",),"1E3A8A",8.4,1.9)
WL=[(A,-15,15),(Q1,-20,20),(Q2,-20,20),(Q3,-15,15),(Be,-31,31),(F,-14,14),(P_,-14,14),(G,-20,20),(J,-17,17),(Cm,-14,14),(H_,-16,16),(Tk,-14,14),(Ai,-15,15),(Kb,-15,15),(V,-13,38),(En,-20,20)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,460,L=1300,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]; fill(sc,cx,t)
    for x,f,r in((A,wA,18),(Q1,q1,22),(Q2,q2,22),(Q3,q3,18),(Be,wBe,33),(F,wF,18),(P_,wP,18),(G,wG,24),(J,wJ,20),(Cm,wCm,18),(H_,wH,18),(Tk,wT,18),(Ai,wAi,18),(Kb,wK,18),(V,wV,14),(V+26,wS,14),(En,wE,28)):
        if abs(x-cx)<12+r: f(sc,t)
    sh=(0,0,0)
    for q in(rid,own,own+.8,nop,tha,no_,two,bks,me_,mig): sh=add(sh,shake(t,q,.22,.33))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-5),-1),radius=23 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("boom",rid-.05),("boom",rid+.45),("boom",own+.3),("crash",own+.75),("ding",hol),("cheer",hol+.1),("bell",run_-.4),("steps",run_-.3),("pop",spy),("bell",mar-.2),("boom",nop),("pop",n19),("splash",bea-.3) if 0 else ("ding",bea),("squeak",frm),("flip",tha-.1),("up",old),("pops",gon-.1),("pop",nam),("squeak",sig),("squeak",sig+.3),("ding",pas),("pop",hat_),("boom",no_),("ding",fin),("crash",b("h")-.05),("sad",wro),("click",els),("whoosh",pla),("pop",lkd),("click",lkd+.2),("click",lkd+.35),("pop",fak),("cheer",jok),("bell",act),("up",sup),("pop",tik),("boom",isn),("bell",ask),("pop",fix),("ding",yes),("boom",two),("coins",two+.3),("pop",prs),("boom",bks),("boom",bks+.39),("sad",bud),("pop",fi2),("boom",cha),("pops",me_),("cheer",me_+.1),("pop",who),("ding",fre),("cheer",fre),("pop",np_),("coins",hun),("up",chp-.1),("ding",dif),("boom",fx2),("ding",sav),("coins",sev-.2),("cheer",sev),("ding",rl_),("pop",eng),("click",day),("click",day+.25),("click",day+.5),("ding",fr2),("pop",car),("flip",mig-.4),("boom",pp2),("cheer",pp2+.3)]+[("whoosh",b(x)-.2) for x in("b","b2","b3","c","d","e","g","h","i","k","l","m","o","p","q","r","t","v","w","x","y")],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
