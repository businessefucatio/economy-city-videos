"""3D kit: meshes, textures, the permanent host and townsfolk. Host geometry is fixed: never edit between episodes."""
import ctypes, math, functools, numpy as np, skia
import character as H2            # original 2D master character: colours, curl positions
lib=ctypes.CDLL("./eng.so"); FP=ctypes.POINTER(ctypes.c_float); IP=ctypes.POINTER(ctypes.c_int); UP=ctypes.POINTER(ctypes.c_uint8)
INST=np.dtype([("mesh","i4"),("tex","i4"),("m","f4",12),("col","f4",3),("emis","f4"),("spec","f4")])
def add_mesh(v,t):
    v=np.ascontiguousarray(v,np.float32); t=np.ascontiguousarray(t,np.int32)
    return lib.add_mesh(v.ctypes.data_as(FP),len(v),t.ctypes.data_as(IP),len(t))
def add_tex(a):
    a=np.ascontiguousarray(a[...,:3],np.uint8); return lib.add_tex(a.ctypes.data_as(UP),a.shape[1],a.shape[0])
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
# ---- matrices
def T(x,y,z): m=np.eye(4); m[:3,3]=x,y,z; return m
def RX(a): c,s=math.cos(a),math.sin(a); m=np.eye(4); m[1,1]=c;m[1,2]=-s;m[2,1]=s;m[2,2]=c; return m
def RY(a): c,s=math.cos(a),math.sin(a); m=np.eye(4); m[0,0]=c;m[0,2]=s;m[2,0]=-s;m[2,2]=c; return m
def RZ(a): c,s=math.cos(a),math.sin(a); m=np.eye(4); m[0,0]=c;m[0,1]=-s;m[1,0]=s;m[1,1]=c; return m
def S(x,y=None,z=None): y=x if y is None else y; z=x if z is None else z; return np.diag([x,y,z,1.])
# ---- meshes
@functools.lru_cache(None)
def box(w,h,d,b=.06):
    """bevelled box centred at origin"""
    b=min(b,w/2.01,h/2.01,d/2.01); V=[];F=[]; hs=np.array([w,h,d])/2
    def quad(p,n):
        i=len(V); c=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0])); o=[0,1,2,3] if np.dot(c,np.mean(n,0))>0 else [0,3,2,1]
        for k in o: V.append([*p[k],*n[k],0,0])
        F.extend([[i,i+1,i+2],[i,i+2,i+3]])
    I=np.eye(3)
    for ax in range(3):
        a,c=(ax+1)%3,(ax+2)%3
        for s in (-1,1):
            ps=[];
            for sa,sc in ((-1,-1),(1,-1),(1,1),(-1,1)):
                p=np.zeros(3); p[ax]=s*hs[ax]; p[a]=sa*(hs[a]-b); p[c]=sc*(hs[c]-b); ps.append(p)
            quad(ps,[I[ax]*s]*4)
        if b>0:
            for sa in (-1,1):
                for sc in (-1,1):   # edges along ax
                    p1=np.zeros(3);p1[a]=sa*hs[a];p1[c]=sc*(hs[c]-b); p2=np.zeros(3);p2[a]=sa*(hs[a]-b);p2[c]=sc*hs[c]
                    e=I[ax]*(hs[ax]-b); quad([p1-e,p1+e,p2+e,p2-e],[I[a]*sa,I[a]*sa,I[c]*sc,I[c]*sc])
    if b>0:
        for sx in (-1,1):
            for sy in (-1,1):
                for sz in (-1,1):
                    s=np.array([sx,sy,sz]); ps=[s*(hs-b)+I[k]*s*b for k in range(3)]; ns=[I[k]*s for k in range(3)]
                    if np.dot(np.cross(ps[1]-ps[0],ps[2]-ps[0]),s)<0: ps[1],ps[2]=ps[2],ps[1]; ns[1],ns[2]=ns[2],ns[1]
                    i=len(V); V.extend([[*p,*n,0,0] for p,n in zip(ps,ns)]); F.append([i,i+1,i+2])
    return add_mesh(V,F)
