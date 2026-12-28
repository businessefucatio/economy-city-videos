import sys
from one import *
import stage
from props2 import *
b=lambda key:st(key); END=stage.TOTAL
W=lambda a,x,n=0:w(a,x,n)
tst=W("b","stamp"); ten=W("c","ten"); hun=W("c","hundred"); mad=W("d","mad"); rul=W("e","rules"); fif=W("e","fifty"); lim=W("f","limit"); bx=W("f","ten"); fty=W("g","forty"); trn=W("o","train"); trk=W("o","truck"); brf=W("s","fail"); rlb=W("s","rolls"); flp=W("s","flips"); fir=W("s","fire"); nop=W("t","nope"); grl=W("q","girl"); coa=W("r","coat"); f48=W("r","forty"); hou=W("u","fifteen"); two=W("y","two"); dsk=W("y","desk"); f15=W("x","fifteen"); los=W("h","losing"); stp=W("i","stop"); sgl=W("i","single"); see=W("j","see"); dbl=W("j","double"); chp=W("j","cheap"); jst=W("k","just"); bnk=W("l","bank"); uta=W("m","utah"); stl=W("m","still"); nrl=W("n","rule"); nob=W("n","not")
P,Q,M,D,O,V=0.,34.,78.,130.,162.,200.
def C(x,y,z,tx,ty,tz=-1.): return (x,y,z,tx,ty,tz)
c0=C(-.2,6.4,8.6,.3,5.6,-.2)
K_=[(0,)+c0,(b("a")+.9,)+C(-.1,6.8,10.6,.2,6.0),(b("b")+.1,)+C(.6,6.6,8.2,.6,5.6),(b("b")+1.1,)+C(-.3,7.6,17,.2,7.2),(b("c"),)+C(-.6,7.7,19.4,0,7.4),(hun+.25,)+C(0,8.4,21.5,0,8.2),(b("d")-.05,)+C(0,8.4,21.5,0,8.2),(mad,)+C(2.2,8.0,20.6,3.4,8.2,1.),(b("e"),)+C(-.4,8.4,16.6,.2,9.6),(fif+.3,)+C(0,8.4,17.4,.3,9.8),(b("q"),)+C(.4,8.4,19.5,.6,8.2),(grl,)+C(1.4,7.4,15.6,1.2,7.0),(f48,)+C(1.4,7.6,14.4,1.4,7.4),(coa,)+C(1.4,7.0,11.8,1.3,6.6),(b("f"),)+C(.6,6.8,12.6,.8,6.6),(lim+.1,)+C(.6,7.4,13.8,.8,7.6),(b("g")-.28,)+C(.6,7.5,13.6,.8,7.7),(b("g")+.26,)+C(Q-2,7.8,21.,Q,7.8),(b("g")+1.3,)+C(Q,8.6,22.5,Q,9.0),(fty+.6,)+C(Q+1,9.2,23.5,Q+.5,9.8),(b("o")-.3,)+C(Q+1,9.2,22.8,Q+.6,9.8),(b("o")+.32,)+C(M-11,8.,21,M-9,7.6),(trk-.7,)+C(M-6,8.,20.5,M-4,7.4),(trk+.25,)+C(M+8.5,8.6,24.5,M+9,7.6),(brf,)+C(M+9.6,8.4,22.5,M+10,7.4),(rlb+.35,)+C(M+4.5,8.8,25.5,M+4.5,7.8),(fir,)+C(M+2,8.6,25.5,M+1.2,7.8),(fir+.5,)+C(M+1.6,8.2,22.5,M+.8,7.4),(b("t"),)+C(M+2,8.8,25.5,M+2,8.2),(nop+.8,)+C(M+4,8.6,25.,M+5,8.0),(b("u"),)+C(D-2,8,19.,D,7.8),(hou+.4,)+C(D+1,7.4,15.6,D+1.6,7.8),(two,)+C(D,8.6,20.5,D,8.6),(dsk,)+C(D+1.,7.6,17.,D+1.4,7.4),(b("h")-.05,)+C(O-1,8,18.5,O,7.6),(los+.8,)+C(O+1,7.6,16.6,O+1.6,7.8),(b("i"),)+C(O-1,7.4,17.,O-1.,7.4),(stp,)+C(O-2,7.4,14.6,O-2.6,7.4),(sgl+.2,)+C(O-2,7.6,15.6,O-2.2,8.0),(see-.1,)+C(O,8.4,20.5,O,8.6),(chp+.2,)+C(O,8.6,21.2,O,8.8),(b("k"),)+C(V-5,6.8,13.,V-4.6,6.4),(jst+.5,)+C(V-4,7.2,15.,V-3.4,7.2),(bnk-.1,)+C(V,9.6,24.5,V,9.2),(bnk+.8,)+C(V,9.4,25.5,V,9.4),(f15+.1,)+C(V+3.6,8.6,16.5,V+3.4,9.8),(b("m")-.05,)+C(V+1,9.0,23.5,V+.6,9.2),(stl,)+C(V+.3,9.4,25.5,V+.2,9.6),(stl+.75,)+C(V+.4,9.4,25.2,V+.3,9.6),(b("n")+.35,)+C(V+22,7.8,19.,V+24,7.8),(nrl,)+C(V+24,8.6,21.5,V+24,9.4),(nob+.2,)+C(V+24,8.6,21.,V+24,9.4),(END,)+C(V+24.2,8.4,19.6,V+24.2,9.0)]
CAM=path(K_)
BR="B8472E"
def brk(sc,m,s=1.,stamp=False,face_=False):
    m=m@S(s); sc.bx(2.6,1.15,1.3,m,BR,.07); [sc.bx(.42,.06,.5,m@T(q,.57,0),"8E321F",.02) for q in(-.7,0,.7)]
    if stamp: sc.bx(.86,.86,.05,m@T(.75,.02,.66),"FFFFFF",.01); sc.panel(.74,.74,m@T(.75,.02,.70),k.label(("1c",),100,100,"2B6BF3","FFFFFF"),.7)
