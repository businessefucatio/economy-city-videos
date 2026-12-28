from props import *
import stage
HAIR=["3A2418","111111","D9A441","5B2A12","1B1410"]; UP=dict(la=(2.7,0,1.7),ra=(2.7,0,1.7)); COL=["FF7A3D","37C6E8","F25BA6","A3E635","B07CFF","FFD23F"]
def civ(sc,i,m,kind="happy",pose=None,**q): q.setdefault("hair",HAIR[(i*2)%5]); return k.person(sc,m,COL[i%6],kind,i*3,pose,**q)
def banker(sc,m,kind="flat",pose=None,**q):
    h=k.person(sc,m,"1E3A8A",kind,0,pose,hair="8A8F99",extra="stache",legs="1E2A4A",**q); t0=h@T(0,-.66,0); sc.panel(.5,1.5,t0@T(0,-1.0,.515),k.label((" ",),40,120,"DC2626"),.1); return h
def nan(sc,m,kind="shock",pose=None,**q): return k.person(sc,m,"C084D8",kind,3,pose,hat="bun",hair="E5E7EB",legs="7A6A8A",**q)
def bank(sc,x,z,t,op=0.,tilt=0.,sink=0.,sign_=0.,name="BANK"):
    m=T(x,-sink,z)@RZ(tilt); sc.bx(17,.8,6,m@T(0,.4,3),"C9C2B0",.05); sc.bx(16,11,7,m@T(0,5.8,-2),"E6DCC6",.1)
    for a in(-6.6,-3.9,3.9,6.6): sc.cy(.62,8.6,m@T(a,5,2.6),"FFFFFF",.9); sc.bx(1.7,.5,1.7,m@T(a,.9,2.6),"D8D2C2",.05)
    sc.bx(17,2.2,4,m@T(0,10.4,2.2),"FFFFFF",.08); s=m@T(0,10.4,4.3)@T(-4.2,1.2,0)@RZ(-sign_)@T(4.2,-1.2,0); sc.bx(8.8,2.5,.35,s,"1E3A8A",.1); sc.panel(8.4,2.1,s@T(0,0,.19),k.label((name,),840,210,"1E3A8A","FFD23F"),.35)
    sc.bx(4.6,6,.2,m@T(0,3.8,1.55),"FFE9A8" if op else "3A2A1C",.03,emis=.5*op)
    for q in(-1,1): sc.bx(2.25,5.9,.22,m@T(q*2.3,3.8,1.75)@RY(-q*1.9*op)@T(-q*1.12,0,0),"6B3E1F",.05)
def clock(sc,m,t,frac,r=2.1):
    sc.cy(r,.6,m@RX(pi/2),GOLD,n=32,spec=.8); sc.cy(r*.88,.66,m@RX(pi/2),"FFFFFF",n=32,emis=.2)
    for ln,wd,a in((r*.5,.26,pi/2),(r*.72,.18,-2*pi*frac)): sc.bx(wd,ln,.1,m@T(0,0,.42)@RZ(a)@T(0,ln/2-.1,0),"14161F",.03)
def rain(sc,t,n=16,w=16,h=14,z=(-6,8),n0=0):
    for i in range(n):
        p=(t*(.5+.3*H(i+n0))+H(i+n0+3))%1; m=T(-w/2+w*H(i+n0+7),h*(1-p),z[0]+z[1]*H(i+n0+9))@RY(t*3+i)@RX(t*4+i); sc.bx(1.3,.1,.7,m,"4FBF70",.02); sc.panel(1.24,.64,m@T(0,.06,0)@RX(-pi/2),k.note())
def mob(sc,t,n,cols,x0,z0,dz=2.2,dx=2.2,face_=pi,run_=True,kind="shock"):
    for i in range(n):
        c=i%cols; r=i//cols; ph=t*18+i*1.3; civ(sc,i,T(x0+(c-(cols-1)/2)*dx+(r%2)*1.0,abs(sin(ph))*.5,z0+r*dz-(i%3)*.5)@RY(face_),kind if i%3 else "angry",run(ph) if run_ else CHEER(t,i),yaw=1.4*(i%5==1)*sin(t*5))
def bubble(sc,m,lines,bg="FFFFFF",fg="14161F",w=4.6,h=2.8,s=1.,tail=-1):
    if s<=0: return
    m=m@S(max(.01,s)); board(sc,m,lines,bg,w,h,fg); sc.bx(.7,.7,.3,m@T(tail*w*.28,-h/2-.05,0)@RZ(pi/4),"FFFFFF",.03)
pop=lambda t,t0,d=.28:back_((t-t0)/d)
def pizza(sc,m,s=1.):
    m=m@S(s); sc.cy(1.9,.25,m,"D9954A",n=24); sc.cy(1.65,.3,m,"F2B632",n=24); [sc.cy(.32,.34,m@T(math.cos(a)*r,.02,sin(a)*r),"B3261E",n=12) for a,r in((0,.9),(1.3,1.1),(2.5,.8),(3.7,1.05),(5.0,.95),(.6,.2))]
def sea(sc,t,x0=-60,x1=60,z=-6,c="2C7FB8"):
    sc.bx(x1-x0,.4,60,T((x0+x1)/2,-1.1,z-28),c,0,spec=.6); [sc.bx(3,.06,.2,T(x0+(x1-x0)*H(i)+.8*sin(t*1.6+i),-.86,z-1-22*H(i+7)),"CFEFFF",0,emis=.3) for i in range(26)]

def dave(sc,m,kind="smirk",pose=None,tag="DAVE",**q):
    h=k.person(sc,m,"F07A1A",kind,0,pose,hat="cap",hair="5B2A12",**q); t0=h@T(0,-.66,0); sc.panel(1.5,.6,t0@T(0,-.75,.515),k.label((tag,),300,120,"FFFFFF","14161F"),.3); return h
@k.functools.lru_cache(None)
def usd():
    s_,cv=k.canvas(256,128,"5FCB7E"); cv.drawRect(skia.Rect(8,8,248,120),k.stroke("2C7A46",8)); cv.drawCircle(128,64,38,k.paint("A9EDBB")); k.ctext(cv,"$",128,64,60,"2C7A46"); return k.done(s_)
def dollars(f):
    def g(*a):
        k.note=usd
        try: return f(*a)
        finally: k.note=GBP
    g.__name__=f.__name__; return g
GBP=k.note

def bag(sc,m,s=1.): m=m@S(s); sc.bx(3.2,2.3,1.4,m@T(0,1.15,0),"B3261E",.2,spec=.7); sc.bx(3.3,1.0,1.5,m@T(0,1.95,0),"8C1D18",.2,spec=.7); sc.bx(.7,.6,.2,m@T(0,1.5,.8),GOLD,.06,spec=1.2); [sc.bx(.25,1.5,.25,m@T(x,3.0,0),"8C1D18",.08) for x in(-.9,.9)]; sc.bx(2.05,.25,.25,m@T(0,3.7,0),"8C1D18",.08)
