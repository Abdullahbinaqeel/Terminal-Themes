# Backgrounds, part 3: station and cassette, each in colour and in one colour on black.
# One drawing serves both: every part has a name, and COLOUR and TONE say how that part looks (fill, outline, width). Tones are explained in ink.py.
import math,random
S=1920
def pol(cx,cy,r,deg): a=math.radians(deg); return cx+r*math.cos(a),cy+r*math.sin(a)
class Pen:
    def __init__(s,look,dark): s.look,s.dark,s.o=look,dark,[]
    def a(s,k,x=''):
        f,l,w=s.look[k]; t=lambda v:'none' if v is None else f't{v}' if isinstance(v,int) else '#'+v
        return f'fill="{t(f)}"'+(f' stroke="{t(l)}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if l is not None else '')+' '+x
    def r(s,k,x,y,w,h,r=0,q=''): s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" {s.a(k,q)}/>')
    def c(s,k,x,y,r,q=''): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" {s.a(k,q)}/>')
    def e(s,k,x,y,a,b,q=''): s.o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" {s.a(k,q)}/>')
    def p(s,k,d,q=''): s.o.append(f'<path d="{d}" {s.a(k,q)}/>')
    def g(s,k,p,q=''): s.o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in p)}" {s.a(k,q)}/>')
    def l(s,k,x1,y1,x2,y2,q=''): s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {s.a(k,q)}/>')
    def t(s,k,x,y,text,size,font='Yu Gothic',q='',at='middle'): s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-family="{font}" text-anchor="{at}" {s.a(k,q)}>{text}</text>')
    def open(s,tr): s.o.append(f'<g transform="{tr}">')
    def shut(s): s.o.append('</g>')
    def clip(s,i,d): s.o.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">')

#                    colour: fill, outline, width             black: tones
STATION={'sun':('F6DDBE',None,0),'far':('CDE0DC',None,0),'near':('BAD3CD',None,0),'house':('C9D9D8',None,0),'roof':('A9BFC2',None,0),'win':('E4EEEC',None,0),'tree':('A4C6B4',None,0),'trunk':('9FB0AC',None,0),
 'pole':('9DB2B6',None,0),'wire':(None,'A3B7BA',2.4),'bed':('C2CFCC',None,0),'stone':('AFBFBD',None,0),'rail':('8FA4A8',None,0),
 'body':('FCFEFD','9DB2B6',3),'roofline':('C6D3D4','9DB2B6',2.4),'glass':('6F8A91',None,0),'shine':('8CA5AB',None,0),'stripe':('2FA58F',None,0),'stripe2':('F0A24E',None,0),'door':('EEF4F2','AABCBF',2.4),'seam':(None,'C6D2D3',2),'under':('8B9DA2',None,0),'wheel':('75898F','A9BABD',3),
 'lamp':('F6D98A','AABCBF',2),'led':('4F636A',None,0),'ledtext':('F6C66E',None,0),'person':('A9BDC1',None,0),
 'floor':('D3DEDB',None,0),'edge':('F4F8F6','AABCBF',2),'tactile':('F0C64A',None,0),'bump':('D9AE30',None,0),'tile':(None,'C3D0CD',2),
 'steel':('A9BBBE',None,0),'steel2':('C3D1D2',None,0),'canopy':('B9C9CA',None,0),'rib':(None,'9FB2B5',2.4),
 'board':('4E626A','86999F',3),'flap':('5F757D',None,0),'split':(None,'4E626A',2.6),'letter':('F7F8F2',None,0),'amber':('F6C66E',None,0),'head':('2FA58F',None,0),
 'clock':('FBFDFC','7F949A',7),'tick':(None,'7F949A',3),'hand':(None,'5F757D',8),'second':(None,'E2705A',3),
 'sign':('FCFEFD','9DB2B6',3),'signband':('2FA58F',None,0),'signtext':('5F757D',None,0),'signdot':('F0A24E',None,0),
 'cat':('6F858B',None,0),'cat2':('8FA3A8',None,0),'eye':('F6D98A',None,0),'bench':('7FA9A0',None,0),'bench2':('95A9AC',None,0)}
