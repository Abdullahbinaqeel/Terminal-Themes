# Turns every theme's prompt layout (C#, used on Windows) into themes\<name>\layout.js for the Mac: python mac.py [name ...]
# Only the small part of C# the layouts use is understood. source\same.ps1 checks that both draw exactly the same rows.
import re,sys,pathlib,json
R=pathlib.Path(__file__).resolve().parent.parent
TOK=re.compile(r'''//[^\n]*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\d+\.\d+|0x[0-9A-Fa-f]+|\d+|[A-Za-z_]\w*|=>|==|!=|<=|>=|&&|\|\||\+\+|--|[-+*/%]=|\s+|.''')
OPEN,CLOSE={'(':')','[':']','{':'}'},{')':'(',']':'[','}':'{'}
TYPE=r'(?:var|int|string|bool|double|char|Line|StringBuilder|List<\w+>|Func<[\w, ]+>)(?:\[\])?'
def divide(code):   # whole numbers divide to whole numbers in C#
    t=TOK.findall(code); i=0
    def back(j):   # start of the thing that ends at j
        while t[j].isspace(): j-=1
        while True:
            if t[j] in CLOSE:
                d=0
                while True:
                    if t[j] in CLOSE: d+=1
                    elif t[j] in OPEN:
                        d-=1
                        if d==0: break
                    j-=1
                if re.match(r'\w',t[j-1]) and t[j-1] not in ('return','in'): j-=1; 
                elif t[j-1] in CLOSE: j-=1; continue
            if t[j-1]=='.': j-=2; continue
            return j
    def ahead(j):
        while t[j].isspace(): j+=1
        if t[j] not in OPEN: j+=1
        while j<len(t):
            if t[j] in OPEN:
                d=0
                while True:
                    if t[j] in OPEN: d+=1
                    elif t[j] in CLOSE:
                        d-=1
                        if d==0: break
                    j+=1
                j+=1
            elif t[j]=='.': j+=2
            else: break
        return j
    while i<len(t):
        if t[i]=='/':
            a=back(i-1)
            while True:
                k=a-1
                while k>=0 and t[k].isspace(): k-=1
                if k>=0 and t[k] in '*%': a=back(k-1)
                else: break
            b=ahead(i+1); t[a:b]=['Div('+''.join(t[a:i]).strip()+', '+''.join(t[i+1:b]).strip()+')']; i=a
        i+=1
    return ''.join(t)
def translate(cs):
    out=[]
    for line in cs.split('\n'):
        s=line[4:] if line.startswith('    ') else line
        if s.strip().startswith('//'): out.append(s); continue
        s=re.sub(r'(?<!\w)new string\(','Rep(',s); s=re.sub(r'string\.Join\(("[^"]*"), (\w+)\)',r'\2.join(\1)',s); s=s.replace('let ink = BranchInk','let ink').replace('new StringBuilder(','new SB(').replace('new List<string>()','[]')
        s=re.sub(r'\(\(char\)\(((?:[^()]|\([^()]*\))*)\)\)\.ToString\(\)',r'String.fromCharCode(\1)',s); s=re.sub(r'\((?:int|double)\)(?=Math)','',s); s=re.sub(r'new\[\] \{(.*?)\}',r'[\1]',s)
        s=re.sub(r'^static readonly (?:string|char)\[\] (\w+) = \{(.*)\};',r'const \1 = [\2];',s); s=re.sub(r'string\[\] (\w+) = \{(.*?)\};',r'let \1 = [\2];',s)
        m=re.match(r'^(?:public )?static [\w<>\[\]]+ (\w+)\((.*?)\)(\s*\{.*)?$',s)
        if m: s=f"function {m[1]}({re.sub(r'(?:out )?'+TYPE+r' (\w+)',r'\1',m[2])}){m[3] or ''}"
        s=re.sub(r'^static (?:string|int|bool) ',"let ",s).replace('let ink = BranchInk','let ink'); s=re.sub(r'^const (?:string|int|char) ','const ',s); s=re.sub(r'\bconst string ','const ',s)
        s=re.sub(r'foreach \(var (\w+) in ',r'for (const \1 of ',s); s=re.sub(r'\bout (\w+)',r'$ => \1 = $',s)
        s=re.sub(r'(?<![\w.<])'+TYPE+r' (?=[a-zA-Z_]\w*\s*(?:=(?!=)|,|;))','let ',s)
        s=re.sub(r'\.Substring\((?!0,)((?:[^(),]|\([^()]*\))+),',r'.substr(\1,',s)     # start and length
        for a,b in (('.Length','.length'),('.Count','.length'),('.Substring(','.substring('),('.ToUpper()','.toUpperCase()'),('.PadRight(','.padEnd('),('.ToString()','.toString()'),('.IndexOf(','.indexOf('),('Math.','M.')): s=s.replace(a,b)
        out.append(divide(s) if '/' in re.sub(r'//.*|"[^"]*"','',s) else s)
    js='\n'.join(out)   # a result handed back through "out" is passed on just before the function ends
    return re.sub(r'function Extra\(brief, len\)\n\{(.*?)return ([^\n;]*);',r'function Extra(brief, give)\n{\n    let len;\1give(len); return \2;',js,flags=re.S)
