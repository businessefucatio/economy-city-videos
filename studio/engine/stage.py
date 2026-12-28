import json,math,sys,subprocess,os,re,numpy as np,cv2,skia,soundfile as sf
import kit as k
from kit import T,RX,RY,RZ,S
FPS=30; TM=json.load(open("timing.json")); LN={l["key"]:l for l in TM["lines"]}; TOTAL=TM["total"]
v,SR=sf.read("voice.wav"); hop=SR//FPS; ENV=np.array([np.sqrt(np.mean(v[i:i+hop]**2)) for i in range(0,len(v),hop)]); ENV=np.clip(ENV/np.percentile(ENV,90),0,1)
def mouth(t): i=min(int(t*FPS),len(ENV)-1); m=ENV[i]; return 0 if m<.1 else m
def st(key): return LN[key]["start"]
def w(key,word,n=0):
    c=[x for x in LN[key]["words"] if re.sub(r"[^a-z']","",x[0].lower())==word]; return c[n][1]
cl=lambda x:max(0.,min(1.,x))
ez=lambda x:(lambda x:x*x*(3-2*x))(cl(x))
def back(x): x=cl(x)-1; return 1+x*x*(2.7*x+1.7)
def bounce(x):
    x=cl(x)
    return 1-abs(math.cos(x*math.pi*2.5))*(1-x)**2
lp=lambda a,b,x:tuple(p+(q-p)*x for p,q in zip(a,b))
sin=math.sin; pi=math.pi
def H(n): return (math.sin(n*127.1)*43758.5453)%1
def shake(t,t0,a=.25,d=.35): u=(t-t0)/d; return (0,0,0) if u<0 or u>1 else (a*(1-u)**2*sin(t*95),a*(1-u)**2*sin(t*121+1),0)
add=lambda a,b:tuple(x+y for x,y in zip(a,b))
def walk(ph,a=.6): s=sin(ph); return dict(la=(-s*a,.06,.25),ra=(s*a,.06,.25),ll=(s*a,max(0,-sin(ph+.9))*a*.9),rl=(-s*a,max(0,sin(ph+.9))*a*.9))
def run(ph): s=sin(ph); return dict(la=(-s*1.5,.1,1.5),ra=(s*1.5,.1,1.5),ll=(s*1.15+.2,max(0,-sin(ph+.9))*1.6),rl=(-s*1.15+.2,max(0,sin(ph+.9))*1.6),lean=.28)
def talk(t,s=0): return dict(la=(.75+.3*sin(t*5.1+s),.25+.15*sin(t*3.3),1.0+.35*sin(t*6.1+s)),ra=(.75+.3*sin(t*4.3+2+s),.25+.12*sin(t*3.9+1),1.0+.35*sin(t*5.3+2)))
POINT=lambda t:dict(la=(.3,.1,.5),ra=(1.75+.08*sin(t*9),.35,.1))
def hst(sc,m,t,pose=None,brow=None,nod=None,**q):
    k.host(sc,m,mouth(t),brow if brow is not None else .5+.5*sin(t*2.7),pose or talk(t),nod if nod is not None else .05*sin(t*7),**q)
# ---------- props
def tree(sc,x,z,s=1.,n=0):
    sc.bx(.7*1,2.6,.7,T(x,1.3*s,z)@S(s),"7A4A26",.08)
    for i,(yy,ww) in enumerate(((3.2,3.4),(4.6,2.6),(5.8,1.6))): sc.bx(ww,1.5,ww,T(x,yy*s,z)@S(s)@RY(n+i*.5),("3FA34D","4DB85B","62CC6E")[i],.18)
def cloud(sc,x,y,z,s):
    for i,(dx,dy,ww) in enumerate(((0,0,6),(3.4,-.5,4),(-3.4,-.4,4.4),(1,1.3,3.6))): sc.bx(ww,2.2,3,T(x+dx*s,y+dy*s,z)@S(s),"FFFFFF",.5,emis=.35,spec=0)
def tower(sc,x,z,ww,h,wall,seed,night=False):
    sc.bx(ww,h,ww,T(x,h/2,z),wall,.1); tx=k.windows(seed,wall,"FFE08A" if night else "BFE8FF"); e=.55 if night else 0
    sc.panel(ww*.94,h*.96,T(x,h/2,z+ww/2+.02),tx,e); sc.panel(ww*.94,h*.96,T(x-ww/2-.02,h/2,z)@RY(-pi/2),tx,e); sc.panel(ww*.94,h*.96,T(x+ww/2+.02,h/2,z)@RY(pi/2),tx,e)
