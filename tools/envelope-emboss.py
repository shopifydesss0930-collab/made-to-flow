import numpy as np, cv2, math
W,H=1080,2040; S=2
APT,APB=960,1100
hm=np.zeros((H*S,W*S),np.float32)
R=np.random.default_rng(20)
def stamp(cx,cy,rad,fn,over=True):
    x0,x1=max(0,int(cx-rad)),min(W*S,int(cx+rad)+2); y0,y1=max(0,int(cy-rad)),min(H*S,int(cy+rad)+2)
    if x1<=x0 or y1<=y0: return
    Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32)
    h,m=fn(X-cx,Y-cy); a=hm[y0:y1,x0:x1]
    a[:]= a*(1-m)+np.maximum(h,a*.35+h*.8)*m if over else np.maximum(a,h*m)
def leaf(x,y,ang,L,w,bend=0,amp=1.):
    x,y,L,w=x*S,y*S,L*S,w*S; ca,sa=math.cos(ang),math.sin(ang)
    def f(X,Y):
        p=X*ca+Y*sa; q=-X*sa+Y*ca; u=np.clip(p/L,1e-4,1-1e-4)
        q=q-bend*L*u*u
        hw=w*2.05*np.power(u,.62)*np.power(1-u,.80)+.01; v=np.abs(q)/hw
        m=np.clip((1-v)*hw/1.6,0,1)*((p>0)&(p<L))
        dome=np.power(np.clip(1-v**2.6,0,1),.55)
        half=.70+.30*np.sin(np.pi*np.clip(v,0,1))
        rib=.42*np.exp(-(q/(1.5+1.3*(1-u)))**2)
        vein=.085*np.sin(2*np.pi*(u*6.5-v*1.15))*np.clip(v*3,0,1)*np.clip((1-v)*4,0,1)
        return amp*7.0*(dome*(half+vein)-rib*.55)*(.75+.35*u),m.astype(np.float32)
    stamp(x,y,L*1.12,f)
def blob(x,y,r,amp=1.):
    x,y,r=x*S,y*S,r*S
    def f(X,Y):
        d=np.sqrt(X*X+Y*Y)/r; m=np.clip((1-d)*r/1.5,0,1)
        return amp*r*.62*np.sqrt(np.clip(1-d*d,0,1)),m
    stamp(x,y,r+2,f)
def stem(pts,r0,r1):
    n=len(pts)
    for i,(x,y) in enumerate(pts):
        r=(r0+(r1-r0)*i/max(1,n-1))*S
        def f(X,Y,r=r):
            d=np.sqrt(X*X+Y*Y)/r; return r*.95*np.sqrt(np.clip(1-d*d,0,1)),np.ones_like(d)
        stamp(x*S,y*S,r+1,f,over=False)
def curve(p0,p1,p2,p3=None,step=.9):
    P=[np.array(p,float) for p in ((p0,p1,p2) if p3 is None else (p0,p1,p2,p3))]
    L=sum(np.linalg.norm(P[i+1]-P[i]) for i in range(len(P)-1)); t=np.linspace(0,1,int(L/step)+2)[:,None]
    if len(P)==3: c=(1-t)**2*P[0]+2*t*(1-t)*P[1]+t*t*P[2]
    else: c=(1-t)**3*P[0]+3*t*(1-t)**2*P[1]+3*t*t*(1-t)*P[2]+t**3*P[3]
    return c
def flower(x,y,r,rot):
    xs,ys,rs=x*S,y*S,r*S
    order=[0,2,4,1,3]
    for k in order:
        a=rot+k*2*math.pi/5; wob=R.uniform(-.06,.06); ln=R.uniform(.94,1.06); ph=R.uniform(0,6)
        def f(X,Y):
            d=np.sqrt(X*X+Y*Y)/rs+1e-5; th=(np.arctan2(Y,X)-a-wob+np.pi)%(2*np.pi)-np.pi
            hw=.70; s=th/hw
            edge=ln*(1-.10*np.exp(-(s/.20)**2))*np.power(np.clip(1-np.abs(s)**2.8,0,1),.42)*(1+.018*np.sin(th*17+ph))
            m=np.clip((edge-d)*rs/1.7,0,1)*(np.abs(s)<1)
            t=np.clip(d/np.maximum(edge,.05),0,1)
            cup=.30+.62*t**1.2                      # rises to the rim
            lip=np.clip((1-t)/.10,0,1)**.6
            ridge=(.040*np.sin(th*34+ph)+.025*np.sin(th*57))*np.clip(t*1.6,0,1)*np.clip((1-t)*3.2,0,1)
            fold=-.16*np.exp(-(s/.10)**2)*(1-t*.75)
            roll=.10*np.cos(s*np.pi)
            return rs*.215*(cup+ridge+fold+roll)*(.35+.65*lip),m.astype(np.float32)
        stamp(xs,ys,rs*1.12,f)
    blob(x,y,r*.17,1.25)
    for ring,n,br in((.25,9,.040),(.34,13,.032)):
        for i in range(n):
            a=2*math.pi*i/n+rot+R.uniform(-.1,.1); q=r*ring*R.uniform(.92,1.1); blob(x+q*math.cos(a),y+q*math.sin(a),r*br*1.25,2.1)
