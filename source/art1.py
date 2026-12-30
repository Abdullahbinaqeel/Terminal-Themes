# Backgrounds, part 1: redline, blueprint, touge, truckart, motherboard, printout, chalkboard, orbit.
# Each function returns the inside of a 1920 x 1920 SVG. Wide windows show only the lower half, so the subject sits there.
import math, random
S=1920
def pol(cx,cy,r,deg): a=math.radians(deg); return cx+r*math.cos(a),cy+r*math.sin(a)
def pts(p): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in p)
def ln(x1,y1,x2,y2,c,w=2,x=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {x}/>'
def ci(x,y,r,f,x_=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {x_}/>'
def re(x,y,w,h,f,rx=0,x_=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" rx="{rx}" {x_}/>'
def pa(d,f='none',s='none',w=0,x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def tx(x,y,t,size,f,font='Bahnschrift',x_=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{f}" font-family="{font}" {x_}>{t}</text>'
def arc(cx,cy,r,a0,a1): x0,y0=pol(cx,cy,r,a0); x1,y1=pol(cx,cy,r,a1); return f'M{x0:.1f},{y0:.1f} A{r},{r} 0 {int(a1-a0>180)} 1 {x1:.1f},{y1:.1f}'

def redline():
    o=['''<defs><pattern id="cf" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="#0D0E11"/>
    <path d="M0,0h12v12h-12zM12,12h12v12h-12z" fill="#111317"/><path d="M0,3h12M0,7h12M12,15h12M12,19h12" stroke="#15171C" stroke-width="1.4"/><path d="M15,0v12M19,0v12M3,12v12M7,12v12" stroke="#0F1014" stroke-width="1.4"/></pattern></defs>''',
    '<rect width="1920" height="1920" fill="url(#cf)"/>']
    o+=[f'<path d="M{1180+a},0 L{1180+a+b},0 L{560+a+b},1920 L{560+a},1920z" fill="{c}"/>' for a,b,c in [(0,90,'#1A1012'),(110,24,'#1A1012')]]
    def gauge(cx,cy,r,n,red,needle,label,unit,big=True):
        hot=(lambda v:v>=red) if big else (lambda v:v<=red)
        a0,a1=140,400; A=lambda v:a0+(a1-a0)*v/n; g=[ci(cx,cy,r*1.13,'#17191E'),ci(cx,cy,r*1.09,'#08090B'),pa(arc(cx,cy,r*1.005,a0,a1),s='#3B3F49',w=3)]
        g.append(pa(arc(cx,cy,r*.955,*((A(red),a1) if big else (a0,A(red)))),s='#A3202A',w=r*.085,x='style="stroke-linecap:butt"'))
        sub=10 if big else 4
        for i in range(n*sub+1):
            v=i/sub; m=i%sub==0; h=i%(sub//2)==0; r0=r*(.86 if m else .91 if h else .945); x0,y0=pol(cx,cy,r0,A(v)); x1,y1=pol(cx,cy,r*.995,A(v))
            g.append(ln(x0,y0,x1,y1,'#D8404A' if hot(v) else '#8C9099',(r/62 if m else r/150)))
            if m: x,y=pol(cx,cy,r*.72,A(v)); g.append(tx(x,y+r*.055,i//sub if big else {0:'E',n:'F'}.get(i//sub,''),r*.16,'#D8404A' if hot(v) else '#83878F','Bahnschrift','text-anchor="middle" font-weight="700" font-style="italic"'))
        t=A(needle); tip=pol(cx,cy,r*.88,t); s1=pol(cx,cy,r*.035,t+90); s2=pol(cx,cy,r*.035,t-90); tail=pol(cx,cy,r*.2,t+180)
        g+=[f'<polygon points="{pts([tip,s1,tail,s2])}" fill="#C42A35"/>',ci(cx,cy,r*.13,'#24272E'),ci(cx,cy,r*.085,'#101216'),
            tx(cx,cy+r*.42,label,r*.085,'#6B6F79',x_='text-anchor="middle" letter-spacing="3"'),tx(cx,cy+r*.53,unit,r*.06,'#565A64',x_='text-anchor="middle" letter-spacing="2"')]
        return ''.join(g)
    o+=[gauge(1390,1440,430,9,7,4.6,'RPM','x1000'),gauge(660,1640,200,4,.5,2.7,'FUEL','unleaded',False)]
    for i,c in enumerate(['#4E9A5A','#4E9A5A','#B98A2E','#B98A2E','#A3202A','#A3202A']): o.append(re(1240+i*52,880,40,14,c,4))
    return ''.join(o)

def blueprint():
    c='#8FB6E6'; f='#3E6CA9'; o=['<rect width="1920" height="1920" fill="#123C78"/>']
    for i in range(0,1921,32): w=1.6 if i%160==0 else .8; k='#285693' if i%160==0 else '#1B4785'; o+=[ln(i,0,i,S,k,w),ln(0,i,S,i,k,w)]
    L=lambda d,w=3,x='':pa(d,s=c,w=w,x=x); base=1660; xr,xf,R=850,1560,98; wy=base-R
    # side view: a small rear-engined coupe
    body=(f'M {xr-134},{wy+14} C 690,1545 676,1500 700,1462 C 716,1438 744,1428 790,1416 C 880,1390 936,1340 1010,1306 C 1080,1274 1180,1268 1258,1290 '
          f'C 1320,1308 1366,1350 1412,1392 C 1500,1396 1610,1410 1672,1446 C 1716,1472 1726,1520 1716,1576 L {xf+124},{wy+22} A 124,124 0 0 0 {xf-124},{wy+22} L {xr+124},{wy+22} A 124,124 0 0 0 {xr-124},{wy+22} Z')
    o.append(pa(body,'#174584',c,4.5))
    o+=[L('M 1016,1326 C 1080,1294 1172,1290 1246,1310 C 1290,1324 1328,1354 1356,1388 L 1006,1392 C 960,1392 930,1390 904,1386 C 940,1364 976,1344 1016,1326 Z',3),L('M 1150,1298 L 1140,1392',3),
        L('M 1010,1392 C 1000,1450 1004,1520 1016,1580 L 1366,1580 C 1386,1520 1386,1450 1364,1390',2.5),L('M 1050,1440 h 44',5),L('M 700,1470 C 900,1440 1500,1440 1700,1474',1.6,'stroke-dasharray="14 8"'),
        L('M 1640,1440 C 1668,1444 1688,1462 1690,1484 C 1664,1486 1640,1470 1640,1440 Z',3),L('M 690,1486 h 60 v 26 h -66',3),L('M 720,1424 C 760,1400 800,1396 830,1402',3),L('M 1030,1606 H 1420',2)]
    for x in (xr,xf):
        o+=[ci(x,wy,R,'#123C78',f'stroke="{c}" stroke-width="4.5"'),ci(x,wy,R*.7,'none',f'stroke="{c}" stroke-width="3"'),ci(x,wy,R*.17,'none',f'stroke="{c}" stroke-width="3"')]
        for k in range(5):
            for d in (-9,9): a=pol(x,wy,R*.17,k*72-90+d*2); b=pol(x,wy,R*.68,k*72-90+d); o.append(ln(*a,*b,c,2.6))
        o+=[ln(x,wy-R-46,x,wy+R+80,f,2,'stroke-dasharray="22 6 4 6"'),ln(x-R-40,wy,x+R+40,wy,f,2,'stroke-dasharray="22 6 4 6"')]
    o.append(ln(560,base,1840,base,c,2.4))
    T=lambda x,y,t,s=24,a='middle',e='':tx(x,y,t,s,c,'Bahnschrift',f'text-anchor="{a}" letter-spacing="2" {e}')
    def dim(x1,x2,y,t): return ln(x1,y,x2,y,c,2)+pa(f'M{x1+18},{y-6} L{x1},{y} L{x1+18},{y+6} M{x2-18},{y-6} L{x2},{y} L{x2-18},{y+6}',s=c,w=2)+re((x1+x2)/2-60,y-15,120,30,'#123C78')+T((x1+x2)/2,y+8,t)
    o+=[dim(xr,xf,1722,'2271'),dim(690,1724,1782,'4291'),ln(690,1560,690,1800,f,2),ln(1724,1560,1724,1800,f,2)]
    o+=[ln(1200,1262,1830,1262,f,2),ln(1800,1262,1800,base,c,2),pa(f'M1794,1280 L1800,1262 L1806,1280 M1794,{base-18} L1800,{base} L1806,{base-18}',s=c,w=2),f'<g transform="translate(1838,1470) rotate(90)">{T(0,8,"1320")}</g>']
    # plan view
    o+=[f'<g transform="translate(0,-60)">',L('M 730,900 C 706,960 706,1080 730,1140 C 800,1176 960,1172 1060,1166 C 1240,1176 1480,1180 1610,1160 C 1690,1140 1716,1080 1716,1020 C 1716,960 1690,900 1610,880 C 1480,860 1240,864 1060,874 C 960,868 800,864 730,900 Z',4),
        L('M 1010,930 C 990,990 990,1050 1010,1110 L 1110,1096 C 1096,1050 1096,990 1110,944 Z M 1110,944 C 1180,934 1260,934 1320,940 C 1340,990 1340,1050 1320,1100 C 1260,1106 1180,1106 1110,1096 M 1320,940 L 1420,910 C 1450,980 1450,1060 1420,1130 L 1320,1100',3),
        L('M 1450,900 C 1560,900 1640,930 1680,970 M 1450,1140 C 1560,1140 1640,1110 1680,1070 M 760,930 H 960 M 760,1110 H 960',2),ln(640,1020,1790,1020,f,2,'stroke-dasharray="22 6 4 6"'),'</g>']
    o+=[L('M 1580,1838 h 300 v 62 h -300 z M 1760,1838 v 62 M 1580,1868 h 180',2),T(1592,1860,'COUPE 2+2',18,'start'),T(1592,1892,'SCALE 1:20',18,'start'),T(1820,1878,'A3',26)]
    o+=[ci(1460,1210,20,'none',f'stroke="{c}" stroke-width="2"'),T(1460,1218,'A',22),ln(1446,1224,1330,1330,c,2),T(1492,1218,'laminated glass',20,'start')]
    return ''.join(o)

def touge():
    rnd=random.Random(5); o=['<rect width="1920" height="1920" fill="#0C2B33"/>',re(0,900,S,1020,'#0E313A'),re(0,1130,S,800,'#11383F')]
    for _ in range(90): x,y=rnd.uniform(0,S),rnd.uniform(0,1000); o.append(ci(x,y,rnd.choice([1.4,1.8,2.6]),'#5F8C90'))
    o+=[ci(1500,1040,150,'#C9A96A','opacity=".62"'),ci(1500,1040,196,'none','stroke="#1B4850" stroke-width="3"')]
    # the big mountain with a torn snow cap
    o+=['<path d="M 380,1560 C 700,1450 900,1210 1010,1090 C 1040,1064 1110,1064 1140,1090 C 1260,1220 1460,1450 1800,1560 Z" fill="#1E535B"/>',
        '<path d="M 1010,1090 C 1040,1064 1110,1064 1140,1090 L 1236,1200 L 1190,1184 L 1166,1226 L 1120,1180 L 1078,1240 L 1040,1186 L 990,1222 L 966,1186 L 916,1200 Z" fill="#7FA3A4"/>']
    def ridge(y,amp,f,seed,step=80):
        r=random.Random(seed); p=[(0,S),(0,y)]; x=0
        while x<S: x+=step; p.append((x,y+r.uniform(-amp,amp)+40*math.sin(x/260+seed)))
        d=f'M0,{S} L0,{p[1][1]:.0f} '
        for a,b in zip(p[1:],p[2:]): m=(a[0]+b[0])/2; d+=f'C {m:.0f},{a[1]:.0f} {m:.0f},{b[1]:.0f} {b[0]:.0f},{b[1]:.0f} '
        return pa(d+f'L{S},{S} Z',f),p
    for y,a,f,s in [(1440,34,'#19484F',2),(1530,30,'#143D45',4)]: o.append(ridge(y,a,f,s)[0])
    def pine(x,y,h,f): return ''.join(f'<polygon points="{pts([(x,y-h+h*k*.24),(x-h*(.12+.07*k),y-h+h*(.42+k*.24)),(x+h*(.12+.07*k),y-h+h*(.42+k*.24))])}" fill="{f}"/>' for k in range(3))
    for i in range(46): x=i*44+rnd.uniform(-14,14); o.append(pine(x,1580+36*math.sin(x/260+4)+rnd.uniform(0,30),rnd.uniform(60,110),'#0F323A'))
    o.append(ridge(1610,16,'#0B272F',7)[0])
    # the road: hairpins that get wider towards us, as outline polygons around a centre line
    c=[(1240,1590,5),(1330,1600,9),(1420,1616,14),(1440,1634,19),(1340,1650,25),(1130,1664,32),(960,1684,40),(930,1712,50),(1060,1742,62),(1330,1772,78),(1560,1812,96),(1720,1872,122),(1850,1990,160)]
    def sm(c,n=24):
        q=[]
        for i in range(len(c)-1):
            a,b,d,e=c[max(0,i-1)],c[i],c[i+1],c[min(len(c)-1,i+2)]
            for k in range(n): t=k/n; q.append(tuple(.5*((2*b[j])+(-a[j]+d[j])*t+(2*a[j]-5*b[j]+4*d[j]-e[j])*t*t+(-a[j]+3*b[j]-3*d[j]+e[j])*t**3) for j in range(3)))
        return q
    q=sm(c)
    def band(k,f,a=0,b=None):
        l,r=[],[]
        for i in range(a,b or len(q)-1): x,y,w=q[i]; x2,y2,_=q[min(i+1,len(q)-1)]; dx,dy=x2-x,y2-y; n=math.hypot(dx,dy) or 1; nx,ny=-dy/n,dx/n*.62; l.append((x+nx*w*k[0],y+ny*w*k[0])); r.append((x+nx*w*k[1],y+ny*w*k[1]))
        return f'<polygon points="{pts(l+r[::-1])}" fill="{f}"/>'
    o+=[band((-.62,.62),'#6E8F90'),band((-.55,.55),'#26474E')]
    for i in range(0,len(q)-9,12): o.append(band((-.03,.03),'#B79C62',i,i+6))
    for i in range(6,len(q)-1,7): x,y,w=q[i]; w>74 or o.append(re(x-w*.02-1,y-w*.72-w*.22,max(2,w*.045),w*.26,'#8FA9A7'))
    # the car, seen from behind, on the second bend
    X,Y,s=1392,1778,1.5
    o.append(f'<g transform="translate({X},{Y}) scale({s})"><polygon points="-40,-14 -190,-58 -190,10 -40,0" fill="#C9A96A" opacity="0"/><ellipse cx="0" cy="2" rx="62" ry="8" fill="#081E25"/>'
      '<path d="M-52,0 V-24 C-52,-32 -46,-36 -40,-38 L-28,-60 C-26,-64 -22,-66 -18,-66 H18 C22,-66 26,-64 28,-60 L40,-38 C46,-36 52,-32 52,-24 V0 Z" fill="#B9C4C2"/><path d="M-33,-39 L-24,-58 H24 L33,-39 Z" fill="#17383F"/>'
      '<path d="M-58,-44 H58 V-38 H-58 Z" fill="#8FA09F"/><rect x="-48" y="-30" width="24" height="10" rx="4" fill="#E0483F"/><rect x="24" y="-30" width="24" height="10" rx="4" fill="#E0483F"/><rect x="-13" y="-24" width="26" height="11" rx="2" fill="#D9C48E"/>'
      '<path d="M-52,-14 H52 V-4 H-52 Z" fill="#55686A"/><rect x="-48" y="-4" width="17" height="10" rx="3" fill="#0A1C22"/><rect x="31" y="-4" width="17" height="10" rx="3" fill="#0A1C22"/></g>')
    for x,h in [(1840,420),(1740,300),(60,260),(170,190)]: o.append(pine(x,1930,h,'#071D24'))
    return ''.join(o)

def truckart():
    Y,P,T,O,B,G,W='#C99312','#B8386A','#1F8F7E','#C05A18','#2C63B0','#4C8A2C','#D9B98A'; cy=[Y,P,T,O,B]; o=['<rect width="1920" height="1920" fill="#4A0E22"/>']
    def petal(cx,cy_,r0,r1,w,a,f,s=None,sw=3):
        A=lambda r,t:pol(cx,cy_,1,0) ; b=pol(cx,cy_,r0,a); t=pol(cx,cy_,r1,a); m=(r0+r1)/2+(r1-r0)*.12; l=pol(cx,cy_,m,a-math.degrees(w/m)); r=pol(cx,cy_,m,a+math.degrees(w/m))
        return pa(f'M{b[0]:.1f},{b[1]:.1f} Q{l[0]:.1f},{l[1]:.1f} {t[0]:.1f},{t[1]:.1f} Q{r[0]:.1f},{r[1]:.1f} {b[0]:.1f},{b[1]:.1f}Z',f,s or 'none',sw)
    def flower(x,y,r,a,b,n=8,c=Y): return ''.join(petal(x,y,r*.1,r,r*.42,i*360/n,a,b,r*.05) for i in range(n))+''.join(petal(x,y,r*.1,r*.62,r*.2,i*360/n+180/n,b) for i in range(n))+ci(x,y,r*.2,c)+ci(x,y,r*.09,'#4A0E22')
    # peacock: rows of tail feathers with eyes, then the body
    X,Z=1360,1740
    for r,n,k,a0,a1 in [(620,23,1,-196,16),(490,19,.92,-192,12),(365,15,.84,-188,8)]:
        for i in range(n):
            a=a0+(a1-a0)*i/(n-1); ex,ey=pol(X,Z,r,a); f=[T,G][i%2]
            o+=[ln(X,Z,ex,ey,'#2D6A3A',4),petal(X,Z,r*.52,r+70*k,46*k,a,'#17614F','#C99312',3)]
            e=pol(X,Z,r-2,a); g=f'<g transform="translate({e[0]:.1f},{e[1]:.1f}) rotate({a+90:.1f}) scale({k})">'
            o.append(g+f'<ellipse rx="33" ry="42" fill="{Y}"/><ellipse cy="4" rx="25" ry="32" fill="{T}"/><ellipse cy="8" rx="17" ry="21" fill="{B}"/><ellipse cy="12" rx="8" ry="10" fill="#33103F"/></g>')
    o+=[pa(f'M{X-96},{Z+190} C{X-150},{Z+40} {X-60},{Z-50} {X-44},{Z-130} C{X-36},{Z-196} {X+44},{Z-200} {X+46},{Z-134} C{X+48},{Z-60} {X+140},{Z+40} {X+96},{Z+190}Z','#24559E',Y,5)]
    for r in range(4):
        for i in range(-r-1,r+2): o.append(pa(f'M{X+i*30-15},{Z+10+r*34} a15,17 0 0 0 30,0',s=T,w=5))
    for a in (-24,-8,8,24): t=pol(X-2,Z-176,70,a-90); o+=[ln(X-2,Z-176,*t,Y,3),ci(*t,8,P)]
    o+=[ci(X-20,Z-142,10,W),ci(X-22,Z-142,5,'#1B0A12'),pa(f'M{X-44},{Z-134} l-36,14 l38,10Z',O)]
    # painted border along the bottom, only as high as the margin under the text
    o+=[re(0,1866,S,54,'#6B1230'),re(0,1866,S,5,Y)]
    for i in range(33): x=i*60+20; o+=[f'<polygon points="{pts([(x,1874),(x+22,1896),(x,1918),(x-22,1896)])}" fill="{cy[i%5]}"/>',f'<polygon points="{pts([(x,1885),(x+11,1896),(x,1907),(x-11,1896)])}" fill="#4A0E22"/>',ci(x+30,1896,5,cy[(i+2)%5])]
    for i in range(33): o.append(pa(f'M{i*60},1866 a30,30 0 0 1 60,0Z','#7A1A3A',cy[i%5],4))
    # flowers and vines around
    for x,y,r,a,b in [(1806,1010,92,P,Y),(980,1130,54,O,Y),(760,1500,74,B,W),(560,1690,50,P,Y),(1560,960,46,T,Y),(1160,960,34,Y,P),(1770,760,60,O,W),(1840,560,40,T,Y),(300,1720,40,T,Y)]: o.append(flower(x,y,r,a,b))
    for d in ['M760,1580 C740,1680 660,1720 560,1740','M700,1540 C640,1560 600,1600 580,1640','M1806,1100 C1880,1140 1900,1200 1880,1260','M1790,830 C1740,880 1760,900 1790,920']: o.append(pa(d,s='#3E7A34',w=6))
    for x,y,a in [(690,1700,200),(640,1590,140),(1870,1180,60),(740,1640,30)]: o.append(petal(x,y,0,60,16,a,G))
    # hanging fringe at the very top
    for i in range(25): x=i*80; o+=[pa(f'M{x},0 h80 v26 a40,44 0 0 1 -80,0Z','#6B1230',cy[i%5],5),ci(x+40,34,12,cy[(i+1)%5]),ln(x+40,72,x+40,100,Y,3),ci(x+40,108,8,cy[(i+3)%5])]
    return ''.join(o)

def motherboard():
    r=random.Random(11); G='#8E6E26'; t='#145239'; t2='#1A6146'; o=['<rect width="1920" height="1920" fill="#0B3B2A"/>']; sk='#7FA892'
    cx,cy_,h=1400,1370,190
    pads=[]
    def route(x,y,dx,dy,a,b,c,s): # straight, 45 degrees, straight
        p=[(x,y),(x+dx*a,y+dy*a)]; x2,y2=p[-1]; k=s*b; p.append((x2+dx*b+(k if dx==0 else 0),y2+dy*b+(k if dy==0 else 0))); x3,y3=p[-1]; p.append((x3+dx*c,y3+dy*c)); return p
    def tr(p,c,w=6,end=True):
        s=f'<polyline points="{pts(p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
        return s+(ci(*p[-1],11,G)+ci(*p[-1],5,'#0B3B2A') if end else '')
    N=17
    for side,(dx,dy) in enumerate([(-1,0),(1,0),(0,-1),(0,1)]):
        for i in range(N):
            k=(i-(N-1)/2)*20; f=abs(i-(N-1)/2); x,y=(cx+dx*(h+30),cy_+k) if dy==0 else (cx+k,cy_+dy*(h+30)); s=(1 if k>0 else -1)
            L=[(200,60+f*30,260+(i%4)*70),(60,40+f*14,300),(90,60+f*26,240+(i%5)*60),(50,40+f*18,300)][side]
            o.append(tr(route(x,y,dx,dy,L[0]-f*8 if side!=1 else L[0],L[1],L[2],s),t2 if i%4 else '#23704F',6))
    for i in range(17):  # quiet bus lines across the left and top
        y=120+i*24; a=620-i*10; o.append(tr([(0,y),(a,y),(a+170,y+170),(a+170+r.choice([60,120,190])+i*10,y+170)],t,5,i%2==0))
    for i in range(11): x=60+i*24; o.append(tr([(x,S),(x,1420+i*10),(x+110,1310+i*10),(x+110,1130+(i%3)*50)],t,5,i%2==0))
    def chip(x,y,w,hh,name,n,both=True):
        g=[]
        for i in range(n):
            q=x+w*(i+.5)/n; g+=[re(q-5,y-16,10,18,G),re(q-5,y+hh-2,10,18,G)]
        return ''.join(g)+re(x,y,w,hh,'#0A1512',8)+re(x+5,y+5,w-10,hh-10,'#101D19',5)+ci(x+22,y+hh-22,7,'#22332D')+tx(x+w/2,y+hh/2+8,name,24,'#56756A','Bahnschrift','text-anchor="middle" letter-spacing="3"')
    for i in range(N):
        k=(i-(N-1)/2)*20
        o+=[re(cx+k-5,cy_-h-34,10,36,G),re(cx+k-5,cy_+h-2,10,36,G),re(cx-h-34,cy_+k-5,36,10,G),re(cx+h-2,cy_+k-5,36,10,G)]
    o+=[re(cx-h,cy_-h,2*h,2*h,'#0A1512',14),re(cx-h+14,cy_-h+14,2*h-28,2*h-28,'#111F1A',8),re(cx-96,cy_-96,192,192,'#1A2C26',10,'stroke="#2C463C" stroke-width="3"'),ci(cx-h+44,cy_+h-44,12,'#26382F'),
        tx(cx,cy_-14,'ABQ-01',38,'#7D9C8F','Bahnschrift','text-anchor="middle" font-weight="700" letter-spacing="4"'),tx(cx,cy_+28,'2026 W52',24,'#56756A','Bahnschrift','text-anchor="middle" letter-spacing="3"')]
    o+=[chip(560,1560,260,110,'EEPROM',9),chip(980,860,220,96,'CLK 8 MHz',8),chip(1620,880,200,150,'FLASH',7)]
    def cap(x,y,R): return ci(x,y,R,'#1C2C39')+ci(x,y,R*.8,'#6F7D86')+pa(f'M{x-R*.55},{y-R*.55} A{R*.8},{R*.8} 0 0 0 {x-R*.55},{y+R*.55}Z','#1C2C39')+pa(f'M{x-R*.3},{y} h{R*.8} M{x+R*.1},{y-R*.4} v{R*.8}',s='#53616A',w=3)
    o+=[cap(900,1340,44),cap(900,1450,44),cap(1000,1395,34),cap(1800,1730,50),cap(1690,1750,38)]
    def smd(x,y,n,v=0):
        w,hh=(46,22) if not v else (22,46); return re(x,y,w,hh,G,2)+re(x+(9 if not v else 0),y+(0 if not v else 9),w-(18 if not v else 0),hh-(0 if not v else 18),'#14110D')+tx(x+w+8,y+18,n,17,sk)
    for i,(x,y) in enumerate([(620,1450),(620,1490),(700,1290),(1240,980),(1240,1020),(1560,1080),(480,1400),(1150,1700),(1150,1740),(860,1720)]): o.append(smd(x,y,f'R{i+12}'))
    o+=[tx(562,1536,'U7',20,sk),tx(cx-h,cy_-h-52,'U1',26,sk),tx(982,836,'Y1',20,sk),tx(1622,856,'U4',20,sk),ci(1840,1240,38,G),ci(1840,1240,22,'#062418'),ci(420,1760,38,G),ci(420,1760,22,'#062418')]
    for i in range(48): x=560+i*26; o.append(re(x,1846,18,74,'#8E6E26' if i not in (18,19) else '#0B3B2A',3))
    return ''.join(o)

def printout():
    o=['<rect width="1920" height="1920" fill="#F8F6EC"/>']
    for i in range(0,20,2): o.append(re(50,i*96,S-100,96,'#DDEBDA'))
    for x in (25,S-25):
        for y in range(24,S,48): o.append(ci(x,y,11,'#C9C5B4'))
    for x in (50,S-50): o.append(ln(x,0,x,S,'#C2C6B6',2.4,'stroke-dasharray="7 9"'))
    for y in (672,1536): o.append(ln(0,y,S,y,'#C2C6B6',2.4,'stroke-dasharray="12 8"'))
    # faint old listing on the right, like the last job on this paper
    lines=['IDENTIFICATION DIVISION.','PROGRAM-ID.  PAYROLL.','PROCEDURE DIVISION.','    PERFORM READ-CARDS','    UNTIL END-OF-FILE.','    DISPLAY "TOTAL " WS-SUM.','    STOP RUN.','','*** STEP 3   COND CODE 0000','*** LINES PRINTED      1,204','*** CPU TIME        00:00.41']
    for i,l in enumerate(lines): o.append(tx(1180,1012+i*48,l.replace(' ','&#160;'),30,'#A9B4AE','Consolas'))
    # coffee ring
    r=random.Random(3); X,Y=1420,1712
    for R,w,op in [(150,13,.5),(143,5,.55),(157,3,.45)]: o.append(f'<circle cx="{X}" cy="{Y}" r="{R}" fill="none" stroke="#C49A6C" stroke-width="{w}" opacity="{op}" stroke-dasharray="{R*4.4:.0f} {R*.35:.0f} {R*1.5:.0f} 0" filter="url(#wob)"/>')
    for _ in range(9): a=r.uniform(0,360); o.append(ci(*pol(X,Y,r.uniform(165,250),a),r.uniform(2,8),'#C49A6C','opacity=".5"'))
    # red pencil
    o+=['<g filter="url(#wob)">',pa('M1160,1402 C1290,1364 1610,1368 1650,1410 C1684,1450 1500,1474 1370,1470 C1230,1466 1130,1452 1150,1410 C1160,1392 1200,1384 1240,1380',s='#E08079',w=5),pa('M1656,1400 C1700,1370 1720,1350 1744,1322 M1744,1322 l-26,6 M1744,1322 l-4,27',s='#E08079',w=5),
        f'<g transform="translate(1530,1300) rotate(-6)">{tx(0,0,"it works!",54,"#E08079","Segoe Print")}</g>','</g>']
    return '<defs><filter id="wob"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter></defs>'+''.join(o)

def chalkboard():
    c,y,p,b,g='#D5DED8','#E6D27C','#E8A5B2','#9CCBE2','#A6D4A8'; F='Segoe Print'; o=[]
    defs='''<defs><filter id="ch" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="2" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3.2 2.35" result="m"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4" result="d"/><feComposite in="d" in2="m" operator="in"/></filter>
    <filter id="sm" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0022 .006" numOctaves="4" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 .82 0 0 0 0 .9 0 0 0 0 .86 .0 .55 0 0 -.19"/></filter></defs>'''
    o+=['<rect width="1920" height="1920" fill="#2B3B36"/>','<rect width="1920" height="1920" filter="url(#sm)" opacity=".28"/>','<g filter="url(#ch)">']
    L=lambda d,k=c,w=5,x='':pa(d,s=k,w=w,x=x); T=lambda x,yy,t,s,k=c,e='':tx(x,yy,t,s,k,F,e)
    # sorting curves
    o+=[L('M1240,1700 V1330 M1240,1700 H1700 M1228,1350 L1240,1326 L1252,1350 M1680,1688 L1704,1700 L1680,1712'),L('M1246,1692 C1360,1680 1430,1560 1470,1350',p),L('M1246,1692 C1420,1640 1560,1540 1660,1440',y),L('M1246,1692 C1300,1640 1500,1622 1680,1610',b),T(1482,1378,'n²',44,p),T(1652,1424,'n log n',36,y),T(1690,1600,'log n',34,b),T(1264,1756,'input',30)]
    # binary tree
    N={'8':(1000,1260),'3':(880,1370),'11':(1120,1370),'1':(810,1490),'6':(950,1490),'14':(1190,1490),'4':(900,1610),'7':(1000,1610)}
    for a,b_ in [('8','3'),('8','11'),('3','1'),('3','6'),('11','14'),('6','4'),('6','7')]:
        (x1,y1),(x2,y2)=N[a],N[b_]; k=36/math.hypot(x2-x1,y2-y1); o.append(ln(x1+(x2-x1)*k,y1+(y2-y1)*k,x2-(x2-x1)*k,y2-(y2-y1)*k,c,5))
    for k,(x,yy) in N.items(): hot=k in '836' or k=='7'; o+=[ci(x,yy,34,'none',f'stroke="{y if hot else c}" stroke-width="5"'),T(x,yy+13,k,34,y if hot else c,'text-anchor="middle"')]
    # rocket and notes
    o+=['<g transform="translate(1690,1080) rotate(24)">',L('M0,-120 C44,-80 50,0 36,60 H-36 C-50,0 -44,-80 0,-120Z'),ci(0,-36,18,'none',f'stroke="{b}" stroke-width="5"'),L('M-36,20 L-70,74 L-34,60 M36,20 L70,74 L34,60',p),L('M-18,70 C-14,110 -8,120 0,150 C8,120 14,110 18,70',y),'</g>',L('M1590,1300 C1560,1330 1530,1346 1490,1352',c,4,'stroke-dasharray="4 16"')]
    o+=[T(1130,1120,'while (!done) learn();',44,g),L('M1132,1146 C1300,1134 1480,1150 1610,1138',g,4),T(560,1770,'P = NP ?',46,p),T(250,1640,'0.1 + 0.2 = 0.30000000000000004',30),T(1360,960,'λx. x x',50,b),T(1490,820,'// TODO: sleep',38,y)]
    o+=['</g>']
    # wooden tray with chalk and eraser
    o+=[re(0,1838,S,82,'#5B422C'),re(0,1838,S,9,'#76573B'),re(0,1872,S,3,'#4C3724'),re(1040,1816,150,24,'#A9B5AD',11),re(1215,1819,110,22,'#B78590',10),re(1350,1820,84,20,'#B7A968',10),re(1560,1786,230,54,'#6B3F32',10),re(1560,1818,230,24,'#8C8F86',4)]
    return defs+''.join(o)

def orbit():
    r=random.Random(21); o=['<rect width="1920" height="1920" fill="#000"/>']; X,Y,R=1420,1450,330
    for _ in range(170): x,y=r.uniform(0,S),r.uniform(0,S); o.append(ci(x,y,r.choice([1.2,1.2,1.7,2.4]),r.choice(['#4A4A50','#5B5348','#3F4A55'])))
    for x,y in [(520,1180),(980,860),(1760,980),(240,1560),(1180,560)]: o.append(pa(f'M{x},{y-13} Q{x},{y} {x+13},{y} Q{x},{y} {x},{y+13} Q{x},{y} {x-13},{y} Q{x},{y} {x},{y-13}','#7A6E5C'))
    tilt=-16
    o.append(f'<g transform="rotate({tilt} {X} {Y})">')
    for a,b in [(860,250),(1080,330),(1310,420)]: o.append(f'<ellipse cx="{X}" cy="{Y}" rx="{a}" ry="{b}" fill="none" stroke="#2B2930" stroke-width="2.4" stroke-dasharray="2 10" stroke-linecap="round"/>')
    ring=lambda half:''.join(f'<path d="M{X-a},{Y} A{a},{b} 0 0 {half} {X+a},{Y}" fill="none" stroke="{c}" stroke-width="{w}"/>' for a,b,c,w in [(440,96,'#6B4A33',26),(482,106,'#8A6240',30),(520,115,'#3E2C22',10),(552,122,'#75543A',22),(592,131,'#4C382B',8)])
    o.append(ring(1))
    o.append(f'<clipPath id="pl"><circle cx="{X}" cy="{Y}" r="{R}"/></clipPath><g clip-path="url(#pl)">')
    bands=['#7A3A1E','#9A4B22','#B96A2E','#A95526','#C48240','#8C3F20','#B2602B','#9A4B22','#6E3320','#84401F','#5B2A1C']; hh=2*R/len(bands)
    for i,c in enumerate(bands):
        y=Y-R+i*hh; d=f'M{X-R},{y:.0f} '+' '.join(f'q{R/6:.0f},{(-1)**k*(9+3*(i%3))} {R/3:.0f},0' for k in range(6)); o.append(pa(d+f' V{Y+R} H{X-R}Z',c))
    o+=[f'<ellipse cx="{X+90}" cy="{Y+96}" rx="66" ry="30" fill="#C48240"/><ellipse cx="{X+90}" cy="{Y+96}" rx="44" ry="17" fill="#8C3F20"/>',
        f'<path d="M{X},{Y-R} A{R},{R} 0 0 1 {X},{Y+R} A{R*1.32:.0f},{R*1.32:.0f} 0 0 0 {X},{Y-R}Z" fill="#000" opacity="0"/>',f'<path fill-rule="evenodd" d="M{X-R*2},{Y-R*2} H{X+R*2} V{Y+R*2} H{X-R*2}Z M{X-120-R*1.16},{Y-70} a{R*1.16},{R*1.16} 0 1 0 {R*2.32},0 a{R*1.16},{R*1.16} 0 1 0 {-R*2.32},0Z" fill="#140A08" opacity=".62"/></g>']
    o.append(ring(0))
    def on(a,b,t): return X+a*math.cos(math.radians(t)),Y+b*math.sin(math.radians(t))
    def planet(x,y,R_,c,c2,extra=''): return ci(x,y,R_,c)+f'<path d="M{x},{y-R_} A{R_},{R_} 0 0 1 {x},{y+R_} A{R_*1.5},{R_*1.5} 0 0 0 {x},{y-R_}Z" fill="{c2}"/>'+extra
    x,y=on(860,250,198); o.append(planet(x,y,44,'#3F7F92','#23505F',f'<path d="M{x-40},{y-10} q20,-12 34,0 t26,2 M{x-36},{y+16} q16,8 30,0" stroke="#6FA7B3" stroke-width="6" fill="none" stroke-linecap="round"/>'))
    x,y=on(1080,330,236); o.append(planet(x,y,62,'#8A74B8','#54447A')+f'<path d="M{x-60},{y-8} C{x-150},{y+4} {x-110},{y+30} {x},{y+26} C{x+110},{y+22} {x+140},{y-4} {x+61},{y-12}" fill="none" stroke="#B3A2D8" stroke-width="8" stroke-linecap="round"/>')
    x,y=on(1310,420,214); o.append(planet(x,y,34,'#B0482F','#6E2A1C',ci(x-10,y-6,7,'#8A3524')+ci(x+4,y+12,5,'#8A3524')))
    x,y=on(860,250,318); o.append(planet(x,y,26,'#A8A296','#625E56',ci(x-8,y-5,6,'#7E796F')+ci(x-2,y+10,4,'#7E796F')))
    o.append('</g>')
    # a small probe passing by
    o.append('<g transform="translate(900,1700) rotate(-28)" stroke="#8C877C" stroke-width="4" fill="none"><rect x="-16" y="-16" width="32" height="32" rx="6" fill="#3A372F"/><path d="M-16,0 H-34 M16,0 H34"/><rect x="-92" y="-14" width="58" height="28" fill="#27404C"/><rect x="34" y="-14" width="58" height="28" fill="#27404C"/><path d="M-72,-14 v28 M-54,-14 v28 M54,-14 v28 M72,-14 v28" stroke-width="2.4"/><path d="M-14,-30 A18,14 0 0 0 14,-30 M0,-24 V-16"/></g>')
    return ''.join(o)
