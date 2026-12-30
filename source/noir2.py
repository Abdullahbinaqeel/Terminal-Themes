# Pitch-black versions of the coloured themes, part 2.
import math,random
import numpy as np
import art1,art2
from ink import *
from noir1 import flower

def pocket():
    # the handheld itself, with the game running on its screen
    o=[]; r=random.Random(4)
    b='M-290,-440 C-290,-466 -276,-480 -250,-480 H250 C276,-480 290,-466 290,-440 V400 C290,460 230,500 170,500 H-250 C-276,500 -290,486 -290,460Z'
    g=[P(b,11,150,2.2),P('M-276,-436 C-276,-456 -266,-466 -246,-466 H246 C266,-466 276,-456 276,-436 V396 C276,450 222,486 166,486 H-246 C-266,486 -276,476 -276,456Z',None,40,1.2),L(-276,-420,276,-420,60,1.3)]
    g+=[L(-230,-420,-230,-466,60,1.2),L(230,-420,230,-466,60,1.2),P('M-236,-392 H236 C246,-392 250,-386 250,-378 V-30 C250,16 214,34 180,34 H-236 C-246,34 -250,30 -250,20 V-378 C-250,-386 -246,-392 -236,-392Z',5,120,1.8)]
    x0,y0,q=-185,-346,10; W,H=37,33; m=[[0]*W for _ in range(H)]
    def spr(x,y,rows,v):
        for j,s in enumerate(rows):
            for i,ch in enumerate(s):
                if ch!='.' and 0<=x+i<W and 0<=y+j<H: m[y+j][x+i]=v
    cl=['..###...','.######.','########']; ht=['##.##','#####','.###.','..#..']; spr(3,8,cl,1); spr(21,2,cl,1); spr(1,1,ht,3); spr(7,1,ht,3); spr(13,1,ht,1)
    spr(24,7,['..#.....#..','..##....##.','..#.....#..','.###...###.','.#####.###.','#.#.#.#.#.#','###########','###########','##.#####.##','###########','####...####','####...####','###.....###','###.....###','###.....###','###.....###','###.....###'],2)
    for x in range(W): h=int(24-3*math.sin(x/5+1)); [m.__getitem__(y).__setitem__(x,m[y][x] or 1) for y in range(h,28)]
    for x in range(W):
        for y in range(27,H): m[y][x]=3 if y==27 else (2 if (x+(y//2%2)*3)%6 and y%2 else 1)
    spr(8,16,['...###...','..#####..','..#.#.#..','..#####..','.#######.','#.#####.#','..#####..','..##.##..','.###.###.'],0); spr(8,18,['...###...','..#####..','..#.#.#..','..#####..','.#######.','#.#####.#','..#####..','..#...#..','.##...##.'],4); [spr(19+i*0,14+i*4,['.#.','###','.#.'],3) for i in range(2)]
    g.append(R(x0-6,y0-6,W*q+12,H*q+12,0,80,1.4,3))
    for y in range(H):
        for x in range(W):
            v=m[y][x]
            if v: g.append(R(x0+x*q+.8,y0+y*q+.8,q-1.6,q-1.6,[0,15,34,62,110][v],[0,34,72,120,200][v],1))
    g+=[X(-216,-364,'STEREO SOUND',13,60,a='start',x_='letter-spacing="2"'),C(-218,-200,7,150,220,1.4),X(-218,-176,'POWER',11,56),X(0,20,'POCKET',22,90,x_='letter-spacing="8" font-weight="700" font-style="italic"'),X(-262,72,'Pocket',34,70,120,1.2,a='start',x_='font-weight="700" font-style="italic"'),X(-130,72,'GAME',22,60,a='start',x_='letter-spacing="4"')]
    cross='M-26,-78 H26 V-26 H78 V26 H26 V78 H-26 V26 H-78 V-26 H-26Z'
    g+=[C(-160,206,104,6,54,1.3),gr(P(cross,22,150,2)+C(0,0,20,10,80,1.3)+''.join(gr(P('M0,-66 l10,14 h-20Z',12,90,1.2)+L(-14,-40,14,-40,60,1.1)+L(-14,-33,14,-33,44,1.1),0,0,k*90) for k in range(4)),-160,206)]
    g.append(gr(R(-118,-52,236,104,6,60,1.4,52),132,196,-25))
    for x,y,n in [(192,168,'A'),(72,224,'B')]: g+=[C(x,y,44,26,150,2),C(x,y,36,None,70,1.2),P(arc(x,y,28,190,280),None,110,1.4),X(x+20,y+76,n,24,90)]
    for i,n in enumerate(['SELECT','START']): x=-70+i*110; g.append(gr(R(-44,-14,88,28,8,54,1.2,14)+R(-34,-8,68,16,24,120,1.5,8),x,366,-25)); g.append(gr(X(0,0,n,15,60,x_='letter-spacing="2"'),x+16,404,-25))
    for i in range(6): g.append(gr(R(-6,-58,12,116,0,84,1.4,6),110+i*27,408-i*0,28))
    o.append(gr(''.join(g),1400,1405,7,.98))
    # link cable and a game card
    d='M1080,960 C960,820 760,860 720,1010 C680,1160 840,1220 860,1330 C876,1430 780,1470 700,1450'; o+=[P(d,None,96,11),P(d,None,8,7.6),P(d,None,34,1.2),gr(R(-34,-20,68,40,14,110,1.7,5)+R(34,-13,22,26,24,100,1.4,2)+''.join(L(-26+i*8,-20,-26+i*8,20,50,1.1) for i in range(5)),680,1448,190)]
    k=P('M-130,-150 H112 L130,-132 V150 H-130Z',11,140,2)+P('M-104,-96 H104 V110 H-104Z',5,96,1.5)+''.join(L(-130,-140+i*8,-104,-140+i*8,46,1.1)+L(104,-120+i*8,130,-120+i*8,46,1.1) for i in range(4))+X(0,-112,'POCKET  GAME',18,80,x_='letter-spacing="3"')+G([(-20,124),(20,124),(0,142)],20,90,1.3)
    k+=clip('lb','M-104,-96 H104 V110 H-104Z',C(36,-30,42,20,90,1.4)+''.join(L(-6,-60+i*9,80,-60+i*9,30,1) for i in range(9))+G([(-104,60),(-50,-14),(-24,20),(20,-34),(104,64),(104,110),(-104,110)],14,110,1.5)+''.join(L(-104,72+i*10,104,72+i*10,34,1) for i in range(5))+X(0,100,'DRAGON HILL',22,100,x_='font-weight="700"'))
    o.append(gr(k,700,1690,-13)); return ''.join(o)

def mecha():
    s=art2.mecha(); s=s[s.index('<polygon points="1550'):] if '<polygon points="1550' in s else s
    s=rx.sub(r'<polygon [^>]*stroke="#291B4A"[^>]*/>','',s).replace('<rect width="1920" height="1920" fill="#1C1135"/>','')
    F={'#4B3390':(30,None),'#3A2773':(21,None),'#2A1B57':(13,70),'#4F8F1E':(52,None),'#33611A':(30,80),'#B4560F':(40,None),'#7A3A10':(26,80),'#1A1038':(6,None),'#8F7A2A':(34,None),'#B59A35':(50,120),'#0E0820':(4,90),'#8CD62E':(150,210),'#C8F29A':(230,None),'#5A41A6':(24,None),'#5B4A8C':(62,None),'#8A4410':(18,64)}
    s=swap(s,F,{'#0E0820':150,'#5B4A8C':62},.36,1.4); o=[s]; X0=1400
    def m(fn): return ''.join(fn(k) for k in (1,-1))
    z=lambda k,x:X0+k*x
    # seams, rivets, vents and shading lines
    for p in [[(40,1040),(104,1052),(170,1122),(196,1190)],[(214,1258),(206,1390),(140,1476)],[(236,1140),(264,1236),(256,1352)],[(330,1182),(326,1290)],[(66,1340),(84,1420),(120,1404)],[(180,1668),(400,1614),(620,1662),(686,1770)],[(200,1720),(380,1668),(452,1716)],[(220,1900),(236,1790),(420,1760),(660,1850)]]: o.append(m(lambda k:V([(z(k,a),b) for a,b in p],72,1.2)))
    for x,y in [(150,1090),(212,1330),(172,1440),(280,1160),(284,1330),(340,1250),(210,1690),(420,1630),(600,1660),(660,1760),(250,1880),(480,1820),(620,1880)]: o.append(m(lambda k:C(z(k,x),y,5,6,96,1.2)+L(z(k,x)-3,y,z(k,x)+3,y,60,1)))
    for i in range(9): o.append(m(lambda k:L(z(k,250+i*5),1262+i*10,z(k,288+i*1),1252+i*10,50,1.1)))
    for i in range(16): o.append(m(lambda k:L(z(k,90+i*23),1158-i*20.5,z(k,96+i*22),1140-i*18-i*0,70,1.1)))
    for i in range(12): o.append(m(lambda k:L(z(k,488+i*16),1730+i*5,z(k,484+i*16),1768+i*4.4,70,1.2)))
    for i in range(7): o.append(m(lambda k:L(z(k,8+i*6.2),820+i*30,z(k,8+i*6.2),1060-i*4,56,1)))
    for i in range(6): o.append(m(lambda k:L(z(k,12+i*7),1322+i*7,z(k,14+i*6),1430-i*3,40,1)))
    for i in range(5): o.append(m(lambda k:L(z(k,104+i*10),1420+i*6-i*i,z(k,40+i*16),1524-i*9,44,1)))
    for i in range(20): o.append(m(lambda k:L(z(k,250+i*18),1900,z(k,262+i*18),1800+i*3,24,1)))
    # targeting rings behind the head
    ring=[C(X0,1262,q,None,t,1.2,x) for q,t,x in ((560,26,''),(574,40,'stroke-dasharray="3 9"'),(700,18,''))]+[L(*pol(X0,1262,560,a),*pol(X0,1262,560+(26 if a%30==0 else 12),a),44,1.2) for a in range(0,360,6)]
    return ''.join(ring)+''.join(o)

def kapow():
    o=[]; Xc,Y=1390,1440; r=random.Random(6)
    for i in range(84):   # speed lines
        a=i*360/84+r.uniform(-1.6,1.6); q=r.uniform(660,860); p=pol(Xc,Y,q,a); e=pol(Xc,Y,q+r.uniform(500,1500),a); n=(math.sin(math.radians(a)),-math.cos(math.radians(a))); w=r.uniform(3,10); o.append(G([p,(e[0]+n[0]*w,e[1]+n[1]*w),(e[0]-n[0]*w,e[1]-n[1]*w)],8,r.uniform(24,56),1.1))
    p=[]
    for i in range(32): q=540*(1+r.uniform(-.1,.14)) if i%2==0 else 540*.68; x,y=pol(0,0,q,i*360/32); p.append((Xc+x,Y+y*.76))
    sc=lambda k,dx=0,dy=0:[(Xc+(a-Xc)*k+dx,Y+(b-Y)*k+dy) for a,b in p]
    o+=[G(sc(1.0,24,28),6,70,1.5),G(sc(1),18,170,2.4),G(sc(.965),None,60,1.2),G(sc(.82),4,130,1.8),G(sc(.8),None,40,1.1)]
    d='M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in sc(.8))+'Z'; dots=''
    for j in range(44):
        for i in range(56): x=880+i*19+(9.5 if j%2 else 0); y=1060+j*17; k=max(0,min(1,(y-1330)/330)); dots+=C(x,y,7.4*k,30) if k>.12 else ''
    o.append(clip('kd',d,dots))
    ring='M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in sc(.965))+'Z M'+' L'.join(f'{a:.0f},{b:.0f}' for a,b in sc(.82)[::-1])+'Z'
    o.append(clip('kr',ring,''.join(L(700+i*15,900,500+i*15,2000,36,1.1) for i in range(100))))
    tx=lambda dx,dy,f,l,w:X(dx,dy,'KAPOW!',212,f,l,w,'Impact','letter-spacing="6"')
    word=''.join(tx(16-i*1.6,18-i*1.8,8,64 if i in (0,9) else 26,1.6) for i in range(10))+tx(0,0,34,215,2.6)
    o.append('<g transform="translate(%d,%d) rotate(-9) skewX(-8)">%s</g>'%(Xc,Y+70,word+'<clipPath id="kt"><text font-size="212" font-family="Impact" text-anchor="middle" letter-spacing="6">KAPOW!</text></clipPath><g clip-path="url(#kt)">'+''.join(L(-420+i*13,-200,-480+i*13,20,72 if i%2 else 54,1.2) for i in range(72))+R(-430,-196,860,60,20)+'</g>'))
    def star(x,y,q,rot): a=[pol(x,y,q if k%2==0 else q*.42,k*36-90+rot) for k in range(10)]; return G([(u+7,v+8) for u,v in a],5,50,1.2)+G(a,24,150,1.8)+''.join(L(x,y,*k,70,1.1) for k in a)
    o+=[star(780,1700,58,12),star(1800,1000,66,-14),star(900,1100,38,8),star(1846,1790,48,20)]
    def puff(c,f,l): return ''.join(C(x,y,q,f,l,2) for x,y,q in c)+''.join(C(x,y,q-2,f) for x,y,q in c)+''.join(P(arc(x,y,q*.74,200,290),None,l*.6,1.3)+P(arc(x,y,q*.5,210,270),None,l*.4,1.1) for x,y,q in c)
    o+=[puff([(120,1860,90),(250,1800,112),(400,1842,96),(520,1884,72),(300,1900,110),(430,1930,110)],14,120)]
    return ''.join(o)

def cat(x,y,w,mood='smile',tail=1,f=20,patch=0,tabby=0,seed=1,extra=''):
    l=140; r=random.Random(seed); g=''
    t=cr([(tail*72,-20),(tail*132,-22),(tail*150,-62),(tail*118,-94)],14); g+=band(t,lambda u:12*min(1,(max(0,1-u)*9)**.5),f,l,1.9)+''.join(V([(a-tail*5,b-6),(a+tail*5,b+5)],56,1.1) for a,b in t[14:-8:6])
    for s in (-1,1): g+=P(f'M{s*82},-96 L{s*74},-168 C{s*72},-178 {s*64},-178 {s*58},-170 L{s*26},-134Z',f,l,1.9)+P(f'M{s*70},-122 L{s*67},-155 L{s*43},-133Z',f+22,l*.7,1.2)+''.join(L(s*(66-i*6),-126-i*1.4,s*(66-i*3),-146+i*3,60,1) for i in range(4))
    b='M-100,-50 C-104,-116 -56,-142 0,-142 C56,-142 104,-116 100,-50 C98,-8 70,0 0,0 C-70,0 -98,-8 -100,-50Z'; g+=P(b,f,l,2)
    fur=''
    if patch: fur+=P('M12,-150 C16,-104 56,-90 112,-94 V-160Z',f+24,80,1.3)+P('M-112,-34 C-72,-44 -56,-22 -60,8 H-112Z',f+24,80,1.3)+''.join(L(26+i*8,-140+i*3,34+i*8,-110+i*2.4,56,1) for i in range(9))
    if tabby: fur+=''.join(P(f'M{a},-142 q{b},14 {b*.4},{c}',None,84,1.6) for a,b,c in [(-14,3,26),(0,0,32),(14,-3,26)])+''.join(P(f'M{s*100},{-50+i*13} q{-s*14},2 {-s*22},8',None,70,1.5) for s in (-1,1) for i in range(3))
    for i in range(60): a=r.uniform(-92,92); v=r.uniform(-30,-4) if r.random()<.6 else r.uniform(-136,-104); fur+=P(f'M{a:.0f},{v:.0f} q{-a*.02-2:.1f},5 {-a*.03:.1f},10',None,46,1)
    g+=clip(f'ct{seed}',b,fur)
    e={'smile':'M-50,-70 q12,-16 24,0 M26,-70 q12,-16 24,0','sleep':'M-50,-76 q12,13 24,0 M26,-76 q12,13 24,0','wink':'M-50,-70 q12,-16 24,0 M26,-74 h24'}.get(mood)
    g+=P(e,None,210,2.6) if e else C(-38,-75,10,60,200,1.8)+C(38,-75,10,60,200,1.8)+C(-35,-78,3.6,230)+C(41,-78,3.6,230)
    for s in (-1,1): g+=E(s*63,-54,13,8,48,None)+''.join(L(s*(58+i*5),-58+i*3,s*(62+i*5),-50+i*2,90,1) for i in range(0,3))+''.join(P(f'M{s*82},{-60+i*9} q{s*24},{-6+i*5} {s*44},{-8+i*11}',None,92,1.2) for i in range(3))
    g+=P('M-4,-64 h8 l-4,5Z',110,190,1.3)+P('M-12,-56 q6,9 12,0 q6,9 12,0',None,190,2)+P('M-30,-2 v-16 M-18,-2 v-9 M30,-2 v-16 M18,-2 v-9',None,110,1.5)+extra
    return gr(g,x,y,0,round(w/200,3))
def heart(x,y,k,f=16,l=120,rot=0): return gr(P('M0,30 C-46,-2 -34,-34 -12,-32 C-4,-31 0,-24 0,-20 C0,-24 4,-31 12,-32 C34,-34 46,-2 0,30Z',f,l,1.7)+P('M-22,-20 C-28,-14 -28,-6 -22,2',None,l*.7,1.3),x,y,rot,k)

def mochi():
    o=[]; paw=lambda x,y,k,a,l=44:gr(P('M0,14 C-14,14 -18,4 -9,-2 C-4,-6 4,-6 9,-2 C18,4 14,14 0,14Z',9,l,1.3)+''.join(E(a_,b,4.4,6,9,l,1.2,c) for a_,b,c in [(-16,-8,-24),(-6,-15,-8),(6,-15,8),(16,-8,24)]),x,y,a,k)
    for i in range(9): o.append(paw(230+i*92,1240-i*74+(34 if i%2 else 0),1.5,42))
    # cherry branch from the right
    o+=[band(cr([(1960,700),(1800,740),(1640,720),(1480,790),(1330,770)],14),lambda t:11-8*t,14,96,1.6),band(cr([(1700,728),(1620,650),(1520,620)],12),lambda t:6-4*t,12,86,1.4)]
    for i,(x,y,q) in enumerate([(1330,770,34),(1480,790,44),(1520,620,36),(1610,672,28),(1640,730,40),(1800,740,50),(1740,690,30),(1420,740,24),(1880,690,34)]): o.append(flower(x,y,q,5,.95,i*17))
    for x,y,a in [(1240,900,20),(1130,1010,70),(1700,930,120),(990,820,40),(1560,960,10),(860,960,80)]: o.append(gr(P('M0,16 C-14,6 -14,-10 -3,-16 L0,-10 L3,-16 C14,-10 14,6 0,16Z',20,86,1.3)+L(0,12,0,-6,50,1),x,y,a,1.1))
    o+=[L(0,1884,S,1884,70,1.6),L(120,1893,1500,1893,30,1.1)]
    bow=P('M0,0 q-44,-34 -50,5 q4,36 50,13Z',34,150,1.8)+P('M0,0 q44,-34 50,5 q-4,36 -50,13Z',34,150,1.8)+P('M-8,4 q-20,-10 -34,-4 M-8,10 q-16,4 -28,4 M8,4 q20,-10 34,-4 M8,10 q16,4 28,4',None,90,1.2)+C(0,7,11,46,170,1.6)
    o+=[cat(1424,1880,540,'smile',1,17,seed=2,extra=gr(bow,-48,-128,-14,.62)),cat(1432,1492,350,'sleep',-1,22,1,seed=3),cat(1424,1230,226,'open',1,20,0,1,seed=4)]
    o+=[P('M1424,1070 q-10,-30 12,-50',None,120,2),leaf(1436,1022,54,-24,.36,24,130,4),leaf(1434,1024,40,200,.36,24,130,3)]
    o+=[cat(1010,1882,280,'wink',-1,20,0,1,seed=5),cat(728,1882,186,'open',1,17,1,seed=6),cat(1796,1882,214,'sleep',1,22,seed=7),cat(548,1882,124,'smile',1,20,seed=8)]
    # ball of wool with a loose thread
    x,y=330,1828; q=54; w=C(x,y,q,12,120,1.9); d=f'M{x-q},{y} a{q},{q} 0 1 0 {2*q},0 a{q},{q} 0 1 0 {-2*q},0'
    w+=clip('wl',d,''.join(E(x-30+i*3,y-30+i*3,20+i*9,q*1.1,None,64,1.2,-40) for i in range(7))+''.join(E(x+34,y+20,14+i*9,q,None,84,1.2,35) for i in range(6))); o+=[w,Q([(x-40,1864),(x-110,1878),(x-160,1850),(x-210,1872),(x-290,1862)],110,1.7)]
    o+=[heart(1150,1330,1.2,20,130,-12),heart(1694,1170,1.6,20,130,14),heart(1772,1390,.9,16,100,8),heart(1090,1520,.8,16,100,-8),heart(1650,1010,.7,14,90,10)]
    return ''.join(o)

def boba():
    s=art2.boba(); s=s[:s.index('<path d="M0,0 H1920')]; s=s.replace('<rect width="1920" height="1920" fill="#F1DFC8"/>','').replace('stroke-width="38"','stroke-width="45"')
    s=rx.sub(r'<circle [^>]*fill="#E7D0B3"[^>]*/>','',s)
    f={'#E2C5A2':None,'#D3B189':(60,None),'#A98263':(13,104),'#D2B294':(70,None),'#FBEBD6':(150,None),'#E79C8C':(44,None),'#FBF3E6':(9,None),'#D9B28A':(24,70),'#B9CC96':(20,66),'#CDB6DC':(17,62),'#F6E6D0':(38,96),'#E6EDCF':(32,90),'#EBDFF0':(30,86),'#F0B7A6':(26,None),'#E9C36F':(22,None),'#A9CDBB':(20,None),'#8A5E40':(190,None),'#EFA898':(48,None),'#C99B70':(22,None),'#E6BFA0':(40,80),'#E9CDAE':(34,86),'#F0DCC4':(36,90),'#7C5439':(150,None)}
    s=swap(s,f,{'#A67A58':150,'#9A7050':150,'#7C5439':200,'#8A5E40':200,'#FBEBD6':170,'#C99B70':22,'*':110},.36,1.4); o=[s]; r=random.Random(5)
    bx,by=1165,1560
    for _ in range(150):   # fur
        a=r.uniform(0,360); q=r.uniform(.72,.95); x,y=bx+112*q*math.cos(math.radians(a)),by+98*q*math.sin(math.radians(a))
        if y>by-20 and abs(x-bx)<60: continue
        o.append(L(x,y,x+(x-bx)*.09,y+(y-by)*.09+4,56,1))
    for _ in range(60): x=bx+r.choice([-1,1])*r.uniform(58,88); y=by+r.uniform(110,240); o.append(L(x,y,x+(x-bx)*.03,y+11,52,1))
    for cx,base,w,h in [(1390,1830,400,560),(960,1830,270,370),(1740,1830,250,340)]:   # milk running into the tea, light on the glass, pattern on the lid
        y0=base-h; t=w*.5
        for i in range(5): x=cx-w*.34+i*w*.17; o.append(Q([(x,y0+h*.27),(x+w*.03,y0+h*.36),(x-w*.03,y0+h*.44+i%2*12),(x+w*.02,y0+h*.52)],62,1.2))
        o+=[L(cx+t*.88,y0+h*.12,cx+t*.76,base-h*.2,110,1.6),L(cx+t*.8,y0+h*.14,cx+t*.73,y0+h*.5,60,1.2)]+[P(f'M{cx-t*(.9-i*.16):.0f},{y0-14} C{cx-t*(.84-i*.14):.0f},{y0-h*.2:.0f} {cx-t*(.5-i*.09):.0f},{y0-h*.26:.0f} {cx-t*(.2-i*.05):.0f},{y0-h*.29:.0f}',None,40,1.1) for i in range(4)]+[L(cx-t*1.04,y0+9,cx+t*1.04,y0+9,70,1.1)]
        for i in range(8): u=i/8; y=y0-h*.4+u*h*.36; q=w*.12+7*0; o.append(gr(L(w*.065,-h*.4+i*h*.05,w*.165,-h*.43+i*h*.05,76,1.2),cx,y0,7))
    o+=[leaf(1090,1130,120,-150,.26),leaf(1090,1130,110,-80,.26),leaf(1090,1130,76,-118,.28,28,120),P('M1090,1130 q16,40 6,80',None,90,1.8),leaf(1760,1040,90,-60,.26),leaf(1760,1040,80,-130,.26),P('M1760,1040 q-6,34 6,60',None,90,1.6)]
    o+=[spark(x,y,k) for x,y,k in [(1560,1010,18),(880,1200,14),(1240,1010,12),(640,1500,14),(1850,1160,12)]]+[L(0,1809,S,1809,34,1.1)]
    return ''.join(o)

def groove():
    o=[]; w=50
    for i in range(5):   # five bands made of thin lines
        q=i*(w+10); R_=180+q; r2=390-q; d=f'M{1560+q},-60 V1000 A{R_},{R_} 0 0 1 1380,{1000+R_} H1160 A{r2},{r2} 0 0 0 {1160-r2},{1180+390} V1980'; b='style="stroke-linecap:butt"'; t=26-i*3
        o+=[P(d,None,130-i*10,w,b),P(d,None,t,w-3.6,b)]
        for k in range(3): z=w-14-k*14; o+=[P(d,None,58-i*4,z,b),P(d,None,t,z-2.6,b)]
    X0,Y=1230,900; g=''
    y=Y-190
    for h,s in [(120,8),(60,12),(46,16),(36,20),(24,24),(16,28)]: g+=R(X0-220,y,440,h,18,130,1.7)+''.join(L(X0-220,y+j,X0+220,y+j,40,1) for j in range(8,h,9)); y+=h+s
    sun=f'M{X0-190},{Y} a190,190 0 1 0 380,0 a190,190 0 1 0 -380,0'; o+=[clip('sn',sun,g),P(sun,None,130,1.8)]+[L(*pol(X0,Y,212,a),*pol(X0,Y,240+18*(a//9%2),a),60,1.5) for a in range(0,360,9)]
    # record and arm
    x,y=1500,1690; o+=[C(x,y,300,7,150,2.2),C(x,y,292,None,60,1.1)]+[C(x,y,q,None,34 if (q//7)%6 else 74,1) for q in range(112,286,7)]
    for a in (205,25): o+=[P(arc(x,y,q,a,a+26-(q%3)*3),None,96,1.1) for q in range(119,284,7)]
    o+=[C(x,y,100,26,150,2),C(x,y,92,None,60,1.1),C(x,y,30,8,120,1.5),C(x,y,7,120,200,1.4)]+[L(*pol(x,y,34,a),*pol(x,y,52,a),50,1) for a in range(0,360,10)]
    o+=['<path id="lp" d="%s" fill="none"/>'%arc(x,y,70,180,359.9),f'<text font-size="19" font-family="Bahnschrift" letter-spacing="4" fill="t130"><textPath href="#lp">SIDE A · STEREO · 33⅓</textPath></text>',X(x,y+78,'GROOVE',17,110,x_='letter-spacing="4"')]
    o+=[C(1856,1450,58,10,130,1.9),C(1856,1450,42,16,80,1.3),C(1856,1450,16,34,150,1.6)]; arm='M1856,1450 L1846,1660 Q1842,1720 1800,1746 L1706,1796'; o+=[P(arm,None,150,13),P(arm,None,18,9.4),P(arm,None,60,1.2),R(1838,1362,36,50,18,120,1.7,6)]+[L(1838,1370+i*7,1874,1370+i*7,60,1.1) for i in range(6)]
    o.append(gr(P('M-10,-17 H56 L66,-10 V12 H-10Z',26,160,1.8)+L(4,-17,4,12,80,1.2)+L(20,-8,54,-8,70,1.1)+L(20,0,54,0,70,1.1)+L(40,12,44,24,150,1.6),1706,1796,152))
    def fl(x,y,q,k=1.,rot=0):
        g=''
        for i in range(6): g+=gr(P(f'M{q*.2},0 C{q*.3},{-q*.5} {q*1.06},{-q*.5} {q*1.06},0 C{q*1.06},{q*.5} {q*.3},{q*.5} {q*.2},0Z',16*k,118*k,1.7)+''.join(P(f'M{q*.34},0 Q{q*.6},{j*q*.18} {q*.9},{j*q*.17}',None,50*k,1.1) for j in (-1,0,1)),x,y,i*60+rot)
        return g+C(x,y,q*.34,34*k,150*k,1.7)+C(x,y,q*.22,None,80*k,1.2)+''.join(C(*pol(x,y,q*.12,a*72),q*.03,150*k) for a in range(5))
    for i,(a,b,q) in enumerate([(330,1290,92),(560,1090,58),(130,1050,48),(1800,1290,56),(420,780,72),(880,640,54),(180,430,60),(700,240,44),(600,1560,50),(200,1660,60),(1000,1000,30)]): o.append(fl(a,b,q,.9,i*13))
    return ''.join(o)

def ukiyo():
    o=[]; r=random.Random(9); sx,sy=1330,1130
    o+=[C(sx,sy,236,14,120,1.9),clip('su',f'M{sx-236},{sy} a236,236 0 1 0 472,0 a236,236 0 1 0 -472,0',''.join(L(sx-240,sy-230+i*13,sx+240,sy-230+i*13,20+i*.9,1.1) for i in range(36)))]
    def mist(x,y,w,h): return R(x,y,w,h,0,54,1.3,h/2)+''.join(L(x+h,y+h*k,x+w-h*(1+k),y+h*k,24,1) for k in (.33,.66))
    o+=[mist(*a) for a in [(930,1180,430,32),(1180,1228,300,28),(300,1130,380,28),(110,1172,430,28),(1060,980,320,26),(620,780,400,26),(780,822,300,24)]]
    # mountain, folds from the top
    A_=cr([(330,1690),(560,1600),(730,1470),(838,1340),(858,1322),(880,1318)],14); B_=cr([(880,1318),(904,1322),(926,1340),(1040,1470),(1200,1600),(1440,1690)],14); o.append(G(np.vstack([A_,B_]),10,120,1.9))
    for i in range(30): u=(i+.5)/30; q=u*2-1; q_=random.Random(i); x0=880+q*46; y0=1332+abs(q)*20+q_.uniform(0,20); x1=880+q*520; o.append(Q([(x0,y0),(x0+(x1-x0)*.24+q_.uniform(-9,9),y0+110),(x0+(x1-x0)*.56+q_.uniform(-12,12),y0+220),(x1,1682)],34+20*(i%3==0),1.1))
    o.append(P('M 838,1340 C 856,1312 906,1312 926,1340 L 992,1414 L 962,1400 L 944,1442 L 916,1402 L 886,1454 L 858,1404 L 826,1432 L 806,1398 L 772,1412Z',28,130,1.6)); o+=[L(*a,60,1.1) for a in [(866,1330,850,1392),(884,1328,888,1430),(902,1330,930,1404),(916,1338,958,1390),(848,1340,816,1396)]]
    # sea of scales
    q=74
    for j in range(9):
        y=1672+j*33
        for i in range(-1,15): x=i*q*2+(q if j%2 else 0); o+=[C(x,y+q*.55,q*k,5 if n%2 else 9,(92 if n==0 else 48),1.4 if n==0 else 1.1) for n,k in enumerate([1,.82,.64,.46,.28])]
    # the great wave, made of lines that flow from the sea to the claws
    D=cr([(1980,2000),(1985,1720),(1970,1420),(1915,1190),(1790,1050),(1640,1066),(1548,1180),(1526,1275)],22); N=cr([(860,2000),(1190,1790),(1490,1680),(1680,1490),(1742,1335),(1705,1236),(1622,1222),(1545,1290)],22)
    o.append(G(np.vstack([D,N[::-1]]),9,130,2))
    for i in range(1,24): u=(i/24)**.9; c=N*(1-u)+D*u; e=len(c)-(4 if i%3 else 10); o.append(V(c[3:e],(96 if i%4==0 else 46),1.6 if i%4==0 else 1.1))
    for i in range(0,22,4): u0,u1=((i+.4)/24)**.9,((i+1.6)/24)**.9; a=N*(1-u0)+D*u0; b=N*(1-u1)+D*u1; o.append(G(np.vstack([a[30:120],b[30:120][::-1]]),30,None))
    def claw(x,y,k,a):
        g=''
        for t,s in ((-58,.8),(-20,1.1),(18,1.05),(54,.75)): g+=gr(P(f'M0,-11 C22,-16 40,-12 {52*s:.0f},4 C{58*s:.0f},12 {52*s:.0f},18 {46*s:.0f},12 C36,4 20,8 0,12Z',24,170,1.7)+P('M4,0 Q24,-4 40,3',None,84,1.1),0,0,t,s)
        return gr(g+C(0,0,19,24,170,1.7)+C(0,0,17,24)+P('M-8,-6 q8,-8 16,0 M-6,5 q6,6 13,0',None,90,1.1),x,y,a,k)
    for x,y,k,a in [(1922,1160,.9,262),(1872,1096,1,250),(1806,1056,1.06,240),(1730,1044,1.1,222),(1656,1064,1.16,204),(1592,1114,1.16,184),(1550,1184,1.1,162),(1536,1256,1,138),(1566,1282,.9,120),(1624,1238,.8,104),(1684,1240,.7,92)]: o.append(claw(x,y,k,a))
    for _ in range(46): a=r.uniform(135,265); x,y=pol(1590,1190,r.uniform(110,320),a); o.append(C(x,y,r.uniform(2.5,8),8,110,1.3))
    def crane(x,y,k,s=1):
        g=P('M0,0 C-40,-50 -100,-66 -158,-34 C-140,-32 -132,-28 -140,-20 C-122,-24 -112,-18 -118,-10 C-98,-16 -84,-8 -90,0 C-70,-6 -56,6 -40,18Z',10,140,1.6)+P('M0,0 C30,-60 90,-96 146,-80 C132,-74 128,-68 132,-60 C116,-64 106,-56 110,-46 C94,-50 82,-40 86,-30 C70,-34 54,-14 36,18Z',10,140,1.6)
        g+=''.join(P(f'M{-16-i*16},{-6-i*3} Q{-40-i*17},{-24-i*3} {-66-i*18},{-14-i*4}',None,60,1.1)+P(f'M{16+i*14},{-8-i*8} Q{34+i*14},{-34-i*8} {58+i*16},{-34-i*9}',None,60,1.1) for i in range(5))
        return gr(g+P('M-46,16 C-10,-4 40,0 70,10 C100,18 130,8 156,-6 L160,0 C134,26 100,34 60,30 C20,34 -20,30 -46,16Z',16,140,1.6)+C(158,-4,6,110,190,1.3)+L(164,-3,188,-1,140,1.6)+L(-46,20,-102,34,120,1.4)+L(-44,24,-96,44,120,1.4),x,y,0,s*k,k)
    o+=[crane(960,1040,.95),crane(740,1180,.62),crane(1150,860,.56),crane(420,980,.48)]
    return ''.join(o)

def orbit():
    r=random.Random(21); o=[stars(190,21)]; Xc,Y,Rr=1420,1450,330
    for c,l in [([(260,1010),(380,930),(500,980),(560,1100),(690,1130),(790,1050)],[(0,1),(1,2),(2,3),(3,4),(4,5)]),([(1080,620),(1190,560),(1300,640),(1250,760),(1120,740)],[(0,1),(1,2),(2,3),(3,4),(4,0)]),([(180,1560),(300,1610),(330,1730),(230,1790)],[(0,1),(1,2),(2,3)])]: o+=[L(*c[a],*c[b],34,1.1) for a,b in l]+[C(*p,4,60,130,1.3) for p in c]
    o.append(f'<g transform="rotate(-16 {Xc} {Y})">')
    for a,b in [(860,250),(1080,330),(1310,420)]:
        o.append(E(Xc,Y,a,b,None,36,1.2)); 
        for k in range(0,360,4): c,s=math.cos(math.radians(k)),math.sin(math.radians(k)); o.append(L(Xc+a*c,Y+b*s,Xc+(a+(12 if k%20==0 else 6))*c,Y+(b+(6 if k%20==0 else 3))*s,40,1))
    def ring(half): 
        g=''
        for i,a in enumerate(range(424,606,6)):
            if a in (520,526,532,514): continue
            b=a*.216; g+=f'<path d="M{Xc-a},{Y} A{a},{b:.1f} 0 0 {half} {Xc+a},{Y}" {A(None,[104,52,40,74,46][i%5] if a not in (424,604) else 130,1.5,"")}/>'
        return g
    fill=lambda half:f'<path d="M{Xc-606},{Y} A606,131 0 0 {half} {Xc+606},{Y} L{Xc+536},{Y} A536,116 0 0 {1-half} {Xc-536},{Y}Z M{Xc-512},{Y} A512,110.6 0 0 {half} {Xc+512},{Y} L{Xc+422},{Y} A422,91 0 0 {1-half} {Xc-422},{Y}Z" fill="t13"/>'
    o+=[fill(1),ring(1)]; d=f'M{Xc-Rr},{Y} a{Rr},{Rr} 0 1 0 {2*Rr},0 a{Rr},{Rr} 0 1 0 {-2*Rr},0'; g=R(Xc-Rr,Y-Rr,2*Rr,2*Rr,14)
    for i,(v,t) in enumerate([(-.86,20),(-.62,12),(-.4,30),(-.14,17),(.1,34),(.36,14),(.58,26),(.8,10)]): g+=G([(Xc-Rr+k*11,Y+Rr*v+8*math.sin(k*.5+i)+26*(1-((k-30)/30)**2)) for k in range(61)]+[(Xc+Rr,Y+Rr*2),(Xc-Rr,Y+Rr*2)],t,None)
    for i in range(58):
        v=-1+i*2/57; q=4+3*(i%5); g+=V([(Xc-Rr+k*11,Y+Rr*v+q*math.sin(k*.42+i*.9)*(.5+.5*math.sin(i*1.7))+26*(1-((k-30)/30)**2)) for k in range(61)],(86 if i%6==0 else 44),1.4 if i%6==0 else 1)
    g+=E(Xc+90,Y+110,74,34,20,120,1.5)+E(Xc+90,Y+110,54,23,None,80,1.2)+E(Xc+90,Y+110,34,13,34,100,1.2)
    for k,z in ((-150,.34),(-110,.34),(-76,.34)): g+=f'<path fill-rule="evenodd" d="M{Xc-700},{Y-700} h1400 v1400 h-1400Z M{Xc+k-Rr*1.08},{Y-40} a{Rr*1.08},{Rr*1.08} 0 1 0 {Rr*2.16},0 a{Rr*1.08},{Rr*1.08} 0 1 0 {-Rr*2.16},0Z" fill="t0" opacity="{z}"/>'
    o+=[clip('pl',d,g),P(d,None,160,2),f'<g>{fill(0)}</g>',ring(0)]
    on=lambda a,b,t:(Xc+a*math.cos(math.radians(t)),Y+b*math.sin(math.radians(t)))
    def moon(x,y,q,cr_,f=14): d=f'M{x-q},{y} a{q},{q} 0 1 0 {2*q},0 a{q},{q} 0 1 0 {-2*q},0'; return P(d,f,140,1.8)+clip(f'm{int(x)}',d,''.join(C(x+a*q,y+b*q,c*q,6,84,1.2)+P(arc(x+a*q,y+b*q,c*q*.66,10,120),None,50,1) for a,b,c in cr_)+''.join(L(x+q*(.2+i*.12),y-q,x+q*(.2+i*.12)-q*.1,y+q,40,1) for i in range(8)))
    x,y=on(860,250,198); o.append(moon(x,y,46,[(-.4,-.3,.28),(.1,.35,.22),(-.5,.4,.14),(.2,-.4,.12)]))
    x,y=on(1080,330,236); d=f'M{x-64},{y} a64,64 0 1 0 128,0 a64,64 0 1 0 -128,0'; o+=[P(d,14,140,1.8),clip('mb',d,''.join(P(f'M{x-70},{y-50+i*12} q70,22 140,0',None,70 if i%3 else 100,1.2) for i in range(10)))]+[f'<path d="M{x-62},{y-14} C{x-150-i*6},{y+2} {x-112-i*6},{y+30+i*3} {x},{y+26+i*3} C{x+112+i*6},{y+22+i*3} {x+142+i*6},{y-6} {x+62},{y-16}" {A(None,130-i*30,1.4,"")}/>' for i in range(3)]
    x,y=on(1310,420,214); o.append(moon(x,y,34,[(-.3,-.2,.3),(.3,.4,.2)])); x,y=on(860,250,318); o.append(moon(x,y,27,[(-.3,-.2,.26),(0,.4,.18)])); o.append('</g>')
    p=R(-18,-18,36,36,16,150,1.8,6)+R(-11,-11,22,22,None,70,1.1,3)+L(-18,0,-34,0,140,2)+L(18,0,34,0,140,2)
    for x in (-104,34): p+=R(x,-17,70,34,10,130,1.6)+''.join(L(x+i*10,-17,x+i*10,17,64,1) for i in range(1,7))+L(x,0,x+70,0,64,1)
    p+=P('M-20,-34 A22,17 0 0 0 20,-34Z',16,140,1.7)+L(0,-26,0,-18,130,1.6)+L(0,-34,0,-48,120,1.4)+C(0,-50,3,160)+P('M-10,18 L-20,44 M10,18 L22,40',None,100,1.3)
    o.append(gr(p,900,1700,-28,1.15)); return ''.join(o)