def pbox(sc,m,s=1.,tx="POST"):   # parcel
    m=m@S(s); sc.bx(2.3,1.7,1.9,m@T(0,.85,0),"C99556",.06); sc.bx(.34,1.74,1.94,m@T(0,.86,0),"EAD9B0",.02); sc.bx(.62,.62,.04,m@T(.75,1.2,.96),"FFFFFF",.01); sc.bx(.5,.5,.05,m@T(.75,1.2,.97),"2B6BF3",.01)
def postie(sc,m,kind="flat",pose=None): 
    h=k.person(sc,m,"1D4ED8",kind,1,pose,hat="cap",legs="1E293B"); return h
def horse(sc,m,ph):
    a=.6*sin(ph); sc.bx(3.6,1.7,1.4,m@T(0,3.1,0),"8A5A33",.2); [sc.bx(.42,2.3,.42,m@T(x,2.4,z)@RZ(s*a)@T(0,-1.15,0),"6E4526",.06) for x,z,s in((-1.4,.45,1),(-1.4,-.45,-1),(1.4,.45,-1),(1.4,-.45,1))]
    n=m@T(1.9,4.3,0)@RZ(-.5+.08*sin(ph*2)); sc.bx(.9,2.2,.8,n,"8A5A33",.12); sc.bx(1.7,.95,.85,n@T(.6,1.2,0)@RZ(.35),"8A5A33",.14); sc.bx(.25,2.3,.5,n@T(-.5,.3,0),"3A2418",.05); [sc.sp(.13,.16,.06,n@T(.5,1.45,z),"14161F") for z in(-.46,.46)]; [sc.bx(.2,.5,.2,n@T(.1,1.9,z),"8A5A33",.05) for z in(-.25,.25)]; sc.bx(.3,1.8,.3,m@T(-1.95,2.9,0)@RZ(-.35),"3A2418",.08)
