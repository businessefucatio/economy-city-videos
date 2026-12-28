import sys
from one import *
import stage
from items import guitar
b=lambda key:st(key); END=stage.TOTAL
W=lambda a,x,n=0:w(a,x,n)
scn=W("a","scans"); chg=W("a","changes"); pst=W("a","posts"); crd=W("b","credit"); sgn=W("c","sign"); snd_=W("c","card"); shp=W("d","shopping"); two=W("d","two"); tel=W("w","telly"); sof=W("w","sofa"); gui=W("w","guitar"); bil=W("e","bill"); lat=W("e","late"); inn=W("e","interest"); lau=W("e","laughs"); eas=W("f","easy"); lwy=W("x","lawyers"); pap=W("x","piece"); con=W("g","contract"); rds=W("h","reads")
i1=W("i","interest"); i2=W("i","fees"); i3=W("i","spending"); pay=W("j","pays"); mil=W("p","three"); evr=W("p","every"); rew=W("k","rewritten"); sg2=W("k","signed"); thi=W("q","thirteen"); f45=W("q","forty"); cni=W("r","can",1) if sum("can" in x[0].lower() for x in stage.LN["r"]["words"])>1 else W("r","can"); dl=W("l","deal's"); nof=W("l","no"); bck=W("l","back"); sue=W("n","sues"); svn=W("n","seven"); fur=W("t","furious"); pri=W("t","prison"); nws=W("u","news"); lov=W("u","loves"); rus=W("m","russia"); pea=W("o","peace"); ano=W("o","another"); red=W("v","read")
A,Bk,Sh,So,Ct,Nw,Fi=0.,38.,76.,110.,148.,190.,224.
def C(x,y,z,tx,ty,tz=-1.): return (x,y,z,tx,ty,tz)
K_=[(0,)+C(-1.2,7.6,15.5,-.6,7.8),(chg,)+C(0,8.4,14.6,0,9.0),(pst-.1,)+C(.4,8.4,16.6,.4,8.6),(pst+.35,)+C(8.4,7.4,17,9.2,6.6),(b("b")-.12,)+C(8.6,7.2,16.2,9.4,6.4),(b("b")+.35,)+C(0,8.6,19.8,0,9.2),(crd+.3,)+C(0,8.8,17.6,0,9.6),(b("c")-.26,)+C(0,8.8,17.0,0,9.6),(b("c")+.26,)+C(Bk-1,8,20.5,Bk,7.8),(sgn,)+C(Bk,7.6,17.4,Bk,7.4),(snd_+.2,)+C(Bk+.5,8.,19.8,Bk+.8,8.4),(b("d")-.24,)+C(Bk+.5,8.2,19.0,Bk+.8,8.8),(b("d")+.3,)+C(Sh-6,8,20,Sh-5.4,7.6),(two+.3,)+C(Sh,8.4,22.5,Sh+.4,8.4),(gui+.2,)+C(Sh+.6,8.4,21.8,Sh+.8,8.4),(b("e")-.26,)+C(Sh+.6,8.4,21.2,Sh+.8,8.4),
(b("e")+.28,)+C(So,8,20.5,So,7.8),(bil,)+C(So,8.6,21,So,8.8),(inn,)+C(So+.3,9.,19.2,So+.3,9.6),(lau+.1,)+C(So-.7,8.0,21.6,So-.8,8.2),(b("f")-.22,)+C(So-.7,8.0,21.0,So-.8,8.2),(b("f")+.3,)+C(Ct,9.2,25,Ct,9.2),(eas+.2,)+C(Ct-3.4,8,17.6,Ct-4.0,7.8),(lwy,)+C(Ct-3.2,8,18.6,Ct-3.6,7.8),(pap,)+C(Ct+3.4,7.6,16.6,Ct+3.8,7.4),(b("g"),)+C(Ct+.6,10.2,17.6,Ct+.2,11.4),(con+.3,)+C(Ct,9.4,22.6,Ct,9.8),(b("h")+.3,)+C(Ct-1.6,8.6,18.6,Ct-2.0,8.8),(rds+.3,)+C(Ct-3.6,7.6,14.4,Ct-4.0,7.4),
(i1-.05,)+C(Ct,10.4,19.4,Ct,11.0),(i3+.6,)+C(Ct,10.4,18.4,Ct,11.0),(pay,)+C(Ct,9.4,22.4,Ct,9.8),(mil,)+C(Ct,9.8,20.4,Ct,10.4),(evr+.4,)+C(Ct,9.6,21.6,Ct,10.0),(rew,)+C(Ct,10.4,18.6,Ct,11.0),(sg2-.1,)+C(Ct,10.0,15.4,Ct,10.4),(b("q")+.0,)+C(Ct,10.0,16.6,Ct,10.6),(b("q")+.6,)+C(Nw,8.6,21.,Nw,9.2),(thi,)+C(Nw,8.8,19.6,Nw,9.8),(f45,)+C(Nw+.4,8.2,13.6,Nw+.4,8.4),(b("r")+.1,)+C(Nw,8.2,19.4,Nw,8.4),(cni,)+C(Nw-2.0,8.2,17.4,Nw-2.4,8.4),(b("l")-.3,)+C(Nw-2.0,8.2,16.8,Nw-2.4,8.4),(b("l")+.22,)+C(Ct+.4,10,19.4,Ct,11.0),(dl+.4,)+C(Ct,10.2,17.8,Ct,11.4),(nof,)+C(Ct+1.6,8.4,20.4,Ct+1.8,8.6),(bck,)+C(Ct+2,8.2,19.4,Ct+2.2,8.2),(sue+.1,)+C(Ct,9.0,23.,Ct,9.0),(svn,)+C(Ct,9.4,22.,Ct,9.8),(b("t")-.3,)+C(Ct,9.4,21.4,Ct,9.8),(fur-.1,)+C(Ct-3.4,8,16.6,Ct-3.8,8.0),(pri,)+C(Ct-3.2,8.4,18.6,Ct-3.4,9.0),(b("u")-.28,)+C(Ct-3.2,8.4,18.0,Ct-3.4,9.0),
(b("u")+.4,)+C(Fi-1,8.4,22.6,Fi-.5,8.8),(lov+.2,)+C(Fi,8.4,21.6,Fi,8.8),(rus,)+C(Fi,8.8,22.6,Fi,9.4),(b("o"),)+C(Fi,8.6,22.4,Fi,9.0),(pea+.2,)+C(Fi,8.0,18.6,Fi,8.0),(ano+.2,)+C(Fi+.6,8.4,18.,Fi+.4,9.0),(red+.2,)+C(Fi-1.6,7.6,14.6,Fi-2.4,7.4),(END,)+C(Fi-1.8,7.5,13.6,Fi-2.6,7.3)]
CAM=path(K_)
def plate(sc,m,w_,h_,ls,bg="FFFFFF",fg="14161F",e=.6,px=80): sc.panel(w_,h_,m,k.label(ls,int(w_*px),int(h_*px),bg,fg),e)
def paper(sc,m,W_,H_,n=9,seed=0,dy=0.,c="FFFDF5"):   # page of squiggles
    sc.bx(W_,H_,.14,m,c,.04); 
    for i in range(n): L=W_*(.82-.22*H(i+seed)); sc.bx(L,H_*.035,.04,m@T(-(W_*.86-L)/2,H_*(.36-.08*i)+dy,.09),"B7BCC8",.01)