def station(sc,x,z,col,night=False):
    sc.bx(11,.22,8.5,T(x,.11,z),"B9BEC7",.05)
    for dx in(-3.6,3.6): sc.cy(.28,5.2,T(x+dx,2.7,z+.6),"E9EDF2",n=12)
    sc.bx(10,.9,6,T(x,5.6,z+.6),col,.1); sc.bx(10.1,.2,6.1,T(x,5.25,z+.6),"FFFFFF",.05,emis=.5 if night else .1)
    sc.panel(6,.8,T(x,5.6,z+3.63),k.label(("PETROL",),512,70,col),.35)
    for dx in(-2,2):
        sc.bx(1.1,2.3,.9,T(x+dx,1.35,z+.8),col,.1); sc.bx(.8,.6,.1,T(x+dx,1.95,z+1.28),"10131C",.02,emis=.1); sc.bx(1.15,.3,.95,T(x+dx,2.55,z+.8),"FFFFFF",.06)
    sc.bx(8,3.6,3,T(x,1.8,z-4),"F3F0E8",.08); sc.bx(8.3,.4,3.4,T(x,3.7,z-4),col,.06); sc.bx(3.2,1.8,.1,T(x-1.6,1.9,z-2.46),"9BD8F5",.02,emis=.15); sc.bx(1.3,2.6,.1,T(x+2.4,1.4,z-2.46),"56606E",.02)
def sign(sc,x,z,col,price,yaw,pop=1.,spin=0.,h=0.):
    m=T(x,h,z)@RY(yaw); 
    for dx in(-1.4,1.4): sc.bx(.28,7.4,.28,m@T(dx,3.7,0),"D7DCE3",.05)
    p=m@T(0,8.7,0)@RX(spin)@S(pop); sc.bx(4.3,3.5,.5,p,col,.12); tx=k.price(price,col)
    sc.panel(3.95,3.1,p@T(0,0,.27),tx,.42); sc.panel(3.95,3.1,p@RY(pi)@T(0,0,.27),tx,.42)
def car(sc,m,col,drv=None,ph=0.):
    sc.bx(2.7,1.0,5.4,m@T(0,1.05,0),col,.2,spec=.9); sc.bx(2.5,.5,1.7,m@T(0,1.65,1.7),col,.16,spec=.9); sc.bx(2.5,.45,1.2,m@T(0,1.6,-2.0),col,.16,spec=.9)
    sc.bx(2.4,.5,.1,m@T(0,2.05,.95)@RX(-.35),"7FC4E8",.03,spec=1.2)
    for s in(-1,1):
        sc.bx(.5,.35,.1,m@T(s*.95,1.25,2.72),"FFF6C9",.03,emis=1.); sc.bx(.5,.3,.1,m@T(s*.95,1.25,-2.72),"FF4B3E",.03,emis=.7)
        for z in(-1.7,1.7): wm=m@T(s*1.35,.62,z)@RZ(pi/2)@RY(0); sc.cy(.62,.42,wm,"1A1C22",n=18); sc.cy(.32,.46,wm,"DDE2EA",n=10)
    sc.bx(2.4,.28,.15,m@T(0,.75,2.75),"E8ECF1",.03)
    if drv: drv(m@T(0,-.55,-.35))
def bills(sc,m,n=1):
    for i in range(n): sc.bx(1.3,.16,.7,m@T(0,.08+i*.17,0)@RY(.12*sin(i*7)),"4FBF70",.02); 
    sc.panel(1.24,.64,m@T(0,n*.17+.005,0)@RY(.12*sin((n-1)*7))@RX(-pi/2),k.note())
