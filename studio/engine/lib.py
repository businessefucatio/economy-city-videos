from props2 import *
import stage
LUX=dict(k.ROOM,sunc=(.6,.55,.55),amb=(.44,.40,.50)); BRT=dict(k.DAY,amb=(.62,.62,.66),sunc=(1.0,.95,.88))
def lux(sc,c="3A2D4A",f="2A2233"): sc.bx(80,.2,80,T(0,-.1,0),f,0,spec=.9); sc.bx(80,40,.5,T(0,14,-13),c,0); [sc.bx(.35,40,.3,T(-14+j*4.7,14,-12.6),GOLD,.04) for j in range(7)]; sc.lights+=[(0,10.5,0,1.5,1.3,1.0,20),(-2,7,7,.7,.65,.75,12)]
def ped(sc,x,z,h=4.4,r=2.1): sc.cy(r,h,T(x,h/2,z),"F4F6FA",n=30); sc.cy(r+.2,.25,T(x,h+.05,z),GOLD,n=30,spec=.9)
def fan(sc,i,x,z,t,yaw=pi,p=1.): civ(sc,i,T(x,.5*abs(sin(t*13+i)),z)@RY(yaw),"happy",dict(la=(2.0,.1,.1),ra=(2.0+.2*sin(t*12+i),.1,.1),iry=lambda q:bills(sc,q@T(0,-.2,0),2)))
def cake(sc,m,s=1.):
    m=m@S(s); [ (sc.cy(r,1.5,m@T(0,.75+j*1.5,0),["F9A8D4","FFFFFF","F9A8D4"][j],n=28),[sc.sp(.24,.24,.24,m@T(math.cos(a)*r*.97,1.5+j*1.5,sin(a)*r*.97),"FFFFFF") for a in np.arange(0,2*pi,.55/r*1.4)]) for j,r in enumerate((2.3,1.65,1.0))]; sc.sp(.42,.42,.42,m@T(0,4.8,0),"DC2626",spec=1.)
AM=dict(la=(.4,1.1,1.0),ra=(.4,1.1,1.0)); PT=lambda t:dict(la=(.4,.3,1.),ra=(1.9+.06*sin(t*9),.3,.1)); OLD=dict(SEP,amb=(.58,.50,.42),sunc=(1.15,.92,.66),fog=.004)
def flipb(sc,t,t0,y,z,a,b_,ww=7.4,hh=3.8,c0="DC2626",c1="16A34A"):
    fl=ez((t-t0+.05)/.28); board(sc,T(0,y,z)@RX(2*pi*fl)@S(1+.35*sin(pi*fl)),(a,) if fl<.5 else (b_,),c0 if fl<.5 else c1,ww,hh); puff(sc,t,t0+.15,(0,y,z+1),18,CC,9)
def bake(sc,c="FFE1E9",c2="FBC4D3",f="F7B7C9"):
    sc.bx(80,.2,80,T(0,-.1,0),f,0,spec=.5); sc.bx(80,40,.5,T(0,14,-13),c,0); [sc.bx(1.6,40,.1,T(-15+j*3.4,14,-12.7),c2,0) for j in range(10)]
def chef(sc,i,m,kind="happy",pose=None,**q):
    h=k.person(sc,m,"FFFFFF",kind,i,pose,hair=HAIR[i%5],**q); sc.cy(.72,.5,h@T(0,.95,0),"FFFFFF"); sc.sp(.95,.6,.95,h@T(0,1.45,0),"FFFFFF"); return h
def oven(sc,m,t,s=1.):
    m=m@S(s); sc.bx(6.4,6.6,3.6,m@T(0,3.3,0),"9AA6B8",.15,spec=.9); sc.bx(5.2,3.4,.2,m@T(0,2.5,1.8),"2B2F38",.1); sc.bx(4.5,2.6,.2,m@T(0,2.5,1.88),"FF8A1F",.06,emis=.9+.25*sin(t*9)); sc.bx(4.6,.25,.3,m@T(0,4.55,2.0),"FFFFFF",.05,spec=1.)
    [sc.cy(.34,.3,m@T(x,5.6,1.85)@RX(pi/2),"DC2626" if x else GOLD) for x in(-2,-1,0,1,2)]; sc.cy(.6,3.0,m@T(1.8,8,-.6),"6B7280")
    for i in range(4): p=(t*.6+i*.25)%1; sc.sp(.5+p,.5+p,.5+p,m@T(1.8+.6*sin(i+p*3),9.6+3*p,-.6),"FFFFFF",emis=.2)
def taxi(sc,m,ph=0.):
    car(sc,m,"FFC928"); [sc.bx(.16,1.2,.16,m@T(x,2.4,z),"14161F",.03) for x in(-1.1,1.1) for z in(-1.3,.9)]; sc.bx(2.5,.2,2.6,m@T(0,3.05,-.2),"FFC928",.08); sc.bx(1.5,.6,.5,m@T(0,3.45,.6),"FFFFFF",.06,emis=.3); sc.panel(1.4,.5,m@T(0,3.45,.87),k.label(("TAXI",),260,95,"FFFFFF","14161F"),.5)
