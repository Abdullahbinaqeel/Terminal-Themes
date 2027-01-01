# Cuts the main part out of every theme's own picture, for the terminal of VS Code:
# themes/*/small.png (next to the greeting), wide.png (the right side of the whole terminal, see-through so text stays readable), full.png (the same for places without text)
# and small.txt (columns small.png takes, rows a tab needs for it; the theme's colours; columns of wide.png for one row).
#   python small.py [name ...] [--sheet out.png]
import sys,re,json,pathlib,subprocess,numpy as np
from PIL import Image,ImageDraw
ROOT=pathlib.Path(__file__).resolve().parent.parent/'themes'; ROWS=7; HIGH=300; WIDE=440; CELL=2.3     # a cell of the terminal is about 2.3 times as high as wide
# left, top, width, height on a picture of 1920 x 1920
BOX={'blueprint':(620,1090,1180,640),'boba':(780,960,1140,930),'chalkboard':(740,860,1160,960),'deco':(620,560,1300,1300),'groove':(680,640,1240,1270),'jaali':(280,560,1640,1340),'jasmine':(700,0,1220,1000),'kapow':(790,960,1130,930),
 'koi':(560,700,1360,1220),'lily':(900,880,1020,1040),'mecha':(700,740,1220,1180),'medusa':(560,620,1360,1300),'mochi':(480,980,1440,940),'moth':(760,620,1160,1260),'motherboard':(760,720,1160,1060),'orbit':(520,1000,1400,860),
 'pocket':(380,640,1540,1200),'pocket-black':(560,820,1240,1100),'printout':(760,900,1160,1000),'printout-black':(600,660,1320,1240),'redline':(380,820,1540,1100),'rose':(940,0,980,1000),'sunflower':(940,940,980,980),'touge':(500,760,1420,1080),
 'tourbillon':(600,760,1320,1160),'truckart':(620,940,1300,940),'ukiyo':(480,800,1440,1080),'station':(600,860,1320,860),'cassette':(620,740,1300,1080)}
ORDER='black red green yellow blue purple cyan white brightBlack brightRed brightGreen brightYellow brightBlue brightPurple brightCyan brightWhite'.split()
def colours(t):
    """the theme's own text, background, cursor and 16 colours, for one tab only"""
    osc=lambda k,c:f'\x1b]{k};{c}\x1b\\'
    return osc(10,t['foreground'])+osc(11,t['background'])+osc(12,t.get('cursorColor',t['foreground']))+''.join(osc(f'4;{i}',t[k]) for i,k in enumerate(ORDER))
def cut(n,t):
    x,y,w,h=BOX.get(n) or BOX[n.replace('-black','')]; im=Image.open(ROOT/n/json.loads((ROOT/n/'theme.json').read_text(encoding='utf-8'))['background']).convert('RGB'); k=im.size[0]/1920
    size=(round(HIGH*w/h),HIGH); a=np.asarray(im.crop([round(v*k) for v in (x,y,x+w,y+h)]).resize(size,Image.LANCZOS))/255.
    bg=np.array([int(t['background'][i:i+2],16) for i in (1,3,5)])/255; d=a-bg; g=np.clip(.8/max(np.percentile(np.abs(d).max(2),99),.05),1,3.2)     # behind text the picture is quiet, here it may be seen
    f=lambda n:np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(HIGH*.07),0,1); d=d*g*(f(size[0])[None,:]*f(size[1])[:,None])[...,None]        # soft edges
    return Image.fromarray((np.clip(bg+d,0,1)*255+.5).astype('uint8')),round(ROWS*2*w/h)