def coin(sc,m,s=.3): sc.cy(s,s*.3,m,"FFC928",emis=.25,spec=1.2,n=16)
def street(sc,t,prices,night=False,yaw=-.95,x0=-60,x1=110,pops=None,spins=None,far=True,sxs=None):
    sc.bx(260,.2,160,T(25,-.12,-20),"2F6E45" if night else "74C94F",0,spec=0)
    sc.bx(260,.08,9.4,T(25,.0,0),"3B3F4A",0,spec=.05)
    for i in range(-14,30): sc.bx(2.2,.03,.28,T(i*5,.06,0),"FFF3C4",0)
    for z in(-5.9,5.9): sc.bx(260,.26,2.4,T(25,.08,z),"B1B8C4",.05)
    for i in range(5):
        x=i*15; station(sc,x,-12.6,k.OWN[i]["c"],night); sign(sc,sxs[i] if sxs else x+5.6,-6.3,k.OWN[i]["c"],prices[i],yaw,(pops or [1]*5)[i],(spins or [0]*5)[i])
        tree(sc,x-6.9,-9,1,i)
    cs=["E8D8C3","C7D6E8","E3C3C0","CFE3D0","D9CBE8","F0E2B8"]
    for i in range(-3,13): tower(sc,i*8.2-6,-29-5*H(i),6.5,12+16*H(i+3),cs[i%6] if not night else "2A3350",i%7,night)
    if far:
        for i in range(-3,12): tree(sc,i*9+3,9.5+2*H(i),1.05,i)
        for i in range(-3,12): tower(sc,i*9-2,22+4*H(i+9),7,9+9*H(i+5),cs[(i+2)%6] if not night else "2A3350",(i+3)%7,night)
    if not night:
        for i in range(8): cloud(sc,-30+i*19+t*.6,30+8*H(i),-60-10*H(i+2),1.5+H(i+4))
    else:
        for i in range(46): sc.sp(.18,.18,.18,T(-70+190*H(i),24+34*H(i+50),-75),"FFFFFF",emis=3)
        sc.sp(5,5,5,T(38,44,-80),"FFF6D8",emis=2.2)
def puff(sc,t,t0,p,n=12,col="FFFFFF",sp=5.,life=.7,s=.45,g=6):
    u=t-t0
    if 0<u<life:
        for i in range(n):
            a=i*2.4;q=.5+.8*H(i+t0); sz=s*(1-u/life); sc.bx(.5,.5,.5,T(p[0]+math.cos(a)*q*sp*u,p[1]+(1.2+H(i*3))*sp*.7*u-g*u*u,p[2]+sin(a)*q*sp*u)@RY(a+u*8)@RX(u*9)@S(sz*2),col if isinstance(col,str) else col[i%len(col)],.06,spec=0)
CC=["E5383B","2B6BF3","22A45D","F5B700","8B45E0"]
def mini(sc,m,c,sk,kind,arm):
    sc.bx(1.5,1.6,.9,m@T(0,.8,0),c,.08); h=m@T(0,2.2,0); s=k.SK[sk]; sc.bx(1.15,1.15,1.15,h,s,.14); sc.panel(.95,1.0,h@T(0,0,.58),k.face(kind,s)); sc.bx(1.25,.35,1.25,h@T(0,.5,0),["3A2418","111111","D9A441"][sk%3],.1)
    for q in(-1,1): sc.bx(.5,1.5,.5,m@T(q*1.0,1.5,0)@RZ(-q*.2)@RX(-arm)@T(0,-.6,0),c,.07)
GL={"V":["10001","10001","10001","10001","10001","01010","00100"]," ":["00000"]*7,"F":["11111","10000","10000","11110","10000","10000","10000"],"I":["11111","00100","00100","00100","00100","00100","11111"],"G":["01110","10001","10000","10111","10001","10001","01110"],"B":["11110","10001","10001","11110","10001","10001","11110"],"K":["10001","10010","10100","11000","10100","10010","10001"],"S":["01111","10000","10000","01110","00001","00001","11110"],"U":["10001","10001","10001","10001","10001","10001","01110"],"D":["11110","10001","10001","10001","10001","10001","11110"],"M":["10001","11011","10101","10101","10001","10001","10001"],"O":["01110","10001","10001","10001","10001","10001","01110"],"N":["10001","11001","10101","10101","10011","10001","10001"],"P":["11110","10001","10001","11110","10000","10000","10000"],"Y":["10001","10001","01010","00100","00100","00100","00100"],"C":["01110","10001","10000","10000","10000","10001","01110"],"A":["01110","10001","10001","11111","10001","10001","10001"],"R":["11110","10001","10001","11110","10100","10010","10001"],"T":["11111","00100","00100","00100","00100","00100","00100"],"E":["11111","10000","10000","11110","10000","10000","11111"],"L":["10000","10000","10000","10000","10000","10000","11111"]}
def letters(sc,s,m,cw,chh,d,t,t0,col="E5383B"):
    W=len(s)*6-1
    for n,c in enumerate(s):
        q=(t-t0-n*.07)/.45
        if q<=0: continue
        y=(1-bounce(q))*9
        for r,row in enumerate(GL[c]):
            for g in re.finditer("1+",row):
                a,b=g.span(); sc.bx((b-a)*cw+cw*.12,chh+.02,d,m@T((n*6+(a+b)/2-W/2)*cw,(6-r)*chh+y,0),col,0,emis=.45)