def modelt(sc,m,part=1.):
    m=m; bl="1B1C22"
    if part>.0:
        sc.bx(2.0,.25,5.2,m@T(0,1.1,0),"3A2A1C",.04)
    if part>.25:
        for s in(-1,1):
            for z in(-1.75,1.75):
                wm=m@T(s*1.25,.85,z)@RZ(pi/2); sc.cy(.85,.22,wm,"14151A",n=24); sc.cy(.66,.26,wm,"E9DFC8",n=24); [sc.bx(1.34,.28,.09,wm@RY(a),"8A6A3A",.01) for a in(0,pi/4,pi/2,3*pi/4)]; sc.cy(.2,.34,wm,"C9A227",n=12)
    if part>.5:
        sc.bx(1.7,1.15,1.6,m@T(0,1.75,1.65),bl,.1,spec=1.); sc.bx(1.8,1.35,.16,m@T(0,1.8,2.5),"C9A227",.05,spec=1.2); sc.bx(1.45,1.0,.1,m@T(0,1.8,2.58),"2B2F38",.02); [sc.sp(.27,.27,.2,m@T(s*.95,1.95,2.6),"FFF6C9",emis=.6) for s in(-1,1)]; [sc.bx(.55,.1,1.7,m@T(s*1.25,1.78,1.75)@RX(-.12*0),bl,.04,spec=1.) for s in(-1,1)]
    if part>.75:
        sc.bx(2.2,1.2,2.9,m@T(0,1.85,-.75),bl,.1,spec=1.); sc.bx(1.9,.35,.8,m@T(0,2.5,-.4),"5B2A12",.1); sc.bx(1.9,.95,.3,m@T(0,2.75,-.95),"5B2A12",.1); [sc.bx(.09,2.1,.09,m@T(x,3.2,z),"C9A227",.01) for x in(-1.05,1.05) for z in(-2.1,.8)]; sc.bx(2.5,.18,3.4,m@T(0,4.25,-.65),"24252C",.07)
def ford(sc,m,kind="flat",pose=None): return k.person(sc,m,"4B5563",kind,3,pose,hair="C9CDD4",legs="374151")
def worker(sc,i,m,kind="flat",pose=None): return k.person(sc,m,["3E5C76","5C6B4F","7A4F3A"][i%3],kind,i,pose,hat="cap",legs="2C3550")
def works(sc):
    sc.bx(80,.2,80,T(0,-.1,0),"9A8468",0); sc.bx(80,40,.5,T(0,14,-14),"B5735A",0); [ (sc.bx(3.6,5.6,.2,T(-13+j*5.2,10.5,-13.7),"F9E7B5",.03,emis=.45),sc.bx(.16,5.6,.24,T(-13+j*5.2,10.5,-13.66),"5A4636",0),sc.bx(3.6,.16,.24,T(-13+j*5.2,10.5,-13.66),"5A4636",0)) for j in range(6)]
def dog(sc,m,s=1.):
    m=m@S(s); [sc.bx(5.4,1.1,1.0,m@T(0,.55,z),"E0A050",.4) for z in(-.75,.75)]; sc.bx(5.2,.5,2.0,m@T(0,.25,0),"D98E45",.22); sc.bx(6.2,.95,.95,m@T(0,1.05,0),"B5452E",.42,spec=.9); [sc.bx(.62,.14,.2,m@T(-2.5+j*.5,1.58,0)@RY(.9 if j%2 else -.9),"FFD23F",.05) for j in range(11)]
stage.GL.update({"H":["10001","10001","10001","11111","10001","10001","10001"],"W":["10001","10001","10001","10101","10101","11011","10001"],"X":["10001","10001","01010","00100","01010","10001","10001"],"Z":["11111","00001","00010","00100","01000","10000","11111"],"J":["00111","00010","00010","00010","00010","10010","01100"],"Q":["01110","10001","10001","10001","10101","10010","01101"]})
SHK=dict(la=(2.7,-.2,1.6),ra=(2.7,-.2,1.6))
def env_room(sc,wall="DDEBF7",stripe="CBDDEE",floor="C9D6E2"): bake(sc,wall,stripe,floor)
def pb(sc,t,t0,x,y,z,txt,c,ww=7,hh=3,rz=0.,fg="FFFFFF",pf=True):
    q=pop(t,t0-.05)
    if q>0: board(sc,T(x,y,z)@S(max(.01,q))@RZ(rz),txt if isinstance(txt,tuple) else (txt,),c,ww,hh,fg); pf and puff(sc,t,t0,(x,y,z+1),10,["FFFFFF","FFD23F"],8)
def sl(sc,t,t0,x,y,z,txt,c,ww=7,hh=3,rz=0.,fg="FFFFFF"):
    if t>t0-.14: board(sc,T(x,y+8*(1-slam(t,t0)),z)@RZ(rz),txt if isinstance(txt,tuple) else (txt,),c,ww,hh,fg); puff(sc,t,t0,(x,y,z+1),14,CC,9)
def cam(t,u,L=5.,sh=(),tgt=(0,6.4,-3),e=k.DAY,a=(.5,6.9,19.0),b=(.1,6.8,18.0),r=17):
    s=(0,0,0)
    for q in sh: s=add(s,shake(t,*q) if isinstance(q,tuple) else shake(t,q,.28))
    return add(lp(a,b,ez(u/L)),s),tgt,52,e,dict(focus=(0,0,-2.5),radius=r)
def host(sc,t,pose=None,x=-2.6,z=2.8,ry=.25): hst(sc,T(x,0,z)@RY(ry),t,pose,brow=1)
def title(t,u,rows,prop,wall=("FFE1E9","FBC4D3","F7B7C9")):
    """rows: [(text,word_time,color,y,cw,ch)]"""
    sc=k.Scene(); bake(sc,*wall); a=rows[0][1]
    t>a-.14 and sc.bx(11.4,8.0,.4,T(0,11.1+12*(1-slam(t,a)),-4.1),"14161F",.12); sh=[]
    for tx,t0,c,y,cw,ch in rows:
        letters(sc,tx,T(0,y,-3.2),cw,ch,1.1,t,t0,c); sh.append((t0+.18,.25)); [puff(sc,t,t0+.18+i*.07,(-4+i*1.6,y+1,-2.4),4,["FFD23F","FFFFFF"],5) for i in range(5)]
    sc.bx(11.4,.4,1.8,T(0,7.1,-3.2),"FFFFFF",.06); [sc.bx(.5,7.0,.5,T(s*5.0,3.5,-3.2),GOLD,.06) for s in(-1,1)]
    sc.cy(1.5,1.4,T(2.4,.7,-.6),"FFFFFF",n=30); prop(sc,T(2.4,1.4,-.6)@RY(t*1.5)); hst(sc,T(-2.0,0,.8)@RY(.25),t,dict(la=(.4,.3,1.1),ra=(1.75+.08*sin(t*9),.35,.1)),brow=1)
    return (sc,)+cam(t,u,2,sh,(0,7.2,-2),BRT,(.6,7.4,21.6),(.5,7.4,20.4),19)
