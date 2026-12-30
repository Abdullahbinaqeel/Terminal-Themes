# Rose, jasmine and lily backgrounds: flat botanical drawings, one colour on pure black, no glow.
# Rose: a climbing vine. Jasmine: hanging garlands. Lily: a moonlit pond with reflections.
# Usage: python garden.py rose|jasmine|lily out.png
import sys, numpy as np
from PIL import Image, ImageDraw
kind=sys.argv[1]; W,H,k=1700,1700,3; rng=np.random.default_rng(7)
COL=np.array({'rose':(255,77,125),'jasmine':(244,238,220),'lily':(188,160,255)}[kind])/255
im=Image.new('RGB',(W*k,H*k),(0,0,0)); d=ImageDraw.Draw(im); R_=np.radians
LIFT={'rose':1.42,'jasmine':1.06,'lily':1.25}[kind]
tone=lambda v:tuple(min(255,int(round(v*c*LIFT))) for c in COL)
def path(p,c,w): d.line([(float(x*k),float(y*k)) for x,y in p],fill=c,width=max(1,int(w*k)),joint='curve')
def poly(p,fill,line=None,w=1.5):
    q=[(float(x*k),float(y*k)) for x,y in p]; d.polygon(q,fill=fill)
    if line: d.line(q+[q[0],q[1]],fill=line,width=int(w*k),joint='curve')
