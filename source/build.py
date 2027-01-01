# Builds themes into ..\themes\<name>\ : python build.py [name ...]    (all when no name is given)
# Coloured themes: palettes.py (colours), layouts.py (info rows and prompt), art1.py/art2.py/art3.py (backgrounds).
# Pitch-black themes: noir.py (colours, info rows, prompt), noir1.py to noir4.py (drawings), ink.py (drawing tools). engine.*: shared code.
import sys,json,re,shutil,subprocess,pathlib,datetime,tempfile
import mac
from concurrent.futures import ThreadPoolExecutor
from palettes import THEMES
from layouts import D
from render import draw,lum
HERE=pathlib.Path(__file__).parent; SAVED=HERE.parent/'themes'
ABOUT={'orbit':'colour planets on pure black','redline':'race car dashboard','blueprint':'technical drawing of a sports car','touge':'night drive on a mountain pass','truckart':'painted truck with a peacock',
 'motherboard':'green circuit board with gold pins','printout':'striped printer paper with a coffee ring','chalkboard':'computer science on a school board','pocket':'handheld game in four greens','mecha':'giant robot and its cockpit','kapow':'comic book page',
 'mochi':'a stack of soft cats','boba':'bubble tea and a bear','groove':'seventies stripes and a record','ukiyo':'japanese wave print','station':'small japanese station, the board flips when you switch git branch','cassette':'mix tape, a new one slides in when you switch git branch'}
GROUP={'orbit':'space','redline':'cars','blueprint':'cars','touge':'cars','truckart':'cars','motherboard':'code','printout':'code','chalkboard':'code','pocket':'play','mecha':'play','kapow':'play','mochi':'cute','boba':'cute','groove':'art','ukiyo':'art','station':'git','cassette':'git'}
import noir
ABOUT.update(noir.ABOUT); GROUP.update(noir.GROUP)
TURN=r"""    // When the branch of this folder changes, the rows above the input are drawn again a few times, for less than half a second, until the new name stands there. A key ends it at once.
    static int turn = -1; static string oldBranch = "", lastBranch = "", lastRoot = "";
    static void Switched()
    {
        string root = ""; if (branch != "") for (string d = dir; !string.IsNullOrEmpty(d); d = Path.GetDirectoryName(d)) if (File.Exists(Path.Combine(d, ".git")) || Directory.Exists(Path.Combine(d, ".git"))) { root = d; break; }
        turn = root != "" && root == lastRoot && branch != lastBranch ? 0 : -1; oldBranch = lastBranch; lastBranch = branch; lastRoot = root;
    }
    static void Turn()
    {
        while (turn >= 0)
        {
            bool key = true; Thread.Sleep(45); try { key = Console.KeyAvailable; } catch { }
            lock (gate) { turn = key || turn >= 8 ? -1 : turn + 1; Redraw(); }
        }
    }

"""
rgb=lambda h:[int(h[i:i+2],16) for i in (0,2,4)]
mix=lambda a,b,t:''.join(f'{round(x+(y-x)*t):02X}' for x,y in zip(rgb(a),rgb(b)))
def ratio(a,b): x,y=sorted((lum(a),lum(b)),reverse=True); return (x+.05)/(y+.05)
def strong(c,bg,fg,need):
    for k in range(41):
        m=mix(c,fg,k/40)
        if ratio(m,bg)>=need: return m
    return fg