@functools.lru_cache(None)
def sphere(n=14,m=9,front=False):
    V=[];F=[]
    for j in range(m+1):
        a=math.pi*j/m
        for i in range(n+1):
            b=2*math.pi*i/n; p=(math.sin(a)*math.sin(b),math.cos(a),math.sin(a)*math.cos(b))
            uv=(p[0]/2+.5,.5-p[1]/2) if (not front or p[2]>-.05) else (.03,.03)
            V.append([*p,*p,*uv])
    for j in range(m):
        for i in range(n):
            a=j*(n+1)+i; F+=[[a,a+n+1,a+n+2],[a,a+n+2,a+1]]
    return add_mesh(V,F)
@functools.lru_cache(None)
def cyl(n=20,top=1.0):
    """radius 1 (top radius `top`), height 1, y from -.5 to .5"""
    V=[];F=[]
    for i in range(n):
        a=2*math.pi*i/n;b=2*math.pi*(i+1)/n; k=len(V)
        for ang,y,r in ((a,-.5,1),(b,-.5,1),(b,.5,top),(a,.5,top)): V.append([math.sin(ang)*r,y,math.cos(ang)*r,math.sin(ang),0,math.cos(ang),0,0])
        F+=[[k,k+1,k+2],[k,k+2,k+3]]
        for y,s,r in ((.5,1,top),(-.5,-1,1)):
            k=len(V); V+=[[0,y,0,0,s,0,.5,.5],[math.sin(a)*r,y,math.cos(a)*r,0,s,0,math.sin(a)/2+.5,.5-math.cos(a)/2],[math.sin(b)*r,y,math.cos(b)*r,0,s,0,math.sin(b)/2+.5,.5-math.cos(b)/2]]
            F.append([k,k+1,k+2] if s>0 else [k,k+2,k+1])
    return add_mesh(V,F)
@functools.lru_cache(None)
def rprism(w,h,d,r):
    """rounded-rectangle slab facing z, softly bevelled"""
    pts=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(7): a=math.radians(a0+i*15); pts.append((cx,cy,math.cos(a),math.sin(a)))
    V=[];F=[];n=len(pts);b=d*.28
    rings=[(r,-d/2,0),(r,d/2-b,0),(r-b*.3,d/2-b*.3,.7),(r-b,d/2,1)]
    for rr,z,nz in rings:
        for cx,cy,c,s in pts: q=math.sqrt(1-nz*nz) if nz<1 else 0; V.append([cx+c*rr,cy+s*rr,z,c*q,s*q,nz,0,0])
    for j in range(3):
        for i in range(n): a=j*n+i;c=j*n+(i+1)%n; F+=[[a,c,c+n],[a,c+n,a+n]]
    V.append([0,0,d/2,0,0,1,0,0]); F+=[[len(V)-1,3*n+i,3*n+(i+1)%n] for i in range(n)]
    return add_mesh(V,F)
@functools.lru_cache(None)
def quad():
    return add_mesh([[-.5,-.5,0,0,0,1,0,1],[.5,-.5,0,0,0,1,1,1],[.5,.5,0,0,0,1,1,0],[-.5,.5,0,0,0,1,0,0]],[[0,1,2],[0,2,3]])
@functools.lru_cache(None)
def arc():
    """curl highlight: 210 degree torus arc facing +z, radius 1"""
    V=[];F=[];n=9;m=5
    for i in range(n+1):
        a=math.radians(190+210*i/n)
        for j in range(m):
            b=2*math.pi*j/m; rr=1+.13*math.cos(b); nx,ny=math.cos(a),-math.sin(a)
            V.append([nx*rr,ny*rr,.13*math.sin(b),nx*math.cos(b),ny*math.cos(b),math.sin(b),0,0])
    for i in range(n):
        for j in range(m):
            a=i*m+j;b=i*m+(j+1)%m; F+=[[a,b,a+m],[b,b+m,a+m],[a,a+m,b],[b,a+m,b+m]]
    return add_mesh(V,F)
# ---- textures
import os
_h=os.path.dirname(os.path.realpath(__file__))
FNT=next(p for p in ("/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf",_h+"/../fonts/Poppins-Bold.ttf",_h+"/../../fonts/Poppins-Bold.ttf") if os.path.exists(p))
FACE=skia.Typeface.MakeFromFile(FNT) or skia.Typeface.MakeFromFile(FNT.replace("ExtraBold","Bold"))
def K(h): return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16))
def paint(h): return skia.Paint(AntiAlias=True,Color=K(h))
def stroke(h,w): return skia.Paint(AntiAlias=True,Color=K(h),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def canvas(w,h,bg):
    s=skia.Surface(w,h); s.getCanvas().clear(K(bg)); return s,s.getCanvas()
def done(s): return add_tex(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))
def ctext(cv,s,x,y,size,c,maxw=9999):
    f=skia.Font(FACE,size); w=f.measureText(s)
    if w>maxw: f.setSize(size*maxw/w); w=maxw
    cv.drawString(s,x-w/2,y+f.getSize()*.35,f,paint(c))
