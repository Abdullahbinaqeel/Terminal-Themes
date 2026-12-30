# Drawing tools for the pitch-black themes: one colour, dark fills, thin lighter outlines, like the flower themes.
# Tones run from 0 (black) to 255 (full colour): fills 8-60, lines 60-200. ink() turns them into the colour of the theme.
import math,random,re as rx
import numpy as np
S=1920
def pol(cx,cy,r,deg): a=math.radians(deg); return cx+r*math.cos(a),cy+r*math.sin(a)
def ink(svg,hue):
    c=[int(hue[i:i+2],16) for i in (0,2,4)]; m=max(c); c=[x*255/m for x in c]; y=(.3*c[0]+.59*c[1]+.11*c[2])/255; k=1.06+max(0,.93-y)*.9
    return rx.sub(r'"t(\d+)"',lambda q:'"#'+''.join(f'{min(255,round(int(q[1])/255*x*k)):02X}' for x in c)+'"',svg)
T=lambda v:'none' if v is None else f't{max(0,round(v))}'
def A(f,l,w,x): return f'fill="{T(f)}"'+(f' stroke="{T(l)}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"' if l is not None else '')+' '+x
def P(d,f=None,l=None,w=1.8,x=''): return f'<path d="{d}" {A(f,l,w,x)}/>'
def C(x,y,r,f=None,l=None,w=1.8,x_=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" {A(f,l,w,x_)}/>'
def E(x,y,a,b,f=None,l=None,w=1.8,rot=0,x_=''): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" {A(f,l,w,x_)}'+(f' transform="rotate({rot:.1f} {x:.1f} {y:.1f})"' if rot else '')+'/>'
def R(x,y,w_,h,f=None,l=None,w=1.8,r=0,x_=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w_:.1f}" height="{h:.1f}" rx="{r}" {A(f,l,w,x_)}/>'
def G(p,f=None,l=None,w=1.8,x=''): return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in p)}" {A(f,l,w,x)}/>'
def V(p,l,w=1.6,x=''): return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in p)}" {A(None,l,w,x)}/>'
def L(x1,y1,x2,y2,l,w=1.6,x=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {A(None,l,w,x)}/>'
def X(x,y,t,size,f=None,l=None,w=1.4,font='Bahnschrift',x_='',a='middle'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-family="{font}" text-anchor="{a}" {A(f,l,w,x_)}>{t}</text>'
def gr(s,x=0,y=0,rot=0,k=1,ky=None): return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({k},{k if ky is None else ky})">{s}</g>'
def cr(p,n=16,closed=False):   # smooth curve through points, as an array
    p=np.array(p,float); q=np.vstack([p[-1],p,p[0],p[1]]) if closed else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]; t=np.arange(n)[:,None]/n
    for i in range(1,len(q)-2): a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.vstack(o+([] if closed else [p[-1:]]))
def O(p,f=None,l=None,w=1.8,x='',n=14): return G(cr(p,n,True),f,l,w,x)
def Q(p,l,w=1.6,x='',n=14): return V(cr(p,n),l,w,x)
def nor(c): g=np.gradient(c,axis=0); m=np.hypot(*g.T)[:,None]+1e-9; return np.stack([-g[:,1],g[:,0]],1)/m
def band(c,wf,f,l,w=1.8,x=''):   # a ribbon around a curve; wf gives half the width for 0..1
    n=nor(c); h=np.array([wf(t) for t in np.linspace(0,1,len(c))])[:,None]; return G(np.vstack([c+n*h,(c-n*h)[::-1]]),f,l,w,x)
def strap(d,w,f,l,e=1.7,x=''): return P(d,None,l,w,x)+P(d,None,f,w-2*e,x)   # line with two edges
def dpath(p,closed=False): return 'M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in p)+('Z' if closed else '')
def arc(cx,cy,r,a0,a1): x0,y0=pol(cx,cy,r,a0); x1,y1=pol(cx,cy,r,a1); return f'M{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 {int(a1-a0>180)} 1 {x1:.1f},{y1:.1f}'
def clip(i,d,s): return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def stars(n,seed,y1=S,y0=0,t=(28,60)): r=random.Random(seed); return ''.join(C(r.uniform(0,S),r.uniform(y0,y1),r.choice([1.2,1.5,2.1]),r.uniform(*t)) for _ in range(n))
def spark(x,y,k,l=90): return P(f'M{x},{y-k} Q{x},{y} {x+k*.7},{y} Q{x},{y} {x},{y+k} Q{x},{y} {x-k*.7},{y} Q{x},{y} {x},{y-k}',l*.5,l,1.2)
def leaf(x,y,ln,ang,wd=.3,f=20,l=90,veins=6,bend=.1):
    t=np.linspace(0,1,40); h=ln*wd*np.sin(np.pi*t**.7)**.9; h[-1]=0; m=ln*bend*t*t; c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); z=lambda a,b:np.stack([x+a*c-b*s,y+a*s+b*c],1)
    o=G(np.vstack([z(ln*t,m+h),z(ln*t[::-1],(m-h)[::-1])]),f,l,1.5)+V(z(ln*t,m)[:-1],l*.85,1.4)
    for i in range(veins):
        a=int(4+i*30/veins)
        for q in (1,-1): b=min(38,a+7); o+=V(np.vstack([z(ln*t[[a]],m[[a]]),z(ln*t[[(a+b)//2]],m[[(a+b)//2]]+q*h[[(a+b)//2]]*.5),z(ln*t[[b]],m[[b]]+q*h[[b]]*.88)]),l*.5,1)
    return o
def swap(svg,fills,strokes,k=.42,w=1.8):   # an existing coloured drawing in tones: fill -> (fill, outline), stroke -> tone
    def tag(m):
        s=m[0]; f=rx.search(r'fill="(#[0-9A-Fa-f]+)"',s); q=rx.search(r'stroke="(#[0-9A-Fa-f]+)"',s)
        if q:
            s=s.replace(q[0],f'stroke="{T(strokes.get(q[1].upper(),strokes.get("*",100)))}"'); s=rx.sub(r'stroke-width="([\d.]+)"',lambda z:z[0] if float(z[1])>20 else f'stroke-width="{max(1.2,float(z[1])*k):.2f}"',s)
        if f:
            v=fills.get(f[1].upper(),fills.get('*',(20,90)))
            if v is None: return '' if s.endswith('/>') else s
            s=s.replace(f[0],f'fill="{T(v[0])}"')
            if not q and v[1] is not None: s=rx.sub(r' stroke="none"| stroke-width="[\d.]+"','',s); s=rx.sub(r'(/?>)$',f' stroke="{T(v[1])}" stroke-width="{w}" stroke-linejoin="round"\\1',s)
        return s
    return rx.sub(r'<(?:path|circle|ellipse|rect|polygon|polyline|line|text|g)\b[^>]*>',tag,svg)