def fits(x,y,panel,mg):
    k=min(x,W-x)
    e1=y-APT/540*k; e2=y-(H-(H-APB)/540*k); g1=e1/math.hypot(1,APT/540); g2=e2/math.hypot(1,(H-APB)/540)
    if panel=='top': return g1<-mg
    if panel=='bot': return g2>mg
    return g1>mg and g2<-mg
class Side:           # draws everything for left half, mirrored copy made afterwards with small natural variation
    pass
def spray(pts,panel,n,leafL,brL,seed,flowers=(),r0=2.3,mir=False,avoid=()):
    r=np.random.default_rng(seed); M=lambda p:(W-p[0],p[1]) if mir else tuple(p)
    pts=np.array([M(p) for p in pts]); N=len(pts)
    occupied=[(M(f[:2]),f[2]) for f in flowers]
    def ok(x,y,mg=13): return fits(x,y,panel,mg) and all(math.hypot(x-c[0],y-c[1])>rad*.93 for c,rad in occupied)
    stem(pts[::1],r0,1.0)
    todo=[]
    for c,rad in occupied:
        d=np.hypot(pts[:,0]-c[0],pts[:,1]-c[1]); j=max(0,int(d.argmin())-int(rad*1.5)); p=pts[j]
        if d.min()>rad*.5: stem(curve(p,(p[0]+(c[0]-p[0])*.25,p[1]+(c[1]-p[1])*.75),c),r0*.75,1.1)
    sd=-1 if mir else 1
    for k in range(n):
        t=.06+.90*k/(n-1); i=int(t*(N-1)); p=pts[i]; q=pts[min(N-1,i+6)]; pp=pts[max(0,i-6)]; ta=math.atan2(q[1]-pp[1],q[0]-pp[0])
        sd=-sd; sc=(1-.36*t)*r.uniform(.88,1.12)
        if k%3!=2:      # leafy branchlet
            a=ta+sd*r.uniform(.62,.86); ln=brL*sc*r.uniform(.8,1.15)
            while ln>18:
                e=(p[0]+ln*math.cos(a-sd*.18),p[1]+ln*math.sin(a-sd*.18))
                if ok(*e,mg=26): break
                ln*=.82
            if ln<=18: continue
            mid=(p[0]+ln*.5*math.cos(a+sd*.16),p[1]+ln*.5*math.sin(a+sd*.16)); c=curve(p,mid,e); stem(c,r0*.62,.75); m=len(c)
            ea=math.atan2(c[-1][1]-c[-5][1],c[-1][0]-c[-5][0]); nl=max(2,int(ln/17)); s2=sd
            for j in range(nl):
                b=c[int((.30+.62*j/nl)*(m-1))]; s2=-s2; L=leafL*sc*r.uniform(.72,.98); aa=ea+s2*r.uniform(.72,1.0)
                if ok(b[0]+L*math.cos(aa),b[1]+L*math.sin(aa)): todo.append((b[0],b[1],aa,L,L*r.uniform(.21,.26),-s2*r.uniform(.03,.14)))
            L=leafL*sc*1.05
            if ok(e[0]+L*math.cos(ea),e[1]+L*math.sin(ea)): todo.append((e[0],e[1],ea,L,L*.24,sd*.06))
        else:           # berry twig
            a=ta+sd*r.uniform(.7,.95)
            for q2 in(-.42,.05,.5):
                ln=brL*.62*sc*r.uniform(.75,1.1); e=(p[0]+ln*math.cos(a+q2),p[1]+ln*math.sin(a+q2))
                if not ok(*e,mg=18): continue
                stem(curve(p,(p[0]+ln*.55*math.cos(a),p[1]+ln*.55*math.sin(a)),e),r0*.42,.65); blob(*e,5.4*sc+1.2,1.0); blob(e[0]+1.2*math.cos(a),e[1]+1.2*math.sin(a),1.5,2.4)
        L=leafL*sc*r.uniform(.85,1.05); aa=ta-sd*r.uniform(.6,.85)
        if ok(p[0]+L*math.cos(aa),p[1]+L*math.sin(aa)): todo.append((p[0],p[1],aa,L,L*r.uniform(.22,.27),sd*r.uniform(.04,.14)))
    e=pts[-1]; pp=pts[-8]; ta=math.atan2(e[1]-pp[1],e[0]-pp[0]); todo.append((e[0],e[1],ta,leafL*.72,leafL*.17,.03))
    for t in todo: leaf(*t)
    for (c,rad),f in zip(occupied,flowers): flower(c[0],c[1],rad,f[3]*(-1 if mir else 1)+(math.pi/5 if mir else 0))