@functools.lru_cache(None)
def label(lines,w,h,bg,fg="FFFFFF",border=None,size=None):
    """lines: tuple of strings"""
    s,cv=canvas(w,h,bg)
    if border: cv.drawRect(skia.Rect(w*.02,w*.02,w*.98,h-w*.02),stroke(border,w*.03))
    n=len(lines); sz=size or h/n*.68
    for i,l in enumerate(lines): ctext(cv,l,w/2,h*(i+.5)/n,sz,fg,w*.88)
    return done(s)
@functools.lru_cache(None)
def host_face(level):
    """same mouth and nose drawing as the 2D host, front-projected on the head"""
    s,cv=canvas(520,600,H2.SKIN); cv.translate(260,300); cv.scale(520/236,600/272); cv.translate(0,-6)
    m=level/7
    p=skia.Path(); p.moveTo(2,30); p.quadTo(20,56,-4,60); cv.drawPath(p,stroke(H2.SKIN_D,8))
    if level==0:
        p=skia.Path(); p.moveTo(-38,92); p.quadTo(8,104,46,80); cv.drawPath(p,stroke(H2.INK,9))
    else:
        h=10+38*m; p=skia.Path(); p.moveTo(-38,88); p.quadTo(4,82,44,82); p.quadTo(8,88+h*1.7,-38,88); p.close()
        cv.drawPath(p,paint("6A2323")); cv.drawPath(p,stroke(H2.INK,7))
    return done(s)
@functools.lru_cache(None)
def suit_front():
    s,cv=canvas(400,400,H2.SUIT); cv.translate(200,0); cv.scale(400/210,400/255); cv.translate(0,505)
    def P(pts,c,o=4):
        p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); cv.drawPath(p,paint(c)); o and cv.drawPath(p,stroke(H2.INK,o))
    P([(-52,-505),(52,-505),(0,-355)],H2.SHIRT); P([(-16,-505),(16,-505),(11,-462),(-11,-462)],H2.TIE,0); P([(-11,-462),(11,-462),(24,-372),(0,-345),(-24,-372)],H2.TIE,0)
    P([(-58,-508),(-100,-460),(-6,-320),(-30,-440)],H2.SUIT_L); P([(58,-508),(100,-460),(6,-320),(30,-440)],H2.SUIT_L); cv.drawCircle(0,-300,8,paint(H2.SUIT_L))
    return done(s)
@functools.lru_cache(None)
def face(kind,skin,extra=""):
    s,cv=canvas(256,256,skin); I="17131A"
    ex=78
    if kind in("shock",):
        for x in(-1,1): cv.drawCircle(128+x*44,ex+22,24,paint("FFFFFF")); cv.drawCircle(128+x*44,ex+22,24,stroke(I,5)); cv.drawCircle(128+x*44,ex+22,9,paint(I))
        cv.drawOval(skia.Rect(102,142,154,214),paint("6A2323")); cv.drawOval(skia.Rect(102,142,154,214),stroke(I,7))
    else:
        for x in(-1,1): cv.drawOval(skia.Rect(128+x*44-13,ex,128+x*44+13,ex+44),paint(I)); cv.drawCircle(128+x*44+4,ex+12,5,paint("FFFFFF"))
        p=skia.Path()
        if kind=="happy": p.moveTo(74,148); p.quadTo(128,170,182,148); p.quadTo(128,248,74,148); p.close(); cv.drawPath(p,paint("6A2323")); cv.drawPath(p,stroke(I,7))
        elif kind=="sad": p.moveTo(82,196); p.quadTo(128,142,174,196); cv.drawPath(p,stroke(I,10))
        elif kind=="angry": cv.drawRoundRect(skia.Rect(84,158,172,196),10,10,paint("FFFFFF")); cv.drawRoundRect(skia.Rect(84,158,172,196),10,10,stroke(I,7)); [cv.drawLine(x,158,x,196,stroke(I,4)) for x in(106,128,150)]
        elif kind=="smirk": p.moveTo(88,176); p.quadTo(140,196,176,156); cv.drawPath(p,stroke(I,10))
        else: cv.drawLine(94,176,162,176,stroke(I,10))
    b={"angry":((40,52),(106,74)),"smirk":((44,58),(108,66)),"sad":((44,66),(104,48)),"shock":((44,40),(104,36)),"happy":((46,54),(104,50)),"flat":((44,58),(108,58))}[kind]
    for x in(0,1):
        q=[(p[0] if not x else 256-p[0],p[1]) for p in b]; cv.drawLine(*q[0],*q[1],stroke("2B1B14",11))
    if "stache" in extra: p=skia.Path(); p.moveTo(128,134); p.quadTo(70,122,58,160); p.quadTo(96,156,128,150); p.quadTo(160,156,198,160); p.quadTo(186,122,128,134); cv.drawPath(p,paint("3A2418"))
    return done(s)