def telly(sc,m): sc.bx(3.4,2.2,.3,m@T(0,1.5,0),"14161F",.06); sc.bx(3.1,1.9,.1,m@T(0,1.5,.15),"3B82F6",.03,emis=.6); sc.bx(1.4,.2,.8,m@T(0,.1,0),"14161F",.04)
def sofa(sc,m,c="8B45E0"): sc.bx(4,.9,1.8,m@T(0,.6,0),c,.2); sc.bx(4,1.5,.6,m@T(0,1.3,-.8),c,.2); [sc.bx(.6,1.3,1.9,m@T(s*1.9,.85,0),c,.2) for s in(-1,1)]
def roll_(sc,m): sc.cy(.5,.8,m@T(0,.4,0),"FFFFFF",n=16); sc.cy(.18,.82,m@T(0,.4,0),"A98B6A",n=10)
def canoe(sc,m,c="DC2626"): sc.bx(7,.8,1.5,m,c,.38); sc.bx(5.6,.3,1.0,m@T(0,.38,0),"3A2A1C",.1); [sc.bx(.8,.9,.8,m@T(s*3.3,.2,0)@RZ(s*.5),c,.3) for s in(-1,1)]
def soda(sc,m,s=1.): m=m@S(s); sc.cy(.75,2.0,m@T(0,1.0,0),"FFFFFF",1.2); sc.cy(.86,.8,m@T(0,1.1,0),"2B6BF3",1.08); sc.cy(.95,.14,m@T(0,2.05,0),"E5E7EB"); sc.bx(.14,1.5,.14,m@T(.2,2.7,0)@RZ(-.15),"DC2626",.03)
def vac(sc,m,c="DC2626",s=1.):
    m=m@S(s); sc.bx(2.2,.75,1.8,m@T(0,.4,.5),c,.18,spec=.8); sc.bx(2.3,.2,.4,m@T(0,.3,1.4),"14161F",.05); sc.sp(.22,.22,.1,m@T(-.6,.6,1.42),"FFF6C9",emis=.8); sc.sp(.22,.22,.1,m@T(.6,.6,1.42),"FFF6C9",emis=.8); n=m@T(0,.8,0)@RX(-.35); sc.bx(1.3,2.6,.8,n@T(0,1.4,0),"374151",.3,spec=.5); sc.bx(.22,2.2,.22,n@T(0,3.5,0),"9AA6B8",.06); sc.bx(.9,.25,.3,n@T(0,4.6,.1),c,.08)
def plane(sc,m,s=1.,c="2B6BF3"):
    m=m@S(s); sc.bx(6.4,1.5,1.5,m,"FFFFFF",.6,spec=.6); sc.bx(5.6,.25,1.56,m@T(-.2,-.1,0),c,.05); sc.sp(1.0,.7,.7,m@T(3.0,0,0),"FFFFFF"); sc.bx(.5,.35,1.2,m@T(3.35,.25,0),"1F2937",.1); sc.bx(1.6,.16,7.6,m@T(.2,-.25,0)@RY(.0),"E5E7EB",.05); sc.bx(1.2,1.9,.18,m@T(-2.9,1.2,0)@RZ(.35),c,.05); sc.bx(.9,.12,3.0,m@T(-2.8,.4,0),"E5E7EB",.04); [sc.cy(.38,1.0,m@T(.6,-.65,s_*2)@RZ(pi/2),"6B7280",n=14) for s_ in(-1,1)]
def rat(sc,m,s=1.,tail=True,ph=0.,c="8A8F99"):
    m=m@S(s); sc.sp(.75,.65,1.15,m@T(0,.7,0),c); h=m@T(0,.85,1.15); sc.sp(.5,.48,.62,h,c); sc.sp(.13,.13,.13,h@T(0,-.05,.62),"F472B6"); [sc.sp(.3,.3,.08,h@T(q*.4,.45,-.15),"F9A8D4") for q in(-1,1)]; [sc.sp(.15,.17,.1,h@T(q*.22,.14,.5),"FFFFFF",emis=.3) for q in(-1,1)]; [sc.sp(.08,.09,.08,h@T(q*.22,.14,.58),"0B0B10") for q in(-1,1)]
    [sc.bx(.2,.35,.35,m@T(q*.45,.18+.12*max(0,sin(ph+z*3+q)),z),"F9A8D4",.08) for q in(-1,1) for z in(-.6,.6)]
    if tail: [sc.sp(.13,.13,.24,m@T(.25*sin(j*.8+ph*.4),.45+.05*j,-1.2-j*.32),"F472B6") for j in range(7)]
    else: sc.sp(.24,.24,.12,m@T(0,.6,-1.12),"FFFFFF")
