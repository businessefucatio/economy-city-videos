import sys
from auto import *
b=lambda key:st(key); END=stage.TOTAL
A,Bb,Sg,H1,H2_,H3,P_,Ap,Lu,Cb,Ae,Mp,Cn,Nw,Au,Ae2=[60.*i for i in range(16)]
gia=W("a","giant"); own=W("a","own"); six=W("b","six"); grn=W("b2","grown"); nei=W("c","neighbours"); str_=W("c","street"); hlp=W("d","help"); sll=W("d","selling"); ali=W("d2","aliens"); nop=W("d2","nope")
rea=W("e","reason"); mad=W("e","madness"); who=W("f","who's"); onl=W("f2","only"); pln=W("g","planes"); mil=W("h","milwaukee"); air=W("h","airport"); low=W("h","low"); lun=W("i","lunch"); ass=W("i","assistant"); wel=W("j","welcome"); yes=W("k","yes"); bet=W("k","better")
ima=W("l","imagine"); hom=W("l2","home"); look=W("l2","look"); wtc=W("m","welcome"); cle=W("m","cleveland"); dif=W("n","different"); sta=W("n","state"); btn=W("o","button"); exc=W("o2","excuse"); whe=W("o2","where"); let_=W("p","letter"); pan=W("p","panic"); jok=W("p2","joking"); prb=W("p2","probably")
ovr=W("q","over"); nop2=W("q","nope"); fre=W("q","fresh"); rl_=W("r","real"); n19=W("r","nineteen"); n78=W("r","seventy"); fty=W("s","forty"); stl=W("s","still"); bst=W("t","best"); t21=W("t2","one"); man_=W("t2","another"); aus=W("t2","australia"); syd=W("u","sydney"); lk2=W("u","look"); wtp=W("v","welcome"); per=W("v","perth")
CAM=autocam([(0,A-1.6,17.5,5.2,2.4,1.6),(own-.2,A,24,6.0,3.4),(b("b")-.3,Bb,19,5.4,1.0),(b("b2")-.2,Bb,17,5.0,1.0),(b("c")-.3,Sg,21,5.8,.8),(str_-.5,Sg,26,8.2,.8),(b("d")-.3,H1,18.5,5.2),(W("d","is",1)-.32,H2_,18.5,5.2),(b("d2")-.38,H3,22.5,6.8),(nop-.15,H3,18.5,6.0),
(b("e")-.3,A,17.5,5.4,1.8),(mad-.2,A,14.5,5.2,1.4),(b("f")-.25,A,20,6.0,1.6),(onl-.2,A,17.5,6.4,.6),(b("g")-.38,P_,24,6.6),(pln-.1,P_,18.5,6.4),(b("h")-.3,Ap,24,7.0,1.4),(air+.3,Ap,26,7.6,1.4),(b("i")-.3,Lu,18.5,5.4,1.6),(b("j")-.12,Lu+.9,16.5,5.6,1.4),(b("k")-.25,Lu-.9,16,5.5,1.4),(bet-.35,Lu-.9,14,5.4,1.2),
(b("l")-.3,Cb,19,5.6),(look-.15,Cb+.0,14.5,5.6,.6),(b("m")-.38,Ae,23,7.4,.4),(wtc-.1,Ae,19.5,7.2,.4),(cle+.35,Ae,22,7.2,.4),(b("n")-.3,Mp,21,6.2),(sta-.3,Mp,19,6.2),(b("o")-.3,Cb,20,5.8),(b("o2")-.1,Cb,17,5.6),(b("p")-.3,Cn,20,5.8),(pan-.35,Cn,18,5.6),(jok-.2,Cn,16,5.2),
(b("q")-.3,A,20,5.8,3.0),(nop2-.1,A,17,5.4,2.2),(b("r")-.3,Ae,24,7.0,.4),(n19-.15,Ae,22,7.4,.4),(b("s")-.3,Nw,21,6.0,1.8),(b("t")-.25,Nw,18,5.6,1.6),(b("t2")-.3,Au,24,6.8,2.2),(aus-.3,Au,21,6.6,2.0),(b("u")-.3,Cb,19,5.6),(lk2-.15,Cb,14.5,5.6,.6),(b("v")-.38,Ae2,20,7.2,.4),(per+.35,Ae2,23,7.4,.4)],END)
def rod(sc,m,p,q,r=.15,c="DC2626"): p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); sc.cy(r/2,L,m@T(*((p+q)/2))@RY(math.atan2(d[0],d[2]))@RX(math.acos(max(-1,min(1,d[1]/L)))),c,n=8)
def tin(sc,m,s=1.): m=m@S(s); sc.cy(.6,1.1,m@T(0,.55,0),"9AA2B2",n=20,spec=1.2); sc.cy(.62,.5,m@T(0,.5,0),"2563EB",n=20); sc.cy(.54,.08,m@T(0,1.1,0),"FFFFFF",n=20); [sc.bx(.16,.5+.3*H(i),.08,m@T(-.3+.3*i,.9,.6),"FFFFFF",.03) for i in range(3)]
def flatL(sc,ch,x,y,z,c=.36,d=.4,q=1.,col="FFFFFF"):   # letter painted flat on the roof
    for r,row in enumerate(stage.GL[ch]):
        if r/7.>q: continue
        for g in __import__("re").finditer("1+",row): a,e=g.span(); sc.bx((e-a)*c+.02,.06,d+.02,T(x+((a+e)/2-2.5)*c,y,z+(r-3)*d),col,0,emis=.25)
def upL(sc,m,ch,c=.36,h=.4,col="FFFFFF",dp=.5):
    for r,row in enumerate(stage.GL[ch]):
        for g in __import__("re").finditer("1+",row): a,e=g.span(); sc.bx((e-a)*c+.02,h+.02,dp,m@T(((a+e)/2-2.5)*c,(3-r)*h,0),col,0,emis=.15)
def plane2(sc,m,s=1.,faces=False,t=0):   # airliner, nose towards +x, about 15 long
    m=m@S(s); sc.sp(7.6,1.55,1.5,m,"FFFFFF",spec=.8); sc.bx(9.5,2.9,2.8,m@T(-.3,0,0),"FFFFFF",.95,spec=.8); sc.bx(10.6,.35,2.95,m@T(-.4,-.55,0),"DC2626",.1); sc.bx(1.3,.5,1.5,m@T(5.7,.55,0),"1F2937",.15,spec=1.5); sc.bx(2.1,3.4,.25,m@T(-6.3,2.3,0)@RZ(.35),"DC2626",.06); sc.bx(1.5,.18,5.2,m@T(-6.3,.7,0),"E5E7EB",.05)
    sc.bx(2.4,.22,16,m@T(0,-.75,0),"D7DCE3",.06); [(sc.cy(.6,1.8,m@T(.9,-1.35,q*3.6)@RZ(pi/2),"6B7280",n=18),sc.cy(.45,1.84,m@T(.9,-1.35,q*3.6)@RZ(pi/2),"14161F",n=18)) for q in(-1,1)]
    for i in range(10): sc.sp(.24,.32,.08,m@T(-4.6+.95*i,.55,1.42),"33404F",spec=1.5)