def lett(sc,m,s=1.): m=m@S(s); sc.bx(2.4,1.6,.14,m,"FFFFFF",.04); [sc.bx(1.42,.08,.05,m@T(q*.6,.32,.08)@RZ(q*.62),"9AA2B2",.01) for q in(-1,1)]; sc.bx(.42,.42,.05,m@T(.0,.0,.1),"DC2626",.1)
def ccard(sc,m,s=1.):
    m=m@S(s); sc.bx(4.6,2.9,.18,m,"FFC928",.22,spec=1.4,emis=.15); sc.bx(4.62,.5,.2,m@T(0,.75,0),"14161F",.02); sc.bx(.8,.6,.22,m@T(-1.5,-.1,0),"FFF3C4",.06); plate(sc,m@T(.3,-.85,.12),3.6,.7,("DAVE",),"FFC928","14161F",.7); 
def suit(sc,m,kind="flat",pose=None,hair="3A2418",extra=""): 
    h=k.person(sc,m,"1F2937",kind,0,pose,hair=hair,legs="111827",extra=extra); q=h@T(0,-.66,0); sc.bx(.5,1.1,.08,q@T(0,-.6,.53),"FFFFFF",.02); sc.bx(.2,.95,.1,q@T(0,-.65,.55),"DC2626",.03); return h
def bossb(sc,m,kind="flat",pose=None): 
    h=k.person(sc,m,"166534",kind,3,pose,hair="E5E7EB",legs="14532D",hat="top",extra="stache"); return h
def judge(sc,m,kind,q): 
    h=k.person(sc,m,"14161F",kind,1,dict(la=(1.3,.1,.5),ra=(2.7-1.5*q,.1,.3),iry=lambda n:(sc.bx(.16,1.6,.16,n@T(0,-.8,.1),"8A5A33",.02),sc.cy(.32,1.0,n@T(0,-1.6,.1)@RZ(pi/2),"6B3E1F",n=14))),hair="F3F4F6",legs="14161F"); [sc.sp(.36,.42,.36,h@T(z*.72,-.1-.42*i,0),"F3F4F6") for z in(-1,1) for i in range(3)]; sc.bx(1.5,.5,1.4,h@T(0,.62,0),"F3F4F6",.2)
