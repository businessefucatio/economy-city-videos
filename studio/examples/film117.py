import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
crt=W("a","cart"); emp=W("a","empty"); sqk=W("b","squeaks"); ful=W("b","full"); n99=W("c","ninety"); swi=W("c","switched"); mat=W("d","mates"); hir=W("d","hired"); end_=W("e","end"); trn=W("e","turns"); wlk=W("e","walks"); up2=W("f","up",1); age=W("f","ages"); sel=W("g","selling"); tak=W("g","taking"); lst=W("g","lost"); stp=W("h","stop"); stps=W("h","stops"); dw=W("h","doesn't"); drv=W("i","driver"); lok=W("i","looks"); mas=W("j","massive"); emp2=W("k","empty"); tel=W("l","tells"); fst=W("l","fast"); lod=W("m","loads"); uho=W("m","uh"); trf=W("m","traffic"); car_=W("n","cars"); blk=W("n","bloke"); grn=W("o","green"); red=W("o","red"); snd=W("p","sending"); him=W("p","him"); rgt=W("q","right"); ofc=W("q","office"); why=W("r","why"); trs=W("r","trust"); thk=W("r","thinking"); crw=W("s","crowd"); noc=W("s","cars"); jam2=W("s","traffic"); ber=W("t","berlin"); nws=W("t","news"); crs=W("u","cross"); tll=W("u","tell"); mbk=W("u","motorbike"); crk=W("v","cracked"); ct2=W("v","cart")
A,D,G,R,M,L,O,S_,W_=0.,48.,96.,184.,232.,280.,328.,376.,424.
CAM=autocam([(0,A,19.5,5.6),(emp-.3,A,24,6.6),(b("b")-.1,A-1.9,13,3.9,2.0),(ful-.2,A-1.6,11.5,3.6,5.6),(b("c")-.1,A-1.6,15,5.6,3.2),(swi-.5,A-1.6,12.5,4.2,5.4),(b("d")-.1,D,20,6.2),(hir-.1,D+9,18.5,6.2),(b("e")-.1,A,20,5.8),(trn-.3,A,17.5,5.4),(wlk,A,21,6.2),(b("f")-.1,A,23,6.8),(up2-.1,A,20,5.8),(age-.1,A,17.5,5.4),
(b("g")-.1,G,20,6.2),(tak-.05,G+19,20,6.0),(lst-.22,G+38,19,6.0),(b("h")-.1,A,18.5,5.6),(stps-.2,A+.6,15.5,5.2),(b("i")-.1,R,21,6.4),(lok-.2,R-.3,18.5,6.4),(b("j")-.1,R-.3,19.5,7.0),(b("k")-.1,A,20,6.0),(emp2-.1,A,26,7.4),
(b("l")-.1,L,21,6.8),(tel-.1,L,18.5,6.4),(fst-.1,L,20,6.4),(b("m")-.1,A-1.4,15,4.6,2.4),(uho-.35,M,20,6.6),(trf-.2,M,18,6.6),(b("n")-.1,A,24,6.8),(blk-.3,A,17.5,5.4),(b("o")-.1,M,20.5,6.6),(red-.3,M,17.5,6.6),(b("p")-.1,M,21,6.6),(him-.3,A+.4,16,5.3),
(b("q")-.1,O,24,7.4),(ofc-.3,O,20,6.4),(b("r")-.1,A+.4,16.5,5.6),(trs-.2,W_,21,6.0),(thk-.1,W_,17.5,5.6),(b("s")-.1,S_,23,6.6),(noc-.1,S_,19,6.2),(jam2-.5,S_,21,7.2),(b("t")-.1,A,25,7.6),(nws-.2,A,21,6.8),(b("u")-.1,O,20,6.2),(tll-.2,O,18,6.0),(b("v")-.1,O,17.5,5.8),(ct2+.35,O,21.5,6.4)],END)
# scrolling: speed of the street past Dave
KEYS_=[(0,1),(trn,1),(trn+.35,-1),(up2,-1),(up2+.05,1),(stps-.15,1),(stps,0),(b("i"),0),(b("i")+.1,1),(1e9,1)]
_n=int(END*60)+200; _v=[]
for i in range(_n):
    t_=i/60; a=[x for x in KEYS_ if x[0]<=t_][-1]; z=[x for x in KEYS_ if x[0]>t_][0]; f=(t_-a[0])/(z[0]-a[0]) if z[0]<1e8 else 0; _v.append(a[1]+(z[1]-a[1])*f)