def wide(n,t):
    x,y,w,h=BOX.get(n) or BOX[n.replace('-black','')]; im=Image.open(ROOT/n/json.loads((ROOT/n/'theme.json').read_text(encoding='utf-8'))['background']).convert('RGB'); k=im.size[0]/1920; x=max(0,x-.25*w)
    size=(round(WIDE*(1920-x)/h),WIDE); a=np.asarray(im.crop([round(v*k) for v in (x,y,1920,y+h)]).resize(size,Image.LANCZOS))/255.
    bg=np.array([int(t['background'][i:i+2],16) for i in (1,3,5)])/255; d=a-bg; d=d*np.clip(.5/max(np.percentile(np.abs(d).max(2),98),.05),1,1.7)
    full=np.where(d>0,d/np.maximum(1-bg,1e-3),-d/np.maximum(bg,1e-3)).max(2); see=np.clip(full,0,.5); c=np.clip(bg+d/np.maximum(full,1e-3)[...,None],0,1)     # only what differs from the background is there, never more than half, so text stays readable
    r=lambda n,a,b:np.clip(np.minimum((np.arange(n)+1)/(n*a),(n-np.arange(n))/(n*b)),0,1); see=see*r(size[0],.2,.03)[None,:]*r(size[1],.08,.04)[:,None]; see[see<.02]=0
    return Image.fromarray((np.dstack([c,see])*255+.5).astype('uint8')),round(CELL*size[0]/WIDE,3)
def full(n,t):
    """the same part in its full colours, for the places without text (Windows); see-through where nothing is drawn"""
    x,y,w,h=BOX.get(n) or BOX[n.replace('-black','')]; im=Image.open(ROOT/n/json.loads((ROOT/n/'theme.json').read_text(encoding='utf-8'))['background']).convert('RGB'); k=im.size[0]/1920; x=max(0,x-.25*w)
    size=(round(WIDE*(1920-x)/h),WIDE); a=np.asarray(im.crop([round(v*k) for v in (x,y,1920,y+h)]).resize(size,Image.LANCZOS))/255.
    bg=np.array([int(t['background'][i:i+2],16) for i in (1,3,5)])/255; d=a-bg; d=d*np.clip(.5/max(np.percentile(np.abs(d).max(2),98),.05),1,1.7)
    r=lambda n,a,b:np.clip(np.minimum((np.arange(n)+1)/(n*a),(n-np.arange(n))/(n*b)),0,1); d=d*(r(size[0],.2,.03)[None,:]*r(size[1],.08,.04)[:,None])[...,None]
    return Image.fromarray((np.dstack([np.clip(bg+d,0,1),np.abs(d).max(2)>.02])*255+.5).astype('uint8'))
def small_enough(im,f):
    for high in (WIDE,380,320,270):
        for colours in (200,128,90):
            im.resize((round(im.size[0]*high/WIDE),high),Image.LANCZOS).quantize(colours,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).save(f,optimize=True)
            if f.stat().st_size<=60*1024: return
    raise SystemExit(f'{f} is too large')
if __name__=='__main__':
    need=json.loads(subprocess.run(['node',str(pathlib.Path(__file__).with_name('rows.js'))],capture_output=True,text=True,check=True).stdout); names=[a for a in sys.argv[1:] if a in need] or sorted(need);     # all, or only the ones named
    m=Image.new('RGB',(8*230,5*166),(70,70,70)); big=0
    for i,n in enumerate(names):
        t=json.loads((ROOT/n/'theme.json').read_text(encoding='utf-8'))['terminal']['scheme']; im,cols=cut(n,t); q=im.quantize(128,dither=Image.Dither.NONE); q.save(ROOT/n/'small.png',optimize=True); big=max(big,(ROOT/n/'small.png').stat().st_size)
        big_one,ratio=wide(n,t); small_enough(big_one,ROOT/n/'wide.png'); small_enough(full(n,t),ROOT/n/'full.png'); big=max(big,(ROOT/n/'wide.png').stat().st_size)
        (ROOT/n/'small.txt').write_text(f'{cols} {need[n]+ROWS}\n{colours(t)}\n{ratio}\n',encoding='utf-8',newline='\n'); s=q.convert('RGB'); s.thumbnail((226,150)); m.paste(s,(i%8*230,i//8*166+13)); ImageDraw.Draw(m).text((i%8*230,i//8*166),f'{n} {cols}',fill='white')
    if '--sheet' in sys.argv: m.save(sys.argv[sys.argv.index('--sheet')+1])
    print(len(names),'pictures, the largest',big//1024,'KB')