def home(sc,t):
    sc.bx(17,18,.5,T(-1,9,-7.4),"FFD9A8",.05); sc.bx(17,.3,14,T(-1,0,-.6),"C08A4E",.03); [sc.bx(.5,18,.2,T(-8.6+3.*i,9,-7.0),"FFCB8C",.02) for i in range(6)]
    sc.bx(11,.4,4,T(0,4.0,-3.2),"8A5A33",.08); [sc.bx(.4,4,.4,T(q,2,-2),"6B3E1F",.05) for q in(-5,5)]
    sc.bx(9.6,7.4,.7,T(0,9.4,-5),"14161F",.22); sc.bx(9.0,6.8,.1,T(0,9.4,-4.62),"2B6BF3",.06,emis=.15); sc.bx(1.2,1.6,1,T(0,5,-5),"14161F",.1)
    if t<b("b")-.05:
        sc.bx(7.4,6.5,.12,T(0,9.4,-4.5),"FFFFFF",.04); plate(sc,T(0,11.8,-4.42),5.0,1.2,("THE BANK",),"FFFFFF","DC2626",.6)
        for i in range(5):
            y=10.6-.92*i; L=6.2-.9*(i%2); sc.bx(L,.26,.05,T(-(6.2-L)/2,y,-4.42),"9AA2B2",.02)
            g=E_(t,chg-.12+.2*i,chg+.06+.2*i); g>0 and i<4 and sc.bx(6.6*g,.8,.1,T(-3.3+3.3*g,y,-4.36),("FFD23F","F9A8D4")[i%2],.03); g>.9 and i<4 and plate(sc,T(0,y,-4.28),5.6,.72,("? ? ? ? ?",),("FFD23F","F9A8D4")[i%2],"14161F",.6,150)
        q=E_(t,scn-.1,scn+.5); 0<q<1 and sc.bx(8.0,.24,.2,T(0,12.4-6*q,-4.2),"22C55E",.02,emis=2.4)
    else:
        q=min(1.04,B(t,b("b")+.0)); m=T(0,9.4,-3.6)@S(max(.02,q)); sc.bx(9.2,7.6,.3,m,"FFFFFF",.12); plate(sc,m@T(0,2.6,.2),8,1.7,("DEAR DAVE,",),"FFFFFF","14161F",.6); [sc.bx(7.4-1.2*(i%2),.24,.05,m@T(-.6*(i%2),1.3-.55*i,.18),"C3C8D4",.01) for i in range(2)]
        g=B(t,crd-.15); g>.02 and ccard(sc,m@T(0,-1.5,.5)@RZ(.08*sin(t*5)),1.05*min(1.08,g)); g>.5 and drop(sc,t,crd+.15,3.0,13.8,-2.8,("BUY ME!",),"DC2626",4.6,1.7,wob=.2)
    sc.bx(3.4,1.0,2.4,T(-3.4,4.7,-2.6),"E5E7EB",.12); sc.bx(3.0,.12,2.0,T(-3.4,5.26,-2.6),"22C55E" if scn-.1<t<scn+.5 else "7DD3FC",.03,emis=1.5 if scn-.1<t<scn+.5 else .1)
    # postbox
    sc.cy(1.35,5.4,T(9.6,2.7,1.0),"DC2626",n=26,spec=.8); sc.cy(1.55,.5,T(9.6,5.5,1.0),"B91C1C",n=26); sc.sp(1.4,.5,1.4,T(9.6,5.8,1.0),"DC2626"); sc.bx(1.6,.34,.3,T(9.3,4.4,2.25),"14161F",.05); plate(sc,T(9.6,3.2,2.42),1.5,.7,("POST",),"FFFFFF","DC2626",.6)
    go_=E_(t,pst-.35,pst+.15) if t<b("b") else 0; x=-3.4+9.6*go_
    dave(sc,T(x,.3*abs(sin(t*12))*(0<go_<1),1.8)@RY(.3 if go_<.5 else .55),"smirk" if t<b("b") else "flat",run(t*15) if 0<go_<1 else dict(la=(1.6+.25*sin(t*24),0,.4),ra=(1.6+.25*sin(t*24+2),0,.4)) if chg-.1<t<pst-.3 else dict(la=(.4,.1,.5),ra=(2.1,.1,.5+.15*sin(t*8))))
    v=(t-pst-.1)/.4
    if t<b("b") and t>pst-.35: lett(sc,T(7.4+1.8*min(1,max(0,v)),5.4+1.2*sin(pi*min(1,max(0,v)))-1.0*min(1,max(0,v)),2.4),1.*(1-.6*min(1,max(0,v)))) if v<1 else None
    puff(sc,t,pst+.5,(9.4,4.6,2.6),12,"FFFFFF",4)
