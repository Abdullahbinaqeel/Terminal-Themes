# Backgrounds, part 2: pocket, mecha, kapow, mochi, boba, groove, ukiyo.
import math, random
from art1 import S,pol,pts,ln,ci,re,pa,tx,arc

def pocket():
    # a handheld game screen: four greens, 16 px blocks, a grid between them
    n=120; a,b,c,d='#A3BC2C','#98B128','#88A124','#7B9322'; g=[[a]*n for _ in range(n)]
    def px(x,y,k):
        if 0<=x<n and 0<=y<n: g[y][x]=k
    def spr(x,y,rows,m):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch in m: px(x+i,y+j,m[ch])
    cloud=['....####......','..########.##.','.#############','##############','.############.']
    for x,y in [(8,64),(44,57),(78,62),(20,20),(70,30),(100,12),(48,42)]: spr(x,y,cloud,{'#':b})
    R=random.Random(4)
    def hills(base,amp,k,ph,step=2,edge=None):
        for x in range(n):
            h=int(base+amp*math.sin((x//step)*step/9+ph)+amp*.6*math.sin((x//step)*step/4.1+ph*2))
            for y in range(h,n): px(x,y,k if y>h or not edge else edge)
    hills(88,5,b,1.2); 
    for x in range(n):
        for y in range(80,n):
            if g[y][x]==b and (x+y)%2==0 and y>90: pass
    # castle on the right
    cas=['#.#.#.........#.#.#','#####.........#####','#####.#.#.#.#.#####','#o#o#.#######.#o#o#','#####.#######.#####','###################','##o##############o#','######ooooooo######','######ooooooo######','###################','#####oooooooooo####','######.........####']
    cas=['..#...............#..','..##.............##..','..###...........###..','..#...............#..','.###.....#.#.....###.','#####....###....#####','#o#o#.#.#####.#.#o#o#','#####.#########.#####','#####.###o#o###.#####','#####################','##o###############o##','#########ooo#########','########ooooo########','########ooooo########','########ooooo########']
    for j,r in enumerate(cas):
        for i,ch in enumerate(r):
            if ch!='.':
                for u in (0,1):
                    for v in (0,1): px(76+i*2+u,74+j*2+v,c if ch=='#' else d)
    hills(101,2,b,3.1,3,c)
    # ground tiles
    for x in range(n):
        for y in range(108,n):
            t=y-108; k=d if t in(0,1) else (c if ((x+(4 if (t//4)%2 else 0))%8 and t%4!=1) else d); px(x,y,k)
    tree=['....###....','..#######..','.###.#####.','.#########.','####.######','.######.##.','..#######..','.....#.....','.....#.....','....###....']
    for x,y in [(6,98),(24,98),(62,98)]: spr(x,y,tree,{'#':d})
    hero=['...####...','..######..','..#o##o#..','..######..','.########.','##.####.##','#..####..#','...#..#...','..##..##..']
    spr(44,99,[r.replace('o','.') for r in hero],{'#':d})
    drag=['......##....','.....####...','.....#.###..','.....######.','#....###....','##..#####...','.##########.','..#######.#.','..######....','...#..#.....','..##..##....']
    spr(28,45,drag,{'#':d}) ; spr(26,50,['##','##'],{'#':c})
    for i in range(4): spr(52+i*6,88,['.##.','####','#.##','####','.##.'],{'#':d})
    for y in (6,): 
        for i in range(3): spr(8+i*9,y,['.#.#.','#####','#####','.###.','..#..'],{'#':c})
    o=['<rect width="1920" height="1920" fill="#A3BC2C"/>']
    for y in range(n):
        x=0
        while x<n:
            e=x
            while e<n and g[y][e]==g[y][x]: e+=1
            if g[y][x]!=a: o.append(re(x*16,y*16,(e-x)*16,16,g[y][x]))
            x=e
    o.append('<defs><pattern id="g" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M0,15.2h16M15.2,0v16" stroke="#A9C233" stroke-width="1.6" opacity=".5"/></pattern></defs><rect width="1920" height="1920" fill="url(#g)"/>')
    return ''.join(o)

def mecha():
    o=['<rect width="1920" height="1920" fill="#1C1135"/>']; r=random.Random(8)
    hx=lambda x,y,R:pts([pol(x,y,R,60*k) for k in range(6)])
    for i in range(24):
        for j in range(26):
            x=i*90; y=j*104+(52 if i%2 else 0); q=r.random(); f='#20143C' if q<.35 else '#241745' if q<.42 else 'none'; o.append(f'<polygon points="{hx(x,y,54)}" fill="{f}" stroke="#291B4A" stroke-width="2"/>')
    X=1400
    def m(p,f,s='#0E0820',w=6):  # one side and its mirror image
        return ''.join(f'<polygon points="{pts([(X+k*x,y) for x,y in p])}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"/>' for k in (1,-1))
    P1,P2,P3,GR,GD,OR,OD='#4B3390','#3A2773','#2A1B57','#4F8F1E','#33611A','#B4560F','#7A3A10'
    # shoulders and chest
    o+=[m([(150,1650),(420,1590),(640,1640),(720,1780),(700,1920),(160,1920)],P2),m([(420,1590),(640,1640),(700,1760),(470,1700)],P1),m([(470,1720),(690,1782),(686,1830),(470,1766)],OR),m([(0,1700),(150,1650),(190,1920),(0,1920)],P3),m([(0,1760),(90,1740),(110,1830),(0,1850)],GD),m([(0,1780),(66,1766),(80,1816),(0,1830)],GR,'none',0)]
    o+=[m([(0,1560),(120,1540),(150,1680),(0,1720)],'#1A1038')]
    for k in range(3): o.append(m([(20,1590+k*34),(110,1578+k*34),(114,1594+k*34),(20,1606+k*34)],P3,'none',0))
    # helmet
    o+=[m([(0,1010),(110,1030),(196,1110),(232,1240),(226,1400),(150,1500),(0,1540)],P1),m([(196,1110),(232,1240),(226,1400),(292,1360),(318,1230),(268,1120)],P2),m([(292,1210),(372,1130),(352,1300),(300,1350)],P3),m([(330,1080),(400,1010),(384,1130),(330,1200)],OR),
        m([(0,1010),(60,1018),(50,1190),(0,1210)],OR),m([(0,1010),(24,1012),(20,1180),(0,1190)],OD,'none',0)]
    # horn and v-shaped crest
    o+=[m([(34,1120),(300,890),(470,800),(360,940),(70,1176)],'#A89B3A' if 0 else '#8F7A2A'),m([(34,1120),(300,890),(470,800),(290,900)],'#B59A35','none',0),m([(18,1090),(56,1010),(48,860),(0,780),(0,1100)],GR),m([(0,800),(22,880),(24,1010),(0,1080)],GD,'none',0)]
    # eyes and face
    o+=[m([(16,1262),(190,1204),(206,1250),(150,1300),(30,1310)],'#0E0820'),m([(50,1276),(176,1228),(186,1250),(140,1284),(60,1296)],'#8CD62E','none',0),m([(80,1278),(150,1252),(150,1268),(100,1286)],'#C8F29A','none',0),
        m([(0,1300),(34,1322),(52,1420),(0,1440)],P2),m([(0,1440),(96,1410),(160,1330),(196,1360),(150,1500),(0,1540)],'#5A41A6'),m([(0,1470),(70,1452),(64,1476),(0,1494)],'#0E0820','none',0),m([(110,1420),(160,1370),(166,1392),(124,1444)],GD,'none',0),m([(0,1220),(30,1216),(26,1250),(0,1254)],GR,'none',0)]
    for y in (1150,1178): o.append(m([(100,y),(170,y+22),(172,y+30),(100,y+8)],P3,'none',0))
    # aiming marks and warning tape
    k='#5B4A8C'
    for x,y,a,b in [(800,900,1,1)]: o.append(pa(f'M{x},{y+70} V{y} H{x+a*70}',s=k,w=5))
    o+=[tx(818,952,'UNIT 09',34,k,x_='letter-spacing="6"'),tx(818,986,'LINK 98.4',22,k,x_='letter-spacing="4"'),tx(560,1500,'SYNC',26,k,x_='letter-spacing="6"')]
    for i in range(22): h=[18,30,52,84,60,34,22,44,70,96,64][i%11]; o.append(re(560+i*18,1600-h/2,9,h,'#33611A' if i<15 else '#3A2773',2))
    o.append('<clipPath id="tp"><rect x="0" y="1868" width="1920" height="52"/></clipPath><g clip-path="url(#tp)">'+re(0,1868,S,52,'#0E0820')+''.join(f'<polygon points="{pts([(i*76,1920),(i*76+38,1920),(i*76+80,1868),(i*76+42,1868)])}" fill="#8A4410"/>' for i in range(-1,27))+'</g>')
    return ''.join(o)

def kapow():
    o=['<rect width="1920" height="1920" fill="#FFD11A"/>']; X,Y=1400,1440
    for i in range(0,48,2): a=pol(X,Y,2600,i*7.5); b=pol(X,Y,2600,i*7.5+7.5); o.append(f'<polygon points="{pts([(X,Y),a,b])}" fill="#FFDC4D"/>')
    for i in range(62):   # halftone: dots grow towards the corner
        for j in range(62):
            x=i*32+(16 if j%2 else 0); y=j*32; k=(x/S*.62+y/S*.75)-.62; q=max(0,min(1,k*1.35)); 
            if q>.06: o.append(ci(x,y,17*q,'#FFA51F'))
    r=random.Random(6)
    def burst(R,n,j,f,rot=0,sq=.74):
        p=[]
        for i in range(n*2): a=i*180/n+rot; q=R*(1+r.uniform(-.1,.14)) if i%2==0 else R*j; x,y=pol(0,0,q,a); p.append((X+x,Y+y*sq))
        return p
    A=burst(560,15,.7,0)
    mv=lambda p,x,y:[(a+x,b+y) for a,b in p]; sc=lambda p,k:[(X+(a-X)*k,Y+(b-Y)*k) for a,b in p]
    o+=[f'<polygon points="{pts(mv(A,22,26))}" fill="#D98A00"/>',f'<polygon points="{pts(A)}" fill="#F26A72" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>',f'<polygon points="{pts(sc(A,.8))}" fill="#FFF3C4"/>',f'<polygon points="{pts(sc(A,.7))}" fill="#8FB8F5"/>']
    o.append(f'<g transform="translate({X},{Y+66}) rotate(-9) skewX(-8)">'+''.join(tx(dx,dy,'KAPOW!',206,f,'Impact',f'text-anchor="middle" stroke="{f}" stroke-width="{w}" stroke-linejoin="round" letter-spacing="6"') for dx,dy,f,w in [(12,14,'#E0787E',22),(0,0,'#FFFFFF',22),(0,0,'#F2707A',0)])+'</g>')
    for i in range(16): a=200+i*9.5; p=pol(X,Y,640+r.uniform(0,60),a); q=pol(X,Y,800+r.uniform(0,160),a); c,s=math.cos(math.radians(a+90))*9,math.sin(math.radians(a+90))*9; o.append(f'<polygon points="{pts([(p[0]+c,p[1]+s),(p[0]-c,p[1]-s),q])}" fill="#F0A000"/>')
    def star(x,y,R,f,rot=0): return f'<polygon points="{pts([pol(x,y,R if k%2==0 else R*.42,k*36-90+rot) for k in range(10)])}" fill="{f}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
    o+=[star(780,1700,54,'#8FB8F5',12),star(1800,1010,64,'#F26A72',-14),star(900,1120,34,'#FFF3C4',8),star(1840,1800,46,'#8FB8F5',20)]
    # a cloud of smoke with a tail, bottom left
    o.append(''.join(ci(x+10,y+12,R,'#E09A00') for x,y,R in [(150,1850,90),(270,1800,110),(410,1840,96),(520,1880,70)])+''.join(ci(x,y,R,'#FFF3C4') for x,y,R in [(150,1850,90),(270,1800,110),(410,1840,96),(520,1880,70)]))
    return ''.join(o)

def cat(x,y,w,f,line,mood='smile',patch=None,ear='#FFB3C7',tail=1,extra=''):
    h=w*.78; k=w/200; g=f'<g transform="translate({x},{y}) scale({k:.3f})">'
    g+=pa(f'M{tail*78},-22 C{tail*150},-10 {tail*150},-86 {tail*112},-92',s=line,w=30)+pa(f'M{tail*78},-22 C{tail*150},-10 {tail*150},-86 {tail*112},-92',s=f,w=21)
    g+=pa('M-82,-96 L-74,-168 C-72,-178 -64,-178 -58,-170 L-26,-134 Z',f,line,5)+pa('M82,-96 L74,-168 C72,-178 64,-178 58,-170 L26,-134 Z',f,line,5)+pa('M-70,-124 L-66,-154 L-44,-132Z',ear)+pa('M70,-124 L66,-154 L44,-132Z',ear)
    g+=pa('M-100,-50 C-104,-116 -56,-142 0,-142 C56,-142 104,-116 100,-50 C98,-8 70,0 0,0 C-70,0 -98,-8 -100,-50Z',f,line,5)
    if patch: g+='<clipPath id="c%d"><path d="M-97,-50 C-101,-114 -54,-139 0,-139 C54,-139 101,-114 97,-50 C95,-10 68,-3 0,-3 C-68,-3 -95,-10 -97,-50Z"/></clipPath><g clip-path="url(#c%d)">'%(x,x)+pa('M16,-150 C20,-104 60,-92 110,-96 V-150Z',patch)+pa('M-110,-30 C-70,-40 -56,-20 -60,6 H-110Z',patch)+'</g>'
    eye={'smile':'M-50,-72 q12,-15 24,0 M26,-72 q12,-15 24,0','sleep':'M-50,-76 q12,13 24,0 M26,-76 q12,13 24,0','wink':'M-50,-72 q12,-15 24,0 M26,-74 h24'}.get(mood)
    g+=pa(eye,s=line,w=6) if eye else ci(-38,-76,9.5,line)+ci(38,-76,9.5,line)+ci(-35,-79,3.4,'#fff')+ci(41,-79,3.4,'#fff')
    g+=f'<ellipse cx="-62" cy="-54" rx="13" ry="8" fill="#FF9DB8"/><ellipse cx="62" cy="-54" rx="13" ry="8" fill="#FF9DB8"/>'+pa('M-12,-58 q6,9 12,0 q6,9 12,0',s=line,w=5)+pa('M-28,-4 v-14 M28,-4 v-14',s=line,w=5)+extra
    return g+'</g>'
heart=lambda x,y,k,f,s='none',w=0:f'<path transform="translate({x},{y}) scale({k})" d="M0,30 C-46,-2 -34,-34 -12,-32 C-4,-31 0,-24 0,-20 C0,-24 4,-31 12,-32 C34,-34 46,-2 0,30Z" fill="{f}" stroke="{s}" stroke-width="{w}"/>'

def mochi():
    r=random.Random(3); L='#C98298'; o=['<rect width="1920" height="1920" fill="#FFE1EA"/>']
    for j in range(16):   # quiet pattern
        for i in range(13):
            x=i*160+(80 if j%2 else 0); y=j*120+40; o.append(heart(x,y,.42,'#FFD3E0') if (i+j)%2 else ''.join(ci(x+a,y+b,q,'#FFD3E0') for a,b,q in [(0,8,11),(-15,-5,5.5),(-5,-14,5.5),(7,-14,5.5),(17,-5,5.5)]))
    # clouds with a scalloped edge
    for y,f,R,ph in [(1640,'#FFEDF3',86,0),(1740,'#FFF7FA',78,40)]: o+=[ci(x*R*1.45-ph,y+12*math.sin(x*1.7),R,f) for x in range(18)]+[re(0,y+10,S,400,f)]
    # a stack of cats on the right, friends next to it
    o+=[cat(1420,1880,520,'#FFFFFF',L,'smile'),cat(1430,1492,340,'#FFE7C2',L,'sleep',patch='#F7C98C',tail=-1),cat(1424,1238,220,'#F6D3E6',L,'open')]
    o+=[pa('M1424,1072 q-10,-34 14,-54',s='#86BFA0',w=7),pa('M1438,1022 q34,-20 48,4 q-26,20 -48,-4Z','#A5D6B9','#86BFA0',4)]
    o+=[cat(1010,1890,270,'#E9DDF7',L,'wink',tail=-1),cat(728,1896,180,'#FFFFFF',L,'open',patch='#D9C6B8'),cat(1788,1896,210,'#D5EFE4',L,'sleep'),cat(560,1900,120,'#FFE7C2',L,'smile')]
    # bow on the big one
    o+=[pa('M1300,1560 q-70,-52 -78,8 q6,58 78,20Z','#FF9DB8','#E57A99',5),pa('M1300,1560 q70,-52 78,8 q-6,58 -78,20Z','#FF9DB8','#E57A99',5),ci(1300,1572,18,'#FFC2D2','stroke="#E57A99" stroke-width="5"')]
    for x,y,k,f in [(1170,1330,1.1,'#FF9DB8'),(1690,1200,1.5,'#FFB3C7'),(1770,1420,.8,'#FF9DB8'),(1100,1540,.7,'#FFB3C7'),(1650,1010,.7,'#FFB3C7')]: o.append(heart(x,y,k,f))
    return ''.join(o)

def boba():
    r=random.Random(12); K='#A67A58'; o=['<rect width="1920" height="1920" fill="#F1DFC8"/>']
    for j in range(20):
        for i in range(20): o.append(ci(i*100+(50 if j%2 else 0),j*96+30,5,'#E7D0B3'))
    o.append(re(0,1800,S,120,'#E2C5A2')); o.append(re(0,1800,S,8,'#D3B189'))
    def pearl(x,y,R,face=0,f='#A98263'): 
        g=ci(x,y,R,f)+f'<ellipse cx="{x-R*.34:.1f}" cy="{y-R*.42:.1f}" rx="{R*.22:.1f}" ry="{R*.14:.1f}" fill="#D2B294" transform="rotate(-35 {x-R*.34:.1f} {y-R*.42:.1f})"/>'
        if face: g+=ci(x-R*.32,y+R*.02,R*.085,'#FBEBD6')+ci(x+R*.32,y+R*.02,R*.085,'#FBEBD6')+pa(f'M{x-R*.14},{y+R*.16} q{R*.14},{R*.16} {R*.28},0',s='#FBEBD6',w=max(2,R*.07))+f'<ellipse cx="{x-R*.52:.1f}" cy="{y+R*.2:.1f}" rx="{R*.13:.1f}" ry="{R*.08:.1f}" fill="#E79C8C"/><ellipse cx="{x+R*.52:.1f}" cy="{y+R*.2:.1f}" rx="{R*.13:.1f}" ry="{R*.08:.1f}" fill="#E79C8C"/>'
        return g
    def cup(x,base,w,h,tea,top,straw,n,mood,name=''):
        t=w*.5; b=w*.37; cid=f'cu{int(x)}'; y0=base-h; P=f'M{x-t},{y0} L{x-b},{base-26} Q{x-b+4},{base} {x-b+34},{base} H{x+b-34} Q{x+b-4},{base} {x+b},{base-26} L{x+t},{y0}Z'
        g=f'<g transform="rotate(7 {x+w*.12} {y0})">'+re(x+w*.06,y0-h*.42,w*.11,h*.62,straw,8,f'stroke="{K}" stroke-width="5"')+'</g>'
        g+=f'<clipPath id="{cid}"><path d="{P}"/></clipPath>'+pa(P,'#FBF3E6')+f'<g clip-path="url(#{cid})">'+pa(f'M{x-t},{y0+h*.16} '+' '.join(f'q{w/12:.0f},{(-1)**k*14} {w/6:.0f},0' for k in range(6))+f' V{base} H{x-t}Z',tea)+pa(f'M{x-t},{y0+h*.16} '+' '.join(f'q{w/12:.0f},{(-1)**k*14} {w/6:.0f},0' for k in range(6))+f' V{y0+h*.3} '+' '.join(f'q{-w/12:.0f},{(-1)**k*34} {-w/6:.0f},0' for k in range(6))+'Z',top)
        q=random.Random(int(x)); R=w*.062
        for row in range(3):
            for i in range(n):
                if row==2 and q.random()<.35: continue
                g+=pearl(x-b*.92+(i+.5+(row%2)*.4)*(b*1.84/n)+q.uniform(-4,4),base-R*1.25-row*R*1.75+q.uniform(-4,4),R)
        g+='</g>'+pa(P,s=K,w=7)+pa(f'M{x-t*1.02},{y0} C{x-t*.96},{y0-h*.24} {x-t*.5},{y0-h*.3} {x},{y0-h*.3} C{x+t*.5},{y0-h*.3} {x+t*.96},{y0-h*.24} {x+t*1.02},{y0}Z','#FBF3E6',K,6,'fill-opacity=".55"')+re(x-t*1.1,y0-12,t*2.2,28,'#FBF3E6',14,f'stroke="{K}" stroke-width="6"')
        ey=base-h*.47; e=w*.15
        g+=(ci(x-e,ey,w*.032,'#8A5E40')+ci(x+e,ey,w*.032,'#8A5E40') if mood=='open' else pa(f'M{x-e-w*.045},{ey} q{w*.045},{-w*.06} {w*.09},0 M{x+e-w*.045},{ey} q{w*.045},{-w*.06} {w*.09},0',s='#8A5E40',w=w*.02))+pa(f'M{x-w*.04},{ey+w*.04} q{w*.04},{w*.045} {w*.08},0',s='#8A5E40',w=w*.018)
        g+=f'<ellipse cx="{x-e*1.6}" cy="{ey+w*.06}" rx="{w*.05}" ry="{w*.03}" fill="#EFA898"/><ellipse cx="{x+e*1.6}" cy="{ey+w*.06}" rx="{w*.05}" ry="{w*.03}" fill="#EFA898"/>'
        return g
    o+=[cup(1390,1830,400,560,'#D9B28A','#F6E6D0','#F0B7A6',7,'smile'),cup(960,1830,270,370,'#B9CC96','#E6EDCF','#E9C36F',6,'open'),cup(1740,1830,250,340,'#CDB6DC','#EBDFF0','#A9CDBB',6,'smile')]
    # a bear holding on to the big cup
    B,BL='#C99B70','#9A7050'; x,y=1165,1560
    o+=[ci(x-62,y-86,34,B,f'stroke="{BL}" stroke-width="6"'),ci(x+62,y-86,34,B,f'stroke="{BL}" stroke-width="6"'),ci(x-62,y-86,16,'#E6BFA0'),ci(x+62,y-86,16,'#E6BFA0'),
        pa(f'M{x-92},{y+262} C{x-120},{y+140} {x-80},{y+70} {x},{y+70} C{x+80},{y+70} {x+120},{y+140} {x+92},{y+262}Z',B,BL,6),f'<ellipse cx="{x}" cy="{y+196}" rx="54" ry="60" fill="#E9CDAE"/>',
        f'<ellipse cx="{x}" cy="{y}" rx="112" ry="98" fill="{B}" stroke="{BL}" stroke-width="6"/>',f'<ellipse cx="{x}" cy="{y+34}" rx="42" ry="32" fill="#F0DCC4"/>',f'<ellipse cx="{x}" cy="{y+20}" rx="13" ry="9" fill="#7C5439"/>',pa(f'M{x-12},{y+38} q6,9 12,0 q6,9 12,0',s='#7C5439',w=5),
        pa(f'M{x-58},{y-4} q12,-16 24,0 M{x+34},{y-4} q12,-16 24,0',s='#7C5439',w=7),f'<ellipse cx="{x-72}" cy="{y+24}" rx="17" ry="10" fill="#E79C8C"/><ellipse cx="{x+72}" cy="{y+24}" rx="17" ry="10" fill="#E79C8C"/>',
        pa(f'M{x+76},{y+120} C{x+130},{y+100} {x+160},{y+96} {x+186},{y+104}',s=BL,w=50),pa(f'M{x+76},{y+120} C{x+130},{y+100} {x+160},{y+96} {x+186},{y+104}',s=B,w=38),f'<ellipse cx="{x-54}" cy="{y+262}" rx="40" ry="22" fill="{B}" stroke="{BL}" stroke-width="6"/><ellipse cx="{x+54}" cy="{y+262}" rx="40" ry="22" fill="{B}" stroke="{BL}" stroke-width="6"/>']
    for x,y,R,f in [(690,1768,40,1),(600,1776,30,0),(770,1782,24,0),(420,1774,34,1),(1010,1180,28,1),(1700,1130,36,1),(1600,1020,20,0),(820,1290,18,0),(1840,1260,22,0),(1120,960,16,0)]: o.append(pearl(x,y,R,f))
    # milk tea running down from the top edge
    d='M0,0 H1920 V70 '; x=1920
    for i,h in enumerate([90,150,70,210,110,60,170,90,130,60,190,80]): d+=f'C{x},{70+h} {x-150},{70+h} {x-150},{80} '; x-=160; d+=f'Q{x+5},{50} {x},{70} '
    o.append(pa(d+'Z','#E2C5A2'))
    return ''.join(o)

def groove():
    o=['<rect width="1920" height="1920" fill="#2C1611"/>']; C=['#8E2F1C','#B4561A','#B98A2A','#B9A27A','#2B7468']; w=50
    # stripes come down from the top, swing left and leave through the floor
    for i,c in enumerate(C):
        q=i*(w+8); R=180+q; r2=382-q; o.append(pa(f'M{1560+q},-60 V1000 A{R},{R} 0 0 1 1380,{1000+R} H1160 A{r2},{r2} 0 0 0 {1160-r2},1562 V1980',s=c,w=w,x='style="stroke-linecap:butt"'))
    # sun cut into slices
    X,Y,k=1240,910,0; o.append(f'<clipPath id="su"><circle cx="{X}" cy="{Y}" r="178"/></clipPath><g clip-path="url(#su)">'); y=Y-178
    for h,g in [(120,8),(60,12),(46,16),(36,20),(24,24),(16,28)]: o.append(re(X-200,y,400,h,['#C06A1C','#B8601B','#AE541B','#A2461C','#963A1C','#8E2F1C'][k])); y+=h+g; k+=1
    o.append('</g>')
    # record
    x,y=1500,1730; o+=[ci(x,y,270,'#150907')]+[ci(x,y,q,'none','stroke="#2A1510" stroke-width="3"') for q in range(112,266,11)]+[ci(x,y,96,'#8E2F1C'),ci(x,y,76,'none','stroke="#C59A5A" stroke-width="4"'),ci(x,y,38,'#B98A2A'),ci(x,y,11,'#150907'),pa(arc(x,y,205,205,238),s='#4A2A20',w=66,x='style="stroke-linecap:butt" opacity=".5"')]
    # flowers in the same colours
    def fl(x,y,R,a,b): return ''.join(ci(*pol(x,y,R*.62,k*60),R*.42,a) for k in range(6))+ci(x,y,R*.36,b)
    o+=[fl(330,1290,92,'#7C341D','#B98A2A'),fl(560,1090,58,'#2B7468','#B9A27A'),fl(140,1040,48,'#8E5A1E','#8E2F1C'),fl(1800,1330,64,'#2B7468','#B98A2A'),fl(420,780,70,'#8E5A1E','#2B7468'),fl(860,620,54,'#7C341D','#B9A27A'),fl(180,420,60,'#2B7468','#B98A2A'),fl(700,240,44,'#8E2F1C','#B9A27A'),fl(1250,420,50,'#8E5A1E','#8E2F1C')]
    return ''.join(o)

def ukiyo():
    r=random.Random(9); o=['<rect width="1920" height="1920" fill="#F0E4CC"/>',ci(1430,1190,230,'#E39482')]
    # bands of mist across the sun
    def mist(x,y,w,h,f): return re(x,y,w,h,f,h/2)
    for a in [(1010,1290,560,34),(1180,1336,620,34),(900,1382,460,30),(1240,1100,520,24),(1500,1062,420,24),(300,1130,380,26),(120,1176,460,26),(600,700,420,24),(760,744,300,24),(1300,520,460,26)]: o.append(mist(*a,'#F0E4CC' if a[0]>880 and a[1]>1050 else '#E6D7B8'))
    # mountain
    o+=['<path d="M 420,1660 C 640,1560 760,1420 838,1330 C 856,1312 906,1312 924,1330 C 1010,1430 1130,1560 1350,1660Z" fill="#9CB3BE"/>','<path d="M 838,1330 C 856,1312 906,1312 924,1330 L 990,1408 L 962,1396 L 944,1432 L 916,1398 L 886,1444 L 858,1400 L 826,1426 L 806,1392 L 776,1404Z" fill="#F7F0E0"/>']
    # sea: rows of scales
    T=[('#8FAFBE','#DCE3DC'),('#A5BFC8','#E8E8DB'),('#7FA3B5','#D5DFDC'),('#98B5C2','#E2E6DB')]; R=78
    for j in range(9):
        y=1650+j*34
        for i in range(-1,14):
            x=i*R*2+(R if j%2 else 0); a,b=T[(i*3+j*5)%4]
            for q,k in enumerate([1,.8,.6,.4,.2]): o.append(ci(x,y+R*.55,R*k,a if q%2==0 else b))
    # the great wave: a hook of water with claws of foam
    W,W2,F='#7C9FB3','#94B2C1','#FBF6E9'
    o.append(pa('M 1960,1960 V 1130 C 1890,1040 1760,1010 1650,1060 C 1540,1112 1500,1220 1540,1300 C 1560,1250 1620,1216 1680,1236 C 1740,1262 1740,1360 1690,1450 C 1620,1580 1420,1690 1180,1760 C 1080,1790 980,1850 940,1960 Z',W))
    for d in ['M1920,1220 C1850,1130 1760,1110 1700,1140','M1940,1330 C1870,1220 1800,1190 1770,1210 C1810,1300 1790,1420 1720,1530','M1950,1470 C1890,1360 1850,1330 1838,1330 C1846,1440 1790,1570 1680,1660','M1950,1620 C1920,1530 1900,1500 1890,1500 C1870,1620 1760,1740 1600,1800','M1300,1800 C1440,1770 1560,1720 1640,1660','M1180,1860 C1340,1836 1500,1800 1600,1750','M1400,1900 C1560,1880 1740,1810 1850,1700']: o.append(pa(d,s=W2,w=22))
    def foam(p,k=1): 
        g=''
        for x,y,q,a in p:
            g+=ci(x,y,q*k,F)
            for t in (-34,0,34): e=pol(x,y,q*k*1.75,a+t); g+=ci(*e,q*k*.3,F)+pa(f'M{x:.0f},{y:.0f} L{e[0]:.0f},{e[1]:.0f}',s=F,w=q*k*.5)
        return g
    o.append(foam([(1920,1100,34,250),(1850,1048,34,240),(1770,1024,34,220),(1690,1040,36,200),(1610,1080,38,180),(1552,1140,38,165),(1524,1210,36,140),(1536,1280,30,110),(1600,1222,24,100),(1660,1222,22,80)]))
    for _ in range(26): a=r.uniform(130,260); x,y=pol(1580,1200,r.uniform(130,300),a); o.append(ci(x,y,r.uniform(3,9),F,'stroke="#A9C0CA" stroke-width="1.5"'))
    # cranes
    def crane(x,y,k,f=1): return f'<g transform="translate({x},{y}) scale({f*k},{k})">'+pa('M0,0 C-40,-50 -100,-60 -150,-30 C-110,-30 -70,-10 -40,18Z','#FBF6E9','#7C93A3',4)+pa('M0,0 C30,-60 90,-90 140,-76 C100,-60 60,-20 36,18Z','#FBF6E9','#7C93A3',4)+pa('M140,-76 L104,-62 M150,-30','#7C93A3','#7C93A3',3)+pa('M-46,16 C-10,-4 40,0 70,10 C100,18 130,8 156,-6 L160,0 C134,26 100,34 60,30 C20,34 -20,30 -46,16Z','#FBF6E9','#7C93A3',4)+ci(158,-4,7,'#E39482')+pa('M164,-3 l22,2',s='#7C93A3',w=4)+pa('M-46,20 l-54,14 M-44,24 l-50,20',s='#7C93A3',w=4)+'</g>'
    o+=[crane(1010,1010,.95),crane(780,1120,.62),crane(1250,900,.5),crane(420,960,.45)]
    return '<defs><filter id="pp" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="5"/><feColorMatrix type="matrix" values="0 0 0 0 .55 0 0 0 0 .45 0 0 0 0 .3 0 0 0 .5 -.2"/></filter></defs>'+''.join(o)+'<rect width="1920" height="1920" filter="url(#pp)" opacity=".5"/>'
