# The pitch-black themes: colour, info rows and prompt. Drawings are in noir1.py to noir4.py (tools: ink.py).
import re
from palettes import THEMES,T
from layouts import D
import noir1,noir2,noir3,noir4
from ink import ink
W='FFFFFF'; rgb=lambda h:[int(h[i:i+2],16) for i in (0,2,4)]
mix=lambda a,b,t:''.join(f'{round(x+(y-x)*t):02X}' for x,y in zip(rgb(a),rgb(b)))
part=lambda h,t:mix('000000',h,t)
def shade(c,h):   # a colour of the original as a light or dark step of the one colour
    v=sum(x*k for x,k in zip(rgb(c),(.3,.59,.11)))/255; return mix(h,W,(v-.72)*2.2) if v>.72 else part(h,.34+v*.9)
#            colour    needs attention   about
HUE={'redline':('FF4A4A','FFC04A','race dashboard in fine red lines'),'blueprint':('6FA8FF','FFB45A','sports car drawing in pale blue lines'),'touge':('9AB8D8','FFB45A','moonlit mountain road in silver'),
 'truckart':('25C2D6','FFB45A','turquoise peacock with every feather drawn'),'motherboard':('E0935C','FF7A7A','circuit board in copper'),'printout':('BFE3BE','FFB45A','old line printer at work'),'chalkboard':('E8E6DC','FF9A8E','white chalk on black'),
 'pocket':('B6D334','FF8A6A','handheld game console'),'mecha':('8B78FF','FFB45A','violet robot head'),'kapow':('FFD11A','FF7A6A','comic explosion in yellow lines'),'mochi':('FF9EBB','FFC04A','a stack of cats in soft pink lines'),
 'boba':('DDA574','FF8A7A','bubble tea and a bear in caramel'),'groove':('FF8A3D','FF7A8A','record player and stripes in orange'),'ukiyo':('FF6A4A','FFC04A','the great wave in vermilion'),'orbit':('E9CF9A','FF9A8E','ringed planet in pale gold'),
 'station':('8FE3FF','FFB45A','last train of the night in ice blue lines'),'cassette':('F472D0','FFC04A','mix tape in magenta lines')}
NEW={'koi':('7FE0C0','FFB45A','two koi circling in a lotus pond'),'moth':('C4F0A0','FFB45A','luna moth under the phases of the moon'),'tourbillon':('E8B4A0','FF8A7A','open watch with all its gears'),
 'jaali':('2FCB7E','FFB45A','carved lattice window and lanterns'),'medusa':('C86BFF','FFB45A','jellyfish in deep water'),'deco':('E8C872','FF8A7A','art deco tower in champagne gold')}
def palette(h,low): return T(bg='000000',fg=mix(h,W,.86),soft=mix(h,W,.55),dim=mix(h,'9A9A9A',.55),acc=h,cmd=mix(h,W,.25),surface=part(h,.11),off=part(h,.27),rail=part(h,.45),low=low,light=0,ansi=['F0706A','9CC98A','E9B872','7FB7D4','B9A2EA','7CC4C4'])
def recolour(n,h):
    d=dict(D[n]); s,s2,off=part(h,.11),part(h,.19),part(h,.27); cs=d['cs']; js=d['js']
    if n=='kapow':
        for a,b in [('Cap("D9002A", "FFFFFF"',f'Cap("@{h}", "@000000"'),('Cap("FFFFFF", L()',f'Cap("@{s}", L()'),('Cap("141414", Where(shown, "E6D27A", "FFD11A"))',f'Cap("@{s}", Where(shown, Dim, Text))'),('wide ? "FFFFFF" : "0046C7"',f'"@{h}"'),('wide ? "CFE0FF" : Soft','Soft'),('Cap("0046C7", g)',f'Cap("@{s2}", g)'),
          ('{ "0046C7", "D9002A" }',f'{{ "@{h}", "@{part(h,.62)}" }}')]: assert cs.count(a)==1,a; cs=cs.replace(a,b)
        js=js.replace("'0046C7','D9002A'",f"'@{h}','@{part(h,.62)}'")
    fixed={'motherboard':{'0A1512':s,'E0B044':h,'14110D':'000000'},'pocket':{'5E7A1C':off,'0C2E0D':h},'mochi':{'FFD0DE':s2},
      'boba':{'DDB58C':part(h,.42),'BFD19C':part(h,.3),'D3BEE0':part(h,.36),'F2BFB0':part(h,.26),'EBCB85':part(h,.4),'4A2A1C':mix(h,W,.35),'FBF3E6':part(h,.62),'EACFAE':s2,'EFA08C':'5E2A1E'},
      'ukiyo':{'B9301A':h,'FBF3E2':'000000','F6D9C8':'2A0E06','2C6590':part(h,.8),'A9B9BA':off,'1B4F86':h},'printout':{'1F5FA8':h},'mecha':{'A8FF3E':h},'redline':{'7A1F27':part(h,.5)},
      'station':{'33444C':s,'50656E':s2,'F7F8F2':mix(h,W,.8),'F9CB78':h,'C3D0D1':mix(h,'9A9A9A',.55),'7FD9C4':h,'71868D':part(h,.45),'FFB3A0':'FFB45A','2FA58F':h},'cassette':{'B5432E':part(h,.42),'FFF6E2':mix(h,W,.6),'FFF9EC':mix(h,W,.35),'2A2344':'000000','B3202B':'FFC04A','2F9185':part(h,.5),'D1901A':part(h,.75),'DB5636':mix(h,W,.35)}}.get(n,{})
    sub=lambda t:re.sub(r'''(?<=['"])(@?)([0-9A-F]{6})(?=['"])''',lambda m:m[2] if m[1] else fixed.get(m[2]) or shade(m[2],h),t)
    d['cs'],d['js']=sub(cs),sub(js); return d