def bankr(sc,t):
    X=Bk; sc.bx(21,18,.5,T(X,9,-7.4),"DCEFE3",.05); sc.bx(21,.3,15,T(X,0,-.6),"9AA2B2",.03); [sc.cy(.7,18,T(X+q,9,-6.6),"FFFFFF",n=20) for q in(-9,9)]; board(sc,T(X,14.8,-6.6),("THE BANK",),"166534",10,2.6)
    sc.bx(9,3.4,3,T(X+.6,1.7,-.4),"6B3E1F",.08); sc.bx(9.6,.35,3.5,T(X+.6,3.5,-.4),"4A2A14",.05)
    n=9; [sc.bx(2.2,.16,1.7,T(X-2.6+.08*sin(i*5),3.8+.17*i,-.4)@RY(.1*sin(i*3)),("FFFDF5","F3F4F6")[i%2],.02) for i in range(22)]
    q=abs(sin((t-b("c"))*7.4)) if t<sgn+.1 else E_(t,sgn-.05,sgn+.05)
    bossb(sc,T(X+1.0,.6,-2.6),"flat" if t<sgn+.2 else "happy",dict(la=(1.2,.1,.5),ra=(1.2+1.1*q,.1,.4)))
    if t<snd_: sc.bx(2.6,.1,2.0,T(X+2.9,3.76,.4),"FFFDF5",.02); sc.bx(.45,1.4,.45,T(X+2.9,4.8+1.6*q,.4),"8A5A33",.08); sc.bx(1.0,.4,.8,T(X+2.9,4.0+1.6*q,.4),"14161F",.05)
    t<sgn-.2 and bubble(sc,T(X-3.4,11.2,-.5)@S(max(.02,min(1.06,B(t,b("c")+.45)))),("BORING",),"FFFFFF","6B7280",5.0,2.0,tail=1)
    t>sgn-.05 and t<snd_+.1 and drop(sc,t,sgn,X,11.6,-1.0,("SIGNED!",),"DC2626",7.6,2.6)
    puff(sc,t,sgn,(X+2.9,4.2,.6),10,"FFFFFF",4); g=E_(t,snd_-.15,snd_+.45); t>snd_-.15 and ccard(sc,T(X+2.4*(1-g),4+6.4*g,1+3*g)@RY(6.28*g)@RZ(.1*sin(t*5)),.4+.9*g)
LOOT=[("tv",tel),("sofa",sof),("gui",gui)]
def item(sc,nm,m,t):
    if nm=="tv": telly(sc,m@S(1.25))
    elif nm=="sofa": sofa(sc,m@S(1.05),"EC4899")
    else: guitar(sc,m@S(1.5))
def shops(sc,t):
    X=Sh
    for i,(c,nm) in enumerate((("8B45E0","TELLYS"),("F97316","SOFAS"),("2B6BF3","GUITARS"))):
        x=X-10+10*i; sc.bx(9.2,9.6,5,T(x,4.8,-8),"FFF3D6",.06); sc.bx(9.6,2.2,.5,T(x,8.6,-5.3),c,.12); plate(sc,T(x,8.6,-5.02),8.2,1.7,(nm,),c,"FFFFFF",.6); sc.bx(5.6,4.2,.2,T(x-1.2,3.8,-5.4),"BFE8FF",.04,emis=.2); sc.bx(2.0,4.8,.25,T(x+3.2,2.4,-5.4),c,.05)
    ph=t*14; g=E_(t,shp-.2,two+.5); x=X-7+7.*g if t<two+.5 else X+.4*sin(t*3)
    pu=.35*abs(sin(ph)); buy=t>two+.3
    dave(sc,T(x-2.6,pu,3.0)@RY(.9 if not buy else .3),"happy",run(ph) if not buy else CHEER(t))
    cm=T(x+1.4,.0,3.0); sc.bx(4.6,.25,2.6,cm@T(0,1.4,0),"9AA2B2",.05); [sc.bx(4.6,.12,.12,cm@T(0,2.2+.6*i,1.25),"9AA2B2",.03) for i in range(2)]; [sc.cy(.4,.3,cm@T(q,.4,1.0)@RX(pi/2),"14161F",n=14) for q in(-1.7,1.7)]; sc.bx(.2,2.4,2.4,cm@T(-2.3,2.4,0),"9AA2B2",.04)
    for i,(nm,t0) in enumerate(LOOT):
        q=min(1,max(0,(t-t0+.12)/.32)); 
        if q>0: item(sc,nm,cm@T([-.6,.5,1.4][i],[1.7,3.9,6.3][i]+7*(1-q)**2,[0,0,.4][i])@RZ([.05,-.06,.25][i]),t); puff(sc,t,t0+.16,(x+1.4,[2,4.4,6.6][i],3.4),8,"FFFFFF",4)
    drop(sc,t,two-.1,X,13.8,-3.6,("2 YEARS",),"DC2626",8.4,2.7); m=T(x-2.6,10.2+.15*sin(t*7),3.0); ccard(sc,m@RY(t*3),.55)