for mir in(False,True):
    sd=100 if mir else 0
    spray(curve((104,1745),(196,1390),(82,900),(158,425)),'side',27,54,128,3+sd,mir=mir,r0=2.7,
          flowers=((150,1160,62,.3),(222,905,37,1.1),(214,1385,40,2.0),(98,690,30,.6),(252,1235,27,2.6),(90,1575,29,1.6)))
    spray(curve((375,600),(318,430),(262,330),(222,128)),'top',13,46,84,7+sd,mir=mir,r0=2.1,flowers=((330,455,33,.9),))
    spray(curve((128,1992),(170,1890),(214,1800),(292,1640)),'bot',9,40,52,11+sd,mir=mir,r0=2.0,flowers=((196,1862,31,.4),))
    spray(curve((150,1985),(230,1950),(310,1968),(410,1935)),'bot',8,36,40,15+sd,mir=mir,r0=1.8)
h=cv2.GaussianBlur(hm,(0,0),1.25)*.72+cv2.GaussianBlur(hm,(0,0),3.2)*.28   # paper softens the die
# deboss moat: paper dips slightly around the relief
h-=cv2.GaussianBlur((hm>.4).astype(np.float32),(0,0),9)*1.6
# cotton paper relief
n1=cv2.GaussianBlur(R.normal(0,1,h.shape).astype(np.float32),(0,0),1.5); n2=cv2.GaussianBlur(R.normal(0,1,h.shape).astype(np.float32),(0,0),6.5,sigmaY=3.5)
h+=n1/n1.std()*.075+n2/n2.std()*.16
gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*1.; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*1.
l=np.array([-.52,-.62,.95]); l/=np.linalg.norm(l)
nz=1/np.sqrt(1+gx*gx+gy*gy); lam=(-gx*l[0]-gy*l[1]+l[2])*nz/l[2]-1
sh=np.where(lam>0,.135*np.tanh(lam*2.3),.40*np.tanh(lam*1.05))
# soft cast shadow, lower right, + occlusion
b=cv2.GaussianBlur(hm,(0,0),5); cast=np.clip(cv2.warpAffine(b,np.float32([[1,0,7],[0,1,9]]),(W*S,H*S))-hm*1.0,0,6)/6
sh-=cv2.GaussianBlur(cast,(0,0),3)*.15
sh=cv2.resize(sh,(W,H),interpolation=cv2.INTER_AREA)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); k=np.minimum(X,W-1-X)
g1=(Y-APT/540*k)/math.hypot(1,APT/540); g2=(Y-(H-(H-APB)/540*k))/math.hypot(1,(H-APB)/540)
A1=np.clip(.5-g1,0,1); A2=np.clip(g2+.5,0,1)
tone=np.ones((H,W),np.float32)*1.0
tone+=.030*(1-(X/W*.45+Y/H*.75))
tone+=.012*A1
# flap edge: bright paper thickness just inside, tiny core line
tone+=A1*(.040*np.exp(-((g1+1.8)/1.5)**2)-.030*np.exp(np.minimum(g1,0)/26))
# bottom flap lies on the sides: lit left edge, shaded right edge
rgt=X>W/2
edge=.045*np.exp(-((g2-1.8)/1.3)**2)*A2
tone+=edge
tone-=(1-A2)*(np.where(rgt,.105,.075)*np.exp(np.minimum(g2,0)/np.where(rgt,9,7))+.035*np.exp(np.minimum(g2,0)/34))
big=cv2.GaussianBlur(R.normal(0,1,(H//4,W//4)).astype(np.float32),(0,0),22); big=cv2.resize(big/big.std(),(W,H))
tone+=big*.006
lum=tone+sh
base=np.array([229,221,209],np.float32); hi=np.array([253,249,242],np.float32); lo=np.array([150,128,106],np.float32)
d=(lum-1)[...,None]
img=np.where(d>0,base+(hi-base)*np.clip(d/.15,0,1),base+(lo-base)*np.clip(-d/.42,0,1))
img+=R.normal(0,1.0,(H,W,1))
img=np.clip(img,0,255).astype(np.uint8)
cv2.imwrite('new.png',img[...,::-1])
# soft shadow the closed flap throws on the envelope (own layer: fades when it opens)
m=(g1<0).astype(np.float32); a=np.clip(.42*cv2.warpAffine(cv2.GaussianBlur(m,(0,0),5),np.float32([[1,0,2],[0,1,5]]),(W,H))+.30*cv2.warpAffine(cv2.GaussianBlur(m,(0,0),20),np.float32([[1,0,4],[0,1,14]]),(W,H)),0,1)
sh4=np.dstack([np.full((H,W),v,np.uint8) for v in(84,60,42)]+[(a*255).astype(np.uint8)])
from PIL import Image
Image.fromarray(sh4,'RGBA').resize((540,1020),Image.LANCZOS).save('flap-shadow.webp',quality=80,method=6)
im=Image.open('new.png'); im.save('envelope.jpg',quality=88,progressive=True)
full=Image.alpha_composite(im.convert('RGBA'),Image.open('flap-shadow.webp').resize((W,H))).convert('RGB')
full.paste(im,(0,0),Image.fromarray((A1*255).astype(np.uint8)))
o=Image.new('RGB',(1500,1000)); o.paste(full.resize((529,1000),Image.LANCZOS),(0,0)); o.paste(full.crop((0,640,940,1640)),(545,0)); o.save('cmp2.jpg',quality=90)
