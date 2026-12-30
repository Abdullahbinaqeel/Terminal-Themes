# New pitch-black themes: koi, moth, tourbillon, jaali, medusa, deco.
import math,random
import numpy as np
from ink import *

def koi():
    o=[]; Xc,Y=1380,1420
    for q,t in [(560,22),(596,16),(640,12),(700,9)]: o.append(C(Xc,Y,q,None,t+10,1.3))
    def fish(a0,seed,big=1.):
        r=random.Random(seed); Rm=292; g=[]; U=[0,.03,.09,.2,.34,.55,.78,.93,1]; Wd=np.array([.12,.42,.7,.94,1,.84,.5,.25,.2])*92*big
        wd=lambda u:np.interp(u,U,Wd); ang=lambda u:math.radians(a0-140*u*big); rad=lambda u:Rm+24*math.sin(u*2*math.pi+.4)
        c=lambda u:np.array([Xc+rad(u)*math.cos(ang(u)),Y+rad(u)*math.sin(ang(u))])
        def fr(u): d=c(u+.004)-c(u-.004); d/=np.hypot(*d); return d,np.array([-d[1],d[0]])   # towards the tail, and across
        pos=lambda u,v:c(u)+fr(u)[1]*v*wd(u)
        def fan(u,v,ln,spread,back,n,sh=.8,f=14):   # a fin: rays that open like a fan
            p=pos(u,v); d,nn=fr(u); base=math.degrees(math.atan2(*(d*math.cos(math.radians(back))+nn*np.sign(v)*math.sin(math.radians(back)))[::-1])); s=np.sign(v); tips=[]; rays=''
            for i in range(n): k=i/(n-1); a=base+s*(k-.5)*-spread; q=ln*(sh+(1-sh)*math.sin(math.pi*(k*.7+.3)))*(1-.35*(1-k)); m=pol(*p,q*.55,a+s*7); e=pol(*p,q,a); tips.append(e); rays+=Q([p,m,e],52,1.1,n=8)
            return O([p]+[pol(*p,ln*.3,base+s*spread*.42)]+tips+[pol(*p,ln*.3,base-s*spread*.42)],f,104,1.5,n=8)+rays
        # tail with two long lobes
        d,nn=fr(1); p=c(1); b=math.degrees(math.atan2(d[1],d[0])); rays=''; tips=[]
        for i in range(25): k=i/24*2-1; q=(100+120*abs(k)**.8)*big; a=b+k*36; m=pol(*p,q*.5,b+k*24); e=pol(*p,q+6*math.sin(i*2.1),a+4*math.sin(k*3)); tips.append(e); rays+=Q([p,m,e],54 if i%2 else 34,1.1,n=8)
        tail=(O([pos(.955,-.8),pol(*p,60*big,b-26)]+tips+[pol(*p,60*big,b+26),pos(.955,.8)],14,120,1.6,n=8)+rays)
        for s in (-1,1): g+=[fan(.27,s*.93,165*big,64,54,13),fan(.62,s*.86,86*big,56,42,9)]
        u=np.linspace(0,1,70); body=np.vstack([[pos(t,1) for t in u],[pos(t,-1) for t in u[::-1]]]); dp=dpath(body,True); g.append(P(dp,18,150,2.1)); s=''
        for u0,v0,a,b_ in ([(.3,.25,.1,.62),(.52,-.3,.09,.6),(.74,.1,.09,.8),(.09,0,.05,.6)] if seed==1 else [(.24,-.2,.08,.7),(.44,.35,.08,.6),(.62,-.1,.07,.8),(.86,0,.07,1)]): s+=O([pos(u0+a*math.cos(t)*(1+.18*math.sin(3*t+seed)),v0+b_*math.sin(t)*(1+.15*math.cos(2*t))) for t in np.linspace(0,2*math.pi,14)[:-1]],52,92,1.3)
        n=34
        for i in range(n):
            u1=.2+i*.78/n; du=.78/n*1.25
            for j in range(-6,7):
                v=(j+(.5 if i%2 else 0))/5.6
                if abs(v)>1.05: continue
                a,m,e=pos(u1,v-.09),pos(u1+du*1.5,v),pos(u1,v+.09); s+=P(f'M{a[0]:.1f},{a[1]:.1f} Q{m[0]:.1f},{m[1]:.1f} {e[0]:.1f},{e[1]:.1f}',None,88-50*abs(v)*.6,1.1)
        g+=[clip(f'kb{seed}',dp,s),tail]
        g.append(O([pos(.33,-.03),pos(.4,-.2),pos(.5,-.24),pos(.6,-.13),pos(.66,.0),pos(.55,.03),pos(.43,.03)],24,130,1.5)+''.join(V([pos(.36+i*.025,0),pos(.4+i*.026,-.19+.012*i)],70,1.1) for i in range(10)))
        for s_ in (-1,1):
            g.append(Q([pos(.175,s_*.05),pos(.2,s_*.42),pos(.17,s_*.72),pos(.12,s_*.9)],110,1.5)+Q([pos(.155,s_*.1),pos(.175,s_*.42),pos(.15,s_*.68)],56,1.1)); e=pos(.068,s_*.66); g.append(C(*e,8.5*big,8,190,1.6)+C(*e,3.6*big,200)); e=pos(.022,s_*.36); g.append(C(*e,2.4,120))
            h=pos(.006,s_*.55); d0,n0=fr(0.01); q=h-d0*26+n0*s_*22; g.append(Q([h,h-d0*8+n0*s_*16,q],130,1.5)); g.append(Q([pos(.03,s_*.1),pos(.07,s_*.3),pos(.12,s_*.3)],50,1.1))
        return ''.join(g)
    o+=[fish(-62,1),fish(118,2)]
    def pad(x,y,q,a): p=[pol(x,y,q*(1+.02*math.sin(t*.13)),a+t) for t in range(14,347,6)]; return G([(x,y)]+p,11,104,1.7)+''.join(Q([(x,y),pol(x,y,q*.5,a+t+2),pol(x,y,q*.93,a+t)],48,1.1,n=6)+L(*pol(x,y,q*.62,a+t+1),*pol(x,y,q*.94,a+t+7),32,1) for t in range(24,346,16))+V([pol(x,y,q*.96,a+t) for t in range(18,343,6)],40,1)+C(x,y,5,40,120,1.2)
    o+=[pad(*a) for a in [(1822,1010,118,150),(1690,900,74,30),(780,1790,124,-40),(930,1868,70,100),(690,1640,60,200),(1868,1800,96,210)]]
    def lotus(x,y,k,a=0):
        g=''
        for n,ln,w,f,l,sh in [(10,100,.32,16,110,0),(8,76,.34,26,130,20),(6,50,.36,38,150,8)]:
            for i in range(n): t=i*360/n+sh; g+=gr(P(f'M8,0 C{ln*.3},{-ln*w} {ln*.8},{-ln*w*.8} {ln},0 C{ln*.8},{ln*w*.8} {ln*.3},{ln*w} 8,0Z',f,l,1.5)+''.join(P(f'M14,0 Q{ln*.5},{j*ln*w*.7:.1f} {ln*.88},{j*ln*w*.22:.1f}',None,l*.45,1) for j in (-1,0,1)),0,0,t)
        return gr(g+C(0,0,15,60,170,1.4)+''.join(C(*pol(0,0,8,i*60),1.8,150) for i in range(6)),x,y,a,k)
    o+=[lotus(1760,968,1.05,8),lotus(840,1822,.9,20)]
    for x,y,q in [(420,1500,40),(420,1500,74),(420,1500,112),(1120,860,30),(1120,860,58),(560,1120,22),(560,1120,44)]: o.append(E(x,y,q,q*.96,None,44-q*.2,1.2))
    return ''.join(o)

