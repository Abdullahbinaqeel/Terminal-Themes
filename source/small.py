# Cuts the main part out of every theme's own picture, for the terminal of VS Code:
# themes/*/small.png (the picture) and small.txt (columns it takes, rows a tab needs for it, the theme's colours).
#   python small.py [--sheet out.png]
import sys,re,json,pathlib,subprocess,numpy as np
from PIL import Image,ImageDraw
ROOT=pathlib.Path(__file__).resolve().parent.parent/'themes'; ROWS=7; HIGH=300
# left, top, width, height on a picture of 1920 x 1920
BOX={'blueprint':(620,1090,1180,640),'boba':(780,960,1140,930),'chalkboard':(740,860,1160,960),'deco':(620,560,1300,1300),'groove':(680,640,1240,1270),'jaali':(280,560,1640,1340),'jasmine':(700,0,1220,1000),'kapow':(790,960,1130,930),
 'koi':(560,700,1360,1220),'lily':(900,880,1020,1040),'mecha':(700,740,1220,1180),'medusa':(560,620,1360,1300),'mochi':(480,980,1440,940),'moth':(760,620,1160,1260),'motherboard':(760,720,1160,1060),'orbit':(520,1000,1400,860),
 'pocket':(380,640,1540,1200),'pocket-black':(560,820,1240,1100),'printout':(760,900,1160,1000),'printout-black':(600,660,1320,1240),'redline':(380,820,1540,1100),'rose':(940,0,980,1000),'sunflower':(940,940,980,980),'touge':(500,760,1420,1080),
 'tourbillon':(600,760,1320,1160),'truckart':(620,940,1300,940),'ukiyo':(480,800,1440,1080)}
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
if __name__=='__main__':
    need=json.loads(subprocess.run(['node',str(pathlib.Path(__file__).with_name('rows.js'))],capture_output=True,text=True,check=True).stdout); names=sorted(need); m=Image.new('RGB',(8*230,5*166),(70,70,70)); big=0
    for i,n in enumerate(names):
        t=json.loads((ROOT/n/'theme.json').read_text(encoding='utf-8'))['terminal']['scheme']; im,cols=cut(n,t); q=im.quantize(128,dither=Image.Dither.NONE); q.save(ROOT/n/'small.png',optimize=True); big=max(big,(ROOT/n/'small.png').stat().st_size)
        (ROOT/n/'small.txt').write_text(f'{cols} {need[n]+ROWS}\n{colours(t)}\n',encoding='utf-8',newline='\n'); s=q.convert('RGB'); s.thumbnail((226,150)); m.paste(s,(i%8*230,i//8*166+13)); ImageDraw.Draw(m).text((i%8*230,i//8*166),f'{n} {cols}',fill='white')
    if '--sheet' in sys.argv: m.save(sys.argv[2])
    print(len(names),'pictures, the largest',big//1024,'KB')