def sky(sc,X,t,c="4AA8F0",w_=44,n=6,v=5.): sc.bx(w_,40,.5,T(X,16,-16),c,0,spec=0,emis=.12); [[sc.bx(ww,1.5,.8,T(X-22+((i*8.3-t*v)%44)+dx,3.5+13*H(i)+dy,-13+i*.1),"FFFFFF",.45,emis=.35,spec=0) for dx,dy,ww in((0,0,4.2),(1.5,.8,2.4),(-1.6,-.5,2.6))] for i in range(n)]
BR=("B5533A","C98A3C","8A6FB0","3E8E7E","C2603F","5F7FA8")
def hs(sc,x,z,i,h=7): c=BR[i%6]; sc.bx(6.2,h,5,T(x,h/2,z),c,.06); sc.bx(4.5,4.5,4.9,T(x,h,z)@RZ(pi/4),c,.02); [sc.bx(5.4,.45,5.8,T(x+q*2.0,h+1.8,z)@RZ(-q*.785),"5B2F22",.04) for q in(-1,1)]; [sc.bx(1.4,1.6,.15,T(x+dx,h-2,z+2.55),"DFF3FF",.04,emis=.1) for dx in(-1.5,1.5)]
RY_=2.1
def roof(sc,X,t,old=0,sky_=True):
    sc.bx(17,6,10,T(X,RY_-3.05,-.8),"A9452F",.03); sc.bx(16.4,.1,9.4,T(X,RY_,-.8),"2B303B" if not old else "3A3D44",0,spec=.05); [sc.bx(16.4,.03,.08,T(X,RY_+.06,-4+2.4*i),"1B1F27",0) for i in range(4)]; sc.bx(17.2,.7,.5,T(X,RY_+.2,-5.6),"E7D7BE",.05); [sc.bx(.5,.7,10,T(X+q*8.4,RY_+.2,-.8),"E7D7BE",.05) for q in(-1,1)]; sc.bx(17.2,.35,.35,T(X,RY_+.0,4.1),"E7D7BE",.04)
    sc.bx(1.8,3.0,1.5,T(X+6.4,RY_+1.5,-4.2),"8A3A28",.04); [sc.cy(.3,.8,T(X+6.0+.8*i,RY_+3.3,-4.2),"C98A5E",n=12) for i in range(2)]; sc.sp(1.2,1.2,1.2,T(X-6.6,RY_+1.3,-4.4),"B8BEC9",spec=1.); sc.cy(.13,3.6,T(X-3.2,RY_+1.8,-5.0),"6B7280",n=8); [sc.bx(1.8-.4*i,.08,.08,T(X-3.2,RY_+2.4+.5*i,-5.0),"6B7280",.01) for i in range(3)]
    [hs(sc,X-15+7.6*i,-17,i+int(X/60),4.5+1.2*(i%2)) for i in range(5)]; [sc.sp(2.4,2.4,2,T(X-11.5+7.6*i,3.2,-13.5),"2F8F46",spec=0) for i in range(4)]
def roller(sc,x,z,hx,hy,hz): rod(sc,T(0,0,0),(hx,hy,hz),(x,RY_+.45,z),.16,"F5B700"); sc.cy(.34,1.5,T(x,RY_+.36,z)@RZ(pi/2),"FFFFFF",n=16); sc.cy(.36,.2,T(x+.75,RY_+.36,z)@RZ(pi/2),"DC2626",n=12)
def paintd(sc,X,t,x,z,ry=.6,kind="smirk",wk=1.):
    s_=.55*sin(t*5); dave(sc,T(X+x,RY_+.06+.06*abs(sin(t*5)),z)@RY(ry),kind,dict(walk(t*5,.35*wk),la=(1.0+.25*s_,.0,.5),ra=(1.25+.25*s_,-.1,.3))); f=np.array([math.sin(ry),math.cos(ry)]); roller(sc,X+x+f[0]*(3.1+s_),z+f[1]*(3.1+s_),X+x+f[0]*1.35,RY_+3.0,z+f[1]*1.35)