def moth():
    o=[stars(60,3,1100,200,(20,44))]; Xc,Y=1370,1250
    F=[(14,-58),(110,-196),(250,-304),(390,-356),(486,-350),(512,-318),(478,-250),(452,-170),(424,-90),(372,-14),(280,22),(170,30),(30,18)]
    H=[(18,6),(120,24),(240,24),(340,54),(384,116),(372,196),(318,268),(262,330),(240,400),(256,470),(300,540),(306,590),(270,612),(222,580),(188,500),(168,410),(140,322),(96,232),(48,140)]
    w=''
    hc=cr(H,14,True); d=dpath(hc,True); w+=P(d,11,150,2); root=np.array([20,20.]); g=''
    for i,(x,y) in enumerate([(330,60),(376,120),(362,200),(310,272),(252,344),(236,400),(196,470),(158,372),(116,268),(70,170)]): g+=Q([root,((x+20)*.5+10,(y+20)*.52-8),(x,y)],72,1.3)
    for k,t in ((.95,60),(.9,110),(.87,46)): g+=V((hc-[150,150])*k+[150,150],t,1.3)
    for a in range(0,len(hc),2): p=hc[a]; q=(p-[180,190])*.955+[180,190]; g+=L(*p,*q,56,1)
    for a in range(70): t=a/70; p=np.array([240+60*t*t-20*t,350+230*t]); g+=L(p[0]-16-14*(1-t),p[1]-6,p[0]+14,p[1]+4,26,1)
    g+=E(214,170,42,32,0,130,1.7,20)+E(214,170,32,23,34,90,1.2,20)+E(214,170,19,13,8,170,1.4,20)+E(209,166,6,4,190,None,0,20); w+=clip('mh',d,g)+P(d,None,150,2)
    fc=cr(F,14,True); d=dpath(fc,True); w+=P(d,16,160,2.1); root=np.array([22,-24.]); g=''
    for x,y in [(506,-318),(476,-250),(452,-170),(424,-92),(372,-16),(280,20),(170,28)]: g+=Q([root,(x*.46+16,y*.52-34),(x,y)],84,1.4)
    for x,y,x2,y2 in [(290,-190,440,-300),(270,-150,430,-210),(250,-104,410,-130),(220,-66,370,-60)]: g+=Q([(x*.55,y*.6-20),(x,y),(x2,y2)],46,1.1)
    for k,t in ((.96,56),(.9,120),(.875,56)): g+=V((fc-[180,-130])*k+[180,-130],t,1.3)
    for a in range(0,len(fc)): p=fc[a]; q=(p-[210,-140])*.95+[210,-140]; g+=L(*p,*q,54,1)
    g+=P('M14,-58 C90,-170 180,-262 290,-322 C390,-368 470,-362 512,-318 C440,-344 380,-330 300,-292 C190,-234 110,-150 30,-36Z',46,120,1.4)
    for i in range(46): t=i/45; p=np.array([18+480*t,-52-300*math.sin(t*1.5)**.8]); g+=L(*p,p[0]+5,p[1]+17,84,1)
    g+=E(262,-164,34,26,0,140,1.7,-30)+E(262,-164,25,18,40,96,1.2,-30)+E(262,-164,14,9,8,180,1.4,-30)+E(258,-168,5,3,200,None,0,-30); w+=clip('mf',d,g)+P(d,None,160,2.1)
    r=random.Random(2); fz=''.join(L(x,y,x+20+r.uniform(0,26),y-8+r.uniform(-8,16),r.uniform(50,96),1.1) for x,y in [(r.uniform(4,22),r.uniform(-62,20)) for _ in range(70)])
    c=cr([(8,-104),(40,-160),(96,-196),(150,-190)],16); n=nor(c); an=V(c,150,1.8)+''.join(L(*c[i],*(c[i]+n[i]*s*(24*math.sin(math.pi*min(1,i/len(c)*.9+.12)))+(c[min(len(c)-1,i+1)]-c[i])*2.4),100,1.1) for i in range(3,len(c)-1) for s in (-1,1))
    half=w+fz+an; o+=[gr(half,Xc,Y,0,1.02),f'<g transform="translate({Xc},{Y}) scale(-1.02,1.02)">{half.replace("mh","mh2").replace("mf","mf2")}</g>']
    b=E(0,-88,17,18,30,160,1.6)+C(-11,-94,6,90,190,1.3)+C(11,-94,6,90,190,1.3)+E(0,-30,30,48,24,150,1.7)
    for i in range(9): q=23-i*1.9; b+=E(0,24+i*19,q,14,20+i%2*10,130,1.4)+''.join(L(-q+4+j*(2*q-8)/7,20+i*19,-q+4+j*(2*q-8)/7,32+i*19,64,1) for j in range(8))
    for i in range(80): a=r.uniform(0,360); p=pol(0,-30,1,a); b+=L(p[0]*18,-30+(p[1]+30)*30,p[0]*34,-30+(p[1]+30)*50,r.uniform(70,120),1.1)
    o.append(gr(b,Xc,Y,0,1.02))
    # phases of the moon above, small night flowers below
    for i in range(2,7):
        x,y=pol(Xc,Y+260,760,-90+(i-4)*13); q=[13,17,22,28,36,28,22,17,13][i]; o.append(C(x,y,q,4,110,1.5))
        if i==4: o.append(C(x,y,q,60,170,1.7)+C(x-9,y-8,7,40,90,1)+C(x+10,y+9,5,40,90,1)+C(x+8,y-13,3.6,40,90,1))
        else: k=[1,.82,.35,-.35][min(i,8-i)]*q; s=1 if i<4 else 0; o.append(f'<path d="M{x:.1f},{y-q:.1f} A{q},{q} 0 0 {s} {x:.1f},{y+q:.1f} A{abs(k):.1f},{q} 0 0 {(1-s) if k>0 else s} {x:.1f},{y-q:.1f}Z" fill="t60" stroke="t130" stroke-width="1.3"/>')
    for x,y,h,a in [(700,1930,300,-6),(780,1930,220,5),(620,1930,200,-12),(1850,1930,260,6),(1760,1930,170,-5),(880,1930,130,8)]:
        e=pol(x,y,h,a-90); o.append(Q([(x,y),pol(x,y,h*.5,a*.3-90),e],92,1.8)); 
        for i in range(5): t=.18+i*.13; p=pol(x,y,h*t,a*t-90); o.append(leaf(*p,h*.24,(-28 if i%2 else -152),.22,14,86,4))
        for i in range(7): o.append(gr(P('M0,0 C-9,-12 -9,-30 0,-40 C9,-30 9,-12 0,0Z',22,130,1.4)+L(0,-4,0,-32,64,1),*e,a+(i-3)*30))
        o.append(C(*e,5,120))
    return ''.join(o)