STATION_B={'sun':(10,60,1.6),'far':(0,44,1.3),'near':(0,62,1.4),'house':(7,58,1.2),'roof':(14,74,1.3),'win':(44,None,0),'tree':(12,66,1.2),'trunk':(20,60,1.2),
 'pole':(16,84,1.4),'wire':(None,60,1.2),'bed':(0,44,1.2),'stone':(18,40,1),'rail':(24,112,1.4),
 'body':(15,176,2.2),'roofline':(20,120,1.6),'glass':(5,118,1.5),'shine':(20,None,0),'stripe':(112,None,0),'stripe2':(66,None,0),'door':(18,112,1.5),'seam':(None,56,1.2),'under':(10,84,1.4),'wheel':(16,112,1.7),
 'lamp':(150,210,1.6),'led':(4,90,1.4),'ledtext':(190,None,0),'person':(38,70,1.1),
 'floor':(0,None,0),'edge':(24,150,1.8),'tactile':(52,120,1.4),'bump':(130,None,0),'tile':(None,30,1.2),
 'steel':(16,96,1.6),'steel2':(26,84,1.3),'canopy':(12,96,1.7),'rib':(None,54,1.2),
 'board':(7,164,2.2),'flap':(24,64,1),'split':(None,5,2.2),'letter':(228,None,0),'amber':(170,None,0),'head':(60,None,0),
 'clock':(10,190,3.4),'tick':(None,150,2.4),'hand':(None,226,6),'second':(None,150,2.4),
 'sign':(12,150,2),'signband':(96,None,0),'signtext':(206,None,0),'signdot':(190,None,0),
 'cat':(22,150,1.7),'cat2':(None,84,1.2),'eye':(230,None,0),'bench':(26,104,1.5),'bench2':(16,90,1.4)}