_s=np.cumsum(np.array(_v)*3.0/60)
sp=lambda t:_v[int(t*60)]; sc_=lambda t:float(_s[int(t*60)])
def ph_(sc,m,on=True,c="22C55E",s=1.): m=m@S(s); sc.bx(.5,1.0,.12,m,"14161F",.06); on and sc.bx(.42,.84,.06,m@T(0,0,.05),c,.02,emis=.55)
def cart(sc,m,t,roll,on=True,n=99):
    sc.bx(3.9,.25,2.6,m@T(0,1.15,0),"B91C1C",.05); [sc.bx(3.9,1.0,.18,m@T(0,1.75,q*1.25),"EF2B2B",.05,spec=.8) for q in(-1,1)]; [sc.bx(.18,1.0,2.6,m@T(q*1.9,1.75,0),"EF2B2B",.05,spec=.8) for q in(-1,1)]
    for x in(-1.3,1.3):
        for z in(-1.4,1.4): w_=m@T(x,.62,z)@RZ(-roll/.62); sc.cy(.62,.26,w_@RX(pi/2),"14161F",n=20); sc.cy(.4,.3,w_@RX(pi/2),"F3F4F6",n=16); [sc.bx(.12,.74,.32,w_@RZ(a),"9AA2B2",.01) for a in(0,pi/2)]
    for i in range(n): c=i%11; r=i//11; ph_(sc,m@T(-1.65+.33*c,2.25+.16*H(i)+.05*abs(sin(roll*3+i)),-1.05+.26*r)@RY(.25*(H(i+5)-.5))@RX(-.25)@RZ(.2*(H(i+2)-.5)),on,("22C55E","4ADE80","38BDF8")[i%3],.82)
def puller(sc,X,t,d=1,z=2.0,kind="smirk",y=0.,still=None,cartn=99):
    v=0 if still else abs(sp(t)); roll=sc_(t) if still is None else 0; ph=t*8*min(1,v*1.0); w0=walk(ph,.55*min(1,v)); w0["la" if d>0 else "ra"]=(-.75,.1,.1); 
    h=dave(sc,T(X+2.5*d,y+.1*abs(sin(ph))*v,z)@RY(.95*d),kind,w0); m=T(X-1.75*d,y+.04*abs(sin(roll*4)),z); cart(sc,m,t,roll,True,cartn); a=np.array([X+.15*d,y+1.5,z+.1]); c=np.array([X+1.95*d,y+2.35,z+.95]); mid_=(a+c)/2; dx,dy=c[0]-a[0],c[1]-a[1]; sc.bx(math.hypot(dx,dy)+.2,.14,.14,T(*mid_)@RZ(math.atan2(dy,dx)),"14161F",.03); return h
def house(sc,x,z,i): c=("F59E0B","38BDF8","F472B6","A3E635","C084FC","FB7185")[i%6]; sc.bx(6.4,8.6,5,T(x,4.3,z),c,.08); sc.bx(5.0,5.0,4.9,T(x,8.6,z)@RZ(pi/4)@S(.9),c,.02); [sc.bx(5.6,.45,5.8,T(x+q*2.0,10.4,z)@RZ(-q*.785),"7C2D12",.04) for q in(-1,1)]; sc.bx(1.4,2.8,.15,T(x-1.6,1.4,z+2.55),"5B3A1E",.04); [sc.bx(1.5,1.6,.15,T(x+dx,y,z+2.55),"DFF3FF",.04,emis=.15) for dx,y in((1.4,2.4),(-1.5,6.0),(1.4,6.0))]
def road_(sc,X,t,w_=60,move=True):
    s=sc_(t) if move else 0; sc.bx(w_,.1,9.5,T(X,.0,2.6),"3B3F4A",0,spec=.05); [sc.bx(w_,.3,1.8,T(X,.05,z),"B1B8C4",.05) for z in(-3.0,8.2)]
    [sc.bx(2.4,.05,.3,T(X-w_/2+((5*i-s)%w_),.08,4.6),"FFF3C4",0) for i in range(int(w_/5))]; 
    for i in range(int(w_/10)): x=X-w_/2+((10*i-s)%w_); house(sc,x,-9.5,i); stage.tree(sc,x+5,-5.6,.75,i); sc.cy(.12,7,T(x+3.2,3.5,-3.0),"4B5563",n=8); sc.bx(1.2,.2,.4,T(x+2.8,7,-2.8),"4B5563",.04); sc.sp(.2,.14,.2,T(x+2.3,6.85,-2.8),"FFF6C9",emis=1.)
