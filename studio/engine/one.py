import numpy as np
from lib import *
import stage
from stage import w,st
from scipy.interpolate import PchipInterpolator as PC
def back_(x): x=min(1,max(0,x))-1; return 1+x*x*(2.7*x+1.7)
B=lambda t,t0,d=.22:back_((t-t0)/d) if t>t0 else 0.
E_=lambda t,a,b:ez(min(1,max(0,(t-a)/(b-a))))
def path(keys):              # [(t, values...)] smooth, holds where values repeat
    k_=np.array(keys,float)
    for i in range(1,len(k_)): k_[i,0]=max(k_[i,0],k_[i-1,0]+.08)
    f=PC(k_[:,0],k_[:,1:],axis=0); a,b=k_[0,0],k_[-1,0]
    return lambda t:f(min(b,max(a,t)))
def land(sc,x0=40,g="74C94F",road=True,L=520):
    sc.bx(L,.2,200,T(x0,-.12,-20),g,0,spec=0)
    if road:
        sc.bx(L,.08,8.4,T(x0,0,8.4),"3B3F4A",0,spec=.05); sc.bx(L,.26,7.6,T(x0,-.1,.4),"9AA2B2",.05)
def dashes(sc,cx,R=20): [sc.bx(2.2,.03,.28,T(i*5,.06,8.4),"FFF3C4",0) for i in range(int((cx-R)//5),int((cx+R)//5)+1)]
CS=["E8D8C3","C7D6E8","E3C3C0","CFE3D0","D9CBE8","F0E2B8"]
def city(sc,t,cx,R=24,x0=-62,n=26,skip=()):
    for i in range(n):
        x=x0+i*8.8
        if abs(x-cx)<R+26 and not any(a<x<b for a,b in skip): stage.tower(sc,x,-32-6*H(i),7,17+15*H(i+3),CS[i%6],i%7)
def clouds(sc,t,cx,R=60): [stage.cloud(sc,-60+i*18+t*.7,34+7*H(i),-74-9*H(i+2),1.5+H(i+4)) for i in range(24) if abs(-60+i*18-cx)<R]
def trees(sc,cx,R=24,x0=-34,n=22,skip=()):
    for i in range(n):
        x=x0+i*8.1
        if abs(x-cx)<R and not any(a<x<b for a,b in skip): stage.tree(sc,x,-9.5-2*H(i),1.15+.3*H(i+1),i)
def fire(sc,t,x,y,z,s=1.,n=16):
    if s<=.02: return
    for i in range(n):
        q=(t*(1.3+.5*H(i))+H(i+3))%1; r=s*(1-q)*(.9+.5*H(i+1)); a=i*2.4; rr=s*1.5*H(i+6)*(1-.5*q)
        sc.bx(r,r*1.25,r,T(x+math.cos(a)*rr,y+q*4.6*s+.3*s,z+sin(a)*rr)@RY(t*5+i),("FF4B1F","FF8A1F","FFD23F")[min(2,int(H(i+9)*3))],.1,emis=1.)
    [sc.sp(.35*s,.35*s,.35*s,T(x+sin(i*3+t)*1.2*s,y+4.5*s+3.5*s*((t*.7+H(i))%1),z-3.6),"5A5F6B") for i in range(5)]
def bundle(sc,m,c="4FBF70"): sc.bx(1.5,.62,.85,m,c,.05); sc.bx(.34,.65,.88,m,"FFF6D6",.02)
def cash(sc,x,z,f=1.,y0=0.,s=1.):     # tidy mountain of money, f = how much is left
    L=[(r,i,j) for r in range(6) for i in range(6-r) for j in range(max(1,3-r//2))]; n=int(round(len(L)*max(0,min(1,f))))
    for r,i,j in L[:n]: bundle(sc,T(x+s*(-(5-r)*.8+i*1.6),y0+s*(.35+r*.66),z+s*(-.95*(max(1,3-r//2)-1)/2+j*.95))@S(s),("4FBF70","45AE63","5BCB7E")[(r+i+j)%3])
def drop(sc,t,t0,x,y,z,ls,c,w_=8.,h=2.5,fg="FFFFFF",wob=.1):   # sign that pops up
    q=B(t,t0-.08,.25)
    if q>.01: board(sc,T(x,y+wob*sin(t*4),z)@S(min(1.15,q)),ls,c,w_,h,fg)
def conf(sc,t,t0,x,z,n=44):
    q=t-t0
    if 0<q<4: [sc.bx(.34,.34,.06,T(x-8+16*H(i),17-((q*7+16*H(i+2))%17),z+5*H(i+4))@RZ(t*4+i)@RX(t*5+i),CC[i%5],.02) for i in range(n)]
def run_film(mod,fn,TOTAL,N=6):
    stage.plan([(fn,round(i*TOTAL*30/N)/30) for i in range(N)])