def wA(sc,t):
    X=A
    roof(sc,X,t)
    if t<b("b")+.3:
        q=cl(t/2.4); [flatL(sc,c,X-5.6+3.0*i,RY_+.08,1.6,.5,.62,1 if i<2 else q) for i,c in enumerate("LCO")]; paintd(sc,X,t,-3.6+1.6*q,-1.6,.75); [tin(sc,T(X+3.2+1.6*i,RY_+.05,-2.4+.6*(i%2))) for i in range(3)]; pb_(sc,t,gia-.1,X-1.5,10.0,-3,("GIANT LETTERS",),"DC2626",6.8,1.7,own-.1); pb_(sc,t,own-.05,X,12.0,-3,("HIS OWN ROOF",),"1E3A8A",8.6,2.0)
        [sc.sp(.12,.12,.12,T(X-1+2.5*H(i),RY_+.4+1.6*((t*2+H(i+2))%1),1.4+H(i)),"FFFFFF") for i in range(8)]
    elif t<b("g")+.2:
        [flatL(sc,c,X-6+3.0*i,RY_+.08,1.9,.5,.62) for i,c in enumerate("LCOME"[:5])] if 0 else [flatL(sc,c,X-4.8+3.2*i,RY_+.08,1.9,.5,.62) for i,c in enumerate("LCO")]
        f_=t>b("f")-.2; up=t>onl-.2; m_=t>mad-.15 and not f_
        dave(sc,T(X,RY_+.06+(.35*abs(sin(t*10)) if m_ else 0),-.4)@RY(t*9 if m_ and t<mad+.7 else 0),"happy" if m_ else "smirk",dict(la=(.7,.9+.1*sin(t*8),1.0),ra=(.7,.9+.1*sin(t*8),1.0)) if not f_ else UP if 0 else dict(la=(.4,.1,.4),ra=(3.0,.05,.05)) if up else dict(la=(.4,.1,.4),ra=(1.9,-.25,1.8)))
        tin(sc,T(X-2.6,RY_+.05,.3)); tin(sc,T(X+2.8,RY_+.05,-.2)); pb_(sc,t,rea-.15,X,9.6,-2,("NO REASON",),"1E3A8A",7.0,1.8,mad-.15); pb_(sc,t,mad-.1,X,9.3,-2,("MADNESS!",),"DC2626",6.0,1.9,b("f")-.2); pb_(sc,t,who-.1,X,10.2,-2,("WHO'S IT FOR?",),"8B45E0",7.6,1.9,onl-.15)
        if up: [sc.bx(.5,1.3,.3,T(X+2.9+q*0,8.6+.35*sin(t*8),-1),"FFD23F",.03,emis=.4) or sc.bx(1.0,1.0,.3,T(X+2.9,9.4+.35*sin(t*8),-1)@RZ(pi/4),"FFD23F",.03,emis=.4) for q in(0,)]; pb_(sc,t,onl,X-.6,11.8,-2,("ONE KIND OF PERSON",),"C2410C",7.4,1.5)
    else:
        n=t>nop2-.12; [flatL(sc,c,X-4.8+3.2*i,RY_+.08,1.9,.5,.62) for i,c in enumerate("LCO")]
        if not n: dave(sc,T(X,RY_+.06,-1.4),"flat",dict(la=(.4,.1,.5),ra=(2.2,-.3,1.7))); tin(sc,T(X+2.4,RY_+.05,-1)); pb_(sc,t,ovr-.3,X,10.2,-2,("PAINT OVER IT?",),"1E3A8A",8.0,1.9)
        else: paintd(sc,X,t,-1.6,-1.6,.75,"happy"); [tin(sc,T(X+2.6+1.3*(i%2),RY_+.05+1.12*(i//2),-1.8)) for i in range(4)]; pb_(sc,t,nop2-.1,X,9.6,-2,("NOPE.",),"DC2626",5.8,1.9,fre-.15); pb_(sc,t,fre-.1,X,9.6,-2,("FRESH PAINT!",),"16A34A",6.8,1.8)
def wB(sc,t):
    X=Bb; room(sc,X,"1D6FA5","3B4252",34,26); g=P(t,b("b")-.25); m=T(X-1.6,2.75,-1.2)@S(max(.05,g)); upL(sc,m,"E",.66,.76,"FFFFFF",1.0); sc.bx(.5,5.6,.3,T(X-4.0,2.8,-.6),"F5B700",.03); [sc.bx(.28 if i%2 else .4,.06,.32,T(X-3.95,.3+.46*i,-.56),"14161F",0) for i in range(12)]
    v=t>b("b2")-.12; pb_(sc,t,six-.12,X-.2,9.6,-1,("6 FEET TALL",),"C2410C",7.2,1.9,b("b2")-.1); dave(sc,T(X+2.2,0,.8)@RY(-.3),"happy" if not v else "smirk",dict(la=(1.5,.3,.2),ra=(.4,.1,.5)) if not v else dict(la=(.2,.1,.2),ra=(2.9,.0,1.2)))
    if v: [sc.bx(.32,.12,.1,T(X-3.0+.62*i,5.55,.9),"FFD23F",0,emis=.7) for i in range(12)]; pb_(sc,t,grn-.15,X,8.9,-1,("SAME SIZE",),"16A34A",6.4,1.8)
def wS(sc,t):   # street: nobody can see it
    X=Sg; sc.bx(60,.1,30,T(X,0,2),"464B57",0); sc.bx(60,.4,5,T(X,.05,-2.2),"B9BEC9",.04); sc.bx(13,9.6,6,T(X,4.8,-8),"A9452F",.05); sc.bx(13.5,.8,6.5,T(X,9.8,-8),"E7D7BE",.06); [sc.bx(1.9,2.4,.15,T(X-4.5+3*i,6.4,-4.95),"BFE3F7",.03,emis=.12) for i in range(4)]; sc.bx(10.4,3.2,.2,T(X,2.4,-4.95),"33404F",.03); [sc.bx(1.04,.15,1.8,T(X-4.9+1.09*j,4.4,-4.2)@RX(.38),"0D9488" if j%2 else "FFFFFF",.02) for j in range(10)]; [hs(sc,X+q*10.5,-9,i+1,6.5) for i,q in enumerate((-1,1))]
    dave(sc,T(X+1.0+1.2*sin(t*2),9.9,-6.2)@RY(.5),"smirk",dict(walk(t*5,.3),la=(1.1,.0,.4),ra=(1.2,.0,.4))); rod(sc,T(0,0,0),(X+1.4+1.2*sin(t*2),12.6,-5.4),(X+2.6+1.2*sin(t*2),10.6,-5.2),.16,"F5B700")
    [civ(sc,i+1,T(X-3.8+2.5*i,.25,-.2+.4*(i%2))@RY(pi+.25*(i-1.5)),"flat",dict(la=(.4,.1,.4),ra=(2.3,-.2,1.7)) if i%2 else dict(la=(.7,.8,1.0),ra=(.7,.8,1.0)),nod=-.45) for i in range(4)]; pup(sc,T(X+4.6,.2,1.6)@RY(pi*.8),t,.8)
    pb_(sc,t,nei-.15,X,7.7,.5,("NOT FOR THEM",),"DC2626",7.2,1.7,str_-.3); pb_(sc,t,str_-.15,X,16.6,-4,("CAN'T SEE IT!",),"DC2626",8.8,2.1)
def qh(sc,t):
    X=H1; sky(sc,X,t,"38BDF8",40,5,1.5); sc.bx(44,.3,30,T(X,-.02,0),"2C7FB8",0,spec=.7); sc.sp(5.2,1.1,3.4,T(X,-.1,.6),"F2D79A",spec=0); palm(sc,X+2.6,-.6,6.0); dave(sc,T(X-1.2,.9+.3*abs(sin(t*9)),.8),"shock",dict(la=(2.8,.5+.4*sin(t*12),.1),ra=(2.8,.5+.4*sin(t*12+1),.1))); [upL(sc,T(X-2.6+1.5*i,1.4,3.3)@RX(-.5),c,.2,.2,"DC2626",.2) for i,c in enumerate("HELP")] if 0 else None; pb_(sc,t,hlp-.2,X,10.0,-1,("HELP!!",),"DC2626",6.2,2.0)
def qs(sc,t):
    X=H2_; room(sc,X,"BE185D","6B4A2F",30,24); sc.bx(8.0,2.6,2.0,T(X,1.3,1.4),"8A5A33",.06); [sc.cy(.13,7.4,T(X+q*3.8,3.7,.8),"FFFFFF",n=8) for q in(-1,1)]; [sc.bx(1.05,.2,3.4,T(X-3.68+1.05*i,7.6,1.2)@RX(.3),"16A34A" if i%2 else "FFFFFF",.03) for i in range(8)]; dave(sc,T(X,1.0,-1.0),"happy",CHEER(t)); [upL(sc,T(X-3.0+1.5*i,3.7+.12*abs(sin(t*8+i)),1.8),c,.24,.29,CC[i],.4) for i,c in enumerate("ABKRS")]; pb_(sc,t,sll-.2,X,10.4,-1,("LETTERS! £1 EACH",),"C2410C",8.0,1.7)
def qa(sc,t):
    X=H3; sc.bx(40,30,.5,T(X,12,-12),"1E1B4B",0); sc.bx(40,.3,24,T(X,-.1,0),"3F6212",0,spec=0); [sc.sp(.1,.1,.1,T(X-10+20*H(i),5+13*H(i+3),-11.5),"FFFFFF",emis=2) for i in range(30)]; n=t>nop-.1; dy=0 if not n else 16*cl((t-nop)*1.8)**2; m=T(X+.6*sin(t*2),9.6+.3*sin(t*3)+dy,-2); sc.cy(4.2,.7,m,"9AA2B2",.7,n=30,spec=1.5); sc.cy(4.2,.5,m@RX(pi)@T(0,.5,0),"7B8290",.5,n=30,spec=1.5); sc.sp(2.0,1.6,2.0,m@T(0,.5,0),"7DE3F4",spec=2,emis=.2); [sc.sp(.3,.3,.3,m@RY(a+t*2)@T(0,-.1,3.7),("FF4B4B","FFD23F","4ADE80")[i%3],emis=1.8) for i,a in enumerate(np.arange(0,2*pi,pi/5))]; g=m@T(0,1.1,.4); sc.sp(.75,.85,.7,g,"84CC16"); [sc.sp(.2,.3,.12,g@T(q*.3,.1,.62)@RZ(q*.3),"14161F",spec=2) for q in(-1,1)]
    if not n: [sc.bx(5.0-.0*i,.12,.12,T(X,1.2+1.6*((i+t*3)%5),-1),"FDE68A",.02,emis=1.) for i in range(5)]
    dave(sc,T(X,.1,.8),"shock" if not n else "flat",UP if not n else dict(la=(.4,.9,.9),ra=(.4,.9,.9)))
    pb_(sc,t,ali-.15,X,14.4,-1,("ALIENS?",),"16A34A",6.8,1.9,nop-.12); pb_(sc,t,nop-.08,X,9.6,-1,("NOPE.",),"DC2626",6.8,2.2)
def wP(sc,t):
    X=P_; sky(sc,X,t,"3B9BE8",60,7,16); y=6.4+.25*sin(t*2.4); m=T(X,y,-3.4); sc.bx(46,7.4,4,m,"F8FAFC",1.4,spec=.7); sc.bx(46,.6,4.1,m@T(0,-2.5,0),"DC2626",.1)
    for i in range(7):
        q=m@T(-9.6+3.2*i,.5,2.0); sc.bx(2.3,2.9,.16,q,"CBD5E1",.5); sc.bx(1.95,2.5,.18,q@T(0,0,.03),"475569",.45); h=q@T(0,-.28+.14*abs(sin(t*7+i)),.2); sk=k.SK[(i*2)%5]; sc.bx(1.25,1.25,.5,h,sk,.14); sc.panel(1.05,1.1,h@T(0,0,.27),k.face("shock" if t>pln-.15 else "happy" if i%2 else "flat",sk)); sc.bx(1.35,.42,.55,h@T(0,.6,0),HAIR[i%5],.12)
        if t>pln-.1 and i%2: [sc.bx(.42,.6,.3,q@T(p*.72,-.55,.35),sk,.1) for p in(-1,1)]
    pb_(sc,t,pln-.1,X,12.2,-1,("PEOPLE IN PLANES!",),"C2410C",8.4,1.9); [sc.bx(4,.08,.1,T(X+12-((t*34+6*i)%24),1+13*H(i+3),2+2*H(i)),"FFFFFF",0,emis=.7) for i in range(7)]
def wH(sc,t):
    X=Ap; sky(sc,X,t,"56B4F5",60,7,1.2); sc.bx(60,.2,40,T(X,0,0),"5DBB4A",0,spec=0); sc.bx(60,.08,4.4,T(X,.1,-9.5),"464B57",0); [sc.bx(1.8,.05,.3,T(X-24+4*i,.18,-9.5),"FFFFFF",0) for i in range(13)]; sc.cy(.7,8.4,T(X+6.8,4.2,-12.5),"E5E7EB",n=16); sc.cy(1.7,1.6,T(X+6.8,9.0,-12.5),"33404F",1.2,n=16,spec=1.5); sc.cy(2.0,.4,T(X+6.8,10,-12.5),"DC2626",n=16)
    sc.bx(8.6,4.6,5,T(X-1,2.3,.0),"A9452F",.05); sc.bx(9.0,.5,5.4,T(X-1,4.7,0),"E7D7BE",.05); [sc.bx(1.4,1.5,.12,T(X-3.8+2.8*i,2.8,2.55),"BFE3F7",.03,emis=.12) for i in range(3)]
    u=((t-b("h")+.1)/2.1)%1.0; px=X-17+34*u; py=11.8-2.6*sin(pi*min(1,u*1.0)); near=max(0,1-abs(px-X+1)/9); dave(sc,T(X-1,4.95-.3*near,.4)@S(1,1-.12*near,1),"happy" if near<.4 else "shock",dict(la=(.5,.2,.8),ra=(2.7,.3+.3*sin(t*10),.1)) if near<.3 else UP); plane2(sc,T(px,py+.6,-6)@RZ(-.07),.95); [stage.tree(sc,X+x,-5.5,.95,i) for i,x in enumerate((-9,4.6,9))]; [sc.bx(2.2,.07,.1,T(px-4-2*i,py-1.8-1.2*H(i),1),"FFFFFF",0,emis=.6) for i in range(4)]
    pb_(sc,t,mil-.12,X,15.6,-3,("MILWAUKEE",),"1E3A8A",8.8,2.1,air+.4); pb_(sc,t,low-.35,X,15.8,-3,("REALLY LOW!",),"DC2626",9.4,2.2)
def lady(sc,m,kind="happy",pose=None): return k.person(sc,m,"14B8A6",kind,3,pose,hat="bun",hair="7C2D12",legs="334155")
def sandw(sc,m,s=1.): m=m@S(s); [sc.bx(1.2,.2,1.0,m@T(0,.12+.42*i,0),"E8B878",.05) for i in range(2)]; sc.bx(1.3,.12,1.1,m@T(0,.3,0),"4ADE80",.03); sc.bx(1.2,.1,1.0,m@T(0,.4,0),"DC2626",.03)
def wL(sc,t):
    X=Lu; roof(sc,X,t); sc.cy(1.9,.2,T(X,RY_+1.9,.9),"FFFFFF",n=28); sc.cy(.2,1.9,T(X,RY_+.95,.9),"9AA2B2",n=10); sandw(sc,T(X-.8,RY_+2.0,1.4),.8); sandw(sc,T(X+.8,RY_+2.0,1.4),.8); coke(sc,T(X,RY_+2.0,.7),.55); sc.cy(.09,5.6,T(X,RY_+3.4,-.6),"9AA2B2",n=8); [sc.bx(3.0,.14,1.5,T(X,RY_+6.2,-.6)@RY(a)@RZ(-.3)@T(1.5,0,0),"DC2626" if i%2 else "FFFFFF",.04) for i,a in enumerate(np.arange(0,2*pi,pi/4))] if t<b("j")-.2 else None
    j=t>b("j")-.1; kk=t>b("k")-.2; dave(sc,T(X-2.9,RY_+.05,.2)@RY(.65 if not kk else .15),"flat" if not kk else "happy" if t>yes-.1 and t<bet-.4 else "smirk",dict(la=(.5,.1,.8),ra=(1.75+.3*sin(t*6),-.3,1.3),iry=lambda q:sandw(sc,q@T(0,-.2,.3)@RX(1.2),.6)) if not kk else dict(la=(1.5,-.45,1.5+.2*sin(t*14)),ra=(1.5,-.45,1.5-.2*sin(t*14))))
    lady(sc,T(X+2.9,RY_+.05,.2)@RY(-.65),"happy",dict(la=(.5,.1,.8),ra=(2.6+.15*sin(t*9),.15,.2)) if j and not kk else dict(la=(.5,.1,.9),ra=(.5,.1,.9)))
    if t<b("j"): u=(t-b("i")+.2)/2.2; plane2(sc,T(X-19+38*u,12.6,-7),.8); pb_(sc,t,lun-.15,X,9.7,.5,("LUNCH ON THE ROOF",),"C2410C",7.8,1.6,ass+.1)
    bub(sc,t,wel-.25,X+1.2,9.6,.5,("WELCOME!",),"16A34A",5.6,1.9,b("k")-.25,tail=1)
    if t>yes-.12: g=P(t,yes-.1); bulb(sc,T(X-2.6,RY_+5.6,.2),1,.55*g); pb_(sc,t,bet-.25,X-.7,10.6,-.5,("EVEN BETTER...",),"8B45E0",6.4,1.7)
def cabin_(sc,t):   # inside the plane
    X=Cb; o=b("o")-.4<t<b("p")-.1; u_=t>b("u")-.5; z=-5.2; sc.bx(40,.3,16,T(X,-.1,0),"3B4A6B",0); lk=(look-.12<t<b("m")+.1) or (t>lk2-.12); 
    for y,h in((1.6,3.6),(12.4,8.5)): sc.bx(40,h,.5,T(X,y,z),"9FB6D3",0)
    for i in range(-3,5): sc.bx(1.75,5.0,.5,T(X+4.6*i-2.3,5.8,z),"9FB6D3",0); q=T(X+4.6*i,5.8,z+.2); [sc.bx(3.1,.32,.3,q@T(0,y,0),"FFFFFF",.1) for y in(-2.4,2.4)]; [sc.bx(.32,4.9,.3,q@T(x,0,0),"FFFFFF",.1) for x in(-1.5,1.5)]
    sc.bx(60,16,.4,T(X,7,-12),"3B9BE8",0,emis=.25); [[sc.bx(ww,1.1,.6,T(X-16+((i*5.3-t*7)%32)+dx,3.5+4.4*H(i)+dy,-10.5),"FFFFFF",.4,emis=.4,spec=0) for dx,dy,ww in((0,0,3.4),(1.2,.6,2))] for i in range(7)]
    sc.bx(40,2.0,2.4,T(X,11.4,z+1.0),"7E98BA",.3); [sc.bx(.08,1.8,.1,T(X-10+4*i,11.4,z+2.25),"9AA2B2",0) for i in range(6)]
    for i in range(-2,3):
        x=X+4.6*i; tm=o and t>btn-.25+.09*abs(i); sc.sp(.35,.35,.2,T(x-1.4,10.1,z+1.6),"FFB020" if tm else "9AA2B2",emis=2.*tm)
        sc.bx(2.6,1.2,2.2,T(x,.9,-2.6),"1D4ED8",.2); sc.bx(2.6,3.7,.6,T(x,3.0,-3.9),"2563EB",.25) if not lk or i else sc.bx(2.6,1.7,.6,T(x,2.0,-3.9),"2563EB",.25)
        kd="happy" if not o else "shock"; pz=dict(ll=(1.4,1.4),rl=(1.4,1.4),la=(.6,.1,.9),ra=(.6,.1,.9))
        if o: pz.update(ra=(2.9,.05+.15*sin(t*12+i),.1))
        if i==0:
            if lk: r=pi; dave(sc,T(x-1.2,-.5,-3.6)@RY(pi-.35),"happy",dict(la=(2.0,.1,.6),ra=(2.0,.1,.6))) if u_ else civ(sc,3,T(x-1.2,-.5,-3.6)@RY(pi-.35),"happy",dict(la=(2.0,.1,.6),ra=(2.0,.1,.6)))
            elif u_: dave(sc,T(x,-.1,-2.5),"happy",pz)
            else: civ(sc,3,T(x,-.1,-2.5),kd if t>b("o")-.5 or t>hom-.3 else "flat",pz)
        else: civ(sc,i+4,T(x,-.1,-2.5),kd if o or i%2 else "flat",pz)
    if o: k.person(sc,T(X+2.2,0,1.6)@RY(-.5),"B91C1C","shock",1,dict(la=(.7,.8,1.),ra=(.7,.8,1.)),hat="bun",hair="14161F",legs="7F1D1D"); pb_(sc,t,btn-.15,X,12.0,0,("DING DING DING",),"C2410C",7.2,1.6,b("o2")-.1); bub(sc,t,exc-.05,X-.2,9.2,.5,("WHERE ARE","WE GOING?!"),"DC2626",6.4,2.9)
    elif t<b("m"): pb_(sc,t,ima-.1,X,9.0,0,("NEARLY HOME",),"16A34A",6.8,1.7,look-.15)
    elif u_: pb_(sc,t,syd-.2,X,9.0,0,("LANDING IN SYDNEY",),"1E3A8A",7.8,1.6,lk2-.12)
def town(sc,X,t,rows,g="5DBB4A",roofc="1F2430",who_="dave",t0=(0,0),fresh=1.,sand=False):
    """seen from the plane window: the ground is a wall facing us"""
    z=-8; oy=.5*sin(t*.5); sc.bx(62,.3,50,T(X,.02,16),g,0,spec=0); sc.bx(62,44,.4,T(X,8,z),g,0,spec=0); [sc.bx(62,1.9,.1,T(X,y+oy,z+.25),"4B5563",0) for y in(-1.2,16.6)]; [sc.bx(1.9,44,.12,T(X+x,8,z+.25),"4B5563",0) for x in(-8.6,8.6,25,-25)]; [sc.bx(1.0,.14,.05,T(X-26+3*i,y+oy,z+.34),"FFFFFF",0) for i in range(18) for y in(-1.2,16.6)]
    for i in range(14):
        x=(-13.2,13.2,-18.5,18.5,-4,3.5,-13,13)[i%8]; y=(4,9,12,2,20.6,20.4,19.5,20)[i%8]+(-9 if i>7 else 0); c=BR[i%6]
        if i>7 and abs(x)<6: y=-5.4
        m=T(X+x,y+oy,z+.8); [sc.bx(4.6,1.9,1.4,m@T(0,q*.95,.2)@RX(-q*.35),c,.04) for q in(-1,1)]; sc.bx(.6,.6,1.0,m@T(1.3,.6,.9),"8A3A28",.03)
    [sc.sp(1.1,1.1,1.0,T(X+(6.9,-6.9,6.8,-6.8,-10.9,10.9,5.5,-6,0)[i],(1.4,2.6,14.2,14.0,7,15,19,19,-3.8)[i]+oy,z+.9),"2F8F46",spec=0) for i in range(9)]
    [car(sc,T(X-14+((t*4+11*i)%28),(-1.6 if i%2 else 16.2)+oy,z+.3)@RX(pi/2)@RY(pi/2)@S(.5),CC[i]) for i in range(4)]
    m=T(X,7.6+oy,z+1.0); sc.bx(11.2,10.8,1.6,m,"C98A5E",.05); sc.bx(10.6,10.2,.2,m@T(0,0,.76),roofc,.02,spec=.05); [sc.bx(10.6,.04,.04,m@T(0,-4+2*i,.88),"3A4150",0) for i in range(5)]
    R=len(rows)
    for r,(tx,tt) in enumerate(rows):
        c=min(.27,9.6/(6*len(tx)-1)); h=.33 if len(tx)>3 else .24; y=(3.0,.35,-2.5)[r] if R==3 else 1.8-3.6*r
        for n,ch in enumerate(tx):
            if t<tt+.035*n: continue
            g_=P(t,tt+.035*n)
            for rr,row in enumerate(stage.GL[ch]):
                for q in __import__("re").finditer("1+",row): a,e=q.span(); sc.bx((e-a)*c+.02,h+.02,.12,m@T((n*6+(a+e)/2-(len(tx)*6-1)/2)*c,y+(3-rr)*h*g_,.93),"FFFFFF",0,emis=.35)
    p=m@T(4.2,-4.0,.9)@RX(pi/2)@S(.42); (dave(sc,p,"happy",UP) if who_=="dave" else oz(sc,p,"happy",UP))
def shad(sc,X,t,t0,d=1.8): # shadow of the plane sweeping over the town
    u=(t-t0)/d; m=T(X-20+40*u,2+13*u,-6.1)@RZ(.31); [sc.bx(a,h,.04,m@T(x,0,0)@RZ(r),"20303A",.0,spec=0) for a,h,x,r in((10,1.3,0,0),(1.7,11,0,0),(1.1,4,-4.4,0))]
def cl2(sc,X,t): [[sc.sp(r_,r_*.6,.5,T(X-15+((i*9.5+t*3.4)%30)+dx,(-.2,18.2,18.9)[i%3]+dy,-2),"FFFFFF",emis=.3,spec=0) for dx,dy,r_ in((0,0,1.5),(1.4,.3,1.1),(-1.4,.1,1.1))] for i in range(3)]
def wAe(sc,t):
    X=Ae
    if t<b("n")+.3: town(sc,X,t,[("WELCOME",wtc-.1),("TO",W("m","to")-.05),("CLEVELAND",cle-.12)]); shad(sc,X,t,b("m")-.4,1.7)
    else: town(sc,X,t,[("WELCOME",0),("TO",0),("CLEVELAND",0)] if t<b("u") else []); shad(sc,X,t,b("r")+.3,2.2); pb_(sc,t,rl_-.15,X,15.2,-3,("REAL STORY",),"16A34A",8.4,2.0,n19-.12); pb_(sc,t,n19-.08,X,15.2,-3,("MILWAUKEE, 1978",),"1E3A8A",9.0,2.0)
def wM(sc,t):
    X=Mp; room(sc,X,"4C1D95","5B3A1E",34,26); m=T(X,8.6,-3.6); sc.bx(9.8,8.6,.3,m,"8A5A33",.1); sc.bx(9.2,8.0,.1,m@T(0,0,.15),"8FCB6B",.02); sc.sp(1.15,3.0,.1,m@T(-1.9,.9,.18)@RZ(-.1),"2C7FB8"); sc.sp(1.0,2.3,.1,m@T(1.3,1.7,.18)@RZ(.5),"2C7FB8"); sc.sp(1.5,.6,.1,m@T(2.7,-.6,.18)@RZ(.35),"2C7FB8")
    p1=(-3.2,.6); p2=(2.6,-1.5); 
    for (x,y),c in((p1,"2563EB"),(p2,"DC2626")): sc.cy(.1,1.0,m@T(x,y+.4,.5),"E5E7EB",n=8); sc.sp(.36,.36,.36,m@T(x,y+1.0,.5),c,spec=1)
    plate(sc,m@T(-2.7,-.15,.3),3.2,.75,("MILWAUKEE",),"2563EB","FFFFFF",.5,150); plate(sc,m@T(2.7,-2.2,.3),3.2,.75,("CLEVELAND",),"DC2626","FFFFFF",.5,150); q=E_(t,dif-.4,dif+.7); n=int(14*q); [sc.bx(.3,.12,.08,m@T(p1[0]+(p2[0]-p1[0])*i/14,p1[1]+.2+(p2[1]-p1[1])*i/14+1.1*sin(pi*i/14),.35)@RZ(-.3),"14161F",0) for i in range(n)]; 
    if q>0 : plane2(sc,m@T(p1[0]+(p2[0]-p1[0])*q,p1[1]+.4+(p2[1]-p1[1])*q+1.1*sin(pi*q),.7)@RZ(.4-.9*q),.13)
    pb_(sc,t,dif-.1,X,14.0,-2.6,("DIFFERENT CITY",),"DC2626",9.0,1.9,sta-.25); pb_(sc,t,sta-.2,X,14.0,-2.6,("DIFFERENT STATE!",),"C2410C",9.0,1.8)
    civ(sc,3,T(X-2.4,0,1.4)@RY(.3),"shock",UP); dave(sc,T(X+2.4,0,1.4)@RY(-.3),"happy",dict(la=(.4,.1,.5),ra=(2.3,.2,.2)))
def wC(sc,t):
    X=Cn; room(sc,X,"0F766E","6B4A2F",32,24); [sc.bx(1.5,16,.4,T(X+q*6,8,-6.8),"B45309",.1) for q in(-1,1)]; sc.bx(6.6,2.6,2.2,T(X,1.3,1.4),"7A4A26",.08); sc.bx(7.0,.3,2.6,T(X,2.7,1.4),"5B3418",.05); j=t>jok-.2; h=k.person(sc,T(X-.2,1.0,-.8),"334155","angry" if not j else "happy",0,dict(la=(1.35,.1,.6),ra=(1.35+.12*sin(t*22),-.15,.7)) if not j else dict(la=(.8,.6,1.4),ra=(.8+.2*sin(t*16),.6,1.4)),hair="C9CDD4",legs="334155"); [sc.bx(.42,.42,.08,h@T(q*.3,.18,.7),"14161F",.12) for q in()]; t0=h@T(0,-.66,0); sc.bx(.24,1.1,.08,t0@T(0,-.6,.55),"DC2626",.02); [sc.cy(.09-.0*a,1.0,t0@T(a*.5,-.3,.5)@RZ(a*.5),GOLD,n=8) for a in(-1,1)]; sc.sp(.35,.35,.12,t0@T(0,-.95,.6),GOLD,spec=1.5)
    plate(sc,T(X,1.4,2.52),4.6,1.0,("COUNCIL",),"5B3418","FFD23F",.4); q=E_(t,b("p")-.2,let_+.2); m=T(X+.0,9.8,-3)@RZ(-.04)@S(max(.05,P(t,let_-.35))); 
    if t>let_-.4 and not j: sc.bx(7.4,5.2,.2,m,"FFFDF5",.04); [sc.bx(6.0-(i%2)*1.3,.16,.05,m@T(-.3+(i%2)*-.65,1.7-.5*i,.12),"9AA2B2",0) for i in range(3)]; t>pan-.15 and plate(sc,m@T(0,-1.1,.16)@S(P(t,pan-.1)),5.6,2.0,("PANIC!",),"DC2626","FFFFFF",.6)
    pb_(sc,t,jok-.1,X-.2,9.2,-2,("JUST JOKING",),"16A34A",6.8,1.8,prb-.12); pb_(sc,t,prb-.08,X-.2,9.2,-2,("PROBABLY.",),"8B45E0",6.4,1.8); [bag(sc,0) for _ in ()]
def oldd(sc,m,t): h=k.person(sc,m,"F07A1A","happy",0,dict(la=(.4,.1,.4),ra=(2.6+.2*sin(t*8),.2,.2)),hat="cap",hair="E5E7EB"); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label(("DAVE",),300,120,"FFFFFF","14161F"),.3); sc.bx(1.2,.75,.3,h@T(0,-.62,.6),"F3F4F6",.12); [sc.bx(.42,.12,.1,h@T(q*.33,.42,.68),"F3F4F6",.03) for q in(-1,1)]; return h
def wN(sc,t):
    X=Nw; roof(sc,X,t,1); [flatL(sc,c,X-4.8+3.2*i,RY_+.08,1.9,.5,.62) for i,c in enumerate("LCO")]; oldd(sc,T(X,RY_+.06,-.6),t); tin(sc,T(X-2.4,RY_+.05,-.4)); y=1978+int(41*E_(t,b("s")-.1,fty+.2)); [plane2(sc,T(X-22+((t-b("s")+1)*16)%44,14.5,-10),.7)]
    if t<b("t")-.1: pb_(sc,t,b("s")-.1,X,10.6,-2,(str(y) if t<fty+.2 else "40+ YEARS LATER",),"1E3A8A",8.4,2.0,stl-.05); pb_(sc,t,stl,X,10.6,-2,("STILL THERE!",),"16A34A",8.0,2.0)
    else: pb_(sc,t,b("t")-.05,X,9.6,-2,("BEST BIT?",),"8B45E0",6.8,1.9)
def oz(sc,m,kind="smirk",pose=None): return k.person(sc,m,"16A34A",kind,3,pose,hat="cowboy",hair="D9A441",legs="B98246")
def roo(sc,m,t): m=m@T(0,.8*abs(sin(t*6)),0); c="B9773F"; sc.sp(.95,1.35,.85,m@T(0,1.7,0),c); h=m@T(.45,3.4,0); sc.sp(.62,.55,.45,h,c); sc.sp(.35,.28,.3,h@T(.5,-.1,0),"D9A878"); sc.sp(.1,.1,.12,h@T(.82,-.05,0),"14161F"); [sc.sp(.15,.55,.12,h@T(-.2,.75,q*.22),c) for q in(-1,1)]; [sc.sp(.07,.1,.06,h@T(.3,.15,q*.4),"0B0B10") for q in(-1,1)]; [sc.bx(1.5,.25,.35,m@T(.4,.15,q*.45),c,.1) for q in(-1,1)]; rod(sc,m,(-.6,1.0,0),(-2.2,.2,0),.45,c); rod(sc,m,(.7,2.2,.3),(1.2,1.7,.3),.25,c)
def wO(sc,t):
    X=Au; sky(sc,X,t,"38BDF8",60,5,1); sc.bx(60,.2,40,T(X,-.05,0),"D98E45",0,spec=0); sc.bx(60,.1,8,T(X,.1,-13),"2C7FB8",0,spec=.8); [ (sc.sp(1.5-.2*i,2.6-.35*i,1.0,T(X-5.6+1.7*i,1.2,-12.4)@RZ(-.5),"FFFFFF",spec=.8)) for i in range(4)]; sc.bx(8.4,1.0,2,T(X-3.6,.6,-12.2),"E7C9A0",.05)
    [sc.add(k.arc(),T(X+7,1.6,-13)@S(5.6,3.6,1.4)@T(0,0,0),"64748B")]; sc.bx(12,.3,.6,T(X+7,2.4,-13),"64748B",.03)
    sc.bx(11,3.4,7,T(X,1.6,-1.4),"94A3B8",.04); sc.bx(11.2,.2,7.2,T(X,3.35,-1.4),"B91C1C" if 0 else "475569",.03); [sc.bx(.08,3.2,.1,T(X-5.2+.8*i,1.6,2.15),"64748B",0) for i in range(14)]; sc.bx(3.4,2.4,.15,T(X-2.4,1.3,2.15),"1E293B",.03); [flatL(sc,c,X-1.6+3.2*i,3.5,.0,.45,.55) for i,c in enumerate("LO")]
    s_=.5*sin(t*5); oz(sc,T(X-1.6,3.5,-1.6)@RY(.7),"happy",dict(la=(1.0+.25*s_,.0,.5),ra=(1.25+.25*s_,-.1,.3))); rod(sc,T(0,0,0),(X-.6,6.4,-.7),(X+1.0+.4*s_,3.9,.6+.3*s_),.16,"F5B700"); sc.cy(.34,1.4,T(X+1.0+.4*s_,3.8,.6+.3*s_)@RZ(pi/2),"FFFFFF",n=14); tin(sc,T(X-4,3.45,-1)); roo(sc,T(X+4.0,.05,4.0)@RY(pi-.5),t); palm(sc,X-7,-4,7)
    pb_(sc,t,t21-.2,X,13.8,-3,("2021",),"1E3A8A",6.0,2.0,man_-.1); pb_(sc,t,man_-.05,X,13.8,-3,("COPYCAT!",),"DC2626",7.6,2.0,aus-.2); pb_(sc,t,aus-.15,X,13.6,-3,("AUSTRALIA",),"16A34A",8.4,2.1)
def wV(sc,t): X=Ae2; town(sc,X,t,[("WELCOME",wtp-.1),("TO",W("v","to")-.05),("PERTH",per-.1)],g="C9A15A",who_="oz"); shad(sc,X,t,b("v")-.4,1.8); t>per+.45 and board(sc,T(X,15.4,-3)@S(P(t,per+.5)),("WRONG AGAIN!",),"DC2626",8.8,2.0); conf(sc,t,per+.4,X,-3)
WL=[(A,15),(Bb,17),(Sg,24),(H1,20),(H2_,15),(H3,20),(P_,23),(Ap,26),(Lu,15),(Cb,18),(Ae,28),(Mp,17),(Cn,16),(Nw,15),(Au,26),(Ae2,28)]
def fill(sc,cx,t):
    for (a,wa),(c,wc) in zip(WL[:-1],WL[1:]):
        lo,hi=a+wa,c-wc
        if hi-lo<3 or cx<lo-18 or cx>hi+18: continue
        m=(lo+hi)/2; L=hi-lo; sc.bx(L,.1,30,T(m,0,2),"5DBB4A",0,spec=0); sc.bx(L,.12,5,T(m,.02,3),"464B57",0); n=max(1,round(L/7.5)); [hs(sc,lo+L*(i+.5)/n,-8,i+int(lo),7.5) for i in range(n)]; [stage.tree(sc,lo+L*i/n,-3.5,1.0,i) for i in range(1,n)]
def s_all(t,u):
    sc=k.Scene(); c=CAM(t); e=tuple(c[:3]); g=tuple(c[3:]); cx=g[0]; land(sc,460,L=1300,road=False,g="6CBF52"); [stage.cloud(sc,cx-54+18*i+(t*.7)%18,30+6*H(i),-84,1.8) for i in range(7)]
    fill(sc,cx,t)
    for x,f in((A,wA),(Bb,wB),(Sg,wS),(H1,qh),(H2_,qs),(H3,qa),(P_,wP),(Ap,wH),(Lu,wL),(Cb,cabin_),(Ae,wAe),(Mp,wM),(Cn,wC),(Nw,wN),(Au,wO),(Ae2,wV)):
        if abs(x-cx)<31: f(sc,t)
    for x,t0 in((Ae,0),(Ae2,0)):
        if abs(x-cx)<20: cl2(sc,x,t)
    sh=(0,0,0)
    for q in(nop,cle,per,nop2,pan): sh=add(sh,shake(t,q,.25,.35))
    return sc,add(e,sh),g,51,dict(k.DAY,fog=.002,sun=(.25,.5,.83)),dict(focus=(g[0],max(0,g[1]-6),-3),radius=24 if e[2]<28 else 30)
ONETAKE=1; SND=dict(fx=[("squeak",.15),("squeak",.7),("squeak",1.2),("squeak",1.7)]+[("whoosh",b(x)-.2) for x in("b","c","d","d2","e","g","h","i","k","l","m","n","o","p","q","r","s","t2","u","v")]+[("pop",gia),("ding",own),("boom",six),("pop",grn),("pop",nei),("boom",str_),("horn",hlp),("whoosh",W("d","is",1)-.2),("coins",sll),("up",ali-.2),("boom",nop),("whoosh",nop+.1),("sad",rea),("cheer",mad),("pop",who),("ding",onl),("machine",b("g")-.1),("crowd",pln),("ding",mil),("machine",air),("whoosh",low-.2),("boom",low),("pop",lun),("machine",b("i")+.3),("pop",wel-.2),("ding",yes),("boom",bet),("bell",ima),("ding",hom),("pop",look),("pops",wtc-.1),("crash",cle),("boom",cle+.05),("pops",dif-.3),("boom",sta),("bell",btn-.1),("bell",btn+.35),("bell",btn+.8),("pop",exc),("boom",whe),("flip",let_-.3),("boom",pan),("cheer",jok),("sad",prb),("boom",nop2),("squeak",fre),("squeak",fre+.4),("ding",rl_),("ding",n19),("up",b("s")),("cheer",stl),("pop",bst),("squeak",man_),("squeak",man_+.5),("pop",t21),("ding",aus),("bell",syd),("pop",lk2),("pops",wtp-.1),("crash",per),("boom",per+.05),("cheer",per+.4)],sections=[0])
run_film(None,s_all,END); SHOTS=stage.SHOTS; TOTAL=stage.TOTAL; TM=stage.TM
if __name__=="__main__": stage.main()