def street(sc,t):
    X=A; road_(sc,X,t); back_w=trn+.15<t<up2; d=-1 if back_w else 1; stop=stps-.1<t<b("i"); ends=b("t")-.3<t<b("u")
    puller(sc,X,t,d,2.0,"shock" if stop else "smirk" if t<ends or 1 else "happy")
    pb_(sc,t,.1,X,-9,0,("",),"DC2626",1,1,.0)
    if t<b("b"): pb_(sc,t,emp+.05,X,11.2,-1.5,("NO CARS",),"16A34A",6.4,1.9)
    elif t<b("c")-.05: [bub(sc,t,sqk-.05+.45*i,X-2.75+1.9*i,5.2+1.1*i,2.6,("SQUEAK!",),"DC2626",2.4,.85,ful-.25) for i in range(2)]
    elif t<b("d"):
        n_=int(99*E_(t,n99-.2,n99+.75)); pb_(sc,t,n99-.2,X-1.6,8.0,.8,("%d"%max(1,n_),),"DC2626",3.6,2.2,swi-.55); pb_(sc,t,swi-.1,X-1.6,6.9,.2,("ALL ON",),"16A34A",4.4,1.3)
    elif t<b("f")-.1:
        ex=X+7.2-3*max(0,sc_(t)-sc_(end_)) if t<trn+2 else 99; pb_(sc,t,end_-.15,X,11.0,-1.5,("END OF ROAD",),"DC2626",7.4,1.9,trn-.1); pb_(sc,t,trn,X,11.0,-1.5,("<  BACK AGAIN",),"2B6BF3",7.8,1.9)
    elif t<b("g"): pb_(sc,t,b("f")-.02,X,11.2,-1.5,("UP",) if (t<W("f","down") or up2-.05<t<W("f","down",1)) else ("DOWN",),"2B6BF3",5.4,2.0,age-.15); pb_(sc,t,age-.1,X,10.2,-1.5,("FOR AGES",),"8B45E0",6.6,1.9)
    elif b("h")-.4<t<b("i"): pb_(sc,t,stp-.3,X,10.4,-1.5,("CAN'T STOP!",),"DC2626",7.0,1.9,stps-.2); pb_(sc,t,stps-.1,X+.5,8.9,-1.0,("OH NO.",),"14161F",4.8,1.7)
    elif b("k")-.4<t<b("l"): pb_(sc,t,emp2-.1,X,11.6,-1.5,("TOTALLY EMPTY",),"16A34A",8.6,2.1); 
    elif b("n")-.4<t<b("o"):
        if t<blk-.3: pb_(sc,t,car_-.7,X,11.2,-1.5,("99 CARS?",),"2B6BF3",7.0,2.0)
        else: pb_(sc,t,blk-.1,X,8.9,-1.0,("1 BLOKE",),"16A34A",5.6,1.7)
        t>car_ and t<blk-.3 and [sc.bx(8.0,.7,.4,T(X,11.2,-1.0)@S(P(t,car_))@RZ(a),"DC2626",.05) for a in(-.22,.22)]
    elif him-.6<t<b("q"): pb_(sc,t,him-.1,X+.4,8.4,-1.0,("HIM",),"DC2626",3.8,1.6); g=P(t,him-.1); sc.bx(.4,1.2,.3,T(X+2.5,7.3+.2*sin(t*8),2.2)@S(g),"FFD23F",.04,emis=.4); sc.bx(.8,.8,.3,T(X+2.5,6.7+.2*sin(t*8),2.2)@S(g)@RZ(pi/4),"FFD23F",.04,emis=.4)
    elif b("r")-.4<t<trs+.2: pb_(sc,t,why-.1,X+.4,8.6,-1.0,("WHY?",),"8B45E0",4.6,1.7)
    elif ends:
        g=P(t,ber-.4); tx=X+4.6; sc.cy(.5,16*g,T(tx,8*g,-20),"D1D5DB",.5,n=16); sc.sp(1.7*g,1.7*g,1.7*g,T(tx,15.4*g,-20),"9AA6B8",spec=1.8); sc.cy(.16,5*g,T(tx,19*g,-20),"DC2626",n=8); pb_(sc,t,ber-.1,X,12.4,-1.5,("BERLIN, 2020",),"1E3A8A",8.8,2.1,nws-.15)
        if t>nws-.35: m=T(X-.2,9.9,-.6)@RZ(.05*sin(t*4)-.04)@S(P(t,nws-.3)); sc.bx(6.6,4.6,.2,m,"F6F1E1",.04); plate(sc,m@T(0,1.65,.12),6.0,1.0,("DAILY NEWS",),"F6F1E1","14161F",.4); plate(sc,m@T(0,.1,.12),6.0,1.6,("MAN FAKES","TRAFFIC JAM"),"DC2626","FFFFFF",.7); [sc.bx(5.6-1.2*(i%2),.2,.05,m@T(-.1,-1.2-.4*i,.12),"9AA2B2",.01) for i in range(2)]