def tail_(sc,m,s=1.): [sc.sp(.16,.16,.26,m@S(s)@T(.3*sin(j*.9),0,j*.32-1),"F472B6") for j in range(7)]
def crate(sc,m,s=1.,c="C08A4E"): m=m@S(s); sc.bx(2.2,1.8,2.2,m@T(0,.9,0),c,.05); [sc.bx(2.3,.22,2.3,m@T(0,y,0),"8A5A33",.03) for y in(.25,1.55)]
def fish(sc,m,s=1.,c="F97316"): m=m@S(s); sc.sp(1.5,.9,.55,m,c,spec=.8); sc.bx(.9,1.5,.2,m@T(-1.7,0,0)@RZ(pi/4),c,.06); [sc.sp(.2,.22,.1,m@T(.85,.25,q*.48),"FFFFFF") for q in(-1,1)]; [sc.sp(.1,.12,.1,m@T(.9,.25,q*.54),"0B0B10") for q in(-1,1)]; sc.bx(.7,.7,.15,m@T(-.1,.9,0)@RZ(.6),c,.05)
def conc(sc,m,fire=True,part=1.):
    sc.bx(7.4,.95,.95,m,"FFFFFF",.4,spec=.8); [sc.bx(1.4,.7-.13*j,.7-.13*j,m@T(3.6+j*.7,-.06*j,0),"FFFFFF",.2) for j in range(3)]
    if part>.4: [sc.bx(1.3,.12,5.6-1.25*j,m@T(-2.6+j*1.15,-.3,0),"EEF1F5",.04) for j in range(4)]
    if part>.6: sc.bx(1.4,1.7,.14,m@T(-3.0,1.0,0)@RZ(.4),"2B6BF3",.04)
    if part>.8:
        [sc.bx(1.6,.4,.6,m@T(-2.6,-.6,s*1.3),"4B5563",.06) for s in(-1,1)]; [sc.bx(.22,.2,1.0,m@T(-2+j*.6,.2,0),"1F2937",.03) for j in range(9)]
        if fire: [sc.sp(.3+.3*H(j),.2,.2,m@T(-3.6-j*.5,-.6,s*1.3),"FF8A1F",emis=2) for s in(-1,1) for j in range(3)]
def bulb(sc,m,on=1.,s=1.):
    m=m@S(s); sc.sp(1.25,1.3,1.25,m@T(0,2.6,0),"FFF3B0" if on>.3 else "9CA3AF",emis=1.1*on,spec=1.); sc.cy(.62,1.0,m@T(0,1.35,0),"FFE9A0" if on>.3 else "8A8F99",1.45,emis=.6*on); [sc.cy(.6,.2,m@T(0,.85-.25*j,0),"9AA6B8",spec=1.2) for j in range(3)]; sc.cy(.3,.25,m@T(0,.1,0),"374151")
def flag(sc,m,cols,w_=1.2,h=2.4): [sc.bx(w_,h,.12,m@T((j-(len(cols)-1)/2)*w_,0,0),c,.02) for j,c in enumerate(cols)]
def uk(sc,m): sc.bx(3.6,2.4,.1,m,"1E3A8A",.02); [sc.bx(4.1,.42,.12,m@RZ(a),"FFFFFF",.01) for a in(-.58,.58)]; sc.bx(3.6,.8,.14,m,"FFFFFF",.01); sc.bx(.8,2.4,.14,m,"FFFFFF",.01); sc.bx(3.6,.45,.16,m,"DC2626",.01); sc.bx(.45,2.4,.16,m,"DC2626",.01)
def fr(sc,m): flag(sc,m,("1E3A8A","FFFFFF","DC2626"))
def diamond(sc,m,s=1.):
    m=m@S(s); sc.cy(1.7,.9,m@T(0,.45,0),"BFF0FF",.62,n=8,spec=1.6,emis=.2); sc.cy(1.7,2.1,m@RX(pi)@T(0,1.05,0),"8ADFF7",.02,n=8,spec=1.6,emis=.15)