u=lambda ch:f'0x{ord(ch):04X}'
def build(name):
    t=dict(THEMES[name]); d=D[name]; bg,fg=t['bg'],t['fg']; out=SAVED/name; f=out
    old=next(iter(out.glob('*.png')),None); kept=(old.name,old.read_bytes()) if old else None
    shutil.rmtree(out,ignore_errors=True); f.mkdir(parents=True)
    for k,n in (('soft',8 if not t['light'] else 6.5),('dim',6.3 if not t['light'] else 5.2),('acc',4.5),('cmd',4.5),('low',4.5)): t[k]=strong(t[k],bg,fg,n)
    an=[strong(c,bg,fg,4.6) for c in t['ansi']]; far='000000' if t['light'] else 'FFFFFF'; br=[mix(c,far,.28) for c in an]
    round_=not name.startswith('printout')
    # C# helper
    cs=(HERE/'engine.cs').read_text(encoding='utf-8')
    const=f'''    const string E = "\\u001b", Text = "{fg}", Soft = "{t['soft']}", Dim = "{t['dim']}", Orange = "{t['acc']}", Surface = "{t['surface']}", Off = "{t['off']}";
    const string Red = "{t['low']}", Rail = "{t['rail']}", Fail = "{t['low']}";
    const int MarkColumn = {2+len(d['pre'])};
    const char Mark = '\\u{ord(d['mark']):04X}';'''
    cs=cs.replace('%CONST%',const).replace('%LAYOUT%',d['cs'].strip('\n')).replace('%NAME%',name)
    if not round_:   # square brackets instead of pills
        a=cs.index('        string c = Rgb(fill);'); b=cs.index('\n    }',a); cs=cs[:a]+'        return Color(Dim, "[") + inner + Color(Dim, "]");'+cs[b:]
    if d.get('turns'):
        for a,b in (('shown = path; Build(w);','shown = path; Switched(); Build(w);'),('        if (cpu < 0) clock.Change(900','        Turn(); if (cpu < 0) clock.Change(900'),('    public static void BeginInput()',TURN+'    public static void BeginInput()')): assert cs.count(a)==1,a; cs=cs.replace(a,b)
    (f/f'{name}.cs').write_text(cs,encoding='utf-8',newline='\n')
    # PowerShell part, ASCII only
    ps=(HERE/'engine.ps1').read_text(encoding='utf-8'); num=lambda c:';'.join(map(str,rgb(c)))
    syn=dict(Command=t['cmd'],Keyword=an[4],Parameter=t['dim'],String=an[1],Number=an[5],Variable=an[3],Operator=t['dim'],Type=an[3],Member=fg,Comment=t['dim'],Default=fg,Error=t['low'])
    cap=lambda s:s.replace('{part}','$part').replace('{who}','$who').replace('{WHO}','$($who.ToUpper())').replace('{PART}','$($part.ToUpper())')
    sub={'%NAME%':name,'%ABOUT%':ABOUT[name],'%ON%':u('#') if not round_ else '0x2501','%OFFCH%':u('-') if not round_ else '0x2500','%MARK%':u(d['mark']),
      '%PRE%':"''" if not d['pre'] else "[string]("+'+'.join(f'[string][char]{u(c)}' for c in d['pre'])+')','%SYNTAX%':'\n'.join(f'        {k:9}= "$e[38;2;{num(v)}m"' for k,v in syn.items()),
      '%HELLO%':cap(d['hello']),'%SUB%':cap(d['sub']),'%failword%':'failed','%failink%':t['low'] if not round_ else 'FFFFFF','%failback%':'7A1F10' if name=='pocket' else 'B3262B'}
    js=(HERE/'statusline.js').read_text(encoding='utf-8')
    sub2={'%NAME%':name,'%JS%':d['js'],'%ROUND%':'true' if round_ else 'false','%CAPS%':'for (const i of info) i[0] = i[0].toUpperCase()\n' if d.get('caps') else ''}
    for k,v in sub.items(): ps=ps.replace(k,v)
    for k,v in sub2.items(): js=js.replace(k,v)
    for k in ('fg','soft','dim','acc','surface','off','rail','low'): ps=ps.replace(f'%{k}%',t[k]); js=js.replace(f'%{k}%',t[k])
    assert ps.isascii() and not re.search(r'%[A-Za-z]+%',ps+js+cs),(name,re.findall(r'%[A-Za-z]+%',ps+js+cs))
    (f/f'{name}.ps1').write_text(ps,encoding='ascii',newline='\n'); (f/'statusline.js').write_text(js,encoding='utf-8',newline='\n')
    for x in ('errors','files'): shutil.copyfile(HERE/f'{x}.format.ps1xml',f/f'{x}.format.ps1xml')
    img=HERE/'art'/f'{name}-art.png'   # drawn with render.py; without a new drawing the theme keeps its picture
    if not img.exists() and not kept: (HERE/'art').mkdir(exist_ok=True); draw(name,HERE/'art')
    if img.exists(): stamp=datetime.datetime.fromtimestamp(img.stat().st_mtime).strftime('%m%d%H%M%S'); pic=f'{name}-{stamp}.png'; shutil.copyfile(img,f/pic)   # new name after a change: Windows Terminal remembers pictures by name
    else: pic=kept[0]; (f/pic).write_bytes(kept[1])
    row=mix(bg,'000000',.10 if t['light'] else .28); font=d['font'] or ('Cascadia Mono',11); H=lambda c:'#'+c
    names=['red','green','yellow','blue','purple','cyan']
    scheme=dict(background=H(bg),foreground=H(fg),cursorColor=H(t['acc']),selectionBackground=H(t['off'] if name!='kapow' else 'FFF0A8'),black=H(bg),white=H(t['soft']),brightBlack=H(t['dim']),brightWhite=H(far if t['light'] else 'FFFFFF'),**{n:H(c) for n,c in zip(names,an)},**{'bright'+n.capitalize():H(c) for n,c in zip(names,br)})
    ov=dict(claude=t['acc'],claudeShimmer=t['acc'],text=fg,inverseText=bg,inactive=t['dim'],inactiveShimmer=t['dim'],subtle=t['dim'] if t['light'] else mix(t['off'],fg,.25),suggestion=t['acc'],remember=t['acc'],permission=t['acc'],permissionShimmer=t['acc'],promptBorder=t['rail'],promptBorderShimmer=t['rail'],bashBorder=t['cmd'],
      userMessageBackground=t['surface'],userMessageBackgroundHover=mix(t['surface'],t['off'],.3),bashMessageBackgroundColor=t['surface'],memoryBackgroundColor=t['surface'],selectionBg=t['off'],composerSidebarBackground=bg,rate_limit_fill=t['acc'],rate_limit_empty=t['off'],briefLabelYou=t['cmd'],briefLabelClaude=t['acc'])
    json.dump(dict(name=name,about=ABOUT[name],group=GROUP[name.replace('-black','')],look='black' if bg=='000000' else 'colour',builtin=True,background=pic,
      terminal=dict(defaults=dict(font=dict(face=font[0],size=font[1],weight=font[2] if len(font)>2 else 'normal',cellHeight='1.3'),cursorShape='bar',padding='44, 18, 40, 20' if name=='printout' else '26, 18, 26, 20',opacity=100,useAcrylic=False,backgroundImageOpacity=1,backgroundImageStretchMode='uniformToFill',backgroundImageAlignment='bottomRight',antialiasingMode='grayscale',scrollbarState='hidden'),
        theme=dict(tab=dict(background=H(bg)+'FF',unfocusedBackground=H(row)+'FF',showCloseButton='hover'),tabRow=dict(background=H(row)+'FF',unfocusedBackground=H(row)+'FF'),window=dict(applicationTheme='light' if t['light'] else 'dark',frame=H(row)+'FF',unfocusedFrame=H(row)+'FF',useMica=False)),scheme=scheme),
      claude=dict(base='light-daltonized' if t['light'] else 'dark-daltonized',overrides={k:H(v) for k,v in ov.items()})),
      open(out/'theme.json','w',encoding='utf-8',newline='\n'),indent=2); (out/'theme.json').open('a',newline='\n').write('\n')
    mac.build(name)   # the same design for the Mac
    dll=pathlib.Path(tempfile.mkdtemp())/'check.dll'   # only to see that it compiles; every PC builds its own
    p=subprocess.run(['powershell','-NoProfile','-NonInteractive','-Command',f"Add-Type -Path '{f/(name+'.cs')}' -ReferencedAssemblies System.Core -OutputAssembly '{dll}'"],capture_output=True,text=True)
    weak=[k for k in ('soft','dim','acc','cmd','low') if ratio(t[k],bg)<4.4]
    return name+(' ok' if p.returncode==0 and not p.stderr.strip() else ' FAILED '+(p.stdout+p.stderr)[:900])+(f' weak {weak}' if weak else '')
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(build,sys.argv[1:] or list(THEMES)): print(r)
    subprocess.run([sys.executable,str(pathlib.Path(__file__).with_name('small.py')),*(sys.argv[1:] or list(THEMES))],check=True)   # the pictures for VS Code, because the folder was emptied
