import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Hm,G,Pl,He,Q_,Ck,Tn,Pd,Fr=0.,90.,150.,210.,255.,300.,350.,420.,480.,530.
OR="F07A1A"
wlk=W("a","walks"); stn=W("a","stands"); pho=W("a","photo"); big=W("b","biggest"); dpl=W("b","doesn't"); nt=W("c","not"); job=W("c","job"); kit=W("d","kit"); nam=W("d2","name"); his=W("d2","his",1); fol=W("e","folds"); ser=W("e","serious")
spo=W("f","spots"); poi=W("f","points"); who=W("f","who's"); shu=W("g","shut"); nop=W("h","nope"); fla=W("i","flash"); twe=W("i","twelve"); ele=W("i","eleven"); wat=W("j","watches"); how=W("k","how"); sec=W("k","security"); snk=W("l","sneak"); wk2=W("l","walked"); mts=W("l","mates")
tel=W("m","telly"); trk=W("n","tracksuit"); ful=W("n","full"); two=W("o","two"); one=W("o","one"); her=W("p","hero"); stp=W("p","stopped"); sto=W("q","stop"); eng=W("r","england"); toi=W("r","toilets"); wo_=W("r2","walked"); phn=W("r2","phone")
gam=W("s","game"); cen=W("s","centre"); win=W("t","winner's"); gra=W("t","grand"); nor=W("u","wasn't"); mun=W("v","munich"); t01=W("v","two"); ran=W("w","ran"); ban=W("w","banned"); lif=W("w","life"); hrs=W("x","harsh"); tm2=W("x","team")
CAM=autocam([(0,A-6.2,17.5,5.4,1.3,1.0),(stn-.35,A+.2,25,6.6,1.8),(b("b")-.1,A,30,9.2,2.6),(dpl-.3,A+4.0,17,5.4),(b("c")-.1,Hm,19,5.6),(W("c","he",0)-.1,Hm-.6,16.5,5.2),(b("d")-.1,A+4.6,16.5,5.0),(b("d2")-.05,A+4.6,13.8,4.6),(b("e")-.1,A+3.8,16,5.0),(ser-.25,A+4.4,11.5,4.9),
(b("f")-.1,A+2.9,18.5,5.6),(who-.1,A+2.2,16.5,5.6),(b("g")-.1,A+3.6,15.5,5.4),(b("h")-.1,A+9.0,19,5.6),(nop-.3,A+9.0,16.5,5.2),(b("i")-.42,A+40,19,5.4),(W("i","and")-.0,A,24.5,7.2),(ele-.4,A+2.6,18.5,5.8),(b("j")-.1,A+4,20,5.6),(W("j","and")-.05,A,18.5,8.6),
(b("k")-.1,G,21.5,6.6),(b("l")-.1,G-.6,18,5.4),(W("l","he",1)-.1,G,21,6.0),(b("m")-.1,G+1,18,5.6),(b("n")-.1,A+9.0,18.5,5.6),(ful-.25,A+9.0,15.5,5.0),(b("o")-.1,Pl,19,6.4),(W("o","for")-.1,Pl,17,6.2),(b("p")-.1,He,20,6.6),(W("p","an")-.1,He,17.5,6.6),(b("q")-.1,Q_,19,5.0),
(b("r")-.1,Ck,19,5.9),(W("r","and")-.1,Ck,16.5,5.3),(b("r2")-.1,Ck+30,22,6.4),(W("r2","and")-.1,Ck+30,17.5,5.6),(b("s")-.1,Tn,23,6.6),(cen-.3,Tn,26,7.6),(b("t")-.1,Pd,21,7.0),(gra-.2,Pd,19,7.0),(b("u")-.1,Pd+1.2,19.5,6.0),
(b("v")-.1,Fr,21,7.4),(mun-.3,Fr,23,8.0),(b("w")-.1,A-2,20,5.6),(W("w","so")-.1,G,20,6.2),(lif-.3,G,18,6.0),(b("x")-.1,G,17,5.8),(W("x","he's")-.1,Fr,20.5,7.0),(tm2-.1,Fr+2.0,14.5,7.9)],END)
CAM0=CAM; DX=lambda t:-6.8+11.7*cl(t/(stn+.2))
def CAM(t):
    c=np.array(CAM0(t),float)
    if t<stn+.3: w_=1-E_(t,stn-.25,stn+.2); c[0]=c[0]*(1-w_)+(DX(t)+2.2)*w_; c[3]=c[3]*(1-w_)+(DX(t)+1.0)*w_
    return c
def arms(sc,h,c,sk): q=h@T(0,-.66,0); [(sc.bx(1.9,.56,.5,q@T(-s_*.25,-1.32+s_*.16,.72+.12*s_)@RZ(s_*.16),c,.08),sc.bx(.5,.54,.48,q@T(-s_*1.22,-1.32,.74+.12*s_)@RZ(s_*.16),sk,.1)) for s_ in(-1,1)]
FOLD=dict(la=(.12,.02,3.1),ra=(.12,.02,3.1)); CR=dict(ll=(1.45,1.5),rl=(1.45,1.5)); KNEE=dict(la=(.8,-.05,.5),ra=(.8,-.05,.5))
def back7(sc,h,nm="HERO",n="7"): q=h@T(0,-.66,0)@T(0,-.975,-.52)@RY(pi); plate(sc,q@T(0,.55,0),1.7,.5,(nm,),OR,"FFFFFF",.3,150); plate(sc,q@T(0,-.3,0),1.2,1.1,(n,),OR,"FFFFFF",.3,150)
def fb(sc,i,m,kind="flat",pose=None,num=None,c=OR,**q):   # footballer in the orange kit
    h=k.person(sc,m,c,kind,(i*3+1)%5,pose,hair=HAIR[(i*2+1)%5],legs="FFFFFF",**q); t0=h@T(0,-.66,0); plate(sc,t0@T(0,-.8,.515),.7,.75,(str(num or i+2),),c,"FFFFFF",.3,150); return h
def dv(sc,m,kind="smirk",pose=None,back=False,**q):
    h=k.person(sc,m,OR,kind,0,pose,hat="cap",hair="5B2A12",legs="FFFFFF",**q); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("DAVE",),300,120,"FFFFFF","14161F"),.3); back and back7(sc,h); pose is FOLD and arms(sc,h,OR,"F1C39B"); return h