def gear(x,y,r,n,sp=5,f=14,l=120,rot=0,hub=.2,rim=.78,tooth=.09):
    p=[]
    for i in range(n):
        for a,q in ((0,1-tooth),(.22,1-tooth),(.34,1),(.62,1),(.76,1-tooth)): p.append(pol(x,y,r*q,rot+(i+a)*360/n))
    g=G(p,f,l,1.6)+C(x,y,r*(rim+.06),None,l*.5,1.1)
    for i in range(sp):   # openings between the arms
        a0,a1=rot+i*360/sp+7,rot+(i+1)*360/sp-7; q=[pol(x,y,r*rim,a0+(a1-a0)*k/12) for k in range(13)]+[pol(x,y,r*(hub+.12),a1-9-(a1-a0-18)*k/6) for k in range(7)]; g+=G(q,0,l*.72,1.3)
    return g+C(x,y,r*hub,f+14,l,1.5)+C(x,y,r*hub*.55,60,l*1.25,1.4)+C(x,y,r*hub*.2,8)

def tourbillon():
    o=[]; Xc,Y,Rr=1345,1430,470
    # crown, lugs and case
    o+=[R(Xc+Rr+34,Y-46,54,92,18,140,1.9,8)]+[L(Xc+Rr+36,Y-40+i*8,Xc+Rr+86,Y-40+i*8,66,1.2) for i in range(11)]+[R(Xc+Rr+12,Y-24,26,48,12,110,1.6)]
    for s in (-1,1): o+=[P(f'M{Xc+s*200},{Y-Rr+20} L{Xc+s*214},{Y-Rr-120} L{Xc+s*300},{Y-Rr-120} L{Xc+s*352},{Y-Rr+130}Z',10,120,1.8),L(Xc+s*250,Y-Rr-112,Xc+s*286,Y-Rr+70,46,1.2)]
    o+=[R(Xc-196,Y-Rr-420,392,390,6,84,1.6)]+[L(Xc-178,Y-Rr-420,Xc-178,Y-Rr-34,50,1.3,'stroke-dasharray="12 7"'),L(Xc+178,Y-Rr-420,Xc+178,Y-Rr-34,50,1.3,'stroke-dasharray="12 7"')]+[L(Xc-196,Y-Rr-400+i*24,Xc+196,Y-Rr-408+i*24,15,1) for i in range(16)]
    o+=[C(Xc,Y,Rr+26,12,160,2.2),C(Xc,Y,Rr+14,None,70,1.2),C(Xc,Y,Rr-4,3,130,1.7),C(Xc,Y,Rr-104,4,110,1.6)]+[L(*pol(Xc,Y,Rr-10,a*6),*pol(Xc,Y,Rr-(30 if a%5==0 else 20),a*6),150 if a%5==0 else 76,2.2 if a%5==0 else 1.2) for a in range(60)]+[C(Xc,Y,Rr-34,None,46,1.1)]
    for i,n in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']): p=pol(Xc,Y,Rr-86,i*30-90); o.append(gr(X(0,0,n,54,30,140,1.4,'Times New Roman'),*p,i*30))
    k=Rr-106; dd=f'M{Xc-k},{Y} a{k},{k} 0 1 0 {2*k},0 a{k},{k} 0 1 0 {-2*k},0'; g=''.join(L(Xc-400+i*17,Y-400,Xc-400+i*17,Y+400,17,1) for i in range(48))
    g+=gear(Xc-196,Y-176,190,60,6,13,96,3)+gear(Xc+150,Y-210,150,44,5,16,104,8)+gear(Xc+250,Y+10,120,36,5,14,96,2)+gear(Xc-250,Y+100,138,40,5,16,104,5)+gear(Xc-20,Y-60,118,34,4,20,120,12)+gear(Xc+96,Y-66,60,18,4,24,130,4,.3,.7)
    for q in range(5): g+=C(Xc-196,Y-176,52+q*0+q*9,None,52,1)
    o.append(clip('wc',dd,g))
    # bridges with fine stripes, screws and stones
    def bridge(p,i): c=cr(p,14,True); d=dpath(c,True); return P(d,16,140,1.8)+clip(f'br{i}',d,''.join(P(f'M{Xc-420+j*22},{Y-400} q14,400 0,800',None,36,5)+P(f'M{Xc-409+j*22},{Y-400} q14,400 0,800',None,48,1) for j in range(40)))+P(d,None,140,1.8)
    o+=[bridge([(Xc-352,Y-40),(Xc-250,Y-60),(Xc-120,Y-10),(Xc-90,Y+60),(Xc-150,Y+66),(Xc-250,Y+10),(Xc-346,Y+20)],1),bridge([(Xc+60,Y-330),(Xc+150,Y-300),(Xc+300,Y-190),(Xc+350,Y-60),(Xc+318,Y-40),(Xc+230,Y-140),(Xc+110,Y-220),(Xc+40,Y-270)],2)]
    def screw(x,y,a,q=11): return C(x,y,q,30,160,1.5)+C(x,y,q*.7,None,70,1)+L(*pol(x,y,q*.8,a),*pol(x,y,q*.8,a+180),170,1.8)
    o+=[screw(*a) for a in [(Xc-322,Y-14,30),(Xc-150,Y+30,80),(Xc+86,Y-292,10),(Xc+318,Y-86,60),(Xc+214,Y-206,120)]]
    for x,y in [(Xc-236,Y-24),(Xc+150,Y-262)]: o+=[C(x,y,15,8,150,1.5),C(x,y,9,90,190,1.4)]
    # the balance wheel in its own round window
    bx,by,q=Xc+30,Y+206,140; o+=[C(bx,by,q+16,4,160,2),C(bx,by,q+6,None,64,1.2),C(bx,by,q-10,None,130,1.7),C(bx,by,q-24,None,130,1.7)]+[gr(R(-5,-(q+2),10,16,70,170,1.4,2),bx,by,a) for a in range(15,375,30)]
    for a in (90,210,330): c=cr([pol(bx,by,16,a),pol(bx,by,60,a+16),pol(bx,by,q-24,a+4)],12); o.append(band(c,lambda t:9-3*t,26,140,1.5))
    sp=[pol(bx,by,14+i*.115,i*5) for i in range(0,560)]; o+=[V(sp,130,1.3),C(bx,by,15,40,170,1.6),C(bx,by,7,110,210,1.4)]
    for s in (-1,1): o.append(P(f'M{bx+s*(q+14)},{by-16} C{bx+s*90},{by-30} {bx+s*40},{by-14} {bx+s*12},{by-9} V{by+9} C{bx+s*40},{by+14} {bx+s*90},{by+30} {bx+s*(q+14)},{by+16}Z',22,150,1.6,'fill-opacity=".85"')); o.append(screw(bx+s*(q-8),by,40,8))
    # hands at ten past ten, leaf shaped and open
    for a,ln,w in [(-150,230,15),(-28,330,12)]: g=P(f'M-46,-4 L60,-4 C{ln*.45},{-w*1.6} {ln*.7},{-w} {ln},0 C{ln*.7},{w} {ln*.45},{w*1.6} 60,4 L-46,4Z',60,220,1.8)+P(f'M80,0 C{ln*.45},{-w*.9} {ln*.65},{-w*.55} {ln*.86},0 C{ln*.65},{w*.55} {ln*.45},{w*.9} 80,0Z',4,150,1.3); o.append(gr(g,Xc,Y,a))
    o+=[C(Xc,Y,17,50,220,1.8),C(Xc,Y,7,130,230,1.4)]
    # loose parts on the table
    o+=[gear(620,1720,96,28,5,12,96,6),gear(760,1580,54,18,4,14,100,3,.3,.7),gear(470,1600,40,14,3,12,84,0,.3,.68),screw(560,1500,30,15),screw(720,1840,100,13),V([pol(330,1760,10+i*.13,i*6) for i in range(400)],84,1.3)]
    return ''.join(o)