def station(dark=False):
    p=Pen(STATION_B if dark else STATION,dark); rnd=random.Random(3); GY=1650   # GY: edge of the platform
    p.o.append('<rect width="1920" height="1920" fill="%s"/>'%('#000' if dark else '#DCEAE8'))
    p.c('sun',980,1010,92)
    if dark: [p.l('tile',980-math.sqrt(92**2-d*d),1010+d,980+math.sqrt(92**2-d*d),1010+d) for d in range(10,90,13)]
    def ridge(k,y,h,seed,x0=0):
        r=random.Random(seed); q=[(x,y-h*(.35+.65*abs(math.sin(x/310+seed)))+r.uniform(-9,9)) for x in range(-40,2000,60)]; d=f'M-40,1660 L{q[0][0]},{q[0][1]:.0f} '
        for a,b in zip(q,q[1:]): m=(a[0]+b[0])/2; d+=f'C {m:.0f},{a[1]:.0f} {m:.0f},{b[1]:.0f} {b[0]:.0f},{b[1]:.0f} '
        p.p(k,d+'L1980,1660 Z')
    ridge('far',1330,150,1.2); ridge('near',1420,110,4.1)
    # the town on the other side of the tracks
    x=20
    while x<900:
        w=rnd.uniform(74,118); h=rnd.uniform(56,96); b=1580; t=b-h-60; p.r('house',x,t,w,b-t); f=rnd.random()<.6
        if f: p.g('roof',[(x-9,t),(x+w*.5,t-rnd.uniform(24,38)),(x+w+9,t)])
        else: p.r('roof',x-4,t-8,w+8,9); p.r('roof',x+w*.62,t-28,15,20)
        for i in range(int(w//30)):
            for j in range(2): p.r('win',x+10+i*28,t+16+j*36,14,18,1)
        x+=w+rnd.uniform(4,30)
        if rnd.random()<.55: p.r('trunk',x+16,b-52,5,52); p.e('tree',x+18,b-74,24,33); x+=44
    # poles and wires over the line
    for x in (104,1880): p.r('pole',x,1040,13,560); p.r('pole',x-6,1082,190 if x<1000 else 46,8); p.l('wire',x+8,1046,x+(176 if x<1000 else 40),1082); [p.r('pole',x+q,1066,7,16) for q in ((60,120) if x<1000 else (24,))]
    p.p('wire','M0,1082 Q50,1088 104,1086 Q1000,1140 1920,1086'); p.p('wire','M0,1122 L1920,1122'); [p.l('wire',x,1103+10*math.sin((x-104)/1816*3.14),x,1122) for x in range(210,1900,110)]
    # the bed of the track
    p.r('bed',-10,1590,1940,70); [p.e('stone',rnd.uniform(0,1920),rnd.uniform(1600,1646),rnd.uniform(4,9),rnd.uniform(3,5)) for _ in range(150)]; p.r('rail',-10,1598,1940,8)
    # the train: a rounded nose on the left, the rest leaves the picture on the right
    nose='M 742,1552 C 722,1530 720,1492 730,1450 C 744,1380 772,1300 812,1240 C 834,1208 862,1196 910,1194 L 1960,1194 L 1960,1552 Z'
    p.r('roofline',980,1170,330,26,8); p.r('roofline',1500,1166,380,30,8); [p.l('seam',1000+i*22,1176,1000+i*22,1190) for i in range(14)]; [p.l('seam',1520+i*22,1172,1520+i*22,1190) for i in range(16)]
    p.p('wire','M880,1194 L930,1150 L880,1124 M930,1150 L980,1194 M856,1123 h50',f'stroke-width="{2.4 if dark else 5}"')
    for x in (800,1130,1560): p.r('under',x,1546,250,26,5)
    for x in (830,960,1190,1330,1610,1750,1880): p.c('wheel',x,1574,27); p.c('wheel',x,1574,10)
    p.r('under',745,1548,1200,14,4); p.p('body',nose)
    p.clip('nose',nose); p.r('stripe',700,1452,1300,36); p.r('stripe2',700,1494,1300,9); p.p('stripe','M700,1452 L812,1452 C790,1470 772,1500 764,1552 L700,1552 Z'); p.shut(); p.p('body',nose,'fill-opacity="0"')
    p.p('glass','M 770,1392 C 782,1338 802,1288 828,1252 C 840,1236 852,1232 868,1232 L 892,1232 L 892,1392 Z'); p.p('shine','M 800,1392 L 852,1244 L 874,1236 L 818,1392 Z')
    p.r('glass',910,1244,74,120,10); p.r('lamp',752,1420,46,15,7); p.r('led',1166,1212,168,36,5); p.t('ledtext',1252,1239,'各駅停車',26,q='font-weight="700" letter-spacing="5"')
    def door(x):
        p.r('door',x,1222,118,322,5); p.l('door',x+59,1224,x+59,1542)
        for q in (9,68): p.r('glass',x+q,1244,41,132,7); p.g('shine',[(x+q+7,1376),(x+q+22,1244),(x+q+33,1244),(x+q+18,1376)])
        p.r('stripe',x+3,1452,53,36); p.r('stripe',x+62,1452,53,36); p.r('stripe2',x+3,1494,53,9); p.r('stripe2',x+62,1494,53,9)
    def window(x,w,who=()):
        p.r('glass',x,1262,w,114,10)
        for q in who: p.p('person',f'M{x+q-23},1375 C{x+q-23},1346 {x+q-14},1340 {x+q},1340 C{x+q+14},1340 {x+q+23},1346 {x+q+23},1375 Z'); p.c('person',x+q,1322,15)
        p.g('shine',[(x+w*.62,1376),(x+w*.74,1262),(x+w*.84,1262),(x+w*.72,1376)]); p.l('door',x+w/2,1264,x+w/2,1374)
    for x in (1010,1370,1730): door(x)
    window(1150,200,(48,)); window(1510,200,(66,)); window(1868,120,(30,)); [p.l('seam',x,1200,x,1548) for x in (1000,1138,1360,1498,1720,1858)]
    [p.r('seam',x,1398,58,26,4) for x in (1220,1580)]; p.t('signtext',1249,1418,'2',22,'Bahnschrift',at='middle'); p.t('signtext',1609,1418,'2',22,'Bahnschrift')
    # our platform, with the yellow line for the blind
    p.r('floor',-10,GY,1940,300); p.r('edge',-10,GY,1940,16); [p.l('tile',x,GY+17,x-(960-x)*.32,GY+230) for x in range(-300,2300,96)]; [p.l('tile',-10,y,1930,y) for y in (GY+76,GY+138,GY+230)]
    p.r('tactile',-10,GY+34,1940,26)
    for x in range(4,1920,17):
        for y in (GY+41,GY+53): p.e('bump',x,y,4.2,2.6)
    # the roof over it, a clock and the flip board
    p.g('canopy',[(760,800),(1930,780),(1930,846),(760,846)]); [p.l('rib',x,846,x,801-(x-760)*.017) for x in range(790,1920,44)]; p.r('steel',750,842,1180,15)
    for x in (1420,): pass
    p.r('steel',1836,850,26,GY-850+12); p.r('steel2',1842,850,6,GY-850+12); p.g('steel',[(1836,930),(1744,857),(1762,857),(1836,914)]); p.r('steel',1822,GY,54,14,2)
    p.r('steel',880,857,7,44); p.c('clock',883,964,64); p.c('tick',883,964,54,'stroke-width="1.4"') if dark else None
    for i in range(12): a=pol(883,964,53,i*30); b=pol(883,964,44 if i%3 else 38,i*30); p.l('tick',*a,*b)
    p.l('hand',883,964,*pol(883,964,30,182)); p.l('hand',883,964,*pol(883,964,43,-60),'stroke-width="5"' if not dark else ''); p.l('second',883,964,*pol(883,964,46,130)); p.c('tick',883,964,4)
    bx,by,bw,bh=1010,900,760,216
    for x in (1090,1690): p.r('steel',x-4,857,8,44)
    p.r('board',bx,by,bw,bh,10); p.r('head',bx+8,by+8,bw-16,36,5); p.t('letter',bx+28,by+35,'発車標  Departures',24,'Yu Gothic','font-weight="700"','start'); p.t('letter',bx+bw-28,by+35,'のりば 2',24,'Yu Gothic','font-weight="700"','end')
    def flaps(x,y,text,k='letter',w=27,h=40):
        for i,ch in enumerate(text):
            p.r('flap',x+i*(w+4),y,w,h,3)
            if ch!=' ': p.t(k,x+i*(w+4)+w/2,y+h*.78,ch,h*.8,'Bahnschrift','font-weight="600"')
            p.l('split',x+i*(w+4),y+h/2,x+i*(w+4)+w,y+h/2)
    for i,(tm,name,tr) in enumerate([('09:05','main           ','2'),('09:20','feature/login  ','1'),('09:41','hotfix         ','3')]): flaps(bx+22,by+56+i*50,tm,'amber'); flaps(bx+196,by+56+i*50,name); flaps(bx+708,by+56+i*50,tr,'amber')
    # the name of the station: terminal, between home and root
    sx,sy,sw,sh=236,1330,404,168
    for x in (sx+46,sx+sw-60): p.r('steel',x,sy,14,GY-sy+8); p.r('steel',x-9,GY,32,11,2)
    p.r('sign',sx,sy,sw,sh,8); p.t('signtext',sx+sw/2,sy+66,'ターミナル',54,q='font-weight="700" letter-spacing="3"'); p.t('signtext',sx+sw/2,sy+94,'Terminal',21,'Bahnschrift','letter-spacing="2"')
    p.r('signband',sx+3,sy+108,sw-6,20); p.r('signdot',sx+sw/2-11,sy+107,22,22); p.g('sign',[(sx+18,sy+118),(sx+34,sy+110),(sx+34,sy+126)],'stroke-width="0"')
    p.t('signtext',sx+20,sy+154,'ホーム  home',20,at='start'); p.t('signtext',sx+sw-20,sy+154,'ルート  root',20,at='end')
    # a cat waiting for the train
    X,Y=694,GY+30
    p.p('cat',f'M{X+34},{Y-4} C{X+66},{Y-6} {X+78},{Y-26} {X+66},{Y-44} C{X+74},{Y-24} {X+56},{Y-16} {X+30},{Y-18} Z')
    p.p('cat',f'M{X-28},{Y} C{X-34},{Y-34} {X-22},{Y-60} {X-14},{Y-76} L{X+14},{Y-76} C{X+30},{Y-54} {X+42},{Y-26} {X+38},{Y} Z')
    p.p('cat',f'M{X-26},{Y-92} L{X-23},{Y-124} L{X-6},{Y-110} L{X+6},{Y-110} L{X+23},{Y-124} L{X+26},{Y-92} C{X+26},{Y-70} {X-26},{Y-70} {X-26},{Y-92} Z')
    p.p('cat2',f'M{X-8},{Y-2} C{X-10},{Y-24} {X-8},{Y-36} {X-4},{Y-48} L{X+4},{Y-48} C{X+8},{Y-36} {X+10},{Y-24} {X+8},{Y-2} Z'); [p.e('eye',X+q,Y-94,3.4,4.4) for q in (-10,10)]
    return ''.join(p.o)

CASSETTE={'plate':('DAD1EC',None,0),'line':(None,'7E88A6',2.4),'shell':('EE7A60','D9644E',4),'shell2':('DD6A52',None,0),'edge':(None,'F79A83',3),'screw':('D9644E','F9B5A3',2.4),'slot':(None,'F9B5A3',3),'paper':('FFF6E2',None,0),'paper2':('F2E3C2',None,0),
 's1':('E9B44C',None,0),'s2':('E07A4A',None,0),'s3':('48A79C',None,0),'rule':(None,'DCCDA8',2.4),'ink':('6E6690',None,0),'glass':('A9A1C4','FFF6E2',4),'tape':('A98375',None,0),'tapeline':(None,'BC9A8C',2),'hub':('FFF6E2','D8C9A4',2.4),'hole':('8F87AE',None,0),'tooth':('FFF6E2',None,0),
 'foot':('DD6A52','F79A83',3),'bore':('9C8FB0','EFA08C',2.4),'ribbon':(None,'A98375',15),'ribbon2':(None,'C9AB9D',3),'grip':(None,'F79A83',3),
 'back':('56B3A8','3E9C94',4),'back2':('48A398',None,0),'bpaper':('F6EDD8',None,0),'bink':('7D759C',None,0),
 'pencil':('E9B44C','F4CF80',2.4),'pencil2':('D39B34',None,0),'wood':('FFF0D2',None,0),'lead':('8A83A8',None,0),'metal':('A9B0C6',None,0),'rubber':('E59A9A',None,0)}
CASSETTE_B={'plate':(6,None,0),'line':(None,22,1.2),'shell':(15,190,2.4),'shell2':(9,None,0),'edge':(None,74,1.4),'screw':(12,130,1.6),'slot':(None,150,1.8),'paper':(34,120,1.6),'paper2':(26,None,0),
 's1':(120,None,0),'s2':(84,None,0),'s3':(54,None,0),'rule':(None,96,1.2),'ink':(236,None,0),'glass':(3,170,2),'tape':(14,96,1.5),'tapeline':(None,46,1.1),'hub':(26,190,2),'hole':(3,120,1.5),'tooth':(150,None,0),
 'foot':(11,140,1.8),'bore':(2,130,1.6),'ribbon':(None,64,14),'ribbon2':(None,150,1.5),'grip':(None,66,1.4),
 'back':(8,110,1.8),'back2':(6,None,0),'bpaper':(18,76,1.3),'bink':(130,None,0),
 'pencil':(26,150,1.8),'pencil2':(14,70,1.1),'wood':(50,120,1.4),'lead':(170,None,0),'metal':(60,130,1.3),'rubber':(36,120,1.4)}

def cassette(dark=False):
    p=Pen(CASSETTE_B if dark else CASSETTE,dark); p.o.append('<rect width="1920" height="1920" fill="%s"/>'%('#000' if dark else '#E6DFF3'))
    # level lines behind everything, like the scale of an old deck
    for i,h in enumerate([40,64,96,130,150,118,170,204,180,236,214,170,190,140,160,116,90,120,84,60,74,46,30]): x=300+i*70; [p.r('plate',x,1000-j*24,46,14,3) for j in range(int(h//24)+1)]
    W,H=1040,660
    def tape(back=False):   # drawn around its own middle
        x,y=-W/2,-H/2
        if back:
            p.r('back',x,y,W,H,34); p.r('back2',x+22,y+22,W-44,H-44,22); p.r('bpaper',x+70,y+54,W-140,400,18); p.t('bink',x+130,y+150,'develop',74,'Ink Free','font-weight="700"','start'); [p.l('rule',x+110,y+172+i*36,x+W-110,y+172+i*36) for i in range(2)]; return
        p.r('shell',x,y,W,H,34); p.r('edge',x+18,y+18,W-36,H-36,22)
        for a,b in ((x+44,y+44),(x+W-44,y+44),(x+44,y+H-44),(x+W-44,y+H-44)): p.c('screw',a,b,15); p.l('slot',a-8,b-6,a+8,b+6); p.l('slot',a-6,b+8,a+6,b-8)
        [p.l('grip',x+30,y+150+i*15,x+58,y+150+i*15) for i in range(20)]; [p.l('grip',x+W-58,y+150+i*15,x+W-30,y+150+i*15) for i in range(20)]
        # the label
        lx,ly,lw,lh=x+80,y+44,W-160,424; p.r('paper',lx,ly,lw,lh,20); p.r('paper2',lx+22,ly+22,56,56,8); p.t('ink',lx+50,ly+66,'A',46,'Bahnschrift','font-weight="700"')
        p.t('ink',lx+112,ly+80,'main',84,'Ink Free','font-weight="700"','start'); p.t('ink',lx+lw-34,ly+66,'90',44,'Bahnschrift','font-weight="700"','end'); p.l('rule',lx+100,ly+94,lx+lw-120,ly+94); p.l('rule',lx+100,ly+126,lx+lw-34,ly+126)
        for i,k in enumerate(('s1','s2','s3')): p.r(k,lx,ly+lh-132+i*30,lw,30 if not dark else 26)
        p.t('ink',lx+34,ly+lh-14,'NORMAL BIAS',19,'Bahnschrift','letter-spacing="3"','start'); p.t('ink',lx+lw-34,ly+lh-14,'STEREO',19,'Bahnschrift','letter-spacing="3"','end')
        # the window with both reels
        gx,gy,gw,gh=-300,y+196,600,168; p.r('shell',gx-16,gy-16,gw+32,gh+32,98); p.r('glass',gx,gy,gw,gh,84)
        d=f'M{gx+84},{gy} H{gx+gw-84} A84,84 0 0 1 {gx+gw-84},{gy+gh} H{gx+84} A84,84 0 0 1 {gx+84},{gy} Z'; p.clip('win',d); cy=gy+gh/2; L,R=-196,196
        for c,r in ((L,176),(R,104)): p.c('tape',c,cy,r); [p.c('tapeline',c,cy,q) for q in range(66,r-3,9)]
        p.shut(); p.r('glass',gx,gy,gw,gh,84,'fill-opacity="0"')
        for i in range(7): p.l('rule',-54+i*18,gy+gh-34,-54+i*18,gy+gh-(20 if i%3 else 12))
        for c,a0 in ((L,12),(R,38)):
            p.c('hub',c,cy,55); p.c('hole',c,cy,38)
            for i in range(6): p.g('tooth',[pol(c,cy,40,a0+i*60-9),pol(c,cy,40,a0+i*60+9),pol(c,cy,25,a0+i*60+8),pol(c,cy,25,a0+i*60-8)])
        # the foot with its holes
        p.g('foot',[(-330,H/2),(-296,H/2-128),(296,H/2-128),(330,H/2)]); [p.c('bore',q,H/2-52,r) for q,r in ((-226,22),(226,22),(-120,15),(120,15))]; p.r('bore',-32,H/2-72,64,40,6)
    p.open('translate(1490,1190) rotate(13)'); tape(True); p.shut()
    # tape that came out: it leaves the foot, makes two loops and runs off to the left
    d='M 1100,1712 C 1040,1800 900,1800 850,1716 C 806,1640 700,1636 676,1712 C 654,1784 748,1822 786,1752 C 826,1676 700,1560 560,1610 C 470,1642 452,1730 380,1744'
    p.p('ribbon',d); p.p('ribbon2',d,'transform="translate(0,-5)"' if not dark else 'transform="translate(0,-6)"'); p.p('ribbon2',d,'transform="translate(0,6)"') if dark else None
    p.open('translate(1240,1400) rotate(-7)'); tape(); p.shut()
    # the pencil that winds it back
    p.open('translate(486,1400) rotate(-62)'); n=430
    p.r('pencil',-n/2,-17,n,34); p.r('pencil2',-n/2,5,n,12); p.l('pencil2',-n/2,-6,n/2,-6) if dark else None; p.g('wood',[(n/2,-17),(n/2+58,0),(n/2,17)]); p.g('lead',[(n/2+38,-6),(n/2+58,0),(n/2+38,6)]); p.r('metal',-n/2-36,-18,36,36); [p.l('line',-n/2-36+i*9,-17,-n/2-36+i*9,17) for i in (1,2,3)]; p.r('rubber',-n/2-74,-17,40,34,9); p.shut()
    return ''.join(p.o)