def disc(x,y,r,fill): d.ellipse([(x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k],fill=fill)
def place(cx,cy,tilt,turn):
    ct,st=np.cos(turn),np.sin(turn)
    def put(p):
        x,y=p[:,0]*ct+p[:,1]*st,(-p[:,0]*st+p[:,1]*ct)*tilt; return np.stack([cx+x*ct-y*st,cy+x*st+y*ct],1)
    return put
def petal(put,r0,r1,wide,ang,bend,f,l,veins=3,peak=.8,w=1.5,rnd=.78,rib=0,spots=0):
    t=np.linspace(0,1,60); half=wide*np.clip(np.sin(np.pi*t**peak),0,1)**rnd; half[0]=wide*.18; x=r0+(r1-r0)*t; mid=bend*t**2.2
    c,s=np.cos(ang),np.sin(ang); out=lambda X,Y:put(np.stack([X*c-Y*s,X*s+Y*c],1))
    poly(np.concatenate([out(x,mid+half),out(x[::-1],(mid-half)[::-1])]),tone(f),tone(l),w)
    if rib: poly(np.concatenate([out(x[2:-3],(mid+half*rib)[2:-3]),out(x[2:-3][::-1],(mid-half*rib)[2:-3][::-1])]),tone(f*1.75))
    for i in range(veins):
        o=(i-(veins-1)/2)/max(1,veins)*1.25; e=slice(4,int(54-12*abs(o))); path(out(x[e],(mid+half*o)[e]),tone(l*.5),w*.62)
    for _ in range(spots):
        u=rng.integers(9,31); o=rng.uniform(-.62,.62); q=out(x[u:u+1],(mid+half*o)[u:u+1])[0]; disc(q[0],q[1],rng.uniform(1.6,3.4),tone(l*.95))
def curve(p0,p1,p2,n=60):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**2*np.array(p0)+2*t*(1-t)*np.array(p1)+t*t*np.array(p2)
def stem(p0,p1,p2,w,b=1.0,thorns=0):
    c=curve(p0,p1,p2); g=np.gradient(c,axis=0); n=np.stack([-g[:,1],g[:,0]],1)/np.linalg.norm(g,axis=1)[:,None]; ww=(w*(1-.25*np.linspace(0,1,len(c))))[:,None]
    for i in range(thorns):
        j=int(8+i*44/max(1,thorns)); s=1 if i%2 else -1; u=g[j]/np.linalg.norm(g[j]); q=c[j]+s*n[j]*w*.8
        poly(np.array([q-u*w*.7,q+s*n[j]*w*1.5+u*w*.5,q+u*w*.7]),tone(30*b),tone(100*b),1.2)
    poly(np.concatenate([c+n*ww,(c-n*ww)[::-1]]),tone(26*b),tone(94*b),1.3); path((c+n*ww*.25)[2:-2],tone(52*b),1); return c
def leaf(x,y,L,ang,wide=.3,b=1.0,bend=.12,teeth=0,par=False,peak=.62):
    t=np.linspace(0,1,140); half=L*wide*np.clip(np.sin(np.pi*t**peak),0,1)**.9; mid=L*bend*t**2; c,s=np.cos(ang),np.sin(ang)
    if teeth: half=half*(1+.11*((t*teeth)%1-.5))
    out=lambda X,Y:np.stack([x+X*c-Y*s,y+X*s+Y*c],1)
    poly(np.concatenate([out(L*t,mid+half),out(L*t[::-1],(mid-half)[::-1])]),tone(23*b),tone(94*b),1.4); path(out(L*t,mid)[:-2],tone(80*b),1.4)
    if par:
        for o in (-.6,-.3,.3,.6): path(out(L*t,mid+half*o)[8:-12],tone(46*b),1)
    else:
        for q in np.linspace(.1,.8,8):
            i=int(q*139); j=min(137,i+20); m=(i+j)//2
            for sg in (1,-1): path(np.concatenate([out(L*t[[a]],(mid+sg*half*z)[[a]]) for a,z in ((i,0),(m,.5),(j,.86))]),tone(48*b),1)

def rose(cx,cy,R,tilt=.9,turn=.4,b=1.0,n=23,start=0.):
    put=place(cx,cy,tilt,turn); w=max(1.,1.7*(R/430)**.5)
    for i in range(n):                                        # broad round petals, from the outside in, each turned by the golden angle
        u=i/(n-1); r=R*(1-u)**.86*.93+R*.085; a=start+i*2.399963+rng.normal(0,.07); s=R_(84-10*u); q=np.linspace(-1,1,90)
        prof=(1-np.abs(q)**2.7)**(1/2.7)*(1+.035*np.exp(-(q/.12)**2)+.018*np.sin(q*9+i))
        ex=lambda m,z=1.0:put(np.stack([r*m*prof*np.cos(a+q*s*z),r*m*prof*np.sin(a+q*s*z)],1))
        f=(20+38*u+(5 if i%2 else 0))*b; l=(122+92*u)*b
        poly(ex(1),tone(f),tone(l),w)
        e=slice(9,-9); outer,inner=ex(1)[e],ex(.915-.05*np.sin(i*1.7),.97)[e]   # rolled rim
        poly(np.concatenate([outer,inner[::-1]]),tone(f*1.75),tone(l*.62),w*.6)
        if r>R*.35:
            for z in (-.45,-.15,.15,.45): p0=put(np.array([[r*m*np.cos(a+z*s*(.6+.4*m)),r*m*np.sin(a+z*s*(.6+.4*m))] for m in np.linspace(.55,.84,12)])); path(p0,tone(l*.36),w*.55)
    t=np.linspace(.6,4.6*np.pi,150); rr=R*.092*t/t[-1]; path(put(np.stack([rr*np.cos(t+a),rr*np.sin(t+a)],1)),tone(225*b),w)
def rosebud(x,y,R,ang,b=1.0):
    c,s=np.cos(ang),np.sin(ang); put=lambda p:np.stack([x+p[:,0]*c-p[:,1]*s,y+p[:,0]*s+p[:,1]*c],1)
    for o,l,wd,f in ((-.30,1.1,.36,34),(.30,1.12,.36,40),(0,1.3,.34,54)): petal(put,0,R*l,R*wd,o,-o*R*.7,f*b,165*b,2,.72,1.5,.7)
    p=np.linspace(0,1,40); path(put(np.stack([R*(.5+.72*p),R*.2*np.sin(p*4.2)],1)),tone(150*b),1.4)
    for o in (-1.0,1.0,-.5,.5,0): petal(put,-R*.1,R*(.72 if abs(o)<.6 else .6),R*.1,o,o*R*.22,24*b,102*b,1,.6,1.2)
def spray(x,y,L,ang,b=1.0):
    e=np.array([x+L*1.15*np.cos(ang),y+L*1.15*np.sin(ang)]); path(np.array([[x,y],e]),tone(84*b),3)
    for f,o in ((.45,1.0),(.5,-1.0),(1.,0)): leaf(x+(e[0]-x)*f,y+(e[1]-y)*f,L*(1 if o==0 else .82),ang+o,.31,b,.06,15)

def jasmine(cx,cy,R,tilt=.9,turn=.4,b=1.0,n=6,start=0.):
    put=place(cx,cy,tilt,turn); w=max(1.1,1.7*(R/260)**.5)
    for i in list(range(0,n,2))+list(range(1,n,2)):
        a=start+2*np.pi*i/n+rng.normal(0,.05); petal(put,R*.06,R*rng.uniform(.95,1.05),R*.225,a,R*.13,(30+10*(i%2))*b,190*b,3,.92,w,.66)
    q=np.linspace(0,2*np.pi,60); ring=lambda r:put(np.stack([r*np.cos(q),r*np.sin(q)],1)); poly(ring(R*.105),tone(20*b),tone(200*b),w); poly(ring(R*.05),tone(150*b))
def jbud(x,y,L,ang,b=1.0):
    c,s=np.cos(ang),np.sin(ang); put=lambda p:np.stack([x+p[:,0]*c-p[:,1]*s,y+p[:,0]*s+p[:,1]*c],1)
    poly(put(np.array([[0,-L*.035],[L*.55,-L*.05],[L*.55,L*.05],[0,L*.035]])),tone(30*b),tone(120*b),1.2)
    petal(put,L*.45,L*1.1,L*.125,0,0,46*b,190*b,2,.8,1.5,.75)
    for o in (-.5,.5,0): petal(put,-L*.03,L*.2,L*.03,o,0,24*b,110*b,0,.7,1.1)
def vine(p0,p1,p2,w,b,pairs,L):
    c=stem(p0,p1,p2,w,b); g=np.gradient(c,axis=0)
    for j in np.linspace(5,56,pairs).astype(int):
        a=np.arctan2(g[j][1],g[j][0])
        for sg in (1,-1): leaf(c[j][0],c[j][1],L*rng.uniform(.85,1.1),a+sg*rng.uniform(.75,1.0),.24,b,-.08*sg)
    return c

def lily(cx,cy,R,tilt=.86,turn=.5,b=1.0,start=0.):
    put=place(cx,cy,tilt,turn); w=max(1.1,1.8*(R/430)**.5)
    for lay,wd,f in ((0,.165,26),(1,.225,38)):                # three narrow petals behind, three broad in front
        for i in range(3):
            a=start+2*np.pi*(i/3+lay/6)+rng.normal(0,.05); petal(put,R*.03,R*rng.uniform(.96,1.06),R*wd,a,R*rng.choice((-1,1))*rng.uniform(.1,.2),f*b,190*b,6,.84,w,.86,.11,int(26*(R/430)) if lay else int(12*R/430))
    q=np.linspace(0,2*np.pi,60); poly(put(np.stack([R*.06*np.cos(q),R*.06*np.sin(q)],1)),tone(16*b),tone(130*b),w)
    for i in range(6):                                         # stamens
        a=start+.3+i*np.pi/3+rng.normal(0,.08); L=R*rng.uniform(.4,.5); t=np.linspace(0,1,30); X,Y=L*t,L*.24*t**2
        p=put(np.stack([X*np.cos(a)-Y*np.sin(a),X*np.sin(a)+Y*np.cos(a)],1)); path(p,tone(205*b),w*1.5)
        u=p[-1]-p[-5]; u=u/np.linalg.norm(u); n=np.array([-u[1],u[0]]); z=np.linspace(0,2*np.pi,40)[:,None]; poly(p[-1]+n*R*.05*np.cos(z)+u*R*.017*np.sin(z),tone(120*b),tone(235*b),w)
    t=np.linspace(0,1,30); a=start+1.35; p=put(np.stack([R*.56*t*np.cos(a+.2*t),R*.56*t*np.sin(a+.2*t)],1)); path(p,tone(190*b),w*2.2); disc(*p[-1],R*.022,tone(225*b))
def lbud(x,y,L,ang,b=1.0):
    c,s=np.cos(ang),np.sin(ang); put=lambda p:np.stack([x+p[:,0]*c-p[:,1]*s,y+p[:,0]*s+p[:,1]*c],1)
    for o,wd,f in ((-.09,.13,28),(.09,.13,32),(0,.12,42)): petal(put,0,L,L*wd,o,-o*L*.7,f*b,175*b,1,.86,1.5,.7)
def loose(L0,wd,rnd,veins,peak=.8):
    for x,y,s,a in ((250,210,1.,25),(640,120,.8,-40),(930,420,.9,70),(180,620,.85,-15),(540,560,1.1,38),(850,760,.8,-62),(330,960,.95,12),(1090,640,.75,20),(620,1010,.85,-30),(120,1130,.7,60)):
        petal(lambda p:p+np.array([x,y]),0,L0*s,L0*s*wd,R_(a),L0*s*.16,36,112,veins,peak,1.3,rnd)


def bez(pts,n=60): return curve(*pts,n)
if kind=='rose':                                               # a thorny vine climbing the right-hand side
    ys=np.linspace(1760,-60,260); xs=1475+105*np.sin(ys/205)+34*np.sin(ys/83+1); c=np.stack([xs,ys],1)
    def vine_(c,w,b,every):
        g=np.gradient(c,axis=0); n=np.stack([-g[:,1],g[:,0]],1)/np.linalg.norm(g,axis=1)[:,None]
        for q,j in enumerate(range(6,len(c)-4,every)):
            s=1 if q%2 else -1; u=g[j]/np.linalg.norm(g[j]); p=c[j]+s*n[j]*w*.8; poly(np.array([p-u*w*.8,p+s*n[j]*w*1.7+u*w*.7,p+u*w*.8]),tone(30*b),tone(104*b),1.2)
        poly(np.concatenate([c+n*w,(c-n*w)[::-1]]),tone(27*b),tone(98*b),1.3); path(c+n*w*.3,tone(52*b),1)
    def curl(x,y,r,a,s,b=.8):
        t=np.linspace(0,1,90); q=a+s*t*8.2; rr=r*(1-t)**1.25; ce=np.array([x+r*np.cos(a+np.pi),y+r*np.sin(a+np.pi)]); p=np.stack([ce[0]+rr*np.cos(q),ce[1]+rr*np.sin(q)],1); path(p-p[0]+np.array([x,y]),tone(88*b),2)
    c2=np.stack([1590+62*np.sin(ys/150+2.2),ys],1); vine_(c2,4.5,.7,15); vine_(c,10,.85,11)
    at=lambda y:c[np.argmin(np.abs(ys-y))]
    for y,L,a,b in ((1640,120,198,.85),(1500,105,-22,.8),(1330,125,205,.85),(1130,110,-15,.8),(960,125,190,.85),(700,112,-28,.8),(560,120,200,.85),(330,105,-12,.8),(150,112,196,.85),(60,96,-40,.8)): p=at(y); spray(p[0],p[1],L,R_(a),b)
    for y,r,a,s in ((1420,46,3.0,1),(1030,54,2.7,-1),(620,42,3.3,1),(240,50,2.8,-1),(840,40,.2,1)): p=at(y); curl(p[0],p[1],r,a,s)
    for (x,y),(tx,ty),R in (((1330,1255),(0,1330),205),((1600,1545),(0,1600),165),((1585,985),(0,1050),150),((1340,770),(0,840),178),((1575,455),(0,520),160),((1385,215),(0,290),135)):
        p=at(ty); path(bez((tuple(p),((p[0]+x)/2,p[1]-20),(x,y))),tone(92*.85),9); path(bez((tuple(p),((p[0]+x)/2,p[1]-20),(x,y))),tone(30),6)
    for (x,y,R,ti,tu,st) in ((1330,1255,205,.9,.5,0.),(1600,1545,165,.84,-.4,1.),(1585,985,150,.8,.9,2.),(1340,770,178,.88,-.5,3.),(1575,455,160,.84,.4,4.),(1385,215,135,.86,-.2,5.)): rose(x,y,R,ti,tu,.68,18,st)
    for y,x1,y1,R,a in ((1450,1235,1480,72,170),(1100,1300,1040,64,-160),(620,1290,560,66,-150),(330,1235,390,56,165),(1230,1625,1220,58,-60)):
        p=at(y); path(bez((tuple(p),((p[0]+x1)/2,y1+20),(x1,y1))),tone(80),4); rosebud(x1,y1,R,R_(a),.72)
    pet=lambda x,y,L,a,b:petal(lambda p:p+np.array([x,y]),0,L,L*.42,R_(a),L*.16,36*b,112*b,3,.95,1.3,.6)
    for x,y,L,a in ((1090,430,58,30),(960,820,52,-35),(1130,1090,60,75),(820,1180,48,10),(1010,1400,56,-20),(640,1440,46,50)): pet(x,y,L,a,1)
    for i in range(34):                                        # fallen petals along the ground
        u=rng.uniform(0,1)**.75; pet(120+1500*u,1690-rng.uniform(0,16+62*u),rng.uniform(40,60),rng.uniform(-35,35)+(180 if rng.random()<.5 else 0),.9)
if kind=='jasmine':                                            # garlands hanging from the top, longer towards the right
    def swag(x0,x1,y,dip,b):
        t=np.linspace(0,1,50); p=np.stack([x0+(x1-x0)*t,y+dip*4*t*(1-t)],1); path(p,tone(70*b),2)
        for j in range(4,48,5): a=np.arctan2(*(p[j+1]-p[j-1])[::-1]); petal(lambda q,o=p[j]:q+o,-15,17,8.5,a+(.5 if j%2 else -.5),0,40*b,165*b,1,.8,1.3,.75)
        jasmine(*p[25],34,.92,rng.uniform(0,3),b,5,rng.uniform(0,2))
    xs=np.array([70,205,335,470,600,735,860,985,1105,1225,1340,1450,1555,1655]); ln=np.array([96,150,104,170,118,205,140,270,205,430,330,720,560,1090])
    for a,b_ in zip(xs[:-1],xs[1:]): swag(a,b_,26,34,.34+.24*a/1700)
    for i,(x,L) in enumerate(zip(xs,ln)):
        b=.34+.32*(i/13)**1.5; sway=lambda y:x+7*np.sin(y/170+i); Y=np.linspace(-10,L,80); path(np.stack([sway(Y),Y],1),tone(74*b),1.7); y=58.
        k_=(i*2+i//3)%5
        while y<L-44:
            if k_%6==5: jasmine(sway(y+16),y+16,41+6*(i%3),.94,rng.uniform(0,3),b*1.06,5+(i+k_)%2,rng.uniform(0,2)); y+=66
            else:                                             # a pair of closed buds
                for sg in (1,-1): petal(lambda q,o=np.array([sway(y),y]):q+o,0,31,8,R_(90)-sg*.52,0,(44+6*sg)*b,176*b,1,.86,1.3,.78)
                y+=25
            k_+=1
        e=(sway(L),L); R=34+58*(i/13)**1.2                             # the flower that ends each string
        for o in (-.5,0,.5): jbud(e[0],e[1]+R*.35,R*1.25,R_(90)+o,b)
        jasmine(*e,R,.95,rng.uniform(0,3),b*1.12,6,rng.uniform(0,2))
    for x,y,R,b in ((1180,1290,40,.5),(930,1080,34,.45),(1420,1430,46,.55),(720,1390,32,.42),(1080,1580,44,.5),(1600,1590,40,.5),(400,1240,28,.38)): jasmine(x,y,R,rng.uniform(.55,.9),rng.uniform(0,3),b,5,rng.uniform(0,2))
if kind=='lily':                                               # lilies at the edge of still water under the moon
    WL=1236; mx,my,mr=1130,905,262
    disc(mx,my,mr,tone(74)); disc(mx,my,mr-1.8,tone(15))
    for x,y,r in ((-90,-70,46),(60,-120,28),(95,60,60),(-60,95,34),(-150,40,22),(20,-10,16)): disc(mx+x,my+y,r,tone(36)); disc(mx+x,my+y,r-1.3,tone(10))
    st=lambda *a:stem(*a)
    for x,y,L,a,z in ((1130,1240,330,-128,.16),(1165,1240,300,-58,-.16),(890,1240,250,-118,.14),(915,1240,235,-66,-.14),(1410,1240,280,-122,.15),(1440,1240,265,-55,-.15),(1090,1240,215,-150,.2),(1200,1240,205,-32,-.2),(1490,1240,185,-30,-.2),(850,1240,170,-152,.2),(1590,1240,230,-100,.1),(1620,1240,200,-70,-.12),(660,1240,130,-105,.1),(690,1240,150,-80,-.1)): leaf(x,y,L,R_(a),.075,.9,z,0,True)
    st((1150,1240),(1175,1080),(1140,880),9,.95); st((900,1240),(885,1140),(905,1030),6.5,.95); st((1425,1240),(1450,1130),(1415,1000),7.5,.95)
    st((1160,1130),(1240,1060),(1280,900),5,.95); lbud(1280,900,150,R_(-80),.8); st((895,1150),(830,1090),(800,985),4.5,.95); lbud(800,985,112,R_(-100),.8); st((1435,1130),(1520,1080),(1560,960),4.5,.95); lbud(1560,960,128,R_(-74),.8)
    lily(905,1010,138,.82,.4,.74,.6); lily(1415,975,162,.84,-.5,.72,.15); lily(1140,845,212,.88,.3,.76,.35)
if kind!='lily': im=im.resize((W,H),Image.LANCZOS)
else:                                                          # place the shore, then mirror it in calm water
    Z,SHORE,SQ=.8,1312,.8; small=im.resize((int(W*Z),int(H*Z)),Image.LANCZOS); up=Image.new('RGB',(W,H)); up.paste(small,(350,SHORE-int(WL*Z)))
    U=np.asarray(up).astype(float); A=U.copy(); A[SHORE:]=0
    e=np.arange(H-SHORE)[:,None].astype(float); x=np.arange(W)[None,:].astype(float)
    ph=2*np.pi*np.log1p(e*.0062)/.0062/15                       # waves get longer towards the viewer
    dx=(.5+e*.017)*np.sin(ph+x*.010+1.2*np.sin(x*.0043)); dy=(.3+e*.006)*np.sin(ph*.5+x*.017)
    sy=np.clip(SHORE-1-(e+dy)/SQ,0,H-2); sx=np.clip(x+dx,0,W-2); y0,x0=sy.astype(int),sx.astype(int); fy,fx=(sy-y0)[...,None],(sx-x0)[...,None]
    M=(U[y0,x0]*(1-fx)+U[y0,x0+1]*fx)*(1-fy)+(U[y0+1,x0]*(1-fx)+U[y0+1,x0+1]*fx)*fy
    A[SHORE:]=M*(.82-.46*e/(H-SHORE))[...,None]
    q=3; im=Image.fromarray(A.clip(0,255).astype(np.uint8)).resize((W*q,H*q),Image.BICUBIC); d=ImageDraw.Draw(im)
    def lens(x,y,L,h,c): t=np.linspace(0,2*np.pi,50); d.polygon([(float((x+L*np.cos(a))*q),float((y+h*np.sin(a)*abs(np.sin(a)))*q)) for a in t],fill=c)
    def arc(x,y,rx,v,a0=8,a1=172,w=1.4): t=np.radians(np.linspace(a0,a1,70)); d.line([(float((x+rx*np.cos(a))*q),float((y+rx*.115*np.sin(a))*q)) for a in t],fill=tone(v),width=int(w*q),joint='curve')
    for _ in range(30):                                         # still, dark slivers where the surface tilts away
        z=rng.uniform(0,1)**.8; y=SHORE+22+z*(H-SHORE-24); lens(rng.uniform(820,1700),y,rng.uniform(26,60)*(1+1.5*z),1.0+2.0*z,(0,0,0))
    d.line([(0,SHORE*q),(W*q,SHORE*q)],fill=tone(44),width=int(1.5*q))
    for bx,k0 in ((1270,1.),(1068,.8),(1494,.85),(890,.42),(1634,.55)):   # rings where the stems meet the water
        for r,v in ((62,96),(112,66),(172,42),(240,26)): arc(bx,SHORE+3,r*k0,v)
    for x0_,y0_,r,v in ((300,1440,120,24),(300,1440,70,36),(620,1590,150,22),(620,1590,92,32),(620,1590,44,44)): arc(x0_,y0_,r,v,-172,172,1.3)
    for px,py,L,a in ((300,1437,46,-8),(620,1587,54,10),(1010,1650,44,-14)):   # petals afloat
        petal(lambda p,o=np.array([px-L/2,py]):(p*np.array([1,.55])+o)*q/k,0,L,L*.2,R_(a),L*.12,46,150,2,.84,1.4,.8)
    for _ in range(64):
        x_,y_=rng.uniform(20,1690),rng.uniform(20,1150)
        if np.hypot(x_-1254,y_-1045)>250: d.ellipse([(x_-1.5)*q,(y_-1.5)*q,(x_+1.5)*q,(y_+1.5)*q],fill=tone(rng.uniform(34,80)))
    im=im.resize((W,H),Image.LANCZOS)
im.save(sys.argv[2]); a=np.asarray(im); print(kind,'pure black %.0f%%, brightest %d'%(100*(a.sum(-1)==0).mean(),a.max()))