def jaali():
    o=[]; Xc=1390; a0,a1,yb=980,1800,1960
    # lattice from eight-fold stars: lines start at the middle of every edge and meet
    def lattice(x0,y0,s,nx,ny,w,f,l,th=66):
        d=''; t8=math.tan(math.pi/8); ap=s/2; e=s*t8/2
        def star(cx,cy,n,a,rot):
            q=''; tn=math.tan(math.pi/n); th_=math.radians(th if n==8 else th-22.5+0); k=a*tn/(math.cos(th_)+math.sin(th_)*tn); 
            for i in range(n):
                r=math.radians(rot+i*360/n); c,s_=math.cos(r),math.sin(r); f_=lambda x,y:(cx+x*c-y*s_,cy+x*s_+y*c); m=f_(a,0); v=f_(a-k*math.sin(th_),k*math.cos(th_)); u=f_(a-k*math.sin(th_),-k*math.cos(th_)); q+=f'M{u[0]:.1f},{u[1]:.1f} L{m[0]:.1f},{m[1]:.1f} L{v[0]:.1f},{v[1]:.1f} '
            return q
        fills=''
        for i in range(nx):
            for j in range(ny):
                cx,cy=x0+i*s,y0+j*s; d+=star(cx,cy,8,ap,0); sq=ap-e; d+=star(cx+ap,cy+ap,4,sq*math.sqrt(2)/2,45)
                p=[pol(cx,cy,ap*(.36 if k%2 else .2),k*22.5) for k in range(16)]; fills+=G(p,20,80,1.2)+C(cx,cy,ap*.09,50,110,1.1)+C(cx+ap,cy+ap,ap*.1,16,70,1.1)
        return fills+P(d,None,l,w)+P(d,None,f,w-3)
    def arch(m,top=0):   # pointed arch with a gentle double curve
        x0,x1=a0+m,a1-m; h=1150; t=690+m*1.25; return f'M{x0},{yb} V{h} C{x0},{h-170} {x0+110-m*.2},{h-250} {Xc-120+m*.2},{h-330+m*.4} C{Xc-50},{h-368+m*.5} {Xc-14},{t+44} {Xc},{t} C{Xc+14},{t+44} {Xc+50},{h-368+m*.5} {Xc+120-m*.2},{h-330+m*.4} C{x1-110+m*.2},{h-250} {x1},{h-170} {x1},{h} V{yb}Z'
    # wall around the arch: a quiet lattice of small stars
    wall=f'M{a0-130},{yb} V600 H{a1+130} V{yb}Z'; o+=[P(f'M{a0-130},{yb} V600 H{a1+130} V{yb}',4,110,1.9),P(f'M{a0-112},{yb} V618 H{a1+112} V{yb}',None,60,1.3)]
    sp=''
    for i in range(24):
        for j in range(27): x=a0-96+i*46; y=636+j*46; sp+=gr(G([pol(0,0,19 if k%2 else 10.5,k*22.5) for k in range(16)],6,46,1.1)+C(0,0,4,22),x,y)
    o+=[sp,P(arch(-22),2,120,1.9),P(arch(0),8,160,2.1),P(arch(12),None,60,1.2)]
    # scroll with leaves between the two arch lines
    pts_=cr([(a0+26,1900),(a0+26,1500),(a0+26,1160),(a0+66,960),(a0+190,850),(Xc-90,792),(Xc-14,742)],30); n=nor(pts_); wv=lambda s:[(pts_[i][0]*1+n[i][0]*9*math.sin(i*.34),pts_[i][1]+n[i][1]*9*math.sin(i*.34)) for i in range(len(pts_))]
    c=np.array(wv(1)); half=V(c,110,1.5)+''.join(leaf(*c[i],26,math.degrees(math.atan2(*(c[min(len(c)-1,i+1)]-c[i])[::-1]))+(48 if (i//6)%2 else -48),.36,26,120,0) for i in range(4,len(c)-4,6)); o+=[half,f'<g transform="translate({2*Xc},0) scale(-1,1)">{half}</g>']
    o+=[P(arch(52),0,150,1.9),clip('jl',arch(56),lattice(Xc-410,740,137,7,10,9,14,104)),P(arch(60),None,60,1.2)]
    # the window seat: steps at the bottom
    o+=[R(a0-150,1880,a1-a0+300,60,6,120,1.7),L(a0-150,1892,a1+150,1892,50,1.1)]+[G([(a0-140+i*40,1908),(a0-128+i*40,1896),(a0-116+i*40,1908),(a0-128+i*40,1920)],22,80,1.1) for i in range(28)]
    # hanging lantern on the left, with a smaller one behind
    def lantern(x,y,k):
        g=L(0,-900,0,-172,96,1.6)+''.join(E(0,-890+i*17,3.4,7,None,90,1.1) for i in range(42))+C(0,-164,9,None,140,1.7)+P('M0,-154 C-10,-130 -14,-122 -34,-112 C-70,-96 -80,-70 -84,-52 H84 C80,-70 70,-96 34,-112 C14,-122 10,-130 0,-154Z',18,150,1.8)
        g+=''.join(P(f'M{s*(i*15)},-54 C{s*i*14},-90 {s*i*7},-108 0,-134',None,70,1.1) for i in range(6) for s in (-1,1))+R(-94,-54,188,15,30,150,1.6,4)
        b='M-86,-39 L-108,60 L-60,190 H60 L108,60 L86,-39Z'; g+=P(b,8,160,1.9)+clip(f'ln{int(x)}',b,lattice(-108,-30,54,6,6,5,8,96)+G([(0,20),(20,80),(0,130),(-20,80)],60,170,1.5))+L(-108,60,108,60,110,1.5)+L(-30,-39,-38,60,90,1.4)+L(-38,60,-22,190,90,1.4)+L(30,-39,38,60,90,1.4)+L(38,60,22,190,90,1.4)
        g+=R(-68,190,136,13,30,150,1.6,4)+P('M-50,203 C-44,232 -16,238 0,262 C16,238 44,232 50,203Z',18,150,1.7)+C(0,270,7,60,170,1.4)+''.join(L(i*2.2,277,i*3.4,336,96,1.2) for i in range(-3,4)); return gr(g,x,y,0,k)
    o+=[lantern(700,1330,1.0),lantern(420,1100,.62)]
    return ''.join(o)

def medusa():
    o=[]; r=random.Random(7)
    for _ in range(90): x,y=r.uniform(0,S),r.uniform(300,S); q=r.choice([1.4,1.8,2.4,4]); o.append(C(x,y,q,None if q==4 else r.uniform(24,56),44 if q==4 else None,1.1))
    def jelly(x,y,k,rot,seed,nt=17,long_=1.):
        r=random.Random(seed); g=''; w,h=260,300
        def flow(x0,y0,ln,amp,ph,drift): return cr([(x0+drift*(t**1.3)+amp*math.sin(ph+t*5.2)*t**.7,y0+ln*t) for t in np.linspace(0,1,11)],12)
        for i in range(nt):   # thin tentacles at the back
            u=(i+.5)/nt*2-1; ln=r.uniform(480,860)*long_; c=flow(u*w*.92,18+20*(1-u*u),ln,r.uniform(18,46),r.uniform(0,6),u*70+r.uniform(-40,40)); g+=band(c,lambda t:3.6*(1-t)+.7,20,84,1.2)
            for j in range(10,len(c)-6,9): g+=C(*c[j],2.1,96)
        for i,u in enumerate([-.42,-.14,.16,.44]):   # frilly arms
            c=flow(u*w*.8,30,(560+60*(i%2))*long_,30,i*1.4+seed,u*110); n=nor(c); m=len(c); f=[36*(1-t)**.7*(1+.45*math.sin(t*46+i))+4 for t in np.linspace(0,1,m)]; f2=[30*(1-t)**.7*(1+.5*math.sin(t*41+i*2))+4 for t in np.linspace(0,1,m)]
            A_=c+n*np.array(f)[:,None]; B_=c-n*np.array(f2)[:,None]; g+=G(np.vstack([A_,B_[::-1]]),17,130,1.6)+V(c,96,1.3)+''.join(L(*c[j],*(c[j]+(A_[j]-c[j])*.9),52,1)+L(*c[j],*(c[j]+(B_[j]-c[j])*.9),52,1) for j in range(2,m,2))+V(c+n*np.array(f)[:,None]*.55,56,1)+V(c-n*np.array(f2)[:,None]*.55,56,1)
        # the bell: outside, rim with lobes, ribs, and the four rings inside
        L_=12; rim=[]
        for i in range(L_): 
            for t in np.linspace(0,1,9)[:-1]: u=(i+t)/L_*2-1; rim.append((u*w,34*(1-u*u)+20*math.sin(math.pi*t)))
        rim.append((w,0)); top=[(w*math.cos(t),-h*math.sin(t)**.86) for t in np.linspace(0,math.pi,60)]; d=dpath(rim+top,True); g+=P(d,12,None)
        s=''
        for i in range(25): u=i/24*2-1; s+=P(f'M0,{-h} C{u*w*.72:.0f},{-h*.98:.0f} {u*w*1.0:.0f},{-h*.4:.0f} {u*w*.985:.0f},{34*(1-u*u)+4:.0f}',None,70 if i%2==0 else 36,1.2)
        for q,t in ((.93,50),(.86,34),(.6,28)): s+=V([(a*q,b*q) for a,b in top],t,1.1)
        for v,t in ((.1,90),(.17,56),(.24,34)): s+=P(f'M{-w},{-h*v:.0f} Q0,{-h*v+76:.0f} {w},{-h*v:.0f}',None,t,1.2)
        for j in range(160): a=r.uniform(.15,math.pi-.15); q=r.uniform(.3,.97); s+=C(w*math.cos(a)*q,-h*math.sin(a)*q,r.uniform(1,2.4),r.uniform(40,90))
        for ex,ey,a,b,rt in [(-86,-118,52,36,-24),(86,-118,52,36,24),(-34,-84,46,28,-8),(38,-150,44,26,8)]: s+=E(ex,ey,a,b,26,150,1.7,rt)+E(ex,ey,a*.72,b*.68,None,84,1.2,rt)+E(ex,ey,a*.42,b*.36,44,110,1.2,rt)+''.join(L(*pol(ex,ey,1,0),*(ex+a*.42*math.cos(z),ey+b*.36*math.sin(z)),1,0.1) for z in ())
        g+=clip(f'be{seed}',d,s)+P(d,None,170,2.2)+P(f'M{-w*.62},{-h*.5} C{-w*.5},{-h*.76} {-w*.28},{-h*.9} {-w*.08},{-h*.93}',None,150,2)
        return gr(g,x,y,rot,k)
    o+=[jelly(760,820,.42,-16,3,11,.9),jelly(1800,760,.34,14,4,9,.8),jelly(1360,1180,1.0,8,5),jelly(560,1560,.3,-24,6,9,.7)]
    return ''.join(o)

def deco():
    o=[]; Xc,base=1390,1960
    for i in range(61):   # rays of light behind the tower
        a=-180+i*3; q0=430 if i%2 else 350; o.append(L(*pol(Xc,1330,q0,a),*pol(Xc,1330,1500,a),34 if i%2 else 18,1.3))
    for q,t in ((330,70),(342,40),(420,26)): o.append(P(arc(Xc,1330,q,-180,0),None,t,1.3))
    m=lambda p,f,l,w=1.7:G([(Xc+a,b) for a,b in p]+[(Xc-a,b) for a,b in p[::-1]],f,l,w)
    # blocks at the sides
    for x,w,h,n in [(620,150,330,7),(760,130,470,6),(900,150,610,7),(1790,170,640,8),(1890,150,470,7),(480,130,230,6),(340,120,160,5)]:
        y=base-h; o+=[R(x,y,w,h,7,92,1.6),R(x+w*.18,y-34,w*.64,34,10,80,1.4),R(x+w*.36,y-62,w*.28,28,12,72,1.3)]+[L(x+(i+.5)*w/n,y+14,x+(i+.5)*w/n,base,40,1.2) for i in range(n)]+[R(x+(i+1)*w/n-3,y+30+j*32,6,15,30+30*((i*7+j*3)%5==0),None) for i in range(n-1) for j in range(int(h/32))]+[C(x+w/2,y-74,4,70,110,1.2)]
    # tower: body with vertical bands, then steps
    o+=[m([(230,1560),(230,base)],8,150,2),m([(176,1400),(176,1560)],10,150,1.9),m([(140,1300),(140,1400)],12,150,1.8)]
    for w,y0,y1,n in [(230,1560,base,11),(176,1400,1560,9),(140,1300,1400,7)]:
        for i in range(n): x=Xc-w+(i+.5)*2*w/n; b=w*.62/n; o+=[R(x-b,y0+18,2*b,y1-y0-18,3,64,1.2)]+[R(x-b+3,y0+28+j*26,2*b-6,14,[16,16,44,16,28][(i*3+j)%5],None) for j in range(int((y1-y0-30)/26))]
    for w,y in [(230,1560),(176,1400),(140,1300)]: o+=[R(Xc-w-10,y-8,2*w+20,13,30,150,1.5)]+[G([(Xc-w+i*2*w/12,y+5),(Xc-w+(i+1)*2*w/12,y+5),(Xc-w+(i+.5)*2*w/12,y+17)],26,90,1) for i in range(12)]
    for s in (-1,1):   # winged ornaments on the corners
        for w,y in [(230,1560),(176,1400)]: o.append(''.join(P(f'M{Xc+s*w},{y+4+i*9} C{Xc+s*(w+26)},{y+2+i*9} {Xc+s*(w+46-i*7)},{y-12+i*9} {Xc+s*(w+54-i*8)},{y-24+i*9}',None,130-i*16,1.7) for i in range(5)))
    # the crown: arches inside arches with triangular windows
    for i,(w,h) in list(enumerate([(140,250),(118,300),(95,344),(71,382),(47,414),(24,440)]))[::-1]:
        y=1300-h; o.append(P(f'M{Xc-w},1300 V{y+w*1.05:.0f} A{w},{w*1.05:.0f} 0 0 1 {Xc+w},{y+w*1.05:.0f} V1300Z',9+i*3,150,1.8)); o.append(P(f'M{Xc-w+7},1300 V{y+w*1.05:.0f} A{w-7},{w*1.05-7:.0f} 0 0 1 {Xc+w-7},{y+w*1.05:.0f} V1300',None,54,1.1))
        n=[11,9,9,7,5,0][i]
        for k in range(n): a=-180+(k+.5)*180/n; c=(Xc,y+w*1.05); p=pol(*c,w*.95,a); q1=pol(*c,w*.8,a-62/n); q2=pol(*c,w*.8,a+62/n); o.append(G([p,q1,q2],70,170,1.2))
    o+=[L(*pol(Xc,1197,34,a),*pol(Xc,1197,104,a),84,1.3) for a in range(-180,1,15)]+[P(arc(Xc,1197,q,-180,0),4 if q==34 else None,110,1.5) for q in (104,72,34)]+[R(Xc-104+i*26+3,1200,20,92,4,70,1.2) for i in range(8)]
    o+=[P(f'M{Xc-19},880 L{Xc-5},700 L{Xc},470 L{Xc+5},700 L{Xc+19},880Z',20,170,1.8),L(Xc,480,Xc,876,90,1.2),C(Xc,462,6,120,200,1.4)]+[L(Xc-17+i*1.4,860-i*24,Xc+17-i*1.4,860-i*24,80,1.1) for i in range(7)]
    # door with a fan above it
    o+=[P(f'M{Xc-74},{base} V1790 A74,74 0 0 1 {Xc+74},1790 V{base}Z',2,150,1.9)]+[L(*pol(Xc,1790,16,a),*pol(Xc,1790,70,a),110,1.3) for a in range(-180,1,15)]+[P(arc(Xc,1790,q,-180,0),None,100,1.3) for q in (16,43)]+[L(Xc-74,1790,Xc+74,1790,120,1.4),L(Xc,1790,Xc,base,110,1.4)]
    # fans along the ground
    for i in range(-1,16):
        x=i*128; 
        for q,t in ((64,110),(54,50),(42,80),(28,50),(14,100)): o.append(C(x,1922,q,5,t,1.4 if q in (64,42) else 1.1))
        o+=[L(*pol(x,1922,14,a),*pol(x,1922,62,a),40,1.1) for a in range(-180,1,20)]
    return ''.join(o)
