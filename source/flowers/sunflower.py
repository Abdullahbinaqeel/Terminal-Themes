# Sunflower background: flat botanical drawing, one colour on pure black, no glow. Usage: python sunflower.py out.png
# For "uniformToFill" + "bottomRight": wide windows show the lower part, tall ones show everything.
import sys, numpy as np
from PIL import Image, ImageDraw
W,H,k=1700,1700,3; rng=np.random.default_rng(5)
im=Image.new('RGB',(W*k,H*k),(0,0,0)); d=ImageDraw.Draw(im)
GOLD=np.array((255,184,28))/255; tone=lambda v:tuple(int(round(v*c)) for c in GOLD)
def poly(p,fill,line=None,w=1.5):
    q=[(float(x*k),float(y*k)) for x,y in p]; d.polygon(q,fill=fill)
    if line: d.line(q+[q[0],q[1]],fill=line,width=int(w*k),joint='curve')
def path(p,c,w): d.line([(float(x*k),float(y*k)) for x,y in p],fill=c,width=max(1,int(w*k)),joint='curve')
def petal(put,r0,r1,wide,ang,bend,fill,line,veins=3,peak=.8,w=1.5):
    t=np.linspace(0,1,46); half=wide*np.clip(np.sin(np.pi*t**peak),0,1)**.78; half[0]=wide*.2; x=r0+(r1-r0)*t; mid=bend*t**2.4
    c,s=np.cos(ang),np.sin(ang); out=lambda X,Y:put(np.stack([X*c-Y*s,X*s+Y*c],1))
    poly(np.concatenate([out(x,mid+half),out(x[::-1],(mid-half)[::-1])]),fill,line,w)
    for i in range(veins):
        o=(i-(veins-1)/2)/max(1,veins)*1.15; e=slice(3,int(40-9*abs(o))); path(out(x[e],(mid+half*o)[e]),tuple(int(v*.62) for v in line),w*.62)
def flower(cx,cy,R,tilt=.9,turn=.5,b=1.0,n=26):
    ct,st=np.cos(turn),np.sin(turn)
    def put(p):
        x,y=p[:,0]*ct+p[:,1]*st,(-p[:,0]*st+p[:,1]*ct)*tilt; return np.stack([cx+x*ct-y*st,cy+x*st+y*ct],1)
    rd=R*.41; w=max(.8,1.6*(R/430)**.5)
    for off,ln,wd,f,l in ((.5,1.0,.098,24,128),(0.,.94,.094,38,168),(.3,.80,.082,56,212)):
        for i in rng.permutation(n):
            a=2*np.pi*(i+off)/n+rng.normal(0,.035); q=rng.uniform(.93,1.05)
            petal(put,rd*.8,R*ln*q,R*wd*rng.uniform(.9,1.08),a,R*rng.normal(0,.075),tone((f+rng.uniform(-6,6))*b),tone(l*b),w=w)
    th=np.linspace(0,2*np.pi,160); ring=lambda r:put(np.stack([r*np.cos(th),r*np.sin(th)],1))
    poly(ring(rd),tone(17*b),tone(120*b),w)
    N=int(620*(R/430)**.9)
    for i in range(N,0,-1):                                   # seeds: golden angle, as in a real sunflower
        u=np.sqrt(i/N); a=i*2.399963; p=put(np.array([[rd*.965*u*np.cos(a),rd*.965*u*np.sin(a)]]))[0]
        s=(.45+.55*u)*rd/np.sqrt(N)*(.72 if u>.42 else .62); v=(142 if u>.74 else 70 if u>.42 else 112)*b
        d.ellipse([(p[0]-s)*k,(p[1]-s*tilt)*k,(p[0]+s)*k,(p[1]+s*tilt)*k],fill=tone(v))
def curve(p0,p1,p2,n=60):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**2*np.array(p0)+2*t*(1-t)*np.array(p1)+t*t*np.array(p2)
def stem(p0,p1,p2,w,b=1.0):
    c=curve(p0,p1,p2); g=np.gradient(c,axis=0); nrm=np.stack([-g[:,1],g[:,0]],1)/np.linalg.norm(g,axis=1)[:,None]
    ww=(w*(1-.25*np.linspace(0,1,len(c))))[:,None]
    poly(np.concatenate([c+nrm*ww,(c-nrm*ww)[::-1]]),tone(26*b),tone(92*b),1.3); path((c+nrm*ww*.25)[2:-2],tone(52*b),1)
def leaf(x,y,L,ang,wide=.36,b=1.0,bend=.12):
    t=np.linspace(0,1,60); half=L*wide*np.sin(np.pi*t**.58)*(1-.25*t); mid=L*bend*t**2; c,s=np.cos(ang),np.sin(ang)
    out=lambda X,Y:np.stack([x+X*c-Y*s,y+X*s+Y*c],1)
    poly(np.concatenate([out(L*t,mid+half),out(L*t[::-1],(mid-half)[::-1])]),tone(24*b),tone(92*b),1.4); path(out(L*t,mid)[:-1],tone(80*b),1.4)
    for q in np.linspace(.1,.78,8):
        i=int(q*59); j=min(59,i+9)
        for sg in (1,-1): path(np.concatenate([out(L*t[i:i+1],mid[i:i+1]),out(L*t[(i+j)//2:(i+j)//2+1],(mid+sg*half*.5)[(i+j)//2:(i+j)//2+1]),out(L*t[j:j+1],(mid+sg*half*.86)[j:j+1])]),tone(50*b),1)
def bud(x,y,R,ang,b=1.0):
    put=lambda p:p+np.array([x,y])
    for o in (-.62,.62,-.34,.34,0): petal(put,0,R*(1.25-.3*abs(o)),R*.24,ang+o,0,tone(60*b),tone(150*b),2,w=1.3)
    for o in (-.95,.95,-.5,.5,0): petal(put,-R*.12,R*.74,R*.2,ang+o,0,tone(26*b),tone(96*b),1,w=1.3)
# --- composition ---
stem((1130,1760),(1180,1600),(1310,1370),17,.8); leaf(1165,1655,290,np.radians(196),.34,.85)
stem((470,1760),(430,1600),(395,1440),10); leaf(452,1650,190,np.radians(-22),.36); leaf(446,1622,165,np.radians(200),.36)
stem((720,1760),(735,1560),(690,1395),7); leaf(728,1600,120,np.radians(-150),.34)
bud(690,1395,74,np.radians(-103),.75); flower(385,1400,190,.86,.3,.68,21); flower(1335,1330,455,.92,.6,.74)
# a spray hanging in from the upper right, seen in tall windows
stem((1760,60),(1560,110),(1425,300),9,.9); leaf(1600,118,170,np.radians(118),.36,.9); leaf(1650,92,150,np.radians(-155),.36,.9)
flower(1400,345,175,.84,-.6,.68,21); stem((1760,300),(1690,400),(1625,520),5,.85); bud(1622,522,62,np.radians(118),.72)
# loose petals drifting down
for x,y,L,a in ((250,210,74,25),(640,120,58,-40),(930,420,66,70),(180,620,60,-15),(540,560,80,38),(850,760,58,-62),(330,960,70,12),(1090,640,52,20),(620,1010,62,-30),(120,1130,50,60)):
    petal(lambda p:p+np.array([x,y]),0,L,L*.2,np.radians(a),L*.16,tone(38),tone(108),2,w=1.2)
im=im.resize((W,H),Image.LANCZOS); im.save(sys.argv[1]); a=np.asarray(im); print('pure black %.0f%%, brightest %d'%(100*(a.sum(-1)==0).mean(),a.max()))
