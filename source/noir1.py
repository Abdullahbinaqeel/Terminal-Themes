# Pitch-black versions of the coloured themes, part 1. Same subjects, drawn in one colour with thin lines.
import math,random
import numpy as np
import art1,art2
from ink import *

def redline():
    o=[]
    def gauge(cx,cy,r,n,red,needle,label,unit,big=True):
        a0,a1=140,400; Z=lambda v:a0+(a1-a0)*v/n; hot=(lambda v:v>=red) if big else (lambda v:v<=red)
        g=[C(cx,cy,r*1.17,12,95,2)]+[L(*pol(cx,cy,r*1.115,k*2),*pol(cx,cy,r*1.155,k*2),58,1.2) for k in range(180)]+[C(cx,cy,r*1.1,5,130,2),C(cx,cy,r*1.06,3,50,1.3)]
        g+=[L(*pol(cx,cy,r*.17,k*2.5),*pol(cx,cy,r*(.5+.05*(k%3)),k*2.5),15+7*(k%2),1.1) for k in range(144)]+[C(cx,cy,r*q,None,t,1.2) for q,t in ((.6,34),(.62,22),(.36,24))]
        b0,b1=(Z(red),a1) if big else (a0,Z(red)); m=int((b1-b0)/1.1)
        g.append(G([pol(cx,cy,r*1.0,b0+(b1-b0)*i/40) for i in range(41)]+[pol(cx,cy,r*.9,b1-(b1-b0)*i/40) for i in range(41)],38,170,1.8)); g+=[L(*pol(cx,cy,r*.905,b0+(b1-b0)*i/m),*pol(cx,cy,r*.995,b0+(b1-b0)*(i+.9)/m),110,1.2) for i in range(m)]
        g.append(P(arc(cx,cy,r*1.0,a0,a1),None,100,1.6)); sub=10 if big else 8
        for i in range(n*sub+1):
            v=i/sub; M=i%sub==0; h=i%(sub//2)==0; g.append(L(*pol(cx,cy,r*(.85 if M else .9 if h else .945),Z(v)),*pol(cx,cy,r*.995,Z(v)),200 if hot(v) and M else 150 if M else 95,3.4 if M else 1.8 if h else 1.2))
            if M: x,y=pol(cx,cy,r*.72,Z(v)); g.append(X(x,y+r*.06,i//sub if big else {0:'E',n:'F'}.get(i//sub,''),r*.17,70 if hot(v) else 26,190 if hot(v) else 130,1.6,x_='font-weight="700" font-style="italic"'))
        t=Z(needle); g+=[G([pol(cx,cy,r*.93,t),pol(cx,cy,r*.04,t+90),pol(cx,cy,r*.24,t+180),pol(cx,cy,r*.04,t-90)],90,230,1.8),L(*pol(cx,cy,r*.2,t+180),*pol(cx,cy,r*.9,t),230,1.2),C(cx,cy,r*.145,14,140,2),C(cx,cy,r*.12,20,70,1.4),C(cx,cy,r*.05,40,150,1.6)]
        g+=[C(*pol(cx,cy,r*.092,k*60+t),r*.012,60,None) for k in range(6)]
        g+=[X(cx,cy+r*.36,label,r*.085,90,x_='letter-spacing="3"'),X(cx,cy+r*.45,unit,r*.055,64,x_='letter-spacing="2"')]
        if big:
            for i,ch in enumerate('024816'): g+=[R(cx-111+i*37,cy+r*.52,35,46,10,80,1.3,3),X(cx-93.5+i*37,cy+r*.52+34,ch,32,100)]
            g+=[X(cx+126,cy+r*.52+32,'km',20,60,a='start')]
        return ''.join(g)
    big=(1390,1450); o.append(gauge(*big,430,9,7,4.6,'RPM','x 1000')); o.append(gauge(660,1650,195,4,.5,2.7,'FUEL','UNLEADED',False))
    for i in range(9): x,y=pol(*big,552,-122+i*8); o+=[C(x,y,18,8+i*7,70+i*13,1.6),C(x,y,11,14+i*9,60+i*12,1.2)]
    # a race track above
    t=cr([(980,760),(1130,790),(1300,740),(1420,770),(1640,740),(1770,640),(1720,520),(1600,540),(1540,630),(1430,610),(1450,480),(1360,400),(1230,430),(1210,560),(1100,600),(1000,520),(900,560),(890,690)],20,True); d=dpath(t,True)
    o+=[P(d,None,80,22),P(d,None,9,18.6),P(d,None,44,1.3,'stroke-dasharray="14 12"')]
    for x,y,n in [(1812,640,'3'),(1716,486,'4'),(1500,680,'5'),(1340,366,'7'),(1064,640,'9'),(850,630,'11')]: o+=[C(x,y,17,6,60,1.3),X(x,y+7,n,20,80)]
    for a in range(2):
        for b in range(6): o.append(R(1204+a*7,749+b*5,7,5,120 if (a+b)%2 else 8))
    return ''.join(o)

def blueprint():
    s=art1.blueprint(); s=s.replace('<rect width="1920" height="1920" fill="#123C78"/>','')
    s=swap(s,{'#123C78':(4,None),'#174584':(17,None),'#8FB6E6':(92,None)},{'#8FB6E6':128,'#3E6CA9':54,'#285693':17,'#1B4785':8},.62)
    o=[s]; xr,xf,wy=850,1560,1562
    for x in (xr,xf):
        o+=[C(x,wy,92,None,70,1.2),C(x,wy,86,None,46,1.1),C(x,wy,50,None,58,1.1,'stroke-dasharray="3 7"')]+[L(*pol(x,wy,88,k*6),*pol(x,wy,95,k*6+3),66,1.1) for k in range(60)]+[C(*pol(x,wy,10,k*72),2.4,80) for k in range(5)]
    d='M 1016,1326 C 1080,1294 1172,1290 1246,1310 C 1290,1324 1328,1354 1356,1388 L 1006,1392 C 960,1392 930,1390 904,1386 C 940,1364 976,1344 1016,1326 Z'
    o.append(clip('gl',d,''.join(L(900+i*16,1400,980+i*16,1290,28,1.1) for i in range(32))))
    # inside the car: seat, steering wheel, engine at the back, all dashed as hidden lines
    H='stroke-dasharray="9 6"'
    o+=[P('M1090,1560 C1064,1500 1060,1440 1072,1410 C1080,1396 1100,1398 1104,1412 C1112,1450 1120,1490 1128,1514 L1222,1506 C1240,1508 1242,1530 1226,1540 L1120,1566Z',None,64,1.4,H),E(1282,1450,12,50,None,64,1.4,18,H),P('M1290,1452 L1370,1500',None,56,1.4,H),
        R(716,1500,110,54,None,58,1.4,8,H)]+[L(732+i*16,1500,732+i*16,1554,42,1.1) for i in range(6)]+[C(772,1484,15,None,58,1.3,H),P('M1640,1500 C1600,1486 1560,1484 1536,1488',None,44,1.3),P('M1500,1416 C1560,1424 1620,1436 1660,1456',None,60,1.3),P('M742,1540 h-44 M742,1552 h-40',None,80,1.4)]
    for i in range(7): o.append(P(f'M{728+i*17},{1442-i*5} l34,-3',None,70,1.2))
    return ''.join(o)

def touge():
    rnd=random.Random(5); o=[stars(110,5,1000)]
    mx,my,mr=1500,1010,168; o+=[C(mx,my,mr,20,140,2),C(mx,my,mr+44,None,26,1.3),C(mx,my,mr+62,None,14,1.2)]
    o.append(clip('mo',f'M{mx-mr},{my} a{mr},{mr} 0 1 0 {2*mr},0 a{mr},{mr} 0 1 0 {-2*mr},0',''.join(C(mx+a,my+b,q,8,50,1.3)+P(arc(mx+a,my+b,q*.7,20,130),None,34,1.1) for a,b,q in [(-70,-50,36),(40,-90,24),(70,20,44),(-30,60,28),(-110,30,18),(10,-10,14),(96,-60,13),(30,120,22)])+''.join(L(mx-mr,my-mr+i*9,mx-mr*.2-(i%4)*22,my-mr+i*9,20,1) for i in range(40))))
    # the mountain: folds run down from the peak
    top=(1080,1085); L0=cr([(300,1600),(520,1510),(720,1400),(880,1260),(1000,1130),(1050,1082),(1080,1074)],14); R0=cr([(1080,1074),(1116,1084),(1170,1140),(1290,1270),(1440,1400),(1620,1510),(1840,1600)],14)
    folds=[]
    for i in range(34):
        u=(i+.5)/34; x1=360+u*1420; q=(x1-1080)/720; r=random.Random(i); x0=1080+q*70+r.uniform(-8,8); y0=1096+abs(q)*60+r.uniform(0,40); y1=1590-r.uniform(0,40); p=[(x0,y0)]
        for k in range(1,6): t=k/5; p.append((x0+(x1-x0)*t**1.05+r.uniform(-16,16),y0+(y1-y0)*(t**(.86+abs(q)*.5))))
        folds.append(Q(p,44+30*(i%3==0),1.2))
    m_=dpath(np.vstack([L0,R0]),True); o+=[P(m_,13,140,2),clip('mt',m_,''.join(folds))]
    o.append(P('M 1000,1130 L 1050,1082 C 1066,1070 1096,1070 1116,1084 L 1170,1140 L 1236,1212 L 1196,1192 L 1172,1244 L 1128,1186 L 1094,1262 L 1054,1190 L 1010,1236 L 976,1194 L 926,1214 Z',38,150,1.7))
    for a,b,c,d in [(1070,1090,1052,1180),(1090,1088,1096,1230),(1110,1096,1130,1172),(1130,1112,1178,1210),(1044,1100,1006,1200)]: o.append(L(a,b,c,d,62,1.1))
    def pine(x,y,h,f,l):
        g=''; n=5
        for k in range(n):
            w=h*(.09+.055*k); a=y-h+h*k*.17; b=a+h*.27; g+=G([(x,a),(x-w*.5,a+(b-a)*.62),(x-w*.36,a+(b-a)*.6),(x-w,b),(x-w*.3,b-h*.03),(x,b+h*.01),(x+w*.3,b-h*.03),(x+w,b),(x+w*.36,a+(b-a)*.6),(x+w*.5,a+(b-a)*.62)],f,l,1.2)
        return L(x,y-h*.05,x,y+h*.06,l,2)+g
    def ridge(y,amp,f,l,sd):
        r=random.Random(sd); p=[(-40+i*84,y+r.uniform(-amp,amp)+36*math.sin(i*.33+sd)) for i in range(25)]; c=cr(p,8); return G(np.vstack([c,[(1980,1980),(-40,1980)]]),f,l,1.6)
    o.append(ridge(1505,30,10,88,2)); o+=[pine(i*40+rnd.uniform(-12,12),1590+30*math.sin(i*.17+2)+rnd.uniform(-6,26),rnd.uniform(66,120),13,80) for i in range(49)]; o.append(ridge(1618,12,5,80,7))
    c=cr([(1230,1604,5),(1330,1610,9),(1420,1624,14),(1440,1642,19),(1340,1658,25),(1130,1672,32),(960,1692,40),(930,1720,50),(1060,1750,62),(1330,1778,78),(1560,1816,96),(1720,1874,122),(1850,1990,160)],24)
    xy,w=c[:,:2],c[:,2:]; n=nor(xy)*[1,.62]
    e=lambda k:xy+n*w*k
    o+=[G(np.vstack([e(.62),e(-.62)[::-1]]),6,120,1.8),V(e(.52),60,1.2),V(e(-.52),60,1.2)]
    for i in range(0,len(c)-9,12): o.append(G(np.vstack([e(.03)[i:i+6],e(-.03)[i:i+6][::-1]]),90,130,1))
    rail=xy-n*w*.74; h=np.stack([0*w[:,0],-w[:,0]*.34],1); a=slice(60,250); o+=[V((rail+h)[a],84,1.5),V((rail+h*.62)[a],70,1.3)]+[L(*rail[i],*(rail+h*1.1)[i],80,1.5) for i in range(60,250,7)]
    car=(E(0,3,70,9,3)+P('M-54,0 V-25 C-54,-33 -48,-38 -41,-40 L-29,-63 C-27,-67 -23,-69 -18,-69 H18 C23,-69 27,-67 29,-63 L41,-40 C48,-38 54,-33 54,-25 V0 Z',22,170,1.9)+P('M-34,-41 L-25,-61 H25 L34,-41 Z',8,120,1.4)+''.join(L(-30+i*9,-43,-22+i*7.4,-60,40,1) for i in range(7))
      +P('M-61,-47 H61 V-41 H-61 Z',34,160,1.5)+P('M-44,-41 l4,8 M44,-41 l-4,8',None,120,1.5)+R(-49,-31,25,11,110,220,1.4,4)+R(24,-31,25,11,110,220,1.4,4)+R(-41,-28,8,5,220)+R(33,-28,8,5,220)+R(-14,-25,28,11,14,130,1.3,2)+L(-52,-15,52,-15,100,1.3)+P('M-50,-13 H50 L46,-3 H-46Z',14,100,1.3)+C(-30,-5,4,6,140,1.3)+C(30,-5,4,6,140,1.3)+R(-50,-3,18,11,8,110,1.4,3)+R(32,-3,18,11,8,110,1.4,3)+''.join(L(-46+i*4,-1,-46+i*4,6,60,1)+L(36+i*4,-1,36+i*4,6,60,1) for i in range(4)))
    o.append(gr(car,1400,1790,-2,1.75)); o+=[pine(x,1940,h,5,l) for x,h,l in [(1856,470,112),(1752,330,96),(56,300,96),(176,210,84),(300,150,70)]]
    return ''.join(o)

def flower(x,y,r,n=8,k=1.,seed=0):   # painted flower: three rings of petals with veins
    o=''
    for ring,(a,b,w) in enumerate([(1,.12,.30),(.74,.1,.27),(.46,.08,.2)]):
        for i in range(n):
            t=i*360/n+(180/n if ring%2 else 0)+seed; g=P(f'M{r*b},0 C{r*a*.4},{-r*w*1.2} {r*a*.86},{-r*w*1.1} {r*a},0 C{r*a*.86},{r*w*1.1} {r*a*.4},{r*w*1.2} {r*b},0Z',(16+11*ring)*k,(96+22*ring)*k,1.5)
            if r>30: g+=''.join(P(f'M{r*b},0 Q{r*a*.5},{q*r*w*.8} {r*a*.84},{q*r*w*.36}',None,(44+12*ring)*k,1) for q in (-1,0,1))
            o+=gr(g,x,y,t)
    return o+C(x,y,r*.14,40*k,150*k,1.5)+''.join(C(*pol(x,y,r*.09,i*60),r*.022,130*k) for i in range(6))

def truckart():
    o=[]; Xc,Y=1360,1750
    def feather(ln,w,k):
        g=P(f'M0,0 C{-w*.5},{-ln*.4} {-w*1.05},{-ln*.86} {-w*.72},{-ln-w*.5} C{-w*.4},{-ln-w*1.25} {w*.4},{-ln-w*1.25} {w*.72},{-ln-w*.5} C{w*1.05},{-ln*.86} {w*.5},{-ln*.4} 0,0Z',9*k,58*k,1.3)
        for i in range(24):
            t=.36+i*.6/23; q=w*(.2+.72*((t-.3)/.66)**.8)
            for s in (-1,1): g+=P(f'M0,{-ln*t:.0f} Q{s*q*.5:.1f},{-ln*t-ln*.03:.0f} {s*q:.1f},{-ln*t-ln*.075:.0f}',None,38*k,1)
        g+=L(0,0,0,-ln+w*.6,96*k,1.6)
        for a,b,dy,f,l in [(.62,.84,0,20,122),(.47,.62,.1,10,84),(.33,.42,.18,52,160),(.17,.2,.26,8,120)]: g+=E(0,-ln+w*dy,w*a,w*b,f*k,l*k,1.5)
        return g
    for r,n,w,a0,a1,k in [(640,21,58,-104,104,.8),(520,18,54,-99,99,.92),(395,15,48,-95,95,1.04),(280,12,40,-90,90,1.12)]: o+=[gr(feather(r,w,k),Xc,Y,a0+(a1-a0)*i/(n-1)) for i in range(n)]
    # body with small feathers, head and crown
    d=f'M{Xc-104},{Y+190} C{Xc-160},{Y+40} {Xc-64},{Y-50} {Xc-46},{Y-136} C{Xc-38},{Y-206} {Xc+44},{Y-210} {Xc+48},{Y-140} C{Xc+50},{Y-60} {Xc+148},{Y+40} {Xc+104},{Y+190}Z'
    o+=[P(d,20,170,2.2),clip('pb',d,''.join(P(f'M{Xc-170+i*22+(11 if j%2 else 0)},{Y-104+j*17} a11,14 0 0 0 22,0',20+j%2*6,58+j*3,1.2)+L(Xc-159+i*22+(11 if j%2 else 0),Y-102+j*17,Xc-159+i*22+(11 if j%2 else 0),Y-94+j*17,40,1) for j in range(17) for i in range(16)))]
    for a in (-34,-20,-7,7,20,34): t=pol(Xc-2,Y-186,78,a-90); o+=[L(Xc-2,Y-186,*t,130,1.4),gr(P('M0,8 C-12,0 -10,-16 0,-24 C10,-16 12,0 0,8Z',36,170,1.4)+C(0,-8,3.4,150),*t,a)]
    o+=[P(f'M{Xc-44},{Y-140} C{Xc-52},{Y-140} {Xc-74},{Y-132} {Xc-92},{Y-120} C{Xc-70},{Y-122} {Xc-54},{Y-124} {Xc-42},{Y-124}Z',44,170,1.6),P(f'M{Xc-40},{Y-152} C{Xc-24},{Y-170} {Xc+2},{Y-168} {Xc+14},{Y-150} C{Xc-4},{Y-136} {Xc-26},{Y-134} {Xc-40},{Y-152}Z',10,130,1.4),C(Xc-16,Y-152,9,60,200,1.5),C(Xc-18,Y-153,3.6,220)]
    # painted border
    o+=[L(0,1866,S,1866,110,1.8),L(0,1873,S,1873,60,1.2)]
    for i in range(33):
        x=i*60+20; o+=[P(f'M{i*60},1866 a30,32 0 0 1 60,0',8,100,1.5),P(f'M{i*60+9},1866 a21,22 0 0 1 42,0',16,64,1.2),C(i*60+30,1857,4,90),G([(x,1877),(x+20,1897),(x,1917),(x-20,1897)],14,110,1.5),G([(x,1886),(x+11,1897),(x,1908),(x-11,1897)],34,90,1.2),C(x+30,1897,5,50,110,1.2)]
    # vine with flowers
    for d in ['M760,1580 C740,1680 660,1730 520,1750','M700,1520 C640,1560 600,1600 580,1660','M1806,1000 C1880,1060 1900,1140 1870,1220','M1790,840 C1740,880 1760,910 1806,930','M770,1430 C800,1340 880,1290 930,1210']: o.append(P(d,None,84,2.2))
    for x,y,a,q in [(690,1690,200,80),(640,1590,140,70),(1870,1180,70,76),(740,1640,30,60),(610,1730,160,70),(850,1310,-20,74),(812,1360,190,64),(900,1262,210,60),(1880,1080,30,60),(596,1636,80,56)]: o.append(leaf(x,y,q,a))
    for i,(x,y,r) in enumerate([(1806,980,96),(944,1170,66),(764,1480,84),(530,1740,58),(1770,740,64),(330,1740,40),(1560,900,40)]): o.append(flower(x,y,r,8,1,i*9))
    return ''.join(o)

def motherboard():
    s=art1.motherboard().replace('<rect width="1920" height="1920" fill="#0B3B2A"/>','')
    s=swap(s,{'#8E6E26':(34,104),'#0B3B2A':(0,None),'#0A1512':(8,118),'#101D19':(12,44),'#22332D':(6,70),'#56756A':(74,None),'#111F1A':(12,50),'#1A2C26':(20,None),'#26382F':(6,80),'#7D9C8F':(110,None),'#7FA892':(66,None),'#1C2C39':(8,110),'#6F7D86':(24,84),'#14110D':(4,70),'#062418':(0,96)},
        {'#145239':30,'#1A6146':44,'#23704F':66,'#2C463C':80,'#53616A':70},.5,1.5)
    x,y,h=1400,1370,190; o=[s]   # etched rings and fine lines on the main chip
    o+=[R(x-h+24+i*7,y-h+24+i*7,2*(h-24-i*7),2*(h-24-i*7),None,30-i*2,1,6) for i in range(8)]+[C(*p,4,60) for p in [(x-150,y-150),(x+150,y-150),(x+150,y+150)]]
    for i in range(12): o.append(L(1000+i*17,868,1000+i*17,876,40,1)); 
    return ''.join(o)

def printout():
    o=[]; x0,x1,yt,yb=1040,1720,800,1560
    # sheet that comes out of the printer, folded over at the top
    o.append(G([(x0,yt),(x1,yt),(x1,yb),(x0,yb)],5,110,1.8))
    for i in range(0,16,2): o.append(R(x0+44,yt+36+i*46,x1-x0-88,46,13))
    for x in (x0+44,x1-44): o.append(L(x,yt,x,yb,40,1.2,'stroke-dasharray="5 6"'))
    for y in range(yt+24,yb,34):
        for x in (x0+22,x1-22): o.append(C(x,y,7,0,74,1.3))
    txt=['IDENTIFICATION DIVISION.','PROGRAM-ID.  HELLO.','ENVIRONMENT DIVISION.','DATA DIVISION.','PROCEDURE DIVISION.','MAIN-LINE.','    DISPLAY "HELLO, WORLD".','    PERFORM GOOD-WORK','        UNTIL IT-IS-DONE.','    STOP RUN.','','* 11 LINES   0 ERRORS','* HELLO, WORLD']
    for i,l in enumerate(txt): o.append(X(x0+66,yt+70+i*46,l.replace(' ','&#160;'),32,74 if i<11 else 120,font='Consolas',a='start'))
    c=cr([(x0,yt),(x0+6,yt-40),(x0+26,yt-66),(x0+60,yt-76)],10); r=c+[x1-x0,0]
    o+=[P(f'M{x0},{yt} C{x0},{yt-60} {x0+20},{yt-84} {x0+56},{yt-84} L{x1+40},{yt-84} C{x1+10},{yt-84} {x1},{yt-60} {x1},{yt}Z',10,110,1.8),L(x0+20,yt-54,x1+8,yt-54,30,1),L(x0+8,yt-28,x1+2,yt-28,30,1),P(f'M{x1+40},{yt-84} C{x1+66},{yt-80} {x1+70},{yt-40} {x1+46},{yt-8} L{x1},{yt-2}',7,90,1.6)]
    # the machine
    o+=[P('M900,1560 L960,1500 H1800 L1860,1560Z',14,120,1.9),P('M1000,1548 L1024,1520 H1736 L1760,1548Z',0,96,1.6),P(f'M1030,1548 V1500 H1730 V1548Z',5,70,1.2),R(880,1560,1000,250,10,140,2.2,18),R(894,1574,972,222,None,38,1.2,12),L(880,1640,1880,1640,80,1.4),L(880,1647,1880,1647,36,1.1)]
    o+=[X(930,1616,'LINE PRINTER',30,96,x_='letter-spacing="6"',a='start'),X(1290,1616,'MODEL 1403',22,60,x_='letter-spacing="4"',a='start')]
    for i in range(30): o.append(R(930+i*15,1676,7,96,3,58,1.1,3))
    for i,n in enumerate(['ONLINE','FORM','LINE']): o+=[R(1440+i*136,1690,116,46,18,110,1.6,8),R(1448+i*136,1697,100,32,None,44,1.1,5),X(1498+i*136,1764,n,18,66,x_='letter-spacing="2"')]
    o+=[C(1470,1606,8,140,200,1.4),C(1500,1606,8,20,90,1.4),C(1530,1606,8,20,90,1.4),R(1720,1590,120,30,4,80,1.3,4)]+[L(1728+i*8,1594,1728+i*8,1616,44,1) for i in range(14)]
    # paper knob on the left side
    o+=[R(838,1586,42,96,16,120,1.7,6)]+[L(838,1592+i*7,880,1592+i*7,58,1.1) for i in range(13)]+[R(824,1610,14,48,10,90,1.4,3)]+[R(930+i*760,1810,120,18,8,90,1.5,4) for i in range(2)]
    # a pile of folded paper on the floor
    for i in range(9): y=1826-i*13; d=8 if i%2 else -8; o.append(G([(330+d,y),(760+d,y),(800+d,y-26),(370+d,y-26)],6+i,60+i*8,1.3))
    y=1826-104; o+=[X(420+j*8,y-8-j*0,'',10) for j in range(0)]+[L(400,y-9,700,y-9,40,1.1),L(414,y-17,640,y-17,40,1.1),L(0,1828,S,1828,56,1.5)]
    o+=[P('M770,1726 C830,1660 850,1720 880,1650',None,80,1.6),P('M800,1700 C860,1640 868,1690 884,1630',None,50,1.2)]
    # punched card
    g=P('M18,0 H300 V130 H0 V18Z',8,96,1.6); q=random.Random(4)
    for r_ in range(8):
        for i in range(22): g+=R(14+i*12.6,20+r_*13,6,9,46 if q.random()<.3 else 0,40,.9)
    o.append(gr(g,470,1420,-14)); o.append(gr(g,560,1500,8))
    return ''.join(o)

def chalkboard():
    s=art1.chalkboard(); i=s.index('<rect width="1920" height="1920" fill="#2B3B36"/>'); j=s.index('<g filter="url(#ch)">'); s=s[:i]+s[j:]; s=s[:s.index('<rect x="0.0" y="1838.0"')]
    c={k:(v,None) for k,v in {'#D5DED8':120,'#E6D27C':150,'#E8A5B2':112,'#9CCBE2':100,'#A6D4A8':120}.items()}
    s=swap(s,c,{k:v[0] for k,v in c.items()},.62); o=[s,'<g filter="url(#ch)">']
    # more of the lesson: a circle with its angle, a neural net, a small robot arm of vectors
    k=(560,1180); o+=[C(*k,150,None,96,3),L(k[0]-190,k[1],k[0]+190,k[1],70,2.4),L(k[0],k[1]-190,k[0],k[1]+190,70,2.4),L(*k,*pol(*k,150,-38),130,3),L(*pol(*k,150,-38),pol(*k,150,-38)[0],k[1],110,2.4,'stroke-dasharray="8 8"'),P(arc(*k,46,-38,0),None,120,2.6),X(k[0]+66,k[1]-14,'θ',30,120,font='Segoe Print'),X(k[0]+166,k[1]-44,'sin θ',30,96,font='Segoe Print',a='start'),X(k[0]+30,k[1]+240,'e<tspan dy="-14" font-size="28">iπ</tspan><tspan dy="14"> + 1 = 0</tspan>',46,120,font='Segoe Print')]
    N=[[(640+a*150,690+b*62+(31 if n==3 else 0)) for b in range(n)] for a,n in enumerate((3,4,3))]
    for a in range(2):
        for p in N[a]:
            for q in N[a+1]: o.append(L(*p,*q,42,1.6))
    o+=[C(*p,17,0,110,2.6) for c_ in N for p in c_]+['</g>']
    o+=[L(0,1838,S,1838,100,1.8),L(0,1847,S,1847,50,1.2),L(0,1874,S,1874,40,1.1)]+[L(i*64+(i*37)%40,1880+(i*13)%30,i*64+90+(i*37)%40,1880+(i*13)%30,18,1) for i in range(30)]
    for x,w,t in [(1040,150,130),(1215,110,96),(1350,84,76)]: o+=[R(x,1814,w,23,t*.24,t,1.6,11),E(x+w-9,1825.5,5,9,None,t*.7,1.2),L(x+12,1820,x+w-22,1820,t*.5,1)]
    o+=[R(1560,1784,230,30,24,120,1.7,8),R(1560,1810,230,27,10,96,1.5,3)]+[L(1572+i*14,1812,1572+i*14,1835,46,1.1) for i in range(16)]
    return ''.join(o)
