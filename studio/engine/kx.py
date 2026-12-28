from one import *
from props2 import *
W=lambda a,x,n=0:w(a,x,n)
def C(x,y,z,tx,ty,tz=-1.): return (x,y,z,tx,ty,tz)
def plate(sc,m,w_,h_,ls,bg="FFFFFF",fg="14161F",e=.6,px=80): sc.panel(w_,h_,m,k.label(ls,int(w_*px),int(h_*px),bg,fg),e)
P=lambda t,t0:max(.02,min(1.06,B(t,t0)))
def pb_(sc,t,t0,x,y,z,ls,c,w_,h,t1=1e9,fg="FFFFFF"): t0-.08<t<t1 and board(sc,T(x,y,z)@S(P(t,t0-.08)),ls,c,w_,h,fg)
def bub(sc,t,t0,x,y,z,ls,fg,w_,h,t1=1e9,tail=-1): t0-.08<t<t1 and bubble(sc,T(x,y+.08*sin(t*5),z)@S(P(t,t0-.08)),ls,"FFFFFF",fg,w_,h,tail=tail)
def paper(sc,m,W_,H_,n=9,seed=0,c="FFFDF5"):
    sc.bx(W_,H_,.14,m,c,.04); 
    for i in range(n): L=W_*(.82-.22*H(i+seed)); sc.bx(L,H_*.035,.04,m@T(-(W_*.86-L)/2,H_*(.36-.08*i),.09),"B7BCC8",.01)
def room(sc,X,c="FFD9A8",f="C08A4E",W_=20,h=18): sc.bx(W_,h,.5,T(X,h/2,-7.4),c,.05); sc.bx(W_,.3,15,T(X,0,-.6),f,.03)
def star(sc,m,s=1.,c="FFD23F"): m=m@S(s); [sc.bx(.42,1.05,.3,m@RZ(i*2*pi/5)@T(0,.42,0),c,.06,emis=.35) for i in range(5)]; sc.sp(.45,.45,.2,m,c,emis=.35)
def phone(sc,m,t,s=1.,ring=True,sc_=None):
    m=m@RZ(.12*sin(t*42) if ring else 0)@S(s); sc.bx(2.4,4.4,.35,m,"14161F",.3); sc.bx(2.1,3.7,.1,m@T(0,.05,.16),"22C55E" if ring else "2B6BF3",.05,emis=.3); sc_ and plate(sc,m@T(0,.5,.23),2.0,1.3,sc_,"22C55E" if ring else "2B6BF3","FFFFFF",.7,160)
    if ring: [sc.sp(.12,.5,.12,m@T(q*(1.8+.35*j),1.2,0)@RZ(-q*.2),"FFD23F",emis=1.) for q in(-1,1) for j in range(2) if (int(t*8)+j)%2]
def cam3(sc,m,t,fl=0): # photo camera on tripod-less body
    sc.bx(1.7,1.15,.8,m,"14161F",.15); sc.cy(.42,.6,m@T(0,0,.55)@RX(pi/2),"3B3F4A",n=20); sc.cy(.3,.64,m@T(0,0,.57)@RX(pi/2),"7AB8E8",n=20,spec=2); sc.bx(.5,.3,.4,m@T(-.4,.7,0),"9AA2B2",.05)
    if fl>.01: sc.sp(1.5*fl,1.5*fl,.6*fl,m@T(-.4,.8,.6),"FFFFFF",emis=2.5)
def hop(t,a,f=9): return a*abs(sin(t*f))
