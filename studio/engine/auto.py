"""Easy camera + animals. SHOTS list -> camera path: (start time, x, distance, look y[, camera height above look, x offset of camera]).
Arrives .38 s after each start, then pushes in slowly until the next one."""
from kx import *
def autocam(S_,END,push=.91):
    K_=[]
    for i,s in enumerate(S_):
        t0,x,d,ly=s[:4]; h=s[4] if len(s)>4 else 1.2; ox=s[5] if len(s)>5 else 0.; e=(S_[i+1][0] if i+1<len(S_) else END+.22)-.16; a=t0+.38 if i else 0.
        a=min(a,e-.12) if i else a; K_+=[(a,)+C(x+ox,ly+h,d,x,ly),(e,)+C(x+ox*.6,ly+h*.9,d*push,x,ly)]
    return path(K_)
FUR="5B3A22"; SKN="D9A878"
def chimp(sc,m,t,kind="flat",pose=None,blue=0.,yaw=0.,tilt=0.,fur=FUR):
    """blocky chimp about 4.2 tall at scale 1. kind: flat happy shock. blue: 0..1 blue paint round the mouth. Returns head matrix."""
    n=k.body(sc,m,fur,fur,SKN,SKN,-1,pose); sc.sp(.72,.82,.2,n@T(0,-1.0,.45),"8A5F3C"); h=n@RY(yaw)@RZ(tilt)@T(0,.72,0)
    sc.sp(.98,.95,.9,h,fur); [sc.cy(.44,.22,h@T(q*1.02,.05,0)@RX(pi/2),SKN,n=20) for q in(-1,1)]; [sc.cy(.26,.26,h@T(q*1.02,.05,0)@RX(pi/2),"B97F52",n=16) for q in(-1,1)]
    [sc.sp(.42,.44,.25,h@T(q*.3,.18,.68),SKN) for q in(-1,1)]; sc.sp(.66,.48,.5,h@T(0,-.38,.62),SKN); blue>.02 and sc.sp(.5*blue+.12,.34*blue+.06,.3,h@T(0,-.42,.88),"1D4ED8",spec=.8)
    e=.2 if kind=="shock" else .15; [(sc.sp(e,e*1.15,.1,h@T(q*.3,.24,.88),"FFFFFF"),sc.sp(.085,.11,.07,h@T(q*.3+.02*sin(t*2),.24,.96),"0B0B10"),sc.bx(.42,.1,.12,h@T(q*.32,.52+(.08 if kind=="shock" else 0),.82)@RZ(-q*.12),"3A2415",.03)) for q in(-1,1)]; [sc.sp(.05,.05,.04,h@T(q*.1,-.16,1.08),"3A2415") for q in(-1,1)]
    if kind=="shock": sc.sp(.17,.2,.08,h@T(0,-.5,1.14),"4A1717")
    elif kind=="happy": sc.sp(.36,.16+.05*abs(sin(t*9)),.1,h@T(0,-.48,1.1),"4A1717"); sc.bx(.46,.08,.06,h@T(0,-.4,1.19),"FFFFFF",.02)
    else: sc.bx(.5,.06,.08,h@T(0,-.46,1.1),"3A2415",.02)
    return h
def brush(sc,m,c="1D4ED8",s=1.): m=m@S(s); sc.cy(.1,2.2,m,"E0A050",n=10); sc.cy(.15,.35,m@T(0,1.2,0),"9AA2B2",n=10,spec=1.4); sc.sp(.2,.42,.2,m@T(0,1.6,0),c,spec=.8)
def tube(sc,m,c="1D4ED8",s=1.): m=m@S(s); sc.bx(.95,1.9,.5,m,"FFFFFF",.18,spec=.8); sc.bx(.98,1.0,.52,m@T(0,-.1,0),c,.1); sc.bx(1.05,.2,.2,m@T(0,-.95,0),"9AA2B2",.03); sc.cy(.24,.35,m@T(0,1.1,0),c,n=12)
def banana(sc,m,s=1.): m=m@S(s); [sc.sp(.2 if abs(i)<4 else .12,.2,.24,m@T(1.0*sin(i*.24),1.0-1.0*math.cos(i*.24),0),"FFD23F" if abs(i)<4 else "6B4A2F") for i in range(-4,5)]
def daub(sc,m,W_,H_,seed=0,q=1.,frame=None,bg="FFFDF5"):
    """a chimp's masterpiece. q = how much is painted. frame = colour or None"""
    frame and sc.bx(W_+.7,H_+.7,.25,m@T(0,0,-.08),frame,.08,spec=.7); sc.bx(W_,H_,.2,m,bg,.02); cs=["1D4ED8","2563EB","1E3A8A","DC2626","F59E0B","1D4ED8","16A34A","0EA5E9"]; n_=16
    for i in range(int(n_*q+.01)):
        L=W_*(.22+.3*H(i+seed*7)); x=(W_-L)*(H(i+seed*3+2)-.5)*.86; y=(H_*.72)*(H(i+seed*5+9)-.5); sc.bx(L,H_*.075,.06,m@T(x,y,.12+.004*i)@RZ((H(i+seed)-.5)*1.5),cs[(i*3+seed)%8],.02)
        i%3==0 and sc.sp(W_*.05,W_*.05,.05,m@T(-x*.9,y*.8,.14),cs[(i+seed)%8])
def easel(sc,m): [sc.bx(.22,6.4,.22,m@T(q*1.3,3.1,-.35)@RZ(-q*.12),"B07A45",.03) for q in(-1,1)]; sc.bx(.22,6.2,.22,m@T(0,2.9,-1.3)@RX(.25),"B07A45",.03); sc.bx(4.2,.25,.6,m@T(0,2.7,.05),"8A5A33",.03)
