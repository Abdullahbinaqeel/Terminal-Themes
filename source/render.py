# Draws backgrounds: python render.py OUTDIR [name ...]
import sys,subprocess,tempfile,pathlib,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import art1,art2,art3,noir
from palettes import THEMES
CH="C:/Program Files/Google/Chrome/Application/chrome.exe"
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
srgb=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,1)**(1/2.4)-.055)
FADE={'chalkboard-black':.5,'redline':.5,'blueprint':.62,'orbit':.78,'mecha':.85,'motherboard':.8}   # how strongly the picture shows
# the info rows and the prompt usually sit at the bottom, so the picture is calmer there
FLOOR={'truckart':.42,'ukiyo':.5,'motherboard':.5,'groove':.5,'chalkboard':.45,'boba':.55,'mochi':.75,'kapow':.8,'pocket':.7,'printout':.7,'station':.85,'cassette':.8}
K=np.array([.2126,.7152,.0722])
def lum(h): return float(lin(np.array([int(h[i:i+2],16) for i in (0,2,4)])/255)@K)
def draw(name,out):
    svg=noir.ART.get(name) or getattr(art1,name,None) or getattr(art2,name,None) or getattr(art3,name); d=pathlib.Path(tempfile.mkdtemp())
    (d/'a.html').write_text(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1920" viewBox="0 0 1920 1920">{svg()}</svg>',encoding='utf-8')
    subprocess.run([CH,'--headless','--disable-gpu','--hide-scrollbars',f'--user-data-dir={d/"p"}','--window-size=1920,1920',f'--screenshot={d/"a.png"}',(d/'a.html').as_uri()],capture_output=True,timeout=110)
    a=lin(np.asarray(Image.open(d/'a.png').convert('RGB'))/255); t=THEMES[name]; f=lum(t['fg']); L=a@K
    b=lin(np.array([int(t['bg'][i:i+2],16) for i in (0,2,4)])/255); y=np.clip((np.arange(1920)-1500)/200,0,1)[:,None,None]; y=y*y*(3-2*y)
    a=b+(a-b)*FADE.get(name,1)*(1-y*(1-FLOOR.get(name,.85 if name in noir.ART else .7))); L=a@K
    # Text must stay readable on every pixel: contrast at least 4.6 for normal text, 2.6 for quiet labels
    q=lum(t['dim'])
    if f>lum(t['bg']): top=min((f+.05)/4.6,(q*1.25+.05)/2.6)-.05; k=np.minimum(1,top/np.maximum(L,1e-6)); a=a*k[...,None]
    else: low=max(4.6*(f+.05),2.6*(q+.05))-.05; Lb=float(b@K); m=np.clip((low-L)/np.maximum(Lb-L,1e-6),0,1); a=a+(b-a)*m[...,None]
    a=np.asarray((srgb(a)*255+.5).astype('uint8')); base=np.median(a.reshape(-1,3),0) if name in noir.ART else None
    assert base is None or not base.any(),f'{name}: background is not black {base}'
    im=Image.fromarray(a); im.save(out/f'{name}-art.png',optimize=True); return name
if __name__=='__main__':
    out=pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True,parents=True); names=sys.argv[2:] or list(THEMES)
    with ThreadPoolExecutor(2) as ex: print(*ex.map(lambda n:draw(n,out),names))