@functools.lru_cache(None)
def windows(seed,wall,lit):
    s,cv=canvas(256,512,wall); r=np.random.default_rng(seed)
    for y in range(10):
        for x in range(4): cv.drawRect(skia.Rect.MakeXYWH(22+x*58,22+y*48,38,30),paint(lit if r.random()<.55 else "3C5470"))
    return done(s)
@functools.lru_cache(None)
def price(v,col):
    s,cv=canvas(512,400,"14161F"); cv.drawRect(skia.Rect(0,0,512,110),paint(col)); ctext(cv,"PETROL",256,56,84,"FFFFFF",440); ctext(cv,"£%.2f"%v,256,252,205,"FFFFFF" if v<1.9 else "FF5A4D",470)
    return done(s)
@functools.lru_cache(None)
def note():
    s,cv=canvas(256,128,"5FCB7E"); cv.drawRect(skia.Rect(8,8,248,120),stroke("2C7A46",8)); cv.drawCircle(128,64,38,paint("A9EDBB")); ctext(cv,"£",128,64,60,"2C7A46"); return done(s)
# ---- scene collector
class Scene:
    def __init__(s): s.items=[]; s.lights=[]
    def add(s,mesh,m,col,tex=-1,emis=0.,spec=.25):
        s.items.append((mesh,tex,m[:3].reshape(12),rgb(col) if isinstance(col,str) else col,emis,spec))
    def bx(s,w,h,d,m,col,b=.06,tex=-1,emis=0.,spec=.25): s.add(box(round(w,3),round(h,3),round(d,3),b),m,col,tex,emis,spec)
    def panel(s,w,h,m,tex,emis=.0): s.add(quad(),m@S(w,h,1),"FFFFFF",tex,emis,.1)
    def cy(s,r,h,m,col,top=1.0,tex=-1,emis=0.,spec=.25,n=20): s.add(cyl(n,top),m@S(r,h,r),col,tex,emis,spec)
    def sp(s,rx,ry,rz,m,col,tex=-1,emis=0.,spec=.2,hi=False): s.add(sphere(48,32,True) if hi else sphere(),m@S(rx,ry,rz),col,tex,emis,spec)
DAY=dict(sun=(.45,.75,.5),sunc=(1.32,1.20,1.0),amb=(.50,.60,.78),gnd=(.32,.30,.26),top=(.10,.33,.85),hor=(.55,.78,1.0),fog=.0035)
NIGHT=dict(sun=(-.4,.7,.45),sunc=(.22,.30,.55),amb=(.09,.12,.26),gnd=(.04,.04,.09),top=(.010,.015,.07),hor=(.05,.07,.20),fog=.008)
ROOM=dict(sun=(.1,.95,.25),sunc=(.10,.09,.08),amb=(.10,.08,.09),gnd=(.05,.04,.04),top=(.01,.01,.02),hor=(.02,.015,.02),fog=.004)
SUNSET=dict(sun=(.7,.38,.55),sunc=(1.7,1.1,.62),amb=(.50,.45,.62),gnd=(.30,.22,.22),top=(.18,.25,.62),hor=(1.0,.60,.36),fog=.004)
def render(sc,eye,tgt,fov,env,W=1080,H=1920,focus=None,radius=30,roll=0.):
    a=np.zeros(len(sc.items),INST)
    for i,(me,tx,m,c,e,sp) in enumerate(sc.items): a[i]=(me,tx,m,c,e,sp)
    P=np.zeros(96,np.float32); P[0:3]=eye;P[3:6]=tgt;P[6]=1/math.tan(math.radians(fov)/2); L=np.array(env["sun"],float);P[7:10]=L/np.linalg.norm(L)
    P[10:13]=env["sunc"];P[13:16]=env["amb"];P[16:19]=env["gnd"];P[19:22]=env["top"];P[22:25]=env["hor"];P[25]=env["fog"];P[26]=radius;P[27:30]=focus if focus is not None else tgt
    ls=sc.lights[:6];P[30]=len(ls)
    for i,l in enumerate(ls):P[31+i*8:31+i*8+7]=l
    P[79]=roll; out=np.empty((H,W,3),np.uint8); lib.render(a.ctypes.data_as(ctypes.c_void_p),len(a),P.ctypes.data_as(FP),W,H,out.ctypes.data_as(UP)); return out