def sofas(sc,t):
    X=So; sc.bx(20,18,.5,T(X,9,-7.4),"FFD9A8",.05); sc.bx(20,.3,15,T(X,0,-.6),"C08A4E",.03); [sc.bx(.5,18,.2,T(X-9+3.*i,9,-7.0),"FFCB8C",.02) for i in range(7)]
    sofa(sc,T(X-3.2,0,1.2)@S(1.45),"EC4899"); telly(sc,T(X-7.2,3,-5)@S(1.2)); guitar(sc,T(X-6.6,2.0,2.6)@RZ(.2)@S(1.2)); lg=t>lau-.1
    dave(sc,T(X-3.2,1.1+.25*abs(sin(t*16))*lg,2.0)@RY(.2),"happy" if lg or t<bil-.2 else "flat",dict(la=(.6+.5*lg*sin(t*18),.2,1.3),ra=(.6-.5*lg*sin(t*18),-.2,1.3),ll=(1.35,.0),rl=(1.35,.0)))
    q=E_(t,bil-.2,bil+.35); L=9.6*q
    if q>.02:
        m=T(X+2.2,14.8-L/2,-1.0)@RZ(.02*sin(t*4)); sc.bx(6.4,L,.16,m,"FFFFFF",.04); sc.bx(6.9,.9,.9,T(X+2.2,15.0,-1.),"E5E7EB",.2)
        q>.95 and (plate(sc,m@T(0,3.6,.1),5.6,1.7,("BIG BILL",),"FFFFFF","DC2626",.6),[sc.bx(4.8,.14,.04,m@T(0,2.5,.1),"9AA2B2",.01)])
        for ls,t0,y in ((("LATE FEES","+$$$"),lat,.9),(("INTEREST","+$$$"),inn,-2.2)):
            g=B(t,t0-.1); g>.02 and board(sc,m@T(0,y,.3)@S(min(1.08,g)),ls,"DC2626",5.6,2.7)
    lg and bubble(sc,T(X-4.0,10.8,1.8)@S(max(.02,min(1.08,B(t,lau-.05)))),("HA HA!",),"FFFFFF","16A34A",4.0,1.8)
def scroll(sc,t,X):   # the contract
    q=E_(t,con-.25,con+.35)
    if q<.02 or b("l")-.1<t: return
    L=9.6*q; m=T(X,16.2-L/2,-1.6); sc.bx(9.4,L,.2,m,"FFF7E0",.05); [sc.cy(.5,10.4,T(X,y,-1.6)@RZ(pi/2),"C9A56B",n=18) for y in(16.4,16.0-L)]
    if q<.95: return
    top=T(X,15.1,-1.44)
    if t<i1-.15: plate(sc,top,7.6,1.4,("CONTRACT",),"FFF7E0","14161F",.6); [sc.bx(7.6-1.4*H(i),.13,.05,T(X-.3*H(i+1),13.8-.55*i,-1.46),"B7A98A",.01) for i in range(12)]
    elif t<b("j")-.05:
        for i,(ls,t0,c) in enumerate(((("INTEREST: 0%",),i1,"16A34A"),(("FEES: 0",),i2,"16A34A"),(("LIMIT: NONE",),i3,"8B45E0"))):
            g=B(t,t0-.05); g>.02 and board(sc,T(X,14.4-2.9*i,-1.3)@S(min(1.06,g)),ls,c,8.4,2.4)
    elif t<rew-.35:
        board(sc,T(X,14.4,-1.3)@S(max(.02,min(1.06,B(t,b("j")+.05)))),("BREAK THE RULES?",),"DC2626",8.6,2.2)
        t>pay-.15 and board(sc,T(X,11.6,-1.3)@S(max(.02,min(1.06,B(t,pay-.1)))),("BANK PAYS DAVE",),"16A34A",8.6,2.4); t>mil-.1 and board(sc,T(X,8.6,-1.3)@S(max(.02,min(1.06,B(t,mil-.05)))*(1+.08*(evr<t<evr+.25))),("3,000,000 ROUBLES","EVERY TIME") if t>evr else ("3,000,000 ROUBLES",),"8B45E0",8.6,2.8)
    else:
        plate(sc,top,7.6,1.4,("CONTRACT",),"FFF7E0","14161F",.6); [sc.bx(7.2,.42,.05,T(X,13.6-.75*i,-1.46),("FFD23F","F9A8D4")[i%2],.01) for i in range(4)]; plate(sc,T(X,10.6,-1.44),7.8,1.1,("WRITTEN BY: DAVE",),"FFF7E0","2B6BF3",.6)
        g=B(t,sg2-.1,.16); 
        if g>.02: board(sc,T(X,8.4,-1.1)@RZ(.07)@S(min(1.25,1.8-.8*min(1,g))),("SIGNED: THE BANK",),"DC2626",7.8,2.0)