def mates(sc,t):
    X=D; room(sc,X+4.5,"0F766E","8A6B45",40); 
    for i in range(3): civ(sc,i+1,T(X-3.4+3.3*i,.25*abs(sin(t*7+i)),-1.2),"flat" if i==1 else "happy",dict(la=(.4,.1,.5),ra=(1.7+.1*sin(t*7+i),-.05,.1),iry=lambda q:ph_(sc,q@T(0,-.1,0)@RX(1.6),True,"22C55E",1.3)))
    d1=t<hir-.2; dave(sc,T(X-.2 if d1 else X+6.2,0,2.6 if d1 else 1.6)@RY(.1 if d1 else .5),"happy",UP if d1 else dict(la=(.4,.1,.5),ra=(1.8,-.1,.4),iry=lambda q:bills(sc,q@T(0,-.2,.2)@RX(.6),3)))
    if d1: [ph_(sc,T(X-.9+.6*(i%3),4.9+.0+(.9*(i//3))+.1*sin(t*9+i),2.9),True,CC[i%5],.9) for i in range(6) if t>b("d")+.15*i]
    pb_(sc,t,mat-.2,X,9.6,-3,("CAN I BORROW IT?",),"2B6BF3",8.2,1.9)
    Y=X+9; sc.bx(5.0,3.0,1.8,T(Y+1.8,1.5,.6),"8B45E0",.1); sc.bx(5.3,.3,2.1,T(Y+1.8,3.1,.6),"FFFFFF",.05); civ(sc,4,T(Y+1.9,0,-1.2),"happy",dict(la=(1.3,.1,.6),ra=(1.3,.1,.6))); [ph_(sc,T(Y+.2+.62*i,3.85,.9),True,CC[i%5],1.05) for i in range(6)]; pb_(sc,t,b("d")+.3,Y+.2,9.8,-3,("PHONE HIRE",),"C2410C",7.4,2.0); [ph_(sc,T(Y-3.6+1.2*(i%7),7.6-1.5*(i//7),-6.9),True,CC[(i*2)%5],1.1) for i in range(7)]
def quiz(sc,t):
    X=G; room(sc,X,"B91C5C","6B4A2F",19); room(sc,X+38,"1D4ED8","6B4A2F",19)
    sc.bx(7.4,2.8,2.0,T(X,1.4,1.0),"8A5A33",.06); [sc.cy(.13,7.6,T(X+q*3.6,3.8,.4),"FFFFFF",n=8) for q in(-1,1)]; [sc.bx(1.05,.2,3.4,T(X-3.68+1.05*i,7.8,.9)@RX(.3),"DC2626" if i%2 else "FFFFFF",.03) for i in range(8)]; [ph_(sc,T(X-2.8+.8*i,3.4+.12*abs(sin(t*8+i)),1.2),True,CC[i%5],1.1) for i in range(8)]; dave(sc,T(X,.9,-1.2),"happy",CHEER(t)); pb_(sc,t,sel-.1,X,10.4,-1,("SELLING THEM?",),"8B45E0",7.8,1.9)
    Y=X+19; sc.bx(18,.1,18,T(Y,.03,-1),"4DB85B",0); [stage.tree(sc,Y-7+4.7*i,-7,1.0,i) for i in range(4)]; s=t*3; dave(sc,T(Y+2.6,.12*abs(sin(t*8)),1.0)@RY(-.7),"happy",dict(walk(t*8,.5),ra=(1.3,.1,.3),la=(1.3,.1,.3)))
    for i in range(4): x,z=Y-3.4+1.35*i,3.0-.6*(i%2); y=1.0+.45*abs(sin(t*10+i*1.3)); ph_(sc,T(x,y,z)@RZ(.2*sin(t*10+i)),True,CC[i],1.55); [sc.bx(.16,.5,.16,T(x+q*.22,y-.95,z)@RX(.6*sin(t*14+i+q)),"14161F",.03) for q in(-1,1)]; p0=np.array([x,y+.4,z]); p1=np.array([Y+1.6,2.9,2.4]); [sc.sp(.06,.06,.06,T(*(p0+(p1-p0)*j/12-np.array([0,.5*sin(pi*j/12),0]))),"DC2626") for j in range(13)]
    pb_(sc,t,W("g","walk")-.25,Y,9.8,-1,("WALKIES?",),"16A34A",6.6,1.9)
    Z_=X+38; m=T(Z_,8.4,-4)@S(P(t,lst-.35)); sc.bx(6.4,7.2,.25,m,"FFFFFF",.05); plate(sc,m@T(0,2.7,.15),6.0,1.4,("MISSING",),"DC2626","FFFFFF",.7); ph_(sc,m@T(0,.1,.2),True,"38BDF8",3.0); [sc.sp(.16,.2,.06,m@T(q*.3,.4,.6),"14161F") for q in(-1,1)]; sc.bx(.6,.1,.06,m@T(0,-.3,.6),"14161F",.02); plate(sc,m@T(0,-2.7,.15),6.0,1.3,("PHONE 100",),"FFFFFF","14161F",.5); dave(sc,T(Z_-2.4,0,1.8)@RY(.3),"sad",dict(la=(.4,.1,.5),ra=(2.4,.1,.2)))
def screen(sc,m,W2,H2_,t,jam,cars=0,tag=True):
    """a made-up map app. jam 0 green .. 1 red"""
    sc.bx(W2,H2_,.2,m,"5E9150",.04); k_=W2/6.4; rd=lambda x,y,w_,h,c="C9D1DB",z=.13,a=0:sc.bx(w_*k_,h*k_,.05,m@T(x*k_,y*k_,z)@RZ(a),c,.02)
    [rd(x,0,.32,H2_/k_-.2) for x in(-2.2,2.2)]; [rd(0,y,6.2,.32) for y in(-2.9,-.9,1.1,3.0) if abs(y)<H2_/k_/2-.3]; (rd(1.25,2.0,1.3,1.2,"2F6B33"),rd(-1.2,-1.9,1.3,1.1,"2872B8"),rd(1.25,-1.9,1.3,1.1,"8A6B45")) if H2_/k_>6 else rd(1.25,.1,1.3,1.2,"2F6B33")
    c="EF2B2B" if jam>.5 else "22C55E"; hh=min(7.4,H2_/k_-.4); rd(0,0,.74,hh,c,.17); jam>.5 and [rd(0,-hh/2+.5+.6*i,.5,.16,"FFFFFF",.21) for i in range(int(hh/.6)-1)]
    if cars:
        for i in range(7):
            u=((t*.22+i/7)%1); L_=[(0,-3.6),(0,-2.9),(-2.2,-2.9),(-2.2,3.0),(0,3.0),(0,3.6)]; ln=[abs(L_[j+1][0]-L_[j][0])+abs(L_[j+1][1]-L_[j][1]) for j in range(5)]; q=u*sum(ln); j=0
            while q>ln[j] and j<4: q-=ln[j]; j+=1
            x=L_[j][0]+(L_[j+1][0]-L_[j][0])*q/ln[j]; y=L_[j][1]+(L_[j+1][1]-L_[j][1])*q/ln[j]; sc.bx(.62*k_,.4*k_,.3,m@T(x*k_,y*k_,.3)@RZ(0 if j in(1,3) else pi/2),CC[i%5] if CC[i%5]!="E5383B" else "F59E0B",.08); 
def driver(sc,t):
    X=R; sc.bx(26,.1,9.5,T(X,.0,2.6),"3B3F4A",0); [sc.bx(2.4,.05,.3,T(X-12+((5*i-t*6*(t<lok-.2))%25),.08,5.6),"FFF3C4",0) for i in range(5)]; m=T(X-2.6,.05*abs(sin(t*18)),1.6)@RY(.75); car(sc,m,"2B6BF3"); civ(sc,5,m@T(0,.7,-.4)@S(.86)@RY(-.5),"flat" if t<mas-.3 else "shock",dict(la=(1.4,.1,.4),ra=(1.9,-.2,1.0),iry=lambda q:ph_(sc,q@T(0,-.2,.2),True,"DC2626",1.0)) if t<mas-.3 else UP)
    if t>lok-.35:
        m=T(X+1.5,10.2,-2.4)@S(P(t,lok-.3))@RZ(.02*sin(t*3)); sc.bx(4.9,7.6,.6,m,"14161F",.4); screen(sc,m@T(0,0,.3),4.4,6.9,t,1 if t>mas-.35 else 0); t>mas-.35 and pb_(sc,t,mas-.3,X-.2,12.4,-1.0,("TRAFFIC JAM!",),"DC2626",7.4,1.9)
def bigmap(sc,t):
    X=M; sc.bx(28,.1,20,T(X,.02,-1),"4C1D95",0,spec=.5); m=T(X,8.6,-4.2); sc.bx(9.4,12.6,.6,m,"14161F",.3); j=1 if (trf-.35<t<b("n")) or t>red-.12 else 0; screen(sc,m@T(0,0,.35),8.8,12.0,t,j,1 if t>snd-.6 else 0)
    y=-1.2+.6*sin(t*1.5); q=m@T(0,y,1.0); sc.bx(.95,.6,.3,q@T(-.15,0,0),"EF2B2B",.06); sc.bx(.62,.62,.3,q@T(.75,.1,0),"F07A1A",.1); [sc.sp(.16,.16,.16,q@T(x,-.36,.05),"14161F") for x in(-.45,.15)]
    pb_(sc,t,uho-.15,X,11.6,-2.6,("UH OH...",),"C2410C",6.0,1.9,trf-.15); pb_(sc,t,trf-.12,X,11.6,-2.6,("TRAFFIC!",),"DC2626",7.0,2.2,b("n")); pb_(sc,t,grn-.15,X,11.6,-2.6,("GREEN",),"16A34A",5.6,2.0,red-.15); pb_(sc,t,red-.12,X,11.6,-2.6,("RED",),"DC2626",5.6,2.2,b("p")-.1); pb_(sc,t,snd,X,12.2,-2.6,("GO ROUND!",),"2B6BF3",7.2,2.0)
    if t>b("o"): dave(sc,T(X-2.8,0,1.8)@RY(.3),"smirk",dict(la=(.4,.1,.5),ra=(2.3+.1*sin(t*9),.1,.2)))
    else: civ(sc,2,T(X+2.6,0,1.8)@RY(-.3),"shock",UP)
def speed(sc,t):
    X=L; road_(sc,X,t,40,False) if 0 else (sc.bx(28,.1,20,T(X,.02,-1),"0EA5A4",0),sc.bx(28,20,.5,T(X,10,-7.6),"0369A1",.05)); m=T(X,8.6,-4.0); sc.bx(5.8,9.6,.7,m,"14161F",.4); screen(sc,m@T(0,0,.36),5.2,8.7,t,0)
    t>tel-.2 and [sc.add(k.arc(),T(X+q*(3.2+.7*i),12.0,-3.4)@RZ(-q*pi/2)@S(.7+.45*i),"FFD23F",emis=1.) for q in(-1,1) for i in range(3) if (int(t*6)-i)%4<2]
    pb_(sc,t,b("l")+.3,X,11.0,-2.6,("I'M HERE!",),"16A34A",6.0,1.7,fst-.2)
    if t>fst-.6: u=((t-fst+.6)*1.1)%1.6; x=X-12+24*u/1.1; car(sc,T(x,.0,3.6)@RY(pi/2),"DC2626"); t>fst-.15 and pb_(sc,t,fst-.15,X,10.6,-2.4,("HOW FAST?",),"DC2626",7.0,2.0)
    dave(sc,T(X-2.9,0,1.4)@RY(.4),"smirk",dict(la=(.4,.1,.5),ra=(2.3,.1,.3)))
def office(sc,t):
    X=O; sc.bx(44,.1,9.5,T(X,.0,2.8),"3B3F4A",0); sc.bx(44,.3,3,T(X,.05,-3.2),"B1B8C4",.05); [sc.bx(2.4,.05,.3,T(X-20+5*i,.08,5.4),"FFF3C4",0) for i in range(9)]
    sc.bx(17,18,6,T(X,9,-9),"7C6FB0",.1); 
    for i in range(12): x,y=X-6.0+4*(i%4),4.0+4.4*(i//4); sc.bx(3.2,3.2,.2,T(x,y,-5.95),"7CC4F0",.05,spec=1.4,emis=.1)
    [k.person(sc,T(X-6+4*i,5.6+.0,-5.9)@S(.62,.62,.2),CC[i],"shock" if t<b("t") else "happy",i,UP if t<b("t") else None,hair=HAIR[i]) for i in range(4)]; board(sc,T(X,13.2 if t<b("r") else 12.6,-5.4),("MAP COMPANY",),"2B6BF3",9.6,2.0)
    if t<b("r"):
        q=(t-b("q"))/(b("r")-b("q")); puller(sc,X-1.6+3.2*q,t,1,2.6); pb_(sc,t,ofc-.15,X,9.7,-4.0,("HELLO!",),"16A34A",5.4,1.7); return
    # boss + things he can tell apart
    v=t>b("v")-.15; h=k.person(sc,T(X-2.6,0,1.6)@RY(.35),"1E3A8A","happy" if not v else "flat" if t<ct2 else "shock",1,dict(la=(.5,.1,1.9),ra=(.5,.1,1.9)) if t<tll else dict(la=(.4,.1,.5),ra=(1.8+.15*sin(t*8),.2,.3)) if not v else dict(la=(1.2,-.5,1.4),ra=(2.05,-.35,1.45)),hair="111111",legs="1E2A4A")
    if not v:
        pb_(sc,t,crs-.2,X-.4,8.2,-.6,("NOT EVEN CROSS",),"16A34A",7.6,1.7,tll-.3)
        if t>tll: g=P(t,W("u","car")-.15); sc.bx(4.4,2.2,4,T(X+2.0,1.1,-.6),"1E3A8A",.1); t<mbk-.3 and car(sc,T(X+2.0,2.2,-.6)@RY(-.7)@S(.7*g),"DC2626"); pb_(sc,t,W("u","car")-.1,X+1.9,6.5,-.6,("CAR",),"16A34A",3.2,1.3,mbk-.2)
        if t>mbk-.35: bike(sc,T(X+2.0,2.2,-.6)@RY(-.7)@S(.95*P(t,mbk-.3))); pb_(sc,t,mbk-.3,X+1.7,6.5,-.6,("MOTORBIKE",),"16A34A",4.6,1.2)
    else:
        q=E_(t,b("v")-.1,b("v")+.55); puller(sc,X+1.6+7*(1-q),t,-1,2.6+.6) if 0 else None; m=T(X+2.1+6*(1-q),0,1.7)@RY(-.25)@S(.92); cart(sc,m,t,sc_(t)*(q<1)+6*q,True); dave(sc,T(X+.1+5*(1-q),0,-.9)@RY(.1),"smirk" if t<ct2 else "happy",dict(la=(.4,.1,.5),ra=(1.5,.2,.4)) if t<ct2 else CHEER(t)); pb_(sc,t,crk-.1,X,9.3,-1.8,("CART = ???",),"DC2626",7.2,1.9); [board(sc,T(X-3.2+.9*i,6.6+.5*(i%2)+.12*sin(t*6+i),1.6)@S(.6*P(t,crk+.1*i)),("?",),"8B45E0",1.5,1.5) for i in range(2)]
def bike(sc,m):
    [ (sc.cy(.85,.3,m@T(0,.85,z)@RZ(pi/2),"14161F",n=22),sc.cy(.45,.34,m@T(0,.85,z)@RZ(pi/2),"9AA2B2",n=16)) for z in(-1.5,1.5)]; sc.bx(.6,.8,2.0,m@T(0,1.35,0),"2B6BF3",.2,spec=1.); sc.bx(.55,.25,1.5,m@T(0,1.9,-.8),"14161F",.1); sc.bx(.18,1.6,.18,m@T(0,1.75,1.25)@RX(-.35),"9AA2B2",.03); sc.bx(1.7,.14,.14,m@T(0,2.5,1.0),"14161F",.04); sc.sp(.25,.25,.2,m@T(0,2.0,1.5),"FFF6C9",emis=1.); sc.cy(.14,1.6,m@T(.4,.7,-.9)@RX(pi/2),"D7DCE3",n=10,spec=1.4)
def pond(sc,t):
    X=W_; sc.cy(8.5,.1,T(X,.05,-.5),"2C7FB8",n=40,spec=.8); [sc.bx(1.6,.05,.14,T(X-6+12*H(i)+.4*sin(t*2+i),.13,-5+9*H(i+4)),"CFEFFF",0,emis=.3) for i in range(14)]; [sc.cy(.09,2.6,T(X-6.6+.6*i,1.3,-3.5-.3*(i%2)),"3FA34D",n=6) for i in range(5)]
    m=T(X-.6,-.5+.12*sin(t*3),.6)@RY(.7)@RZ(.06*sin(t*2.3))@RX(.12); car(sc,m,"F59E0B"); civ(sc,1,m@T(0,1.1,-.5)@S(.9)@RY(-.45),"happy",dict(la=(1.2,.1,.4),ra=(1.9,-.1,.9),iry=lambda q:ph_(sc,q@T(0,-.2,.2),True,"22C55E",1.1))); [sc.cy(.9+.8*((t*.6+i/3)%1),.04,T(X-.6,.12,.6)@S(2.4),"8CCBF2",n=30) for i in range(1)]
    pb_(sc,t,trs,X-.2,8.9,-1,("MAP SAYS: STRAIGHT ON",),"2B6BF3",7.8,1.5); r=T(X+3.0,.35+.1*sin(t*3+1),2.6)@RY(-.8); sc.sp(.7,.45,.95,r,"FFD23F"); sc.sp(.42,.42,.42,r@T(0,.7,.6),"FFD23F"); sc.bx(.35,.14,.4,r@T(0,.62,1.05),"F97316",.04); [sc.sp(.06,.08,.05,r@T(q*.2,.8,.96),"14161F") for q in(-1,1)]
def crowd(sc,t):
    X=S_; sc.bx(30,.1,24,T(X,.02,-1),"9AA2B2",0)
    for i in range(26): r=i//7; c=i%7; x=X-6.3+2.1*c+(r%2)*1.0; civ(sc,i,T(x,.15*abs(sin(t*6+i*1.7)),2.4-2.1*r)@RY(.3*sin(i)),"happy" if i%4 else "flat",dict(la=(.4,.1,.5),ra=(1.5,-.1,.9),iry=lambda q:ph_(sc,q@T(0,-.2,.2),True,"22C55E",.8)) if i%3 and i not in(2,4) else None) if not(r==0 and c==3) else dave(sc,T(X,0,4.1),"smirk" if t<jam2 else "shock",dict(la=(.4,.1,.5),ra=(1.9,-.2,1.2),iry=lambda q:ph_(sc,q@T(0,-.2,.2),True,"DC2626",1.)) if t<jam2 else UP)
    pb_(sc,t,noc-.15,X,8.6,-2.4,("0 CARS",),"16A34A",5.6,1.7,jam2-.6)
    if t>jam2-.65: m=T(X,11.0,-3.2)@S(P(t,jam2-.6)); sc.bx(8.2,5.4,.5,m,"14161F",.3); screen(sc,m@T(0,0,.25),7.6,4.8,t,1); pb_(sc,t,jam2-.15,X,11.2,-2.0,("TRAFFIC JAM",),"DC2626",7.2,1.9)
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; F_=((A,street,18),(D,mates,22),(G,quiz,50),(R,driver,8),(M,bigmap,8),(L,speed,8),(O,office,12),(S_,crowd,8),(W_,pond,4)); sk=[(-30,30),(D-14,D+24),(G-12,G+50)]+[(x-16,x+16) for x in(R,M,L,O,S_,W_)]
    land(sc,210,L=1200,road=False); clouds(sc,t,cx); city(sc,t,cx,20,n=70,x0=-90,skip=[q for q in sk if q[0]!=-30]); trees(sc,cx,20,n=74,x0=-90,skip=sk[:3]+[(M-15,M+15),(L-15,L+15),(O-15,O+15)])
    for x,f,r in F_:
        if abs(x-cx)<12+r: f(sc,t)
    return sc,add(e,add(shake(t,trf,.22,.3),add(shake(t,red,.22,.3),shake(t,mas,.2,.3)))),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-8),0),radius=22)
SQ=[("squeak",.15),("squeak",.75),("squeak",1.35),("squeak",sqk),("squeak",sqk+.4),("squeak",b("e")+.2),("squeak",b("e")+.8),("squeak",wlk),("squeak",wlk+.5),("squeak",b("f")+.2),("squeak",up2+.2),("squeak",age+.1),("squeak",b("k")+.2),("squeak",b("n")+.2),("squeak",blk+.2),("squeak",him),("squeak",b("q")+.3),("squeak",b("q")+.9),("squeak",b("t")+.3),("squeak",b("v")),("squeak",ct2+.5)]
ONETAKE=1; SND=dict(fx=SQ+[("steps",.3),("steps",1.1),("ding",emp+.05),("whoosh",b("b")),("pops",ful-.1),("up",n99-.1),("ding",swi),("whoosh",b("d")),("pop",mat-.2),("pops",mat),("coins",hir),("whoosh",b("e")),("horn",end_-.1),("whoosh",trn),("pop",W("f","down")),("pop",up2),("sad",age),("whoosh",b("g")),("ding",sel),("whoosh",tak-.1),("pops",tak+.2),("whoosh",lst-.4),("sad",lst+.1),("whoosh",b("h")),("pop",stp-.2),("crash",stps),("down",dw),("whoosh",b("i")),("machine",b("i")+.3),("pop",lok-.2),("horn",mas-.3),("boom",mas),("whoosh",b("k")),("ding",emp2),("whoosh",b("l")),("bell",tel),("whoosh",fst-.4),("ding",fst),("whoosh",b("m")),("pops",lod),("pop",uho-.1),("horn",trf-.1),("boom",trf),("whoosh",b("n")),("horn",car_-.4),("boom",car_),("ding",blk),("whoosh",b("o")),("ding",grn),("boom",red),("horn",red+.1),("whoosh",b("p")),("up",snd),("whoosh",him-.4),("pop",him),("whoosh",b("q")),("ding",ofc),("whoosh",b("r")),("pop",why),("whoosh",trs-.2),("crash",trs+.1),("squeak",thk),("whoosh",b("s")),("crowd",crw-.3),("ding",noc),("boom",jam2),("whoosh",b("t")),("ding",ber),("flip",nws-.2),("whoosh",b("u")),("ding",crs),("pop",W("u","car")-.1),("horn",W("u","car")+.05),("pop",mbk-.2),("machine",mbk),("whoosh",b("v")),("boom",crk),("cheer",ct2+.1)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": print([(l["key"],round(l["start"],1)) for l in TM["lines"]],round(END,1)); stage.main()