def block(cs,start,end): i=cs.index(start); return cs[cs.rindex('\n',0,i)+1:cs.index(end,i)]
JS=lambda t:'`'+re.sub(r'\$\((\$\w+)\.ToUpper\(\)\)',lambda m:'${'+m[1][1:]+'.toUpperCase()}',t).replace('$part','${part}').replace('$who','${who}')+'`'
# The flowers greet in their own way; everyone else has a bold line and a quiet one
HELLO=dict(lily="`  ${Color(Soft, `Good ${part}, `)}${Bold(Color(Orange, who))}\\n  ${Color(Rail, '\u2248'.repeat(part.length + who.length + 7))}`",
  rose="`  ${Capsule(Bold(Color('000000', `${Mark} Good ${part}, ${who}`)), Orange)}`",
  jasmine="`  ${[0, 1, 2].map(() => Color(Orange, Mark)).join(Color(Rail, '\u2500\u2500\u2500'))}  ${Color(Soft, `Good ${part}, `)}${Bold(Color(Orange, who))}`",
  sunflower="`  ${Capsule(Bold(Color('000000', who)), Orange)}  ${Color(Soft, 'Good ' + part)}`")
# Sunflower came first: two rows of readings and one bar with everything else
SUN="""let infoLen, barLen
function Layout(w)
{
    const path = shown, need = 4 + path.length + 4 + (branch ? branch.length + 3 : 0) + (venv ? venv.length + 3 : 0) + rightLen + 1, info = Info(w);
    Add(info[0]); Add(info[1]); Add('');
    if (need > w) { Add('  ' + PathText(path)); globalThis.shown = ''; }
    Add(Bar(w));
}"""
def build(name):
    d=R/'themes'/name; cs=(d/f'{name}.cs').read_text(encoding='utf-8'); ps=(d/f'{name}.ps1').read_text(encoding='utf-8'); head=cs[:cs.index('static readonly object gate')]
    colors=dict(re.findall(r'(\w+) = "([0-9A-F]{6})"',head)); colors.setdefault('Fail','E5484D'); sun='static string[] Info(' in cs
    if 'BranchInk = Orange' in head: colors['BranchInk']=colors['Orange']
    if 'Bloom' in head: colors['Bloom']=chr(int(re.search(r"Bloom = '\\u(\w{4})'",head)[1],16))
    signs=lambda t:''.join(chr(int(x,16)) for x in re.findall(r'0x([0-9A-Fa-f]{4})',t)); mono=lambda k:re.search(rf"\b{k} = '(\w+)'",ps)[1]
    mark=signs(re.search(r'\bMark = (\S+)',ps)[1]); pre=re.search(r'\bPre = \[string\]\((.*?)\);',ps); pre=signs(re.search(r'Corner = (.*?);',ps)[1])+' ' if sun else signs(pre[1]) if pre else ''
    fail=re.search(r"Format-Mono (\$Mono\.FailInk|'\w+') 'failed'\)\$e\[22m\", (\$Mono\.FailBack|'\w+')",ps); val=lambda t:t.strip("'") if "'" in t else mono(t.split('.')[1])
    if name in HELLO: hello=HELLO[name]
    else: m=re.search(r'Format-Mono \$Mono\.Orange "(.*?)"\)\$e\[22m`n  \$\(Format-Mono \$Mono\.Dim "(.*?)"\)`n"\)',ps); hello='`  ${Bold(Color(Orange, '+JS(m[1])+'))}\\n  ${Color(Dim, '+JS(m[2])+')}`'
    if sun: body=block(cs,'static string Meter(','    // Full path')+block(cs,'static string[] Info(','    // Builds the rows')
    elif 'static string Extra(' in cs: body=block(cs,'static string Extra(','    static bool hideNote')
    else: a=cs.index('\n    }\n',cs.index('static void Place('))+7; body=cs[a:cs.index('    static bool hideNote')]
    q=lambda o:json.dumps(o,ensure_ascii=False); wide=re.search(r'\bWidest = (\d+)',cs[:cs.index('static void Layout(')] if not sun else cs)
    text=f"""// {name}: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from {name}.cs and {name}.ps1 - change the design there, not here.
const Mark = {q(mark)}
{translate(body.rstrip())}{chr(10)+SUN if sun else ''}
module.exports = {{
  Layout, mark: Mark, pre: {q(pre)}, square: {q('Color(Dim, "[")' in cs)}, Widest: {wide[1] if wide else 24},{' turns: true,' if 'static void Turn()' in cs else ''}{' solid: true,' if 'const string Board' in cs else ''}
  colors: {q(colors)},
  soft: '{mono('Soft')}', faint: '{mono('Faint')}', markFail: '{mono('Red')}', failInk: '{val(fail[1])}', failBack: '{val(fail[2])}',
  hello: (part, who) => {hello}
}}
"""
    (d/'layout.js').write_text(text,encoding='utf-8',newline='\n'); return f'{name} ok'
if __name__=='__main__':
    for n in sys.argv[1:] or sorted(p.name for p in (R/'themes').iterdir()): print(build(n))