def court(sc,t):
    X=Ct; sc.bx(26,20,.5,T(X,10,-7.6),"8A5A33",.05); sc.bx(26,.3,16,T(X,0,-.6),"6B3E1F",.03); [sc.bx(4.2,13,.3,T(X-10.2+5.1*i,8,-7.2),"A9713F",.1) for i in range(5)]
    sc.bx(9.6,6.6,3,T(X,3.3,-5.0),"6B3E1F",.12); sc.bx(10.2,.5,3.4,T(X,6.8,-5.0),"4A2A14",.08); sc.cy(1.3,.2,T(X,3.8,-3.4)@RX(pi/2),"FFC928",n=26,spec=1.2)
    g=E_(t,dl-.35,dl-.05)-E_(t,dl+.25,dl+.5) if t>b("l")-.2 else 0; g2=E_(t,b("f")+.35,b("f")+.5)-E_(t,b("f")+.7,b("f")+.9) if t<b("x") else 0
    judge(sc,T(X,4.8,-6.0),"flat" if t<b("i")-.2 else "shock" if t<b("l")-.1 else "happy",max(g,g2))
    shk=t>rds and t<b("n")-.1; fr=t>fur-.6
    # bank side
    [sc.bx(5.8,2.6,1.6,T(X+q,1.3,1.0),"8A5A33",.08) for q in(-5.0,5.0)]
    kb="happy" if t<con else "flat" if t<rds else "shock" if t<b("n")-.1 else "shock" if t<fur-.2 else "angry"
    jb=.5*abs(sin(t*13))*fr
    bossb(sc,T(X-4.2,.4+jb,-1.2)@RY(.2),kb,UP if shk and t<b("k") else dict(la=(2.6,.1,.6+.3*sin(t*14)),ra=(2.6,-.1,.6-.3*sin(t*14))) if fr else dict(la=(.5,.1,1.8),ra=(.5,.1,1.8)))
    n=1+3*(t>lwy-.2)
    for i in range(n):
        g_=1 if i==0 else B(t,lwy-.2+.12*i,.2); y=0; g_>.02 and suit(sc,T(X-6.6-1.7*(i%2)+1.2*(i==2),.4,-1.4-1.9*(i//2)-.4*(i%2))@RY(.3)@S(min(1.05,g_)),"smirk" if t<rds else "shock",dict(la=(.5,.1,1.8),ra=(.5,.1,1.8)) if t<rds else UP,hair=["3A2418","D9A441","111111","8A5A33"][i])
    b("f")-.2<t<b("x")-.1 and bubble(sc,T(X-4.0,11.4,-.2)@S(max(.02,min(1.06,B(t,eas-.1)))),("EASY WIN!",),"FFFFFF","16A34A",5.6,2.2)
    if rds-.2<t<i1-.1: m=T(X-1.7,6.9,.6)@RZ(-.3); sc.cy(1.0,.16,m@RX(pi/2),"14161F",n=26); sc.cy(.84,.2,m@RX(pi/2),"BFE8FF",n=26,emis=.3); sc.bx(.28,1.6,.28,m@T(0,-1.7,0),"8A5A33",.08)
    # dave
    win=t>dl; pp=pap-.15<t<con-.1
    dave(sc,T(X+4.6,.4+.35*abs(sin(t*9))*(win and t<b("n") or b("i")<t<b("k")),-1.0)@RY(-.25),"happy" if t>b("i") else "smirk",CHEER(t) if win and t<b("n")-.1 else dict(la=(.4,.1,.5),ra=(2.7,.0,.25)) if pp else dict(la=(.5,.1,1.8),ra=(.5,.1,1.8)) if t<b("n")-.1 else dict(la=(.4,.1,.5),ra=(1.9+.15*sin(t*13),.1,.3)))
    if pp: paper(sc,T(X+5.3,8.8+.1*sin(t*5),.2)@RZ(.08*sin(t*4))@S(max(.02,min(1.1,B(t,pap-.15)))),2.2,2.8,7)
    scroll(sc,t,X)
    if t>b("l")-.1 and t<b("n")-.1:
        t<nof-.1 and drop(sc,t,dl-.05,X,14.6,-3.2,("A DEAL'S A DEAL!",),"16A34A",10.6,2.6); drop(sc,t,nof-.05,X+1.8,13.6,-2.6,("NO FEES!",),"16A34A",7.6,2.8)
        q=E_(t,bck-.2,bck+.4); 0<q<1 and [bundle(sc,T(X+3.6-7.*q,4.6+4*sin(pi*q)+.7*i,.2)) for i in range(2)]
    if b("n")-.1<t<fur-.45:
        drop(sc,t,sue-.05,X,14.4,-2.6,("DAVE  vs  THE BANK",),"8B45E0",10.6,2.4); t>svn-.1 and drop(sc,t,svn-.05,X,11.2,-2.4,("$700,000",),"DC2626",8.8,3.0)
        q=E_(t,sue-.1,sue+.25); paper(sc,T(X+3.8-7.4*q,5.2+3*sin(pi*q),1.4)@RZ(6*q),1.9,2.4,6)
    if fr:
        [sc.sp(.4+.2*q,.4+.2*q,.4,T(X-4.2+s*(1.0+1.4*q),6.6+1.8*q,-1),"FFFFFF") for s in(-1,1) for q in[(t*2.2+i/3)%1 for i in range(3)]]
        t>pri-.35 and [sc.cy(.16,8.4*min(1,B(t,pri-.3)),T(X-7.6+.95*i,4.2,2.6),"6B7280",n=10) for i in range(0)]; t>pri-.3 and bubble(sc,T(X-3.2,12.2,.2)@S(max(.02,min(1.08,B(t,pri-.25)))),("PRISON!!",),"FFFFFF","DC2626",6.2,2.5)
    conf(sc,t,dl,X+2,-1,40)
def advert(sc,t):
    X=Nw; sc.bx(20,18,.5,T(X,9,-7.4),"FFD9A8",.05); sc.bx(20,.3,15,T(X,0,-.6),"C08A4E",.03)
    rp=t>b("r")-.1; m=T(X,10.2,-3.4)@S(max(.02,min(1.,B(t,b("q")+.35)))) ; sc.bx(9.2,8.6,.3,m,"FFFFFF",.1); plate(sc,m@T(0,3.1,.2),8.2,1.4,("CREDIT CARD",),"FFFFFF","166534",.6)
    g=B(t,thi-.12); g>.02 and board(sc,m@T(0,.9,.4)@S(min(1.06,g)),("ONLY 13%!",),"16A34A",8.0,2.8)
    plate(sc,m@T(.4,-2.0,.2),2.6,.5,("(actually 45%)",),"FFFFFF","6B7280",.6,200)
    z=E_(t,f45-.45,f45)*(1-E_(t,b("r")-.1,b("r")+.2))
    if z>.02:
        mm=T(X+.4+3*(1-z),8.2-3*(1-z),.2); sc.cy(2.9,.3,mm@RX(pi/2),"14161F",n=40); sc.cy(2.55,.36,mm@RX(pi/2),"FFFFFF",n=40,emis=.1); plate(sc,mm@T(0,.55,.24),3.9,1.7,("45%",),"FFFFFF","DC2626",.7); plate(sc,mm@T(0,-.9,.24),3.4,.8,("actually",),"FFFFFF","6B7280",.6); sc.bx(.6,3.6,.6,mm@RZ(-.6)@T(0,-4.4,0),"8A5A33",.15)
    dave(sc,T(X-3.6,.35*abs(sin(t*9))*(t>cni-.1),1.8)@RY(.35),"shock" if f45-.2<t<b("r") else "smirk" if t>b("r") else "flat",UP if f45-.1<t<b("r") else dict(la=(.4,.1,.5),ra=(2.35,.1,1.5)) if t>b("r") else dict(la=(.4,.1,.5),ra=(1.9,.1,.5)))
    if t>cni-.25: g=min(1.1,B(t,cni-.2)); mm=T(X-3.6,10.6+.12*sin(t*6),1.8)@S(g); sc.sp(1.0,1.1,1.0,mm,"FFD23F",emis=1.4); sc.cy(.5,.7,mm@T(0,-1.2,0),"9AA2B2",n=16); [sc.bx(.16,.7,.16,mm@RZ(a)@T(0,1.7,0),"FFD23F",.02,emis=1.4) for a in(-1.4,-.7,0,.7,1.4)]
def finale(sc,t):
    X=Fi; pc_=t>b("o")-.12; sc.bx(24,.3,13,T(X,.02,-1),"C9CDD4",.03)
    if not pc_:
        sc.bx(13.4,7.6,.8,T(X,11.6,-6),"14161F",.3); sc.bx(12.6,6.8,.1,T(X,11.6,-5.56),"DC2626",.1,emis=.2); plate(sc,T(X,13.9,-5.45),9,1.5,("BREAKING NEWS",),"DC2626","FFFFFF",.7); sc.bx(12.6,4.4,.1,T(X,10.5,-5.5),"FFF7E0",.05,emis=.15); plate(sc,T(X,10.5,-5.4),10,3.0,("MAN BEATS BANK",) if t<rus-.15 else ("RUSSIA, 2013",),"FFF7E0" if t<rus-.15 else "1E3A8A","14161F" if t<rus-.15 else "FFFFFF",.7); [sc.cy(.4,7.8,T(X+q,3.9,-6),"3B3F4A",n=12) for q in(-4,4)]
        for i in range(7): x=X-7.2+2.4*i; abs(x-X)>1.3 and civ(sc,i,T(x,.6*abs(sin(t*10+i*1.7)),.6+1.5*(i%2))@RY(-.1*(i-3)),"happy",CHEER(t+i))
        dave(sc,T(X,1.6+.5*abs(sin(t*9)),2.6),"happy",CHEER(t)); sc.bx(3.4,1.6,2.6,T(X,.8,2.6),"FFC928",.1)
        [ (sc.sp(.36,.36,.24,m@T(-.26,.2,0),"E5383B"),sc.sp(.36,.36,.24,m@T(.26,.2,0),"E5383B"),sc.bx(.52,.52,.3,m@T(0,-.06,0)@RZ(pi/4),"E5383B",.1)) for i in range(9) for q in[((t-lov)*.7+i/9)%1] for m in[T(X-6+12*H(i),5+8*q,2+2*H(i+2))@S(1.1)] if t>lov-.1]; conf(sc,t,nws,X,0,40)
    else:
        sc.bx(20,18,.5,T(X,9,-7.4),"DCEFE3",.05); t<b("v")-.05 and board(sc,T(X,15.4,-6.6),("THE BANK",),"166534",9.4,2.3); shk=pea-.3<t<ano-.3; u=abs(sin(t*11)) if shk else 0
        t>ano-.35 and t<b("v")+.0 and ccard(sc,T(X+.6,9.6+.2*sin(t*5),1.6)@RY(.4*sin(t*4))@S(max(.02,min(1.1,B(t,ano-.3)))),1.35)
        t<ano-.3 and drop(sc,t,pea-.1,X,11.8,-3.4,("PEACE!",),"2B6BF3",7.4,2.6)
        vv=t>b("v")-.05
        bossb(sc,T(X-(1.9 if t<ano-.3 else 2.5),0,1.2)@RY(.75 if not vv else .15),"flat" if t<ano-.3 else "happy" if not vv else "shock",dict(la=(.3,.1,.4),ra=(1.35+.25*u,.1,.2)) if not vv else dict(la=(1.75,.2,.7),ra=(1.75,-.2,.7)))
        dave(sc,T(X+(1.9 if t<ano-.3 else 2.5),0,1.2)@RY(-.75),"smirk" if vv or t<ano-.3 else "happy",dict(la=(1.35+.25*u,-.1,.2),ra=(.3,.1,.4)) if t<ano-.3 else CHEER(t) if not vv else dict(la=(.5,.1,1.8),ra=(.5,.1,1.8)))
        if vv: paper(sc,T(X-3.0,4.0,2.9)@RX(-.3)@RY(.15),2.4,2.0,6); m=T(X-2.0+.25*sin(t*3),6.2+.08*sin(t*9),2.9)@RZ(.5); sc.cy(1.15,.16,m@RX(pi/2),"14161F",n=30); sc.cy(.98,.2,m@RX(pi/2),"FFFFFF",n=30,emis=.2); sc.sp(.42,.5,.14,m@T(.2*sin(t*6),0,.12),"14161F"); sc.sp(.13,.15,.08,m@T(.2*sin(t*6)+.14,.2,.24),"FFFFFF",emis=.6); sc.bx(.26,1.7,.26,m@T(0,-1.9,0),"8A5A33",.06); drop(sc,t,red-.1,X-2.2,11.6,-.6,("READING IT","THIS TIME"),"16A34A",7.4,3.4)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,100,L=760); clouds(sc,t,cx); sk=((-13,14),(Bk-13,Bk+13),(Sh-17,Sh+17),(So-13,So+13),(Ct-16,Ct+16),(Nw-13,Nw+13),(Fi-13,Fi+13)); city(sc,t,cx,20,n=42,skip=sk); trees(sc,cx,20,n=42,skip=sk)
    if vis(A): home(sc,t)
    if vis(Bk): bankr(sc,t)
    if vis(Sh,14): shops(sc,t)
    if vis(So): sofas(sc,t)
    if vis(Ct): court(sc,t)
    if vis(Nw): advert(sc,t)
    if vis(Fi): finale(sc,t)
    return sc,add(e,add(shake(t,sgn,.25,.3),add(shake(t,dl,.3,.4),add(shake(t,sg2,.35,.4),shake(t,pri,.3,.4))))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],0,0),radius=20)