def trackd(sc,m,kind="smirk",pose=None): h=k.person(sc,m,"1F2A5A",kind,0,pose,hat=None,hair="5B2A12",legs="1F2A5A"); t0=h@T(0,-.66,0); sc.bx(.1,1.9,.04,t0@T(0,-.97,.52),"FFFFFF",.01); sc.bx(1.4,.42,1.4,h@T(0,.62,0),OR,.14); sc.bx(1.2,.1,.6,h@T(0,.46,.9),OR,.04); [sc.bx(.06,1.8,.5,t0@T(q*1.01,-.97,0),"FFFFFF",.01) for q in(-1,1)]; return h
def stew(sc,i,m,kind="flat",pose=None): h=k.person(sc,m,"D9E021",kind,(i*2)%5,pose,hair="14161F",legs="17171C"); t0=h@T(0,-.66,0); plate(sc,t0@T(0,-.75,.52),1.75,.5,("SECURITY",),"14161F","FFFFFF",.4,170); pose is FOLD and arms(sc,h,"D9E021",k.SK[(i*2)%5]); return h
def ball_(sc,m,s=.55): m=m@S(s); sc.sp(1,1,1,m,"FFFFFF",spec=.7); [sc.sp(.36,.36,.2,m@RY(a)@RX(b_)@T(0,0,.88),"14161F") for a,b_ in((0,0),(1.3,.4),(-1.3,-.3),(2.6,.2),(0,1.2),(.6,-1.1),(3.6,-.7))]
def stand(sc,X,t,z=-15,rows=6,n=17,cols=(OR,"FFFFFF","F59E0B","1F2A5A"),jump=.25,base="334155"):
    for r_ in range(rows):
        y=2.4+1.55*r_; zz=z-1.7*r_; sc.bx(n*1.75+2,1.6,1.8,T(X,y-1.0,zz),base if r_%2 else "475569",.02)
        for i in range(n):
            x=X+(i-(n-1)/2)*1.75+.4*(r_%2); j=i*7+r_*13; yy=y+jump*abs(sin(t*(5+3*H(j))+j)); sc.bx(1.05,1.15,.7,T(x,yy+.35,zz),cols[j%len(cols)],.08); sc.bx(.72,.72,.72,T(x,yy+1.3,zz),k.SK[(j*3)%5],.1); sc.bx(.78,.26,.78,T(x,yy+1.65,zz-.03),HAIR[j%5],.08)
    sc.bx(n*1.75+4,1.7,.3,T(X,.85,z+1.3),"1E3A8A",.03)