N={}
N['koi']=dict(mark='◗',pre='',hello='Good {part}, {who}',sub='still water, clear mind',font=None,cs=r'''
    // Fish scales as bars. The path floats on top, the readings swim below it.
    static void Layout(int w)
    {
        var items = Items(); int level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " ~ "), null); Gap();
        var a = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left); var b = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
            for (int k = 0; k < tile; k++) a.T(k < at ? Hot(x, k % 2 == 0 ? "{H}" : "{H2}") : Off, "\u25E0"); b.Add(Pair(x, tile, level, Dim, Text));
        }
        Add(a); Add(b);
    }''',js="(n,k,low,c)=>[...Array(n).keys()].map(i=>c(i<k?low||(i%2?'{H2}':'{H}'):OFF,'◠')).join('')")
N['moth']=dict(mark='◑',pre='',hello='Good {part}, {who}',sub='follow the light',font=None,cs=r'''
    // Moons as bars: full ones for what is used, the half moon is where it stands now.
    static void Layout(int w)
    {
        var items = Items(); int level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
        foreach (var x in items)
        {
            int n = (tile + 1) / 2, h = Cut(x.Share, n * 2), at = 2 + left + i++ * (tile + gap); a.To(at).Add(Pair(x, tile, level, Dim, Text)); b.To(at);
            for (int k = 0; k < n; k++) { if (k > 0) b.Sp(1); bool full = h >= 2 * k + 2, half = h == 2 * k + 1; b.T(full || half ? Hot(x, Orange) : Off, full ? "\u25CF" : half ? "\u25D0" : "\u25CB"); }
        }
        Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, "  \u2022  "), null);
    }''',js="(n,k,low,c)=>{const m=(n+1)>>1,h=Math.round(k/n*m*2);return [...Array(m).keys()].map(i=>h>=2*i+2?c(low||'{H}','●'):h===2*i+1?c(low||'{H}','◐'):c(OFF,'○')).join(' ')+' '.repeat(n-(2*m-1))}")
N['tourbillon']=dict(mark='◎',pre='',hello='Good {part}, {who}',sub='wound and running',font=None,cs=r'''
    // Every reading is a scale with fine marks and a hand that stands on the value.
    static void Layout(int w)
    {
        var items = Items(); int level, tile = Fit(items, w - 12, 3, out level), i = 0;
        var a = L().Sp(2).Cap(Orange, "000000", Clock("HH:mm"), true).To(12); var b = L().Sp(3).T(Dim, Clock("d MMM")).To(12);
        foreach (var x in items)
        {
            int at = Math.Min(tile - 1, Cut(x.Share, tile)); if (i++ > 0) { a.Sp(3); b.Sp(3); } a.Add(Pair(x, tile, level, Dim, Text));
            for (int k = 0; k < tile; k++) b.T(k == at ? Hot(x, "{H3}") : k < at ? Hot(x, "{H2}") : Rail, k == at ? "\u25C6" : k % 3 == 0 ? "\u253C" : "\u2500");
        }
        Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2500\u253C\u2500 "), n => { var o = L(); for (int k = 0; k < n; k++) o.T(Off, k % 3 == 0 ? "\u253C" : "\u2500"); return o; });
    }''',js="(n,k,low,c)=>[...Array(n).keys()].map(i=>i===Math.min(k,n-1)?c(low||'{H3}','◆'):c(i<k?low||'{H2}':RAIL,i%3?'─':'┼')).join('')")