ONETAKE=1; SND=dict(fx=[("pop",.12),("up",scn)]+[("click",chg-.05+.16*i) for i in range(5)]+[("steps",pst-.35),("pop",pst+.45),("whoosh",b("b")),("ding",crd-.1),("coins",crd+.1),("whoosh",b("c")-.15)]+[("click",b("c")+.2+.42*i) for i in range(int(max(0,(sgn-b("c")-.3)/.42))+1)]+[("boom",sgn),("whoosh",snd_-.1),("ding",snd_+.3),("steps",shp-.2),("cheer",shp),("ding",two),("pop",tel),("pop",sof),("pop",gui),("coins",gui+.2),("whoosh",b("e")-.15),("flip",bil-.1),("boom",lat),("boom",inn),("cheer",lau),("whoosh",b("f")),("boom",b("f")+.5),("ding",eas),("pops",lwy-.1),("pop",pap),("flip",con-.2),("click",rds),("sad",rds+.4),("ding",i1),("ding",i2),("boom",i3),("horn",b("j")+.1),("coins",pay),("coins",mil),("boom",evr),("whoosh",rew-.3),("boom",sg2),("crash",sg2+.1),("whoosh",b("q")+.1),("ding",thi),("up",f45-.4),("horn",f45),("ding",cni-.15),("whoosh",b("l")-.3),("boom",dl),("cheer",dl+.1),("ding",nof),("coins",bck-.1),("whoosh",sue-.1),("boom",sue+.15),("coins",svn),("horn",fur),("crash",pri),("whoosh",nws-.3),("cheer",nws),("cheer",lov),("pop",rus),("whoosh",b("o")-.1),("ding",pea),("boom",ano-.2),("coins",ano),("pop",b("v")),("ding",red)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