def pitch(sc,X,L=90,c=("4CAF3F","58BF49")): [sc.bx(6.02,.12,60,T(X-L/2+6*i,.0,2),c[i%2],0,spec=0) for i in range(int(L/6)+1)]; sc.bx(L,.03,.25,T(X,.08,-10.5),"FFFFFF",0)
def light(sc,x,z): sc.cy(.35,20,T(x,10,z),"64748B",n=10); [sc.sp(.55,.55,.3,T(x-1.6+1.6*(i%3),19+1.3*(i//3),z+.4),"FFFFFF",emis=1.4) for i in range(6)]
TEAMX=[-4.6,-2.75,-.9,.95,2.8]
def team(sc,X,t,sad=False,gone=(),wob=1.,front=True,point=0,look=0.):
    for i,x in enumerate(TEAMX+[-6.45]):
        if i in gone: continue
        pz=dict(la=(.05,.1,.1),ra=(.05,.1,.1)); kd="flat"; ry=0.
        if i==4 and point: pz=dict(la=(.05,.1,.1),ra=(1.55+.1*sin(t*16),.75,.05)); kd="angry"; ry=.45
        elif look: ry=look*(.3 if i%2 else .15); kd="shock" if i==3 else "flat"
        fb(sc,i,T(X+x,.03*sin(t*3+i)*wob+.05,-1.2)@RY(ry),kd,pz)
    if front:
        for i,x in enumerate((-5.4,-3.5,-1.6,.3,2.2)): fb(sc,i+6,T(X+x,-1.25,1.3),"flat",dict(CR,**KNEE))
SL_=4.9
def stad(sc,t):
    X=A
    if abs(CAM(t)[3]-X)>18: return
    pitch(sc,X); stand(sc,X,t,n=21,rows=7); [light(sc,X+x,-27) for x in(-17,17)]; tt=t
    if t<b("c")-.12:
        x=DX(t); w_=t<stn+.2; team(sc,X,t,look=.8 if t>b("b") else 0)
        dv(sc,T(X+x,.12*abs(sin(t*9))*w_+.05,3.6-4.6*E_(t,stn-.45,stn+.2))@RY(1.2*(1-E_(t,stn-.1,stn+.25))),"smirk" if t<stn else "happy",walk(t*9,.8) if w_ else None)
        pb_(sc,t,stn-.1,X+.2,12.0,-3,("TEAM PHOTO",),"1E3A8A",8.6,2.0,b("b")-.05); pb_(sc,t,big-.2,X,17.6,-6,("HUGE TEAM",),"C2410C",12.0,3.2,dpl-.2); pb_(sc,t,dpl-.1,X+4.0,9.8,-2,("NOT HIS TEAM",),"DC2626",7.4,1.8)
        if t>big-.3 and t<dpl: conf(sc,t,big-.3,X,0,40)
    elif t<b("e")-.12:
        bk=t>b("d2")-.05; r=pi*E_(t,b("d2")-.1,b("d2")+.35); team(sc,X-3,t,gone=(4,),front=False); dv(sc,T(X+4.6,.05,2.0)@RY(r),"happy",dict(la=(.4,.7,.4),ra=(.4,.7,.4)) if not bk else dict(la=(2.0,.9,2.0),ra=(2.0,.9,2.0)),back=True)
        [star(sc,T(X+4.6+2.6*math.cos(a+t),4.2+2.6*sin(a+t),1.2),.32) for a in np.arange(0,2*pi,pi/3) if kit-.2<t<b("d2")]; pb_(sc,t,kit-.1,X+4.6,9.0,-.5,("FULL KIT",),"16A34A",6.2,1.8,b("d2")-.05); pb_(sc,t,his-.15,X+4.6,7.7,.5,("NOT HIS NAME",),"DC2626",5.6,1.4)
    elif t<b("f")-.12:
        team(sc,X,t); f_=t>fol-.1; dv(sc,T(X+SL_,.05,-.9),"smirk" if t<ser-.2 else "flat",FOLD if f_ else None); pb_(sc,t,ser-.2,X+4.4,7.6,-1,("VERY SERIOUS",),"14161F",5.0,1.3)
    elif t<b("h")-.12:
        g=t>b("g")-.12; team(sc,X,t,point=poi-.15<t,look=.7 if t>spo-.1 else 0); dv(sc,T(X+SL_,.05,-.9)@RY(0 if not g else -.55),"flat" if not g else "angry",FOLD if t<shu-.15 else dict(la=(2.0,.1,.9),ra=(.4,.1,.5)))
        bub(sc,t,who-.1,X+1.9,9.7,-1.4,("WHO'S THAT?",),"DC2626",6.6,2.0,b("g")-.05,tail=1); bub(sc,t,shu-.1,X+4.0,9.0,-1.2,("SHUT IT!",),"14161F",5.6,1.9,tail=1)
    elif t<b("i")-.12:
        team(sc,X,t); dv(sc,T(X+SL_,.05,-.9),"smirk",FOLD); n=t>nop-.12
        for i in range(3): stew(sc,i,T(X+6.9+2.3*i,.05,2.2+.4*(i%2))@RY((.9 if i%2 else -.6)*sin(t*2.2+i)*.6),"flat" if not n else "happy",FOLD if i!=1 else dict(la=(.4,.1,.5),ra=(1.8,.0,1.9)))
        pb_(sc,t,W("h","stop")-.2,X+9.0,10.0,-1,("STOP HIM?",),"1E3A8A",7.0,1.9,nop-.12); pb_(sc,t,nop-.1,X+9.0,9.5,-1,("NOPE.",),"DC2626",6.6,2.2)
    elif t<b("j")-.12:
        team(sc,X,t); dv(sc,T(X+SL_,.05,-.9),"happy",FOLD); xs=sorted([(x,5.95) for x in TEAMX+[-6.45]]+[(x,2.5) for x in(-5.4,-3.5,-1.6,.3,2.2)],key=lambda a:(a[1],a[0]))
        t0=twe-.35
        for i,(x,y) in enumerate(xs): t>t0+.05*i and plate(sc,T(X+x,y+.75,2.2 if y<4 else -.4)@S(P(t,t0+.05*i)),.95,.85,(str(i+1),),"1E3A8A","FFFFFF",.6,150)
        if t>t0+.6: s=1+.12*sin(t*10); plate(sc,T(X+SL_,6.9,.2)@S(P(t,t0+.62)*s),1.6,1.35,("12",),"DC2626","FFFFFF",.8,150)
        pb_(sc,t,twe-.2,X,13.0,-3,("12 PLAYERS?!",),"DC2626",9.4,2.3,ele-.3); fl_=max(0,1-(t-W("i","and")+.1)*3); fl_>0 and sc.sp(7*fl_,7*fl_,1,T(X,6,8),"FFFFFF",emis=2)
    elif t<b("k")+.3:
        v=t>W("j","and")-.12
        if not v: q=E_(t,b("j")-.1,b("j")+1.4); team(sc,X-3,t,look=.8,gone=(5,)); dv(sc,T(X+2.6+5.5*q,.12*abs(sin(t*9))+.05,2.8)@RY(1.2),"smirk",dict(walk(t*8.5,.75)))
        else:
            sc.bx(9.8,3.0,3.0,T(X,4.0,-9.6),"1E3A8A",.05); [civ(sc,i+2,T(X+q*3.2,5.0+.3*abs(sin(t*9+i)),-10.2),"happy",CHEER(t,i)) for i,q in enumerate((-1,1))]
            u=(t*2.2)%1; dv(sc,T(X,5.2,-9.8),"happy",dict(la=(1.2,-.1,1.0),ra=(1.2+.9*abs(sin(t*7)),-.25,1.4))); sc.bx(1.5,1.6,1.2,T(X-.1,7.2,-8.2),"DC2626",.05); [sc.sp(.22,.2,.22,T(X-.6+.35*(i%4),8.1+.12*(i%3),-8.3+.25*(i//4)),"FFF0B8") for i in range(10)]; [sc.sp(.16,.16,.16,T(X-1+2*H(i),8.4+1.6*((t*1.5+H(i+2))%1),-8.0),"FFF0B8") for i in range(5)]
            pb_(sc,t,wat-.15,X,14.0,-8.5,("GREAT SEATS",),"16A34A",7.8,1.9)
    elif t<b("o")+.3:   # n: tracksuit off, side of the pitch
        o=t>ful-.18; x=X+9.0; [mateb(sc,i,T(X+6.2+5.8*i,.05,.6)@RY(.3-.6*i),"happy",CHEER(t,i) if o else None) for i in range(2)]
        if not o: trackd(sc,T(x,.05,2.2),"smirk",dict(la=(1.3,-.35,1.5+.3*sin(t*18)),ra=(1.3,-.35,1.5+.3*sin(t*18)))); pb_(sc,t,trk-.2,X+9,9.8,-1,("JUST A TRACKSUIT",),"1F2A5A",7.4,1.7,ful-.2)
        else:
            u=t-ful+.18; dv(sc,T(x,.05,2.2),"happy",dict(la=(.6,1.2,.9),ra=(.6,1.2,.9))); [(sc.bx(1.6,1.6,.25,T(x+q*(1.2+7*u),4.5+6*u-10*u*u,2.8)@RZ(q*u*7),"1F2A5A",.1)) for q in(-1,1)]; puff(sc,t,ful-.15,(x,3.5,3.2),18,"FFFFFF",8); pb_(sc,t,ful-.05,X+9,8.6,-1,("TA-DA!",),"C2410C",5.8,1.8)
    else:            # w: second pitch run
        q=(t-b("w"))/1.9; x=-9.5+14*q; dv(sc,T(X+x,.3*abs(sin(t*15))+.05,2.8)@RY(1.25),"happy",dict(run(t*15),la=(2.7,.2,.2),ra=(2.7,.2,.2)))
        [stew(sc,i,T(X+x-2.9-2.1*i,.3*abs(sin(t*15+i+1))+.05,2.2+.7*(i%2))@RY(1.25),"angry",dict(run(t*15+i*1.7),la=(1.6,.0,.3),ra=(1.6,.0,.3))) for i in range(3)]; pb_(sc,t,W("w","two")-.05,X-2,10.4,-2,("2003",),"1E3A8A",6.0,2.0,ran-.1); pb_(sc,t,ran-.05,X-2,10.4,-2,("AGAIN?!",),"DC2626",7.2,2.1)
def mateb(sc,i,m,kind="happy",pose=None,boom_=False,t=0.):
    h=k.person(sc,m,("0E7490","7C3AED")[i%2],kind,(3,1)[i%2],pose,hair=("D9A441","111111")[i%2],hat="cap" if i==1 else None); sc.bx(1.5,.14,.2,h@T(0,.72,0),"14161F",.03); [sc.cy(.3,.25,h@T(q*.76,.05,0)@RZ(pi/2),"14161F",n=14) for q in(-1,1)]; return h
def tvcam(sc,m,t): m=m; sc.bx(1.2,1.2,2.6,m,"14161F",.12); sc.cy(.5,.9,m@T(0,0,1.6)@RX(pi/2),"3B3F4A",n=18); sc.cy(.38,.95,m@T(0,0,1.62)@RX(pi/2),"7AB8E8",n=18,spec=2); sc.sp(.16,.16,.16,m@T(.4,.72,1.0),"FF3B30",emis=2.5*(int(t*4)%2)+.3); sc.bx(.2,.5,1.0,m@T(0,.85,-.2),"3B3F4A",.05)
def photog(sc,t):
    X=A+40
    if abs(CAM(t)[3]-X)>16: return
    sc.bx(40,24,.5,T(X,12,-9),"1E293B",0); sc.bx(40,.2,24,T(X,0,0),"475569",0)
    for r_ in range(2):
        for i in range(4):
            u=(t*2.6+i*.31+r_*.47)%1; h=k.person(sc,T(X-4.2+2.8*i+(.0 if r_ else 0),2.2*r_*1.0,1.2-2.8*r_),("0F766E","7C2D5B","4B5563","1D4ED8")[(i+r_)%4],"happy",(i*2+r_)%5,dict(la=(1.75,-.25,.55),ra=(1.75,-.25,.55)),hair=HAIR[(i+r_)%5]); cam3(sc,h@T(0,.0,1.05)@S(.95),t,(1-u/.25)*1.7 if u<.25 and t>fla-.35 else 0)
        r_ and sc.bx(13,2.2,2.6,T(X,1.1,-1.6),"334155",.03)
    pb_(sc,t,fla-.1,X,11.6,-3,("FLASH!",),"C2410C",6.8,2.1)
def home(sc,t):
    X=Hm; room(sc,X,"B45309","6B4A2F",24); sofa(sc,T(X,0,-1.0)@S(1.5),"2563A8"); sc.bx(2.2,1.0,1.4,T(X-3.8,.5,2.6),"8A5A33",.05); [soda(sc,T(X-4.2+.8*i,1.0,2.6),.4) for i in range(2)]
    n=t>W("c","he",0)+.9; telly(sc,T(X+3.4,.3,2.6)@RY(-2.5)@S(.9)); sc.lights+=[(X+2,4,4,.3,.45,.7,8)]; h=dv(sc,T(X-.4,.75,.6),"flat" if t<job-.1 else "happy",dict(ll=(1.45,1.45),rl=(1.45,1.45),la=(1.1,.1,.6),ra=(1.2+.9*abs(sin(t*6)),-.2,1.4)))
    ball_(sc,T(X+2.5,.6,4.4)@RZ(t),.6); pb_(sc,t,nt-.1,X-.2,10.2,-3,("NOT A FOOTBALLER",),"DC2626",8.6,1.8,W("c","he",1)-.05 if 0 else job-.35); pb_(sc,t,job-.2,X-.6,9.6,-3,("NO JOB",),"DC2626",6.6,2.0)
def gate_(sc,t):
    X=G; sc.bx(60,.12,40,T(X,.0,2),"64748B",0); sc.bx(40,15,2,T(X,7.5,-9),"9F3A26",.03); [sc.bx(.9,15.4,2.4,T(X+x,7.7,-9),"7C2D1E",.04) for x in(-14,-6,6,14)]; sc.bx(7.4,8.0,.4,T(X,4.0,-7.9),"0F172A",.03); sc.bx(8.4,1.7,.5,T(X,9.2,-7.8),"1E3A8A",.06); plate(sc,T(X,9.2,-7.5),8.0,1.4,("STADIUM",),"1E3A8A","FFFFFF",.5)
    [sc.cy(.13,6.0,T(X+q*(4.0+1.1*i),3.0,-5.8),"CBD5E1",n=8) for q in(-1,1) for i in range(8)]; [sc.bx(8.5,.22,.22,T(X+q*8,y,-5.8),"CBD5E1",.02) for q in(-1,1) for y in(1.2,5.4)]
    if t<b("l")-.12:
        [stew(sc,i,T(X-3.9+2.6*i,.05,.4+.5*(i%2)),"angry",FOLD) for i in range(4)]; pup(sc,T(X+1.4,0,3.4)@RY(-.3),t,1.0); pb_(sc,t,sec-.25,X,13.4,-6,("SECURITY",),"DC2626",8.0,2.1); pb_(sc,t,how-.1,X,13.4,-6,("HOW?!",),"8B45E0",7.0,2.2,sec-.3)
    elif t<b("n")+.3:
        w1=t>wk2-.25; [stew(sc,i,T(X+q*5.0 if not w1 else X+q*4.9,.05,-2.6)@RY(-q*.4),"flat" if not w1 else "happy",FOLD if not w1 else dict(la=(.3,.1,.3),ra=(.3,.1,.3)) if q<0 else dict(la=(.3,.1,.3),ra=(2.5,-.2,1.2))) for i,q in enumerate((-1,1))]
        if not w1:
            u=t-b("l"); x=X-3.2+1.9*u; trackd(sc,T(x,.05,2.4)@RY(1.0),"smirk",dict(walk(t*6,.45),la=(1.5,.2,1.6),ra=(1.5,.2,1.6),lean=.35)); g=P(t,snk-.1); t>snk-.2 and [sc.bx(7.0,.6,.3,T(X-.6,4.2,4.6)@S(g)@RZ(a),"DC2626",.05) for a in(-.75,.75)]; pb_(sc,t,snk-.1,X-.6,10.2,-3,("NO SNEAKING",),"DC2626",7.2,1.7)
        else:
            q=min(1,(t-wk2+.3)/1.6); 
            for i,(dx,z) in enumerate(((0,3.0),(-2.7,2.0),(2.7,2.0))):
                xx=X+dx-6*(1-ez(q)); yy=.05+.12*abs(sin(t*9+i))*(q<1); wl=walk(t*8.5+i,.65) if q<1 else {}; ry=.9*(1-q)+.05
                if i==0: trackd(sc,T(xx,yy,z)@RY(ry),"smirk",dict(wl,la=(1.3,.0,.9),ra=(1.3,.0,.9),iry=lambda q_:None)); sc.bx(1.3,1.7,.12,T(xx+.1,3.2+yy,z+1.5)@RX(-.35),"8A5A33",.04); sc.bx(1.1,1.4,.14,T(xx+.1,3.25+yy,z+1.54)@RX(-.35),"FFFFFF",.02)
                elif i==1: mateb(sc,0,T(xx,yy,z)@RY(ry),"happy",dict(wl,la=(.4,.1,.5),ra=(2.3,.2,1.4))); tvcam(sc,T(xx+1.2,5.3+yy,z+.3)@RY(ry+.15),t)
                else: mateb(sc,1,T(xx,yy,z)@RY(ry),"happy",dict(wl,la=(2.9,.1,.1),ra=(2.9,.1,.1))); sc.cy(.1,6.0,T(xx-1.6,6.6+yy,z+.2)@RZ(pi/2+.12),"4B5563",n=8); sc.cy(.5,1.6,T(xx-4.6,6.9+yy,z+.2)@RZ(pi/2),"6B7280",n=16)
            pb_(sc,t,tel-.2,X+1,10.8,-3,("\"TV CREW\"",),"C2410C",7.4,1.9)
    else:
        s=t>ban-.15; sc.bx(6.6,5.4,.6,T(X,2.7,-1.6),"334155",.05); [sc.bx(.3,5.4,.5,T(X-2.8+1.4*i,2.7,-1.2),"94A3B8",.03) for i in range(5)]; hr=t>b("x")-.12
        dv(sc,T(X,.05,2.6),"shock" if not hr else "sad",UP if not hr else dict(la=(.4,1.1,1.0),ra=(.4,1.1,1.0))); [stew(sc,i,T(X+q*3.4,.05,1.4)@RY(-q*.4),"angry",dict(la=(1.55,-.0,.1),ra=(.3,.1,.3)) if q>0 else dict(la=(.3,.1,.3),ra=(1.55,0,.1))) for i,q in enumerate((-1,1))]
        g=1.7-.7*E_(t,ban-.15,ban+.05); s and not hr and (board(sc,T(X,10.5,-.8)@S(g)@RZ(.05),("BANNED",) if t<lif-.2 else ("BANNED FOR LIFE",),"DC2626",8.2,2.1),board(sc,T(X,8.4,-.8)@S(P(t,lif)),("DON'T TRY THIS",),"14161F",5.4,1.1)); pb_(sc,t,hrs-.2,X,10.0,-.8,("A BIT HARSH",),"8B45E0",7.0,1.8)
def planw(sc,t):
    X=Pl; room(sc,X,"0F766E","6B4A2F",24); m=T(X+.4,8.6,-6.6); sc.bx(9.4,7.0,.3,m,"B98246",.06); [sc.bx(1.6,1.2,.08,m@T(x,y,.22)@RZ(r),c,.02) for x,y,r,c in((-3.4,2.2,.1,"FFFFFF"),(3.4,2.3,-.12,"FDE68A"),(-3.3,-2.2,-.1,"BFDBFE"),(3.4,-2.1,.1,"FFFFFF"))]
    pts=((-3.4,2.0),(-.8,.6),(3.4,2.1),(1.0,-1.2),(-3.3,-2.0),(3.4,-2.0)); [sc.bx(math.hypot(c_[0]-a[0],c_[1]-a[1]),.08,.06,m@T((a[0]+c_[0])/2,(a[1]+c_[1])/2,.34)@RZ(math.atan2(c_[1]-a[1],c_[0]-a[0])),"DC2626",0) for a,c_ in zip(pts[:-1],pts[1:])]; [sc.sp(.17,.17,.17,m@T(x,y,.38),"DC2626") for x,y in pts]
    v=t>W("o","for")-.12
    if not v:
        n=int(24*E_(t,b("o"),W("o","plan")+.1)); c=T(X,9.0,-4.6); sc.bx(4.6,4.8,.4,c,"FFFFFF",.08); plate(sc,c@T(0,1.8,.24),4.4,1.1,("MONTH",),"DC2626","FFFFFF",.4); plate(sc,c@T(0,-.6,.24),4.0,3.0,(str(max(1,n)),),"FFFFFF","14161F",.4)
        for i in range(6): u=((t*2.4+i/6)%1); sc.bx(2.2,1.8,.05,T(X+(6*u+.5)*(1 if i%2 else -1),9+3*sin(pi*u)-5*u*u,-3.6+3*u)@RZ(u*6)@RX(u*5),"FFFDF5",.01)
        pb_(sc,t,W("o","years")-.1,X,13.2,-4,("2 YEARS",),"1E3A8A",7.0,1.8)
    else: m2=T(X,9.2,-4.2)@RZ(.04*sin(t*5))@S(P(t,one-.25)); sc.bx(5.6,4.8,.3,m2,"FFFFFF",.05); sc.bx(5.0,3.7,.1,m2@T(0,.35,.16),"4CAF3F",.02); [(sc.bx(.62,.9,.1,m2@T(-1.8+.72*i,.2,.26),OR,.03),sc.bx(.42,.42,.12,m2@T(-1.8+.72*i,.9,.26),k.SK[i%5],.05)) for i in range(6)]; pb_(sc,t,one-.05,X,13.0,-3.6,("1 PHOTO",),"C2410C",6.8,1.8)
    dv(sc,T(X-2.4,.0,1.2)@RY(.4),"smirk" if not v else "happy",dict(la=(.4,.1,.5),ra=(2.2+.2*sin(t*9),.2,.1)) if not v else CHEER(t)); mateb(sc,0,T(X+2.6,0,1.0)@RY(-.4),"flat" if not v else "happy",dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if not v else CHEER(t,1))
def herow(sc,t):
    X=He; room(sc,X,"4C1D95","5B3A1E",24); g=T(X,9.4,-6.8); sc.bx(6.6,8.6,.3,g,"FFD23F",.1,spec=1.2); sc.bx(5.9,7.9,.2,g@T(0,0,.12),"1D4ED8",.03); 
    h=k.person(sc,T(X,5.7,-6.0)@S(1.18),OR,"smirk",3,dict(la=(.5,.9,1.7),ra=(.5,.9,1.7)),hair="1B1410",legs="FFFFFF"); t0=h@T(0,-.66,0); plate(sc,t0@T(0,-.85,.52),1.0,1.0,("7",),OR,"FFFFFF",.4,150); sc.lights+=[(X,11,-2,.9,.75,.4,12)]
    [sc.cy(.18,.9,T(X-4.2+1.2*i,.95+.0,-3.6),"FFFFFF",n=10) or sc.sp(.14,.26+.05*sin(t*14+i),.14,T(X-4.2+1.2*i,1.65,-3.6),"FFB703",emis=2) for i in range(8)]; sc.bx(10,.5,1.4,T(X,.25,-3.6),"8A5A33",.05)
    dv(sc,T(X-2.9,.0,1.4)@RY(2.5),"happy",dict(la=(2.6,.2,.2),ra=(2.6,.2,.2)) if t<stp-.3 else dict(la=(.3,.1,.2),ra=(2.2,-.3,1.5)),back=True); pb_(sc,t,her-.15,X+.4,13.8,-4.6,("HIS HERO",),"C2410C",7.2,1.8,stp-.15); pb_(sc,t,stp-.1,X+.4,13.8,-4.6,("RETIRED",),"475569",7.2,1.8)
    [star(sc,T(X-4.4+8.8*H(i),6+7*H(i+4),-4.4)@RZ(t+i),.3+.12*sin(t*6+i)) for i in range(9)]
def qw(sc,t):
    X=Q_; sc.bx(30,26,.5,T(X,12,-9),"DB2777",0); [sc.bx(1.6,30,.1,T(X,5.5,-8.6)@RZ(a+t*.8),"BE185D",0) for a in np.arange(0,pi,pi/5)]; sc.bx(30,.2,20,T(X,0,0),"831843",0)
    dv(sc,T(X,.4*abs(sin(t*12)),1.8),"happy",dict(run(t*14),la=(2.6,.5,.3),ra=(2.6,.5,.3)))
    for i in range(4):
        a=t*3.2+i*pi/2; m=T(X+3.7*math.cos(a),5.4+3.4*sin(a),.4)
        if i==0: ball_(sc,m@RZ(t*4),.7)
        elif i==1: sc.sp(.62,.62,.62,m,"D6F23A",spec=.3); sc.bx(1.2,.08,.1,m@T(0,0,.6),"FFFFFF",.02)
        elif i==2: sc.sp(.62,.62,.62,m,"B91C1C",spec=1); sc.bx(.1,1.1,.1,m@T(0,0,.6),"FFFFFF",.02)
        else: tyre(sc,m,.45)
    pb_(sc,t,sto-.3,X,12.6,-3,("UH OH...",),"14161F",7.6,2.0)
def whites(sc,m,kind="smirk",pose=None,helm=True,cap=False):
    h=k.person(sc,m,"F4F1E4",kind,0,pose,hair="5B2A12",legs="F4F1E4"); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("DAVE",),300,120,OR,"FFFFFF"),.3); [sc.bx(.9,1.5,.25,m@T(q*.5,.95,.6),"FFFFFF",.08) or [sc.bx(.92,.08,.27,m@T(q*.5,.5+.4*j,.62),"CBD5E1",.01) for j in range(3)] for q in(-1,1)] if helm and not (pose or {}).get("ll") else 0
    if helm: sc.bx(1.55,.6,1.55,h@T(0,.6,0),"1E3A8A",.2); sc.bx(1.4,.1,.6,h@T(0,.36,1.0),"1E3A8A",.03); [sc.bx(1.35,.06,.06,h@T(0,-.25-.2*j,.92),"CBD5E1",.01) for j in range(2)]
    return h
def bat(sc,q): sc.cy(.13,1.2,q@T(0,-.1,.3)@RX(.3),"14161F",n=8); sc.bx(.75,2.6,.25,q@T(0,-1.8,-.25)@RX(.3),"E8B878",.08)
def crick(sc,t):
    X=Ck
    if abs(CAM(t)[3]-X)<14:
        v=t>W("r","and")-.12; room(sc,X,"0E7490","CBD5E1",24); 
        if not v:
            sc.bx(5.0,8.4,.3,T(X,4.6,-5.6),"8A5A33",.08); sc.bx(4.4,7.8,.1,T(X,4.6,-5.4),"BFE8FF",.02,emis=.25,spec=2); whites(sc,T(X,0,1.4)@RY(.25*sin(t*3)),"smirk",dict(la=(.5,.9,1.7),ra=(.3,.3,.1),iry=lambda q:bat(sc,q))); [star(sc,T(X-3.8+7.6*H(i),4+7*H(i+4),-3)@RZ(t+i),.3+.12*sin(t*7+i)) for i in range(7)]; pb_(sc,t,eng-.15,X,10.8,-1.5,("\"CRICKETER\"",),"1E3A8A",7.8,1.9)
        else:
            for i in range(3): x=X-4.6+4.6*i; sc.bx(.35,8.4,4,T(x-2.3,4.2,-3.2),"94A3B8",.03); i!=1 and sc.bx(4.1,6.6,.25,T(x,4.0,-1.6),"DC2626",.05)
            sc.bx(.35,8.4,4,T(X+6.9,4.2,-3.2),"94A3B8",.03); sc.bx(14,.4,4,T(X,8.5,-3.2),"94A3B8",.03); o=.35+.2*sin(t*5); sc.bx(1.4,.6,1.6,T(X,2.0,-3.0),"FFFFFF",.2); sc.bx(1.6,2.0,.6,T(X,3.2,-4.0),"FFFFFF",.15); whites(sc,T(X,1.35,-1.9),"flat" if t<toi else "smirk",dict(ll=(1.45,1.45),rl=(1.45,1.45),la=(1.0,.1,.6),ra=(.9,.1,.4))); d=T(X-2.1,4.0,-1.5)@RY(-1.0-o); sc.bx(4.1,6.6,.2,d@T(2.05,0,0),"DC2626",.05)
            pb_(sc,t,toi-.2,X,10.4,-1,("HIDING...",),"8B45E0",7.0,1.9)
    X=Ck+30
    if abs(CAM(t)[3]-X)<15:
        pitch(sc,X,60,("5DBB4A","66C653")); stand(sc,X,t,z=-15,rows=5,n=19,cols=("FFFFFF","60A5FA","FDE68A","F87171"),jump=.12); sc.bx(3.4,.06,16,T(X+2.8,.08,-2),"D9C28A",0); [sc.cy(.11,2.4,T(X+2.4+.42*i,1.2,-2.4),"E8B878",n=8) for i in range(3)]
        r_=t>phn-.25; q=E_(t,b("r2")-.2,W("r2","play")+.1); x=X-5.5+4.4*q
        if not r_: whites(sc,T(x,.1*abs(sin(t*9))+.05,2.0)@RY(.6),"smirk",dict(walk(t*8,.6),la=(.4,.1,.5),ra=(.3,.3,.1),iry=lambda q_:bat(sc,q_))); [civ(sc,i+1,T(X+2.2+2.4*i,.05,.2-1.4*i)@RY(-.7),"happy",CHEER(t,i)) for i in range(2)] if 0 else 0
        else: whites(sc,T(X-1.1,.05,2.0),"shock",dict(la=(.4,.1,.5),ra=(2.5,-.2,1.9))); phone(sc,T(X+2.0,4.6,2.0),t,1.15,True,("RING",)); stew(sc,1,T(X+5.4-1.2*E_(t,phn,phn+.6),.05,-.6)@RY(-.8),"angry",dict(la=(1.6,.1,.2),ra=(1.6,.1,.2)))
        pb_(sc,t,wo_-.15,X,11.2,-3,("OFF HE GOES",),"16A34A",8.0,1.9,phn-.3); pb_(sc,t,phn-.1,X,10.6,-2.4,("RING RING!",),"DC2626",7.6,2.0)
def tenn(sc,t):
    X=Tn; sc.bx(60,.12,40,T(X,.0,0),"2F7D32",0,spec=0); sc.bx(15,.14,11,T(X,.02,.6),"58B34A",0,spec=0); [sc.bx(15,.05,.16,T(X,.1,z),"FFFFFF",0) for z in(-4.6,-3.2,4.6,6.0)]; [sc.bx(.16,.05,11,T(X+x,.1,.6),"FFFFFF",0) for x in(-7.3,-3.6,3.6,7.3)]; stand(sc,X,t,z=-11,rows=6,n=19,cols=("FFFFFF","166534","7C3AED","FDE68A"),jump=.1,base="14532D")
    sc.bx(.12,2.4,11.4,T(X,1.2,.6),"E5E7EB",0); [sc.bx(.16,.3,11.4,T(X,2.4,.6),"FFFFFF",.03)]; [sc.cy(.16,2.8,T(X,1.4,z),"4B5563",n=10) for z in(-5.2,6.4)]
    ph=(t-b("s"))*1.25; u=ph%1; d=int(ph)%2; x=(-3.4+6.8*u)*(1 if d==0 else -1); sc.sp(.36,.36,.36,T(X+x,3.6+3.2*sin(pi*u),1.8),"D6F23A",emis=.2)
    for i,q in enumerate((-1,1)):
        hit=max(0,1-min(u,1-u)*5)*(1 if (u<.5)==((d==0)==(q<0)) else 0); pz=dict(la=(.6,.4,.6),ra=(1.4+.9*hit,.1 if q<0 else .3,.3),iry=lambda q_:(sc.cy(.1,1.3,q_@T(0,-.2,.4)@RX(1.2),"14161F",n=8),sc.cy(.8,.12,q_@T(0,-.1,1.7)@RX(0),"FDE68A",n=20)))
        if q<0: h=whites(sc,T(X-4.4+.3*sin(t*5),.15*abs(sin(t*8)),1.8)@RY(.75),"happy",pz,helm=False); sc.bx(1.4,.42,1.4,h@T(0,.62,0),OR,.14); sc.bx(1.2,.1,.6,h@T(0,.46,.9),OR,.04)
        else: k.person(sc,T(X+4.4+.3*sin(t*5+2),.15*abs(sin(t*8+1)),1.8)@RY(-.75),"F4F1E4","happy",3,pz,hair="D9A441",legs="F4F1E4")
    pb_(sc,t,gam-.15,X,12.2,-3,("TENNIS?!",),"16A34A",8.0,2.0,cen-.2); pb_(sc,t,cen-.1,X,14.4,-3,("CENTRE COURT",),"7C3AED",10.4,2.3)
def rcar(sc,m,c): sc.bx(5.0,.6,1.3,m@T(0,.7,0),c,.2,spec=1); sc.bx(1.6,.7,1.0,m@T(-.6,1.2,0),c,.25,spec=1); sc.bx(.7,.12,3.0,m@T(2.7,.5,0),"14161F",.03); sc.bx(.6,.14,2.6,m@T(-2.5,1.9,0),"14161F",.03); [sc.cy(.75,.7,m@T(x,.75,z)@RX(pi/2),"14161F",n=20) for x in(-1.8,1.7) for z in(-1.3,1.3)]; [sc.cy(.35,.74,m@T(x,.75,z)@RX(pi/2),"9AA2B2",n=14) for x in(-1.8,1.7) for z in(-1.3,1.3)]
def driver(sc,m,c,kind="shock",pose=None): h=k.person(sc,m,c,kind,1,pose,legs=c); sc.bx(1.6,.75,1.6,h@T(0,.6,0),c,.3,spec=1); sc.bx(1.6,1.3,.5,h@T(0,.1,-.6),c,.2); [sc.bx(.25,1.0,1.2,h@T(q*.72,-.1,.1),c,.1) for q in(-1,1)]; return h
def podw(sc,t):
    X=Pd; sc.bx(60,.12,40,T(X,.0,0),"3B3F4A",0); sc.bx(30,18,.5,T(X,9,-9),"0C4A6E",.03); [sc.bx(1.4,1.4,.1,T(X-13.3+1.4*i,16.2+1.4*j,-8.7),"FFFFFF" if (i+j)%2 else "14161F",0) for i in range(20) for j in range(2)]
    for x,h_,n,c in((X,3.0,"1","FFC928"),(X-3.1,2.0,"2","CBD5E1"),(X+3.1,1.4,"3","C27C3E")): sc.bx(3.0,h_,2.6,T(x,h_/2,-.6),c,.06); plate(sc,T(x,h_/2,.73),1.2,min(1.3,h_-.2),(n,),c,"14161F",.4,120)
    v=t>b("u")-.12; dv(sc,T(X,3.0,-.6),"happy",dict(la=(2.7,.3,.2),ra=(2.2+.15*sin(t*20),-.1,.3),iry=lambda q:(sc.cy(.32,1.5,q@T(0,-.2,.4)@RX(1.2),"166534",n=14),sc.cy(.13,.8,q@T(0,.2,1.4)@RX(1.2),"166534",n=10))) if not v else CHEER(t))
    if not v:
        for i in range(26): u=(t*1.7+H(i))%1; sc.sp(.13+.1*H(i+2),.13+.1*H(i+2),.13,T(X+1.5+(1.2+5*H(i+5))*u*(1 if i%3 else -1.2),7.2+4.2*u-6*u*u+1.2*H(i+1),.8+2*u*H(i+7)),"FFFBEB",emis=.4)
        [driver(sc,T(X+q*3.1,1.4 if q>0 else 2.0,-.6)@RY(-q*.4),("DC2626","2563EB")[i],"shock",dict(la=(.3,.1,.3),ra=(.3,.1,.3))) for i,q in enumerate((-1,1))]; conf(sc,t,win,X,1); pb_(sc,t,win-.15,X,13.0,-3,("WINNER?!",),"C2410C",8.0,2.0)
    else:
        q=E_(t,b("u")-.2,b("u")+.5); rcar(sc,T(X+10-6.4*q,.05,4.6)@RY(pi),"DC2626"); driver(sc,T(X+4.6,.05,2.2)@RY(-.5),"DC2626","shock",UP); pb_(sc,t,nor-.1,X+1.2,12.6,-3,("NOT IN THE RACE",),"DC2626",8.6,1.9)
def framew(sc,t):
    X=Fr; room(sc,X,"7F1D1D","5B3A1E",30,26); m=T(X,9.6,-6.4); sc.bx(11.6,9.0,.4,m,"FFC928",.12,spec=1.2); sc.bx(10.8,8.2,.2,m@T(0,0,.14),"4CAF3F",.03); sc.bx(10.8,3.4,.1,m@T(0,2.4,.22),"1E3A8A",.01); [sc.bx(.5,.5,.05,m@T(-5.0+.68*(i%16),3.6-.75*(i//16),.3),(OR,"FFFFFF","FDE68A")[(i*5)%3],.05) for i in range(48)]
    for i in range(6): fb(sc,i,m@T(-4.5+1.55*i,-2.6,.6)@S(.78,.78,.35),"flat")
    for i in range(5): fb(sc,i+6,m@T(-3.7+1.55*i,-4.45,1.3)@S(.78,.78,.35),"flat",dict(CR,**KNEE))
    f_=t>b("x"); dv(sc,m@T(4.6,-2.6,.7)@S(.78,.78,.35),"happy" if f_ else "smirk",FOLD)
    if f_:
        [sc.sp(.16,.16,.1,m@T(4.55+1.15*math.cos(a),.75+1.05*sin(a),1.3),"FF2D2D",emis=.8) for a in np.linspace(0,2*pi*E_(t,W("x","he's"),tm2+.1)+.01,34)]; pb_(sc,t,tm2-.1,X+2.4,13.4,-4.6,("THAT'S HIM!",),"C2410C",5.6,1.5)
    else: pb_(sc,t,W("v","real")-.15,X,16.0,-5,("REAL STORY",),"16A34A",8.6,2.0,mun-.2); pb_(sc,t,mun-.15,X,16.0,-5,("MUNICH",) if t<t01-.1 else ("MUNICH, 2001",),"1E3A8A",9.4,2.2)
    [civ(sc,i,T(X-3.4+2.2*i if i<2 else X-3.4+2.3*i,0,.6)@RY(pi+.3-.2*i),"happy",CHEER(t,i) if i%2 else dict(la=(.4,.1,.5),ra=(2.3,.1,.1))) for i in range(4)] if not f_ else 0
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,260,L=1400,road=False); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,36+6*H(i),-84,1.8) for i in range(7)]
    stad(sc,t); photog(sc,t); crick(sc,t)
    for x,f in((Hm,home),(G,gate_),(Pl,planw),(He,herow),(Q_,qw),(Tn,tenn),(Pd,podw),(Fr,framew)):
        if abs(x-cx)<17: f(sc,t)
    sh=(0,0,0)
    for q in(nop,twe,shu,ban,ful): sh=add(sh,shake(t,q,.2,.3))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("crowd",.1),("steps",.2),("steps",.9),("whoosh",stn-.3),("click",pho),("whoosh",b("b")),("cheer",big),("boom",dpl),("whoosh",b("c")),("pop",nt),("sad",job),("whoosh",b("d")),("ding",kit),("whoosh",b("d2")),("pop",nam),("boom",his),("whoosh",b("e")),("squeak",fol),("ding",ser),("whoosh",b("f")),("pop",spo),("boom",poi),("pop",who),("whoosh",b("g")),("boom",shu),("whoosh",b("h")),("boom",nop),("whoosh",b("i")),("click",fla),("click",fla+.15),("click",fla+.3),("click",fla+.45),("pops",twe-.3),("boom",twe+.3),("whoosh",b("j")),("steps",b("j")+.1),("crowd",wat-.2),("pop",wat),("whoosh",b("k")),("pop",how),("horn",sec),("whoosh",b("l")),("squeak",b("l")+.2),("boom",snk),("steps",wk2),("steps",mts),("whoosh",b("m")),("ding",tel),("whoosh",b("n")),("squeak",trk),("flip",ful),("cheer",ful+.1),("whoosh",b("o")),("pops",two),("pop",two+.3),("click",one),("ding",one+.1),("whoosh",b("p")),("ding",her),("sad",stp),("whoosh",b("q")),("up",sto-.2),("whoosh",b("r")),("pop",eng),("whoosh",W("r","and")),("squeak",W("r","hid")),("pop",toi),("whoosh",b("r2")),("crowd",wo_),("bell",phn-.1),("bell",W("r2","rang")),("bell",W("r2","rang")+.5),("whoosh",b("s")),("pop",gam),("pop",cen-.1),("pop",W("s","wimbledon")),("cheer",cen),("whoosh",b("t")),("cheer",win),("ding",win),("whoosh",b("u")),("machine",b("u")),("boom",nor),("whoosh",b("v")),("ding",mun),("whoosh",b("w")),("steps",ran),("steps",ran+.6),("crowd",ran),("whoosh",W("w","so")),("crash",ban),("boom",lif),("whoosh",b("x")),("sad",hrs),("whoosh",W("x","he's")),("ding",tm2),("cheer",tm2+.1)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