N['jaali']=dict(mark='◈',pre='',hello='Salam, {who}',sub='good {part}',font=None,cs=r'''
    // Carved lattice: a row of stones for every reading between two fine rails, path and branch on the sill below.
    static void Layout(int w)
    {
        var items = Items(); int level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0, end = 2 + left + items.Count * (tile + gap) - gap;
        var a = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left); var b = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
            for (int k = 0; k < tile; k++) b.T(k < at ? Hot(x, k % 2 == 0 ? "{H}" : "{H3}") : Off, k % 2 == 0 ? "\u25C8" : "\u25CA");
        }
        Add(a); Add(b); Add(L().Sp(2).R(Rail, '\u2550', end - 2)); Place(w, end, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, "  \u25CA  "), null);
    }''',js="(n,k,low,c)=>[...Array(n).keys()].map(i=>c(i<k?low||(i%2?'{H3}':'{H}'):OFF,i%2?'◊':'◈')).join('')")
N['medusa']=dict(mark='≈',pre='',hello='Good {part}, {who}',sub='drifting, all calm',font=None,cs=r'''
    // Waves as bars: moving water up to the value, a flat sea after it.
    static void Layout(int w)
    {
        var items = Items(); int level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0; const string wave = "\u2860\u2814\u280A\u2811\u2822\u2884";
        var a = L().Sp(2).B(Orange, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
            for (int k = 0; k < tile; k++) b.T(k < at ? Hot(x, "{H3}") : Rail, k < at ? wave[k % 6].ToString() : "\u2824");
        }
        Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2822\u2884\u2860\u2814 "), null);
    }''',js="(n,k,low,c)=>c(low||'{H3}',[...Array(k).keys()].map(i=>'⡠⠔⠊⠑⠢⢄'[i%6]).join(''))+c(RAIL,'⠤'.repeat(n-k))")
N['deco']=dict(mark='▲',pre='',hello='Good {part}, {who}',sub='the city is yours',font=None,cs=r'''
    // Columns of a facade: lit ones up to the value. The path is set into a double line like a name over a door.
    static void Layout(int w)
    {
        var items = Items(); int level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0, end = 2 + left + items.Count * (tile + gap) - gap; Line p = Where(shown, Dim, Text);
        if (p.N + 8 <= w) p = L().T(Rail, "\u2550\u2550 ").Add(p); Place(w, end, p, f => Git(f, Orange, Soft), L().T(Rail, " \u2550\u2550 "), n => L().R(Rail, '\u2550', n)); Gap();
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
            b.R(Hot(x, Orange), '\u2551', at).R(Rail, '\u2502', tile - at);
        }
        Add(a); Add(b);
    }''',js="(n,k,low,c)=>c(low||'{H}','║'.repeat(k))+c(RAIL,'│'.repeat(n-k))")
ABOUT,GROUP,ART,PAL,LAY={},{},{},{},{}
for n,(h,low,about) in {**HUE,**NEW}.items():
    k=n+'-black' if n in HUE else n; PAL[k]=palette(h,low); ABOUT[k]=about; GROUP[k]='black' if n in HUE else 'elegant'
    f=next(getattr(m,n) for m in (noir1,noir2,noir3,noir4) if n in vars(m) and getattr(m,n).__module__==m.__name__); ART[k]=lambda f=f,h=h:'<rect width="1920" height="1920" fill="#000"/>'+ink(f(),h)
    if n in HUE: LAY[k]=recolour(n,h)
    else: d=dict(N[n]); LAY[k]={**d,**{q:d[q].replace('{H}',h).replace('{H2}',part(h,.66)).replace('{H3}',mix(h,W,.4)) for q in ('cs','js')}}
THEMES.update(PAL); D.update(LAY)