def wheel(sc,m,r,a,c="6B3E1F"): sc.cy(r,.3,m@RX(pi/2),c,n=22); sc.cy(r*.72,.34,m@RX(pi/2),"D9B07A",n=22); [sc.bx(r*1.7,.16,.36,m@RZ(a+i*pi/3),c,.02) for i in range(3)]
def wagon(sc,m,ph,n=9):
    sc.bx(6.6,.5,3.0,m@T(0,1.9,0),"8A5A33",.05); [wheel(sc,m@T(x,1.1,1.6),1.1,-ph) for x in(-2.2,2.2)]; [pbox(sc,m@T(-2.1+2.1*(i%3),2.1+1.65*(i//3),.1*sin(i))@RZ(.03*sin(ph*2+i)),.88) for i in range(n)]
def ptruck(sc,m,ph): 
    sc.bx(2.4,2.6,3.0,m@T(3.6,2.4,0),"DC2626",.2,spec=.8); sc.bx(.1,1.1,2.3,m@T(4.85,3.0,0),"BFE8FF",.03); sc.bx(1.4,1.4,2.6,m@T(5.3,1.7,0),"DC2626",.2,spec=.8); sc.bx(7.4,.5,3.2,m@T(-.8,1.6,0),"3B3F4A",.05); [wheel(sc,m@T(x,.95,1.6),.95,-ph,"1B1D24") for x in(-2.8,4.6)]; [pbox(sc,m@T(-3.2+2.2*(i%3),1.85+1.65*(i//3),0),.9) for i in range(9)]
def train_(sc,m,ph):
    sc.bx(5.4,2.4,2.8,m@T(3.2,2.7,0),"166534",.2,spec=.8); sc.cy(1.25,3.8,m@T(4.6,3.1,0)@RZ(pi/2),"22A45D",n=22); sc.bx(2.2,4.0,3.0,m@T(1.2,3.4,0),"166534",.12); sc.bx(2.7,.35,3.4,m@T(1.2,5.5,0),"FFC928",.05); sc.bx(1.3,1.3,.1,m@T(1.2,4.1,1.55),"BFE8FF",.03); sc.cy(.45,1.6,m@T(5.6,4.9,0),"14161F",n=14)
    [wheel(sc,m@T(x,.95,1.5),.95,-ph,"14161F") for x in(1.2,3.4,5.6)]; [sc.sp(.6+.25*i,.6+.25*i,.6,m@T(5.4-1.1*i-.6*sin(ph+i),6.4+.8*i,0),"FFFFFF") for i in range(4)]
    sc.bx(6.6,.6,3.0,m@T(-3.8,1.6,0),"3B3F4A",.05); [wheel(sc,m@T(x,.8,1.5),.8,-ph,"14161F") for x in(-5.8,-1.8)]; [pbox(sc,m@T(-5.8+2.1*(i%3),1.9+1.65*(i//3),0),.88) for i in range(9)]
def office(sc,t):
    sc.bx(20,17,.6,T(0,8.5,-7.4),"F6E3C5",.05); sc.bx(20,.3,15,T(0,0,-.6),"A9713F",.03); [sc.bx(.5,17,.3,T(q,8.5,-7.0),"C9974E",.03) for q in(-9.4,9.4)]
    e=b("e")-.12; showr=e<t<b("q")+.1; gi=b("q")-.05<t<b("f")-.02
    if not showr and not (t>f48-.15): board(sc,T(0,13.9,-6.8),("POST OFFICE",),"1D4ED8",11.4,2.6)
    for i in range(15): x=-7.5+(i%5)*1.05-0; sc.bx(.95,.95,.5,T(x,8.0+1.05*(i//5),-6.9),("E7D3AE","D9BF90")[i%2],.05); sc.bx(.6,.15,.12,T(x,8.0+1.05*(i//5),-6.6),"8A5A33",.02)
    sc.bx(11,3.8,2.2,T(1.0,1.9,-.6),"8A5A33",.08); sc.bx(11.6,.4,2.8,T(1.0,4.0,-.6),"C08A4E",.06)
    # postman
    sh=mad-.5<t<b("e") or hun<t<b("d") or grl-.3<t<b("f"); q=E_(t,tst-.22,tst)-E_(t,tst+.12,tst+.4)
    postie(sc,T(3.9,.35,-2.6)@RY(-.25),"shock" if sh else "flat",UP if hun<t<b("d") else dict(la=(1.0,.1,.7),ra=(2.6-1.5*q if tst-.3<t<tst+.4 else 1.0,-.1,.4)))
    f=b("f")-.1
    if gi:
        q_=B(t,grl-.45,.22); sc.bx(3.6,.35,2.6,T(1.2,4.45,.2),"9AA2B2",.08)
        for i,(x,fn) in enumerate(((-3.4,"egg"),(-1.6,"pump"))):
            g=min(1.05,B(t,W("q","post")+.0+.2*i,.2)); 
            if g>.02: (sc.sp(.55*g,.75*g,.55*g,T(x,5.0,.1),"FFF7E0"),sc.bx(.5,.5,.06,T(x,5.0,.62),"2B6BF3",.01)) if fn=="egg" else (sc.sp(.95*g,.75*g,.9*g,T(x,4.95,.1),"F97316"),sc.cy(.13,.5,T(x,5.8,.1),"3FA34D"),sc.bx(.5,.5,.06,T(x+.1,5.0,.98),"2B6BF3",.01))
        if q_>.02:
            m=T(1.2,4.6+.25*abs(sin(t*7))*(t<f48),.2)@S(min(1.06,q_)*.72); k.person(sc,m,"EC4899","happy",0,dict(la=(2.4+.4*sin(t*9),.1,.5),ra=(.3,.1,.5)) if t<coa-.3 else dict(la=(.3,.1,.3),ra=(.3,.1,.3)),hat="bun",hair="D9A441",legs="F9A8D4")
            for i,(x,y) in enumerate(((-.42,2.9),(.42,2.9),(-.42,3.6),(.42,3.6))):
                g=B(t,coa-.45+.12*i,.12); g>.02 and (sc.bx(.62*min(1.2,g),.62*min(1.2,g),.06,m@T(x,y,.62),"FFFFFF",.01),sc.bx(.48*min(1.2,g),.48*min(1.2,g),.08,m@T(x,y,.62),"2B6BF3",.01))
        t>f48-.1 and board(sc,T(1.2,12.0,-2.4)@S(max(.02,min(1.06,B(t,f48-.1)))),("48 lb",),"16A34A",5.2,2.3)
    elif t<f:
        s=1.+.12*B(t,tst,.2)*(t<tst+.3); brk(sc,T(.4,4.85,.2)@RY(.12*sin(t*2)),1.05*s,t>tst)
        if tst-.3<t<tst+.12: sc.bx(.5,1.8,.5,T(1.2,5.9+1.6*(1-q),1.2)@RX(.3),"6B3E1F",.1); sc.bx(1.1,.35,.8,T(1.2,5.0+1.6*(1-q),1.2),"14161F",.08)
        puff(sc,t,tst,(1.2,5.2,1.2),10,"FFFFFF",4)
        if t>ten-.1:
            for i in range(10):
                g=B(t,ten-.1+.025*i,.18); g>.02 and brk(sc,T(-3.3+ (i%2)*.2,.6+1.05*(i//2) if 0 else 4.85+.95*(i//4)+0,-.4)@T(1.5*(i%4)-1.2 if i//4<1 else 1.5*(i%4)-.6,0,-.3)@S(min(1.1,g)*.62))
        if t>hun-.1:
            for i in range(70):
                g=min(1,max(0,(t-hun+.1-.006*i)/.22)); r=i//10; x=-8.4+(i%10)*1.86+(r%2)*.5
                if g>0: brk(sc,T(x,.55+1.05*r+9*(1-g)**2,-4.9)@RZ(.4*(1-g)),.7)
    else:
        # box on scales with 10 bricks going in
        sc.bx(3.4,.35,2.4,T(1.0,4.5,.2),"9AA2B2",.08); op=t<lim-.25
        if op:
            sc.bx(3.0,.12,2.0,T(1,4.8,.2),"C99556",.02); [sc.bx(3.0,1.7,.12,T(1,5.6,.2+z),"C99556",.02) for z in(-1.,)]; [sc.bx(.12,1.7,2.0,T(1+q*1.5,5.6,.2),"C99556",.02) for q in(-1,1)]; sc.bx(3.0,.7,.12,T(1,5.1,1.2),"C99556",.02)
            for i in range(10):
                g=min(1,max(0,(t-f-.075*i)/.2)); 
                if g>0: brk(sc,T(1+(-.62 if i%2 else .62),5.05+.36*(i//2)+7*(1-g)**2,.2)@RZ(1.*(1-g)),.42)
        else: pbox(sc,T(1.0,4.7,.2)@S(min(1.1,.7+.3*B(t,lim-.25,.18))),1.3)
        lb=int(5*min(10,max(0,(t-f)/.075))) - (1 if t>lim-.3 else 0); board(sc,T(1.0,9.5,-1.6),("%d lb"%lb,),"16A34A" if t>lim-.3 else "14161F",5.2,2.2); t>lim-.2 and drop(sc,t,lim-.15,1.0,12.2,-1.4,("OK!",),"F59E0B",3.6,2.0)
    if showr:
        s=max(.02,min(1.06,B(t,e+.05))); m=T(0,11.8,-3.4)@S(s*.74); sc.bx(13.4,8.2,.6,m,"7C2D12",.12); sc.bx(12.6,7.5,.5,m@T(0,0,.12),"FFF7E0",.05); sc.bx(.14,7.5,.56,m@T(0,0,.13),"C9A56B",.02)
        sc.panel(5.6,2.0,m@T(-3.1,2.4,.42),k.label(("THE RULES",),560,200,"FFF7E0","14161F"),.6); [sc.bx(4.8-.6*(i%2),.22,.05,m@T(-3.1-.3*(i%2),.8-.8*i,.4),"B9AE92",.01) for i in range(5)]
        t>W("e","anything")-.1 and sc.panel(5.6,2.4,m@T(3.1,2.0,.42),k.label(("POST","ANYTHING"),560,240,"FFF7E0","16A34A"),.7); t>fif-.2 and sc.panel(5.6,2.6,m@T(3.1,-1.4,.42),k.label(("UNDER","50 lb"),560,260,"FFD23F","14161F"),.7)
    up=mad-.7<t<b("e")
    if hun-.2<t<b("e"):
        for i in range(3): civ(sc,i+1,T(5.6+1.9*i,.3*abs(sin(t*9+i)),3.0+.5*(i%2))@RY(-.7),"shock",dict(la=(1.6,.1,.6),ra=(2.6,.1,1.2)))
        t>mad-.2 and bubble(sc,T(5.0,10.6,3.0)@S(max(.02,min(1.08,B(t,mad-.2)))),("HE'S","LOST IT"),"FFFFFF","DC2626",5.0,2.9)
    act=t<tst; wh=ten-.4<t<hun+.2
    dave(sc,T(-3.6,.35*abs(sin(t*9))*(rul<t<b("q") or t>lim),2.2)@RY(.45),"happy" if t>1.2 else "smirk",UP if t>lim-.1 else dict(la=(.5,.1,.5),ra=(1.9+.15*sin(t*8),.0,.4)) if not wh else dict(la=(1.7+.3*sin(t*20),0,.4),ra=(1.7-.3*sin(t*20),0,.4)))
def depot(sc,t):
    X=Q; n=int(150*E_(t,b("g")-.2,fty+.7)) if t>b("g")-.2 else 0
    sc.bx(22,.3,12,T(X,.05,-2),"9AA2B2",.03)
    for i in range(min(n+1,150)):
        r=0; j=i; wd=9
        while j>=wd*2: j-=wd*2; r+=1; wd=max(3,wd-1)
        x=X-(wd-1)*1.2+2.4*(j%wd); z=-4.+(j//wd)*2.1; g=1 if i<n else (150*E_(t,b("g")-.2,fty+.7))%1
        r<8 and pbox(sc,T(x,.2+1.72*r+8*(1-g),z)@RY(.08*sin(i*5)),1.)
    tn=min(37.5,37.5*E_(t,b("g")+.1,fty+.6)); board(sc,T(X,15.6,2.),(("%d TONS"%round(tn)) if t<fty+.6 else "37 TONS!",),"DC2626" if tn>20 else "F59E0B",9.6,2.9)
    postie(sc,T(X+7.4,0,4.0)@RY(-.5),"shock",dict(la=(2.6,.2,.8+.4*sin(t*12)),ra=(2.6,-.2,.8-.4*sin(t*12))))
    run_=(t*3)%2.4; dave(sc,T(X-7.6+.3*sin(t*7),.4*abs(sin(t*9)),4.2)@RY(.6),"happy",dict(la=(2.0,.0,.4),ra=(2.0+.5*sin(t*14),.0,.4))); 
    [pbox(sc,T(X-6+ (6+3*H(i))*v,5+7*sin(pi*v),3-4*v)@RZ(6*v)) for i in range(7) for v in[((t-b("g"))*1.5+i/7)%1] if b("g")-.3<t<fty+.7]
def hills(sc,t):
    for i in range(7): x=M-24+9*i; h=15+7*H(i+2); sc.cy(9.5,h,T(x,h/2-.2,-21-3*(i%2)),("7E8FA8","8FA0B8","6F819B")[i%3],.05,n=5); sc.cy(3.2,h*.32,T(x,h*.865-.2,-21-3*(i%2)+.3),"FFFFFF",.05,n=5)
    u=t-b("o"); sc.bx(60,.12,2.2,T(M,.12,-3.4),"8A7A66",.02); [sc.bx(60,.16,.2,T(M,.24,-3.4+z),"6B7280",.02) for z in(-.9,.9)]
    train_(sc,T(M-13+3.*u,.1,-3.4),t*9); 
    uu=min(t,brf)-b("o"); x=M+3.+2.0*uu-10*E_(t,rlb-.15,flp+.3); fl=1.62*E_(t,flp-.05,flp+.4); ph=t*9 if t<brf else -t*14 if t<flp+.3 else 0
    tm=T(x,.15+1.6*sin(fl)+.9*sin(pi*fl/1.62),2.4)@RZ(.14*(1-E_(t,flp,flp+.3)))@RX(-0)@RZ(fl if 0 else 0)@RX(fl*.98); ptruck(sc,tm,ph)
    if t>flp:
        for i in range(26):
            q=min(1,(t-flp-.012*i)/.55); 
            if q>0: brk(sc,T(x-6+12*H(i)*1.,.5+(3.2+3*H(i+3))*4*q*(1-q)+.5*(i%2)*(q>=1),3.8+3.2*H(i+5)*q)@RY(i)@RZ(5*q*(1-q)*3),.6)
    fire(sc,t,x+.5,1.6,2.6,1.9*E_(t,fir-.15,fir+.3),22)
    if t>flp-.6: postie(sc,T(x+9.4,.45*abs(sin(t*13)),4.4)@RY(-.9),"shock",UP)
    t>b("t")-.3 and [wagon2(sc,T(M+30-9*(t-b("t"))*1.+ -14*i+0,.12,6.6),t*7) for i in range(0)]
    if t>b("t")-.2:
        for i in range(3): ptruck(sc,T(M-10+13*(t-b("t"))-13*i,.1,-.6)@S(.95),t*12)
        board(sc,T(M+4,14.2,-8),("400 MILES",),"F97316",10.,2.8)
def desk_(sc,t):
    X=D; sc.bx(20,17,.6,T(X,8.5,-7.4),"F6E3C5",.05); sc.bx(20,.3,15,T(X,0,-.6),"A9713F",.03); t<two-.1 and board(sc,T(X,15.,-6.8),("VERNAL POST OFFICE",),"1D4ED8",12.4,2.2)
    sc.bx(6.2,3.2,2.4,T(X+1.4,1.6,.2),"8A5A33",.08); sc.bx(6.7,.35,2.8,T(X+1.4,3.4,.2),"6B3E1F",.05)
    hr=(t*1.6)%1*2*pi if t>hou-.3 else .5; m=T(X-5.4,10.6,-6.6); sc.cy(1.9,.3,m@RX(pi/2),"FFFFFF",n=30); sc.bx(.2,1.4,.12,m@T(0,0,.3)@RZ(-hr)@T(0,.7,0),"14161F",.02); sc.bx(.26,.95,.12,m@T(0,0,.3)@RZ(-hr/3)@T(0,.45,0),"DC2626",.02)
    t>hou-.1 and t<two and drop(sc,t,hou-.1,X+3.2,10.8,-5.4,("15 HOURS",),"F97316",7.6,2.4); t>two-.1 and drop(sc,t,two-.1,X+.4,14.2,-3.6,("2 TONS A DAY",),"DC2626",10.4,2.6)
    postie(sc,T(X+1.4,.5,-1.8),"flat" if t<two else "shock",dict(la=(1.5+.7*sin(t*17),.1,.6),ra=(1.5-.7*sin(t*17),-.1,.6)) if t<dsk-.2 else UP)
    n=int(8+70*E_(t,two-.2,dsk+.2)) 
    for i in range(n):
        g=min(1,max(0,(t-two-.013*(i-8))/.25)) if i>=8 else 1; r=i//9 if i<54 else 6; x=X-8.6+2.15*(i%9)
        if i<54: pbox(sc,T(x,.15+1.72*r+8*(1-g),-4.9),1.)
        else: j=i-54; pbox(sc,T(X-3.4+1.9*(j%6),(3.6 if j//6<1 else 5.3 if j//6<2 else 7.0 if j//6<3 else 8.7)+7*(1-g),.5+.1*sin(i)),.88)
def boss(sc,t):
    X=O; sc.bx(22,18,.6,T(X,9,-7.4),"CBD8EA",.05); sc.bx(22,.3,15,T(X,0,-.6),"6B4A33",.03); sc.bx(6.4,3.4,2.4,T(X+3.2,1.7,-.4),"8A5A33",.08); sc.bx(6.9,.35,2.9,T(X+3.2,3.55,-.4),"6B3E1F",.05)
    j=t>see-.15
    k.person(sc,T(X+3.4,.6,-2.6)@RY(-.2),"1E3A8A","shock" if t<b("i") else "angry",3,dict(la=(2.7,.1,.5+.3*sin(t*12)),ra=(2.7,-.1,.5-.3*sin(t*12))) if t<b("i") else dict(la=(1.2,0,.6),ra=(1.2,0,.6)),hair="E5E7EB",extra="stache",hat="top")
    if not j:
        [bundle(sc,T(X+3+(1.4+3*H(i))*q*(1 if i%2 else -1),4+10*q,-1.4+3*H(i+2))@RZ(q*6+i)@S(.8)) for i in range(12) for q in[((t-los)*.8+i/12)%1] if los-.2<t<sgl-.3]
        t<b("i")-.0 and drop(sc,t,los-.1,X+1.4,14.2,-5.4,("LOSING MONEY!",),"DC2626",12.4,2.8)
        t>=sgl-.4 and drop(sc,t,sgl-.4,X-2.4,13.4,-5.4,("RULES BROKEN: 0",),"16A34A",9.4,2.3)
    else:
        t<dbl-.4 and drop(sc,t,b("j")+.15,X,13.4,-4,("WHY?!",),"8B45E0",8.0,3.6,wob=.25); drop(sc,t,dbl-.35,X-3.0,13.6,-4,("DELIVERY","$2.50"),"DC2626",5.7,4.2); drop(sc,t,chp-.55,X+3.0,13.6,-4,("POST","$1.05"),"16A34A",5.7,4.2)
    ps=dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if b("i")-.1<t<see else dict(la=(.5,.1,.5),ra=(1.7+.1*sin(t*8),0,.4)) if not j else dict(la=(2.3,.0,.8),ra=(2.3,0,.8))
    dave(sc,T(X-3.8,.25*abs(sin(t*8))*(t>b("i")),2.0)@RY(.3),"smirk" if t<b("i") else "happy",ps)
    not j and [pbox(sc,T(X-8.4+.1*i,.1+1.72*i,-3.4)@RY(.1*sin(i*4))) for i in range(5)]
def bank_(sc,t):
    X=V; q=E_(t,b("k")+.35,bnk-.02); t0=b("k")+.35; W_=9; R_=14
    sc.bx(22,.35,13,T(X,.05,-3),"C9CDD4",.05)
    for r in range(R_):
        for i in range(W_):
            h=(r*W_+i)/(R_*W_); g=min(1,max(0,(t-t0-h*(bnk-.35-t0))/.28)); x=X-6.9+1.72*i+(r%2)*.42-.2
            if abs(x-X)<1.9 and r<7: continue
            if g>0: brk(sc,T(x,.6+.8*r+12*(1-g)**2,-4.6+4*(1-g))@RZ(2*(1-g)),.665)
    if t>bnk-.5: 
        s=min(1.05,B(t,bnk-.45)); [sc.cy(.62,10.4*s,T(X+q_,5.2*s,-3.3),"FFF7E0",n=20) for q_ in(-6.2,-3.,3.,6.2)]; sc.bx(16.8*s,1.5,3.2,T(X,12.2,-4.2),"FFF7E0",.08); sc.bx(15.4,11.4,.3,T(X,5.9,-4.95),"E8D8C3",.02); sc.bx(3.2,5.6*s,.5,T(X,2.9*s,-4.3),"6B3E1F",.08); [sc.sp(.17,.17,.17,T(X+z,2.9,-3.95),"FFC928") for z in(-.3,.3)]
    if t>bnk-.12: board(sc,T(X,14.4,-3.4)@S(max(.02,min(1.1,B(t,bnk-.12,.2)))),("BANK",),"16A34A",9.6,3.4)
    if t<bnk: 
        for i in range(14):
            g=E_(t,b("k")+.4+.05*i,b("k")+.8+.05*i); g<1 and pbox(sc,T(X-8.4+2.4*(i%7),.2+1.72*(i//7),1.2)@S(1-g))
    puff(sc,t,bnk,(X,1.5,-2),26,["F6E3C5","FFFFFF"],10); conf(sc,t,bnk,X,-1,56)
    if b("x")-.05<t<b("m"): drop(sc,t,f15,X+3.6,17.4,-2.2,("15,000 BRICKS",),"B8472E",8.0,2.1)
    if t>b("m")-.1:
        t<stl-.15 and drop(sc,t,uta-.1,X,17.7,-2.8,("UTAH, 1916",),"1E3A8A",9.0,2.3); drop(sc,t,stl-.1,X,17.7,-2.8,("STILL THERE!",),"F97316",9.6,2.3); u=t-stl; 0<u and car(sc,T(X-14+14*u,.1,7.6)@RY(pi/2),"2B6BF3",ph=t)
    dave(sc,T(X-3.6,.5*abs(sin(t*10))*(t>bnk),2.6)@RY(.25),"smirk" if t<bnk-.1 else "happy",CHEER(t) if t>bnk-.05 else dict(la=(.4,.1,.5),ra=(2.4,.1,.6+.2*sin(t*8))))
    if t>bnk+.1: [civ(sc,i+2,T(X+4.6+2*i,.45*abs(sin(t*11+i)),2.4)@RY(-.3),"shock" if t<b("m") else "happy",UP) for i in range(2)]
def last(sc,t):
    X=V+24; sc.bx(18,17,.6,T(X,8.5,-7.4),"F6E3C5",.05); sc.bx(20,.3,14,T(X,0,-.6),"A9713F",.03)
    s=max(.02,min(1.06,B(t,nrl-.35)))
    t>nrl-.4 and board(sc,T(X-.0,14.4,-5.4)@S(s),("NEW RULE:",) if t<nob-.1 else ("NEW RULE:","NO POSTING","BUILDINGS"),"DC2626",11.6,3. if t<nob-.1 else 6.4)
    k.person(sc,T(X-4.,.0,.2)@RY(.45),"1E3A8A","angry",3,dict(la=(.4,.1,.5),ra=(1.75+.12*sin(t*16),.1,.2)),hair="E5E7EB",extra="stache",hat="top")
    from items import hous
    dave(sc,T(X+2.6,0,1.8)@RY(-.4),"happy" if t<nob-.05 else "shock",dict(la=(2.9,.0,.25),ra=(2.9,.0,.25)))
    m=T(X+2.6,6.85+.12*sin(t*9),1.6)@RY(-.3); hous(sc,m,.42); sc.bx(.9,.9,.06,m@T(-.62,1.15,.88)@S(.8),"FFFFFF",.01); sc.bx(.72,.72,.08,m@T(-.62,1.15,.89)@S(.8),"2B6BF3",.01)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; vis=lambda x,r=10:abs(x-cx)<13+r
    land(sc,90,L=700); clouds(sc,t,cx); sk=((-13,13),(M-36,M+36),(D-13,D+13),(O-13,O+13),(V-12,V+36)); city(sc,t,cx,20,n=40,skip=sk); trees(sc,cx,20,n=40,skip=((-12,12),(Q-13,Q+13),(M-30,M+30),(D-12,D+12),(O-12,O+12),(V-11,V+35)))
    if vis(P): office(sc,t)
    if vis(Q): depot(sc,t)
    if vis(M,24): hills(sc,t)
    if vis(D): desk_(sc,t)
    if vis(O): boss(sc,t)
    if vis(V): bank_(sc,t)
    if vis(V+24): last(sc,t)
    return sc,add(e,add(shake(t,tst,.18,.25),add(shake(t,hun+.2,.3,.4),add(shake(t,bnk,.45,.5),shake(t,nob,.3,.35))))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],0,0),radius=20)
ONETAKE=1; SND=dict(fx=[("pop",.12),("boom",tst),("whoosh",b("c")-.1),("pop",ten),("boom",hun+.05),("crash",hun+.15),("horn",mad),("flip",b("e")-.05),("ding",W("e","anything")),("pop",fif)]+[("click",b("f")-.1+.075*i+.18) for i in range(10)]+[("boom",lim-.25),("ding",lim)]+[("whoosh",b("g")-.25)]+[("pop",b("g")+.13*i) for i in range(14)]+[("crash",fty+.4),("whoosh",b("o")-.2),("ding",W("q","post")),("pop",grl-.4),("cheer",grl),("ding",f48)]+[("click",coa-.45+.12*i) for i in range(4)]+[("machine",trn-.6),("horn",trk),("up",brf),("whoosh",rlb),("crash",flp+.1),("boom",flp+.3),("boom",fir),("pop",nop),("steps",nop+.2),("whoosh",b("u")-.2),("ding",hou),("pops",two-.1),("pops",two+.5),("crash",dsk)]+[("whoosh",b("h")-.2),("sad",los),("pop",f15),("horn",stp),("ding",sgl),("pop",dbl-.35),("coins",chp-.5),("whoosh",b("k")-.15)]+[("click",b("k")+.45+.05*i) for i in range(int((bnk-b("k")-.6)/.05))]+[("boom",bnk),("cheer",bnk),("coins",bnk+.15),("pop",uta-.1),("ding",stl),("whoosh",b("n")-.25),("boom",nrl-.3),("crash",nob),("sad",nob+.3)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