SHOTS=[]
def plan(L):
    SHOTS[:]=[(f,round(s*FPS),round((L[i+1][1] if i+1<len(L) else TOTAL)*FPS)) for i,(f,s) in enumerate(L)]
# ---------- subtitles
KEY={}
CH=[]
for l in TM["lines"]:
    cur=[]
    for x in l["words"]:
        cur.append(x)
        if len(cur)>=3 or x[0][-1] in ".,?:": CH.append(cur); cur=[]
    if cur: CH.append(cur)
_c={}
def subs(img,t):
    c=None
    for x in CH:
        if x[0][1]-.03<=t: c=x
    if not c or t>c[-1][2]+.35: return
    i=max([0]+[n for n,x in enumerate(c) if x[1]-.03<=t]); pop=min(4,int((t-c[0][1]+.03)*FPS)); key=(id(c),i,pop)
    if key not in _c:
        s=skia.Surface(1080,360); cv=s.getCanvas(); cv.clear(0); f=skia.Font(k.FACE,92); ws=[x[0].upper().strip().replace('FUCK','F*CK') for x in c]; rows=[[]]
        for n,q in enumerate(ws):
            if rows[-1] and f.measureText(" ".join(ws[j] for j in rows[-1]+[n]))>860: rows.append([])
            rows[-1].append(n)
        z=[.8,.95,1.06,1.03,1][pop]; cv.translate(540,180); cv.scale(z,z)
        for r,row in enumerate(rows):
            tw=f.measureText(" ".join(ws[j] for j in row)); g=min(1,900/tw); cv.save(); cv.scale(g,g); xx=-tw/2; y=(r-(len(rows)-1)/2)*112+32
            for j in row:
                kc=KEY.get(re.sub(r"[^a-z]","",ws[j].lower())); cv.drawString(ws[j],xx,y+5,f,k.stroke("0B0B10",26)); cv.drawString(ws[j],xx,y,f,k.paint(kc or ("FFD23F" if j==i else "FFFFFF"))); xx+=f.measureText(ws[j]+" ")
            cv.restore()
        _c[key]=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    o=_c[key]; a=o[...,3:].astype(np.uint16); R=img[1270:1630]; R[:]=((o[...,:3].astype(np.uint16)*0+cv2.convertScaleAbs(o[...,:3]).astype(np.uint16))*a//255+R.astype(np.uint16)*(255-a)//255).astype(np.uint8)
def frame(n):
    f,s,e=next(x for x in SHOTS if x[1]<=n<x[2] or (x is SHOTS[-1])); t=n/FPS; r=f(t,(n-s)/FPS); im=k.render(*r[:5],**r[5])
    # soft bloom at quarter size
    q=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(205,205,205,0)); q=cv2.GaussianBlur(q,(0,0),9); im=cv2.addWeighted(im,1,cv2.resize(q,(1080,1920)),1.1,0)
    subs(im,t); return im
def main():
    if sys.argv[1]=="stills":
        fr=[]
        for a in sys.argv[2:]: fr.append(cv2.resize(frame(round(float(a)*FPS)),(432,768),interpolation=cv2.INTER_AREA))
        while len(fr)%5: fr.append(fr[0]*0)
        cv2.imwrite("st.jpg",cv2.cvtColor(np.vstack([np.hstack(fr[i:i+5]) for i in range(0,len(fr),5)]),4),[1,88])
    else:
        me=int(sys.argv[2]); os.makedirs("clips",exist_ok=True)
        for j in sorted(range(len(SHOTS)),key=lambda j:SHOTS[j][1]-SHOTS[j][2])[me::2]:
            if len(sys.argv)>3 and str(j) not in sys.argv[3].split(","): continue
            f,s,e=SHOTS[j]; o=f"clips/{j:02d}"
            p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",o+".tmp.mp4"],stdin=subprocess.PIPE)
            for n in range(s,e): p.stdin.write(frame(n).tobytes())
            p.stdin.close(); assert p.wait()==0; os.rename(o+".tmp.mp4",o+".mp4"); print(j,e-s,flush=True)