# ================= THE HOST (permanent) =================
U=.0066
def _curls():
    c=[]
    for x,y,r in H2.CURLS[:19]:            # original silhouette ring
        c.append((x,-y,0,r))
    for ph in range(30,180,30):            # same ring swept round the back and crown
        a=math.radians(ph)
        for i,(x,y,r) in enumerate(H2.CURLS[:19]):
            X,Z=x*math.cos(a),-abs(x)*math.sin(a) if False else x*math.sin(a)
            if Z<8 or -y>98: c.append((X,-y,Z*.92,r))
    for y0,rr in((-20,96),(-60,80)):
        for i in range(9):
            a=math.radians(200+i*17.5); c.append((math.cos(a)*rr*1.1,y0,math.sin(a)*rr*1.1,34))
    for x,y,r in H2.CURLS[19:]:            # original fringe
        z=112*math.sqrt(max(.05,1-(min(-y-6,128)/136)**2-(x/125)**2)); c.append((x,-y+3,z*.80,r*.93))
    return c
CURL3=_curls()
def head(sc,m,mouth=0.,brow=0.):
    k=m@S(U)
    sc.sp(118,136,112,k@T(0,-6,0),"FFFFFF",host_face(int(round(min(1,max(0,mouth))*7))),spec=.12,hi=True)
    for e in(-122,122): sc.sp(28,28,20,k@T(e,-12,-4),H2.SKIN)
    for i,(x,y,z,r) in enumerate(CURL3):
        sc.sp(r,r,r,k@T(x,y,z),H2.HAIR,spec=.12)
        l=math.sqrt(x*x+(y*.8)**2+(z+20)**2)+1e-6; yaw=math.atan2(x,z+45 if z>=0 else z-10); pit=-math.asin(max(-.95,min(.95,(y-20)/l*.75)))
        sc.add(arc(),k@T(x,y,z)@RY(yaw)@RX(pit)@T(0,0,r*.86)@S(r*.55),H2.HAIR_L,spec=.1)
    for s in(-1,1):
        lift=brow*14 if s==1 else 0
        sc.bx(62,13,12,k@T(s*60,58+lift*.7,99)@RY(s*.45)@RZ(s*(.11+lift*.012)),H2.HAIR,5)
        g=k@T(s*58,4,108)@RY(s*.26); sc.add(rprism(100,64,14,24),g,H2.INK,spec=1.6); sc.bx(24,8,3,g@T(-20,18,7)@RZ(.2),"8FA3C8",1.4,emis=.5)
        sc.bx(8,9,104,k@T(s*113,10,56),H2.INK,2)
    sc.bx(24,10,10,k@T(0,18,114),H2.INK,3)
def limb(sc,m,ln,wd,sleeve,skin,cuff=None,hand=None,bend=0.,item=None):
    """two part blocky limb hanging from its joint (origin)"""
    a=ln*.5; sc.bx(wd,a+.1,wd,m@T(0,-a/2+.05,0),sleeve,.07); f=m@T(0,-a,0)@RX(bend)
    if cuff: sc.bx(wd,a*.62,wd,f@T(0,-a*.31,0),sleeve,.07); sc.bx(wd*1.03,a*.16,wd*1.03,f@T(0,-a*.68,0),cuff,.04); sc.bx(wd*.96,a*.36,wd*.96,f@T(0,-a*.9,0),skin,.1)
    else: sc.bx(wd,a*.7,wd,f@T(0,-a*.35,0),sleeve,.07); sc.bx(wd*1.01,a*.34,wd*1.01,f@T(0,-a*.84,0),hand or skin,.09)
    if item: item(f@T(0,-a*1.0,0))