def pop_(sc,m,s=1.,lab_="M"):
    m=m@S(s); sc.cy(1.1,2.8,m@T(0,1.4,0),"FFFFFF",1.3,n=24); [sc.bx(.36,2.7,.1,m@RY(a)@T(0,1.4,1.2)@RX(.12),"DC2626",.02) for a in np.arange(0,2*pi,pi/5)]; sc.panel(1.3,1.0,m@T(0,1.4,1.36)@RX(.12),k.label((lab_,),130,100,"FFD23F","14161F"),.4); [sc.sp(.44,.4,.44,m@T(1.0*math.cos(j*2.4)*(1-(j//9)*.45),3.0+.3*(j//9)+.12*H(j),1.0*sin(j*2.4)*(1-(j//9)*.45)),"FFF3C2" if j%3 else "FFE08A") for j in range(18)]
def shelf(sc,m,wob=0.):
    sc.bx(.4,6,1.6,m@T(-2.0,3,0)@RZ(.07+wob),"D9A866",.03); sc.bx(.4,5.8,1.6,m@T(2.1,2.9,0)@RZ(-.09+wob),"C99556",.03); [sc.bx(4.4,.32,1.6,m@T(.05,y,0)@RZ(r+wob*.6),"E8BE82",.03) for y,r in((.5,.05),(2.3,-.1),(4.1,.13),(5.8,-.06))]; sc.bx(.9,.9,.8,m@T(-.6,3.0,0)@RZ(-.1),"DC2626",.05); sc.sp(.45,.45,.45,m@T(.7,4.9,.1),"2B6BF3"); [sc.bx(.28,1.2,.9,m@T(-1.0+j*.32,1.35,0)@RZ(.1*j),CC[j],.02) for j in range(4)]
def van(sc,m,c="F9A8D4"):
    sc.bx(3.0,3.2,5.6,m@T(0,2.2,-.3),c,.25,spec=.8); sc.bx(3.05,.9,5.65,m@T(0,1.2,-.3),"FFFFFF",.1); sc.bx(2.6,1.2,.2,m@T(0,2.7,2.5),"BFE8FF",.05); sc.bx(.2,1.5,2.6,m@T(1.52,2.8,-.6),"5B2A12",.03); sc.bx(1.4,.15,3.0,m@T(2.1,3.8,-.6)@RZ(-.3),"DC2626",.03); [sc.cy(.6,.4,m@T(s*1.4,.6,z)@RZ(pi/2),"14161F") for s in(-1,1) for z in(-2,1.6)]; sc.cy(.75,1.5,m@T(0,4.6,.8)@RX(pi),"E0A050",.1,n=16); [sc.sp(r,r*.75,r,m@T(0,5.5+j*.55,.8),"FFF6E8") for j,r in enumerate((.95,.7,.42))]
def cbar(sc,m,n=8,step=1.0,s=1.,wr=True):
    m=m@S(s); L=n*step; sc.bx(L+.3,.5,1.9,m@T(0,.25,0),"6B3E1F",.06,spec=.7); [sc.bx(min(step*.86,.86),.95,1.6,m@T(-L/2+(i+.5)*step,.85,0),"7E4A26",.16,spec=.8) for i in range(n)]; wr and (sc.bx(L*.45,1.8,2.1,m@T(L*.3,.72,0),"DC2626",.1,spec=1.2),sc.bx(.3,1.7,2.0,m@T(L*.06,.7,0)@RZ(.2),"E5E7EB",.05,spec=1.6))
def eiffel(sc,m,s=1.):
    m=m@S(s); c="8A6A45"
    for sx in(-1,1):
        for sz in(-1,1):
            for j in range(9): y=j/9; r=2.6*(1-y)**2.0+.22; sc.bx(.62-.35*y,1.35,.62-.35*y,m@T(sx*r,.65+j*1.2,sz*r)@RZ(sx*.42*(1-y)**2)@RX(-sz*.42*(1-y)**2),c,.03)
    [sc.bx(2*r+.9,.35,2*r+.9,m@T(0,y,0),"6E5232",.04) for y,r in((2.7,1.75),(5.4,.85))]; sc.bx(.5,.9,.5,m@T(0,11.4,0),"6E5232",.04); sc.bx(.12,1.6,.12,m@T(0,12.5,0),c,.01); [sc.add(k.arc(),m@T(0,.7,z)@S(1.6,1.6,1),c) for z in(2.4,-2.4)]
def rock(sc,m,s=1.,eyes=True,col=True,c="8A8F99",mouth=0.):
    m=m@S(s); sc.sp(1.7,1.2,1.4,m@T(0,1.0,0),c,spec=.4); sc.sp(.8,.6,.8,m@T(1.0,.7,.3),c); 
    if eyes: [(sc.sp(.34,.38,.2,m@T(x,1.4,1.2),"FFFFFF",emis=.3),sc.sp(.17,.2,.12,m@T(x,1.4,1.38),"0B0B10")) for x in(-.45,.45)]; sc.bx(.7,.12,.1,m@T(0,.85,1.38)@RZ(mouth),"14161F",.03)
    if col: [sc.cy(.16,.2,m@T(1.75*math.cos(a),.15,1.6*sin(a)),"DC2626") for a in np.arange(0,2*pi,pi/6)]
def frame_(sc,m,sh=0.,pic=True):
    sc.bx(6.4,.6,.5,m@T(0,3.1,0),GOLD,.08,spec=1.2); sc.bx(6.4,.6,.5,m@T(0,-3.1,0),GOLD,.08,spec=1.2); [sc.bx(.6,6.8,.5,m@T(s*2.9,0,0),GOLD,.08,spec=1.2) for s in(-1,1)]; sc.bx(5.2,5.6,.1,m@T(0,0,-.15),"8A8272",0); d=3.0*sh; lo=-2.8
    h=5.6-d; sc.bx(5.2,h,.12,m@T(0,2.8-d-h/2,0),"FFFFFF",0) if h>0 else None; c=m@T(0,.3-d,.1); sc.sp(1.2,.95,.08,c,"F5B700"); sc.sp(.6,.55,.08,c@T(.8,.9,.02),"F5B700"); sc.bx(.5,.22,.08,c@T(1.5,.85,.04),"F97316",.05); sc.sp(.09,.11,.06,c@T(1.0,1.05,.1),"14161F"); [sc.bx(.5,.12,.06,c@T(-1.2+j*.9,-1.1,0),"38A3D8",.03) for j in range(4)]
    if sh>0: [sc.bx(.42,d,.08,m@T(-2.3+j*.51,-3.4-d/2,.1)@RZ(.05*sin(j*2+sh*6)),"FFFFFF" if j%2 else "FBE9B0",.01) for j in range(10)]
def auct(sc,m,t,hit=0.,kind="flat"): h=k.person(sc,m,"1B1C22",kind,0,dict(la=(1.2,.1,.5),ra=(2.5-1.4*hit,.1,.3),iry=lambda q:(sc.bx(.14,1.3,.14,q@T(0,-.4,0),"8A5A33",.02),sc.cy(.34,.95,q@T(0,-1.0,0)@RZ(pi/2),"6B3E1F"))),hair="8A8F99",legs="17171C"); sc.bx(.5,.24,.12,h@T(0,-.82,.55),"DC2626",.05); return h
def pod(sc,x,z): sc.bx(3.0,3.6,1.8,T(x,1.8,z),"6B3E1F",.08); sc.bx(3.3,.3,2.1,T(x,3.7,z),"8A5A33",.05)
def jersey(sc,m,c="DC2626",mud=False): sc.bx(3.4,4.0,.6,m,c,.15); [sc.bx(1.5,1.5,.6,m@T(s*2.1,1.3,0)@RZ(-s*.5),c,.12) for s in(-1,1)]; sc.bx(1.2,.4,.64,m@T(0,1.95,0),"FFFFFF",.1); sc.panel(1.8,1.8,m@T(0,-.1,.32),k.label(("7",),180,180,c,"FFFFFF"),.35); mud and [sc.sp(.3+.2*H(i),.22,.08,m@T(-1.4+2.8*H(i+2),-1.8+2.6*H(i+4),.33),"6B4526") for i in range(7)]
def spud(sc,m,s=1.,face=False): m=m@S(s); sc.sp(1.0,.8,.8,m@T(0,.7,0),"C9975B"); [sc.sp(.09,.07,.05,m@T(-.5+.35*j,.7+.3*sin(j*2),.76),"8A5A33") for j in range(4)]; face and [sc.sp(.13,.15,.08,m@T(x,.95,.74),"0B0B10") for x in(-.25,.25)]
def guard(sc,m,kind="angry"): h=k.person(sc,m,"1D4ED8",kind,0,dict(la=(.1,.1,.2),ra=(1.3,.1,.5),iry=lambda q:sc.bx(.16,5.2,.16,q@T(0,.4,.1)@RX(-1.3),"8A5A33",.02)),hair="3A2418",legs="F3F4F6"); sc.bx(2.1,.35,1.2,h@T(0,.85,0),"14161F",.15); sc.bx(1.2,.5,.9,h@T(0,1.1,0),"14161F",.15); [sc.bx(.16,1.7,.08,h@T(0,-1.6,.56)@RZ(a),"FFFFFF",.01) for a in(-.6,.6)]
def cabin(sc): sc.bx(80,.2,80,T(0,-.1,0),"3B4A6B",0); sc.bx(80,40,.5,T(0,14,-14),"E5E9EF",0); [(sc.sp(1.0,1.3,.2,T(-7+j*3.4,10.4,-13.7),"9CCBF0",emis=.4),sc.add(k.arc(),T(-7+j*3.4,10.4,-13.5)@S(1.2),"FFFFFF")) for j in range(6)]
def seat(sc,m): sc.bx(1.8,1.1,1.6,m@T(0,.55,0),"2B6BF3",.2); sc.bx(1.8,2.9,.5,m@T(0,1.9,-.8),"2B6BF3",.22); sc.bx(1.1,.6,.2,m@T(0,3.1,-.52),"FFFFFF",.1)
def gate(sc,t,txt="GATE 12"): bake(sc,*("DCE9F5","CADCEC","B4C2D2")); sc.bx(9,5.2,.2,T(1,8.2,-11.9),"8CCBF2",.05,emis=.2); [sc.bx(.25,5.4,.3,T(x,8.2,-11.7),"FFFFFF",.02) for x in(-3.6,-.6,2.4,5.6)]; plane(sc,T(1.4+.15*sin(t),7.6,-11.0),.62); sc.bx(9.4,.3,.4,T(1,5.5,-11.6),"FFFFFF",.05)
def desk(sc,x=2.6,z=-6.2): sc.bx(4.2,3.4,1.6,T(x,1.7,z),"2B6BF3",.1); sc.bx(4.5,.3,1.9,T(x,3.5,z),"FFFFFF",.06); sc.bx(1.4,.9,.15,T(x-1.0,4.2,z),"14161F",.05)
def tick(sc,m,s=1.): m=m@S(s); sc.bx(2.6,1.3,.08,m,"FFFFFF",.05); sc.bx(.6,1.3,.09,m@T(-1,0,0),"DC2626",.05); plane(sc,m@T(.35,0,.1)@S(.2),1)
def king(sc,m,kind="happy",pose=None): h=k.person(sc,m,"7C2D9A",kind,0,pose,hair="E5E7EB",legs="F3F4F6"); sc.cy(.72,.45,h@T(0,.95,0),GOLD,1.12,spec=1.2); [sc.sp(.13,.16,.13,h@T(.72*sin(a),1.25,.72*math.cos(a)),GOLD) for a in np.arange(0,2*pi,pi/4)]; sc.bx(2.4,.5,1.3,h@T(0,-.75,0),"FFFFFF",.2); return h
def pig(sc,m,s=1.): m=m@S(s); sc.sp(1.3,.95,.95,m@T(0,1.2,0),"F4A6B7"); sc.sp(.7,.65,.6,m@T(1.2,1.5,0),"F4A6B7"); sc.cy(.28,.25,m@T(1.85,1.4,0)@RZ(pi/2),"E27A92"); [sc.sp(.1,.12,.1,m@T(1.65,1.75,z),"0B0B10") for z in(-.28,.28)]; [sc.bx(.28,.7,.28,m@T(x,.35,z),"E88FA4",.08) for x in(-.7,.7) for z in(-.45,.45)]; [sc.bx(.15,.4,.3,m@T(1.0,2.15,z),"E88FA4",.05) for z in(-.35,.35)]
def vill(sc,i,m,kind="flat",pose=None): h=k.person(sc,m,["8A6B45","6B7F5A","7A5A5A","5B6E86"][i%4],kind,[0,1,0,3][i%4],pose,hair=["6B3E1F","3A2418","D9A441","14161F"][i%4],legs="4B3A2A"); sc.cy(1.25,.14,h@T(0,.78,0),"D9B36A",n=20); sc.cy(.6,.55,h@T(0,1.0,0),"D9B36A",.8,n=18); return h
def hold(sc,fn,y=-.9): return dict(la=(.4,.3,1),ra=(2.1,.1,.3),iry=lambda q:fn(q@T(0,y,.1)))
def card(sc,m,tx,c="14161F",s=1.): m=m@S(s); sc.bx(1.8,2.6,.1,m,"FFFFFF",.12); sc.panel(1.4,1.8,m@T(0,0,.07),k.label((tx,),140,180,"FFFFFF",c),.4)
def pc(sc,m,tx,c="14161F",fg="5BE37D"): sc.bx(5.6,3.8,.4,m,"14161F",.12); sc.panel(5.1,3.3,m@T(0,0,.22),k.label((tx,) if isinstance(tx,str) else tx,510,330,c,fg),.7); sc.cy(.25,1.2,m@T(0,-2.4,-.1),"4B5563"); sc.bx(2.2,.2,1.2,m@T(0,-3.0,0),"4B5563",.05)
def box_(sc,m,s=1.): m=m@S(s); sc.bx(1.6,1.2,1.3,m@T(0,.6,0),"FFFFFF",.05); sc.bx(1.62,.3,1.32,m@T(0,.75,0),"5B21B6",.02); sc.bx(.3,1.22,1.32,m@T(0,.6,0),"F97316",.02)
def jet(sc,m,s=1.): m=m@S(s); sc.bx(6.4,1.1,1.2,m,"6B7A8F",.5,spec=.6); sc.cy(.45,1.8,m@T(4.0,0,0)@RZ(-pi/2),"6B7A8F",.05); sc.sp(1.0,.5,.45,m@T(1.7,.65,0),"1F3B5C",spec=2); sc.bx(2.4,.14,6.4,m@T(-.4,.2,0)@RY(0),"55647A",.05); sc.bx(1.4,1.8,.16,m@T(-2.7,1.1,0)@RZ(.4),"55647A",.04); sc.bx(1.1,.12,2.8,m@T(-2.9,.2,0),"55647A",.04); sc.cy(.42,.5,m@T(-3.3,0,0)@RZ(pi/2),"F97316",emis=1.6); [sc.cy(.13,1.6,m@T(.4,-.25,s_*2.2)@RZ(pi/2),"E5E7EB") for s_ in(-1,1)]
def finger(sc,m,s=1.): m=m@S(s); sc.sp(1.0,1.5,1.0,m@T(0,1.5,0),"F1C39B"); sc.cy(1.0,1.8,m@T(0,2.6,0),"F1C39B",n=20); sc.sp(.6,.7,.25,m@T(0,1.0,.85),"FBE3D0"); sc.cy(1.08,.7,m@T(0,3.6,0),"FFFFFF",n=20)
def pizza(sc,m,s=1.): m=m@S(s); sc.bx(2.4,.32,2.4,m@T(0,.16,0),"E9D3A6",.03); sc.bx(2.42,.1,2.42,m@T(0,.18,0),"DC2626",.02)
def tyre(sc,m,s=1.): m=m@S(s); sc.cy(1.5,.9,m@RX(pi/2),"1B1D24",n=34); [sc.bx(.3,.22,.94,m@RZ(a)@T(0,1.5,0),"14161F",.04) for a in np.arange(0,2*pi,pi/12)]; sc.cy(.85,.94,m@RX(pi/2),"C3CAD6",n=26,spec=1.4); sc.cy(.25,.98,m@RX(pi/2),"4B5563",n=14)
def can(sc,m,s=1.): m=m@S(s); sc.cy(.62,1.9,m@T(0,.95,0),"1D4ED8",n=22,spec=1.6); sc.cy(.635,.55,m@T(0,1.0,0),"FFFFFF",n=22); sc.cy(.52,.12,m@T(0,1.95,0),"D7DCE3",n=22,spec=1.8)
def tulip(sc,m,s=1.,c="DC2626"): m=m@S(s); sc.cy(.13,3.0,m@T(0,1.5,0),"3FA34D"); [sc.sp(.22,1.1,.45,m@T(q*.5,1.1,0)@RZ(-q*.45),"3FA34D") for q in(-1,1)]; sc.sp(.8,1.0,.8,m@T(0,3.6,0),c); [sc.sp(.34,.85,.3,m@T(.55*sin(a),3.95,.55*math.cos(a)),c if j%2 else "FFFFFF") for j,a in enumerate(np.arange(0,2*pi,pi/3))]
def ship(sc,m,s=1.):
    m=m@S(s); sc.bx(8.4,2.2,2.6,m@T(0,1.0,0),"8A5A33",.3); sc.bx(8.6,.3,2.8,m@T(0,2.0,0),GOLD,.05); sc.bx(2.2,2.0,2.5,m@T(-3.3,3.0,0),"6B3E1F",.1); sc.bx(2.3,.25,2.6,m@T(-3.3,4.0,0),GOLD,.04); sc.cy(.13,3.2,m@T(5.2,2.6,0)@RZ(-1.1),"6B3E1F"); [sc.bx(.55,.55,.1,m@T(-2.4+j*1.2,y,1.32),"14161F",.03) for j in range(6) for y in(.6,1.45)]
    for x,h in((-2.0,6.5),(.6,8.0),(3.0,6.2)): sc.cy(.14,h,m@T(x,2+h/2,0),"6B3E1F"); [sc.bx(2.3-.4*j,1.7,.12,m@T(x+.12,3.7+2.0*j,.25),"FBF3E0",.12) for j in range(int((h-1.5)/2.0))]; sc.bx(.8,.4,.05,m@T(x+.4,2+h+.1,0),"2B6BF3",.01)
def camera_(sc,m,s=1.): m=m@S(s); sc.bx(3.6,2.6,1.8,m@T(0,1.3,0),"2563A8",.08); sc.cy(.85,.7,m@T(-.4,1.4,1.1)@RX(pi/2),"14161F",n=26); sc.cy(.6,.75,m@T(-.4,1.4,1.12)@RX(pi/2),"7AB8E8",n=26,spec=2); sc.bx(1.1,1.0,1.4,m@T(1.9,.9,0),"9AA6B8",.05); sc.bx(.8,.5,.1,m@T(1.9,1.0,.72),"14161F",.03); sc.bx(.5,.3,.3,m@T(1.2,2.7,.3),"DC2626",.05); [sc.cy(.05,1.2,m@T(1.4+.2*j,2.2,-.5)@RZ(.6),["DC2626","F5B700","22C55E"][j]) for j in range(3)]
def pup(sc,m,t,s=1.):
    m=m@S(s); c="C98F4E"; sc.bx(2.0,1.0,1.0,m@T(0,1.0,0),c,.3); [sc.bx(.3,.7,.3,m@T(x,.35,z),c,.1) for x in(-.7,.7) for z in(-.3,.3)]; h=m@T(1.0,1.9,0)@RZ(.06*sin(t*6)); sc.bx(1.15,1.05,1.05,h,c,.25); sc.bx(.55,.45,.55,h@T(.7,-.2,0),"F3E2C2",.15); sc.sp(.15,.13,.17,h@T(1.0,-.05,0),"14161F"); [sc.sp(.12,.15,.1,h@T(.5,.18,z),"0B0B10") for z in(-.35,.35)]; [sc.bx(.35,.75,.2,h@T(-.25,.15,z),"7A4F2A",.1) for z in(-.6,.6)]; sc.bx(.2,.9,.2,m@T(-1.1,1.6,0)@RZ(.6)@RX(.6*sin(t*16)),c,.08); sc.bx(.25,.3,1.08,m@T(.75,1.35,0),"DC2626",.05)
def coke(sc,m,s=1.,c="DC2626"): m=m@S(s); sc.cy(.62,1.9,m@T(0,.95,0),c,n=22,spec=1.6); sc.bx(.16,1.7,.1,m@T(0,.95,.62)@RZ(.35),"FFFFFF",.05); sc.cy(.52,.12,m@T(0,1.95,0),"D7DCE3",n=22,spec=1.8)
def onion(sc,m,s=1.,c="D9A55B"): m=m@S(s); sc.sp(1.0,.92,1.0,m@T(0,.9,0),c); sc.cy(.26,.7,m@T(0,1.95,0),"B9843F",.2); [sc.bx(.05,1.0,.05,m@RY(a)@T(0,1.0,.97),"B9843F",0) for a in np.arange(0,2*pi,pi/4)]
def sack(sc,m,s=1.,full=True): m=m@S(s); (sc.sp(1.1,1.35 if full else .5,.9,m@T(0,1.2 if full else .4,0),"C9A56B"),sc.cy(.35,.4,m@T(0,2.6 if full else .85,0),"8A6B3E"),full and [onion(sc,m@T(-.4+.4*j,2.35,.2),.34,"C9853B") for j in range(3)])
def bwrap(sc,m,W=6.,Hh=6.,t=0.,popd=()): sc.bx(W,Hh,.1,m,"CFEAF7",.02); n=int(W/.95); r=int(Hh/.95); [sc.sp(.4,.4,.3 if (i,j) not in popd else .04,m@T(-W/2+.6+i*.95,-Hh/2+.6+j*.95,.08),"E6F7FF" if (i,j) not in popd else "A9CFE0",spec=1.8) for i in range(n) for j in range(r)]
def palm(sc,x,z,h=5.,c="3FA34D"): sc.cy(.3,h,T(x,h/2,z)@RZ(.06*sin(x)),"8A5A33",.7); [sc.bx(2.8,.16,.7,T(x,h,z)@RY(a)@RZ(-.42)@T(1.3,0,0),c,.12) for a in np.arange(0,2*pi,pi/3.5)]
def fmap(sc,m,q=1.): sc.bx(8.0,5.6,.2,m,"8CCBF2",.05); [sc.bx(8.5,.35,.3,m@T(0,y,0),"8A5A33",.05) for y in(2.9,-2.9)]; q>.02 and ([sc.cy(r*q,.14,m@T(x,y,.15)@RX(pi/2),"7DBB4F",n=20) for r,x,y in((1.3,0,0),(.9,1.0,.5),(.8,-.9,-.4),(.7,.4,-.9))],sc.cy(.05,1.4,m@T(.2,.9,.4),"6B3E1F"),sc.bx(.9*q,.6*q,.05,m@T(.65,1.35,.4),"DC2626",.0))
def note_(sc,m,c="FFE45C",s=1.,tx=None): m=m@S(s); sc.bx(1.6,1.6,.05,m,c,.01); tx and sc.panel(1.4,1.0,m@T(0,0,.04),k.label(tx,150,110,c,"4B4020"),.1)
def pad(sc,m,s=1.,c="FFE45C"): m=m@S(s); [sc.bx(2.0,.1,2.0,m@T(0,.05+.1*i,0),c if i%2 else "F5D84A",0) for i in range(7)]
def dress(sc,m,c="EC4899"): sc.cy(1.7,3.0,m@T(0,-1.2,0),c,.42,n=26); sc.bx(1.5,1.7,.8,m@T(0,1.0,0),c,.2); [sc.bx(.4,.9,.5,m@T(s*.6,2.1,0),c,.1) for s in(-1,1)]; sc.cy(.8,.2,m@T(0,.25,0),"FFFFFF",n=22)
def glue(sc,m,s=1.): m=m@S(s); sc.cy(.9,2.4,m@T(0,1.2,0),"F3F4F6",n=24); sc.cy(.92,1.1,m@T(0,1.2,0),"DC2626",n=24); sc.cy(.5,.9,m@T(0,2.85,0),"F59E0B",.25,n=18)
def brain(sc,m,t,s=1.): m=m@S(s); [sc.sp(.62+.1*H(i),.55,.6,m@T(1.25*math.cos(i*2.4)*math.sqrt((i+1)/16),.9*sin(i*2.4)*math.sqrt((i+1)/16),.55-.5*((i+1)/16)),["F4A6B7","EE93A8"][i%2]) for i in range(16)]; sc.bx(.14,1.9,.3,m@T(0,.15,.75),"D9728A",.05); [sc.cy(.13,1.0,m@T(x,-1.5,.1),"F4A6B7") for x in(-.5,.5)]; [sc.bx(.5,.18,.3,m@T(x,-2.0,.2),"DC2626",.06) for x in(-.5,.5)]; [sc.sp(.24,.28,.12,m@T(x,.1,1.0),"FFFFFF") for x in(-.4,.4)]; [sc.sp(.12,.15,.1,m@T(x,.1,1.1),"0B0B10") for x in(-.4,.4)]
def gboard(sc,m,s=1.): m=m@S(s); sc.bx(7,.3,7,m,"DFF3E4",.03); [sc.bx(.92,.12,.92,m@T(*p),CC[i%5],.02) for i,p in enumerate([(-3+1.0*j,.2,-3) for j in range(7)]+[(3,.2,-2+1.0*j) for j in range(6)]+[(2-1.0*j,.2,3) for j in range(6)]+[(-3,.2,2-1.0*j) for j in range(5)])]; [ (sc.bx(.6,.5,.5,m@T(x,.45,z),c,.03),sc.bx(.44,.44,.5,m@T(x,.72,z)@RZ(pi/4),c,.02)) for x,z,c in((-1,-3,"16A34A"),(1,-3,"16A34A"),(3,0,"DC2626"))]
def brick(sc,m,c="DC2626",nx=2,s=1.): m=m@S(s); sc.bx(.98*nx,1.0,1.96,m@T(0,.5,0),c,.05,spec=.8); [sc.cy(.3,.24,m@T(-.49*nx+.49+.98*i,1.1,z),c,n=16,spec=.8) for i in range(nx) for z in(-.49,.49)]
def go(shots):
    plan(shots)