def body(sc,m,suit,legs,shoe,skin,front=-1,pose=None,cuff=None):
    """pose: la,ra=(forward,out,bend) ll,rl=(forward,bend) lean, turn. Feet at origin, 3.9 tall to neck."""
    p=dict(la=(0,.08,.1),ra=(0,.08,.1),ll=(0,0),rl=(0,0),lean=0,turn=0,ily=None,iry=None); p.update(pose or {})
    hip=m@T(0,2.0,0)
    for s,k in((-1,"ll"),(1,"rl")): limb(sc,hip@T(s*.5,0,0)@RX(-p[k][0]),2.0,.92,legs,shoe,hand=shoe,bend=p[k][1])
    t=hip@RX(p["lean"])@RY(p["turn"]); sc.bx(2.0,1.95,1.0,t@T(0,.975,0),suit,.08)
    if front>=0: sc.panel(1.86,1.85,t@T(0,.975,.505),front)
    for s,k,it in((-1,"la","ily"),(1,"ra","iry")):
        a=p[k]; limb(sc,t@T(s*1.42,1.72,0)@RZ(s*a[1])@RX(-a[0]),1.95,.82,suit,skin,cuff=cuff,bend=-a[2],item=p[it])
    return t@T(0,1.95,0)
def host(sc,m,mouth=0.,brow=0.,pose=None,nod=0.,yaw=0.,tilt=0.):
    n=body(sc,m,H2.SUIT,H2.SUIT,H2.INK,H2.SKIN,suit_front(),pose,cuff=H2.SHIRT)
    head(sc,n@RY(yaw)@RX(nod)@RZ(tilt)@T(0,142*U-.08,0),mouth,brow)
SK=["F1C39B","C98A5E","8A5A3B","F6D3B3","A66E48"]
def person(sc,m,shirt,kind="happy",skin=0,pose=None,hair="3A2418",hat=None,extra="",legs="2C3550",yaw=0.,nod=0.):
    sk=SK[skin%5]; n=body(sc,m,shirt,legs,"20222B",sk,-1,pose); h=n@RY(yaw)@RX(nod)@T(0,.66,0)
    sc.bx(1.3,1.3,1.3,h,sk,.16); sc.panel(1.06,1.12,h@T(0,0,.655),face(kind,sk,extra))
    if hat=="cap": sc.bx(1.4,.42,1.4,h@T(0,.62,0),shirt,.14); sc.bx(1.2,.1,.6,h@T(0,.46,.9),shirt,.04)
    elif hat=="top": sc.cy(1.0,.1,h@T(0,.66,0),"17171C"); sc.cy(.66,.95,h@T(0,1.14,0),"17171C"); sc.cy(.68,.2,h@T(0,.82,0),shirt)
    elif hat=="cowboy": sc.cy(1.15,.1,h@T(0,.64,0),"9A6231"); sc.cy(.66,.6,h@T(0,.95,0),"9A6231",.8)
    elif hat=="police": sc.bx(1.42,.45,1.42,h@T(0,.68,0),"16244F",.12); sc.bx(1.25,.09,.5,h@T(0,.48,.85),"0B0F1E",.03); sc.bx(.3,.3,.06,h@T(0,.7,.73),"FFD23F",.02)
    elif hat=="bun": sc.bx(1.42,.6,1.42,h@T(0,.48,-.05),hair,.18); sc.bx(1.42,1.2,.4,h@T(0,.0,-.56),hair,.12); sc.sp(.42,.42,.42,h@T(0,1.0,-.2),hair)
    else: sc.bx(1.42,.42,1.42,h@T(0,.56,-.04),hair,.14); sc.bx(1.42,.9,.35,h@T(0,.2,-.57),hair,.1)
    return h
OWN=[dict(c="E5383B",hat="cap",extra="stache",skin=0),dict(c="2B6BF3",hat="top",extra="",skin=3),dict(c="22A45D",hat="cowboy",extra="stache",skin=1),dict(c="F5B700",hat="bun",extra="",skin=2),dict(c="8B45E0",hat=None,extra="",skin=4)]
def owner(sc,i,m,kind,pose=None,**k):
    o=OWN[i]; return person(sc,m,o["c"],kind,o["skin"],pose,hat=o["hat"],extra=o["extra"],hair=("1B1410","1B1410","1B1410","5B2A12","D9A441")[i],**k)
