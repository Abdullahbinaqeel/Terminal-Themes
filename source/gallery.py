# Writes ..\Themes.html, the cover picture and the list in ..\README.md from the themes and screenshots: python gallery.py
import json,pathlib,html
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parent.parent; SHOTS=R/'screenshots'; e=html.escape
REPO='https://github.com/Abdullahbinaqeel/Terminal-Themes'; SITE='https://abdullahbinaqeel.github.io/Terminal-Themes/'
INSTALL='npx terminal-themes'
SCRIPT='irm https://raw.githubusercontent.com/Abdullahbinaqeel/Terminal-Themes/main/install.ps1 | iex'
NPM_READY=True
GROUPS=[('flowers','Flowers',['lily','rose','jasmine','sunflower']),('elegant','Elegant',['koi','moth','tourbillon','jaali','medusa','deco']),('cars','Cars',['redline','blueprint','touge','truckart']),
 ('code','Code',['motherboard','printout','chalkboard']),('play','Play',['mecha','kapow','pocket']),('cute','Cute',['mochi','boba']),('art','Art',['ukiyo','groove']),('space','Space',['orbit']),('git','Moves with git',['station','cassette'])]
T={p.parent.name:json.loads(p.read_text(encoding='utf-8')) for p in (R/'themes').glob('*/theme.json')}
order=[(g,x) for g,_,l in GROUPS for n in l for x in (n,n+'-black') if x in T]
assert len(order)==len(T),set(T)-{x for _,x in order}
N=len(T)

def card(g,n):
    t=T[n]; w,h=Image.open(SHOTS/f'{n}.webp').size; s=t['terminal']['scheme']; about=e(t['about'][0].upper()+t['about'][1:])
    dots=''.join(f'<i style="background:{s[k]}"></i>' for k in ('red','yellow','green','cyan','blue','purple'))
    return (f'<article data-g="{g}" data-l="{t["look"]}" style="--b:{s["background"]};--a:{s["cursorColor"]};--f:{s["foreground"]}">'
      f'<button class="shot" aria-label="See {n} larger"><img src="screenshots/{n}.webp" width="{w}" height="{h}" alt="{n}: {about}" loading="lazy"></button>'
      f'<h2>{n}</h2><p>{about}</p><button class="use" data-c="theme use {n}"><span>theme use {n}</span><span class="dots" aria-hidden="true">{dots}</span></button></article>')
chips=''.join(f'<button data-g="{g}" aria-pressed="false">{t}</button>' for g,t,_ in GROUPS)
COMMANDS='\n'.join(f'<div><dt>{c}</dt><dd>{t}</dd></div>' for c,t in [('theme list','Every theme, by group'),('theme gallery','See them on this page'),('theme use &lt;name&gt;','Set a theme'),('theme random','Set a surprise one'),
 ('theme back','Return to the theme before'),('theme off','Bring your own look back'),('theme save &lt;name&gt;','Keep your own changes as a new theme (Windows)'),('theme claude off','Leave Claude Code alone'),('theme update','Get the newest version'),('theme uninstall','Remove everything')])
cmd=lambda c:f'<button class="cmd" data-c="{e(c)}"><span>{e(c)}</span></button>'
FIXES='\n'.join(f'<details><summary>{q}</summary>{a}</details>' for q,a in [
 ('Running scripts is disabled on this system','<p>Install with this line, which works around it:</p>'+cmd(SCRIPT)),
 ('&ldquo;theme&rdquo; is not recognized','<p>Open a new tab. If it still happens, run the install command again.</p>'),
 ('The colours changed but the prompt did not','<p>Open a new tab. If the prompt is still plain, allow PowerShell to load your profile, then open another tab:</p>'+cmd('Set-ExecutionPolicy RemoteSigned -Scope CurrentUser')),
 ('One profile keeps its old colours','<p>That profile has its own colours in Windows Terminal. Open Settings, pick the profile, then Appearance, and reset them.</p>'),
 ('I use Oh My Posh or Starship','<p>Only one prompt can be active, and the last one in your PowerShell profile wins. Move the terminal-themes block to the start to keep yours and use only the colours and backgrounds.</p>'),
 ('I see small boxes instead of symbols','<p>Update Windows Terminal. The font it needs, Cascadia Mono, comes with it.</p>'),
 ('Mac: &ldquo;theme&rdquo; is not found','<p>Open a new tab. The prompt needs zsh, the shell Macs start with. If you changed yours, switch back and open a new tab:</p>'+cmd('chsh -s /bin/zsh')),
 ('Mac: Ghostty kept its old colours','<p>Press Cmd+Shift+, so it reads its settings again.</p>'),
 ('Linux: there is no background picture','<p>GNOME Terminal, Ptyxis and Alacritty cannot show one. Ghostty, kitty, Konsole and Xfce Terminal can.</p>'),
 ('Linux: &ldquo;theme&rdquo; is not found','<p>Open a new tab. The prompt needs bash 5 or newer, or zsh.</p>'),
 ('Claude Code did not change','<p>Close it and start it again.</p>'),
 ('VS Code: how do I get the theme there?','<p>Open a new terminal in VS Code. The theme&rsquo;s picture fills its right side, in the theme&rsquo;s colours. This came with version 1.3.0, so run <b>theme update</b> if you don&rsquo;t see it. A very low or narrow panel shows no picture.</p>'),
 ('How do I update?','<p>Run <b>theme update</b>. It came with version 1.2.0, so if you have an older one, run this once. Your theme stays. Please do: older versions could run a program hidden in a folder&rsquo;s git settings when you opened that folder.</p>'+cmd('npx terminal-themes@latest')),
 ('I want everything back as it was','<p>This brings your own look back. To remove the themes too, use <b>theme uninstall</b>.</p>'+cmd('theme off'))])
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Terminal Themes</title>
<meta name="description" content="{N} illustrated themes for the terminals of Windows, Mac and Linux, and for Claude Code. Switch with one command.">
<meta property="og:title" content="Terminal Themes"><meta property="og:description" content="{N} illustrated themes for the terminals of Windows, Mac and Linux, and for Claude Code."><meta property="og:image" content="{SITE}screenshots/cover.jpg"><meta name="twitter:card" content="summary_large_image">
<style>
:root{{color-scheme:dark;--line:#2b2b30;--quiet:#a4a4ad;--mono:"Cascadia Mono","Cascadia Code",ui-monospace,Consolas,monospace}}
*{{box-sizing:border-box}}
body{{margin:0;background:#000;color:#f0f0f2;font:16px/1.5 "Segoe UI Variable Text","Segoe UI",system-ui,sans-serif}}
button{{font:inherit;color:inherit;cursor:pointer}} :focus-visible{{outline:2px solid #fff;outline-offset:3px}} a{{color:inherit;text-underline-offset:3px}}
main,header{{max-width:1560px;margin:auto;padding-inline:clamp(18px,4vw,56px)}}
header{{padding-block:clamp(40px,7vw,88px) 40px}}
h1{{font:600 clamp(34px,5vw,60px)/1.05 var(--mono);letter-spacing:-.03em;margin:0 0 18px;text-wrap:balance}}
header>p{{margin:0 0 40px;max-width:58ch;color:var(--quiet);font-size:18px;text-wrap:pretty}}
.steps{{list-style:none;counter-reset:s;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:30px 32px}} .steps li{{counter-increment:s}} .steps h2::before{{content:counter(s) ". "}} .steps p{{margin:12px 0 0;color:var(--quiet);font-size:15px;max-width:44ch}}
.cmd{{display:block;width:100%;margin-top:12px;background:#000;border:1px solid #4a4a52;border-radius:12px;padding:15px 18px;font:16px/1.5 var(--mono);text-align:left;overflow-wrap:anywhere}} .cmd:hover{{border-color:#fff}} .small{{font-size:13.5px;padding:12px 16px}}
.help{{border-top:1px solid var(--line);max-width:1560px;margin:auto;padding:56px clamp(18px,4vw,56px) 90px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:56px 64px}} .help section{{min-width:0;scroll-margin-top:80px}} .help>section>h2{{font-size:24px;margin-bottom:18px}}
dl{{margin:0}} dl div{{display:grid;grid-template-columns:minmax(0,15em) 1fr;gap:4px 20px;padding:11px 0;border-top:1px solid var(--line)}} dt{{font:15px/1.5 var(--mono)}} dd{{margin:0;color:var(--quiet)}}
details{{border-top:1px solid var(--line)}} summary{{cursor:pointer;padding:12px 0}} details p{{margin:0 0 14px;color:var(--quiet);max-width:64ch}} details .cmd{{margin:0 0 18px;font-size:14px}}
header>.note{{font-size:15px;margin:26px 0 0;max-width:80ch}} .note a{{margin-left:14px}}
nav{{position:sticky;top:0;z-index:2;background:#000;border-bottom:1px solid var(--line)}}
nav>div{{max-width:1560px;margin:auto;padding:12px clamp(18px,4vw,56px);display:flex;gap:8px 28px;flex-wrap:wrap;align-items:center}}
nav span{{display:flex;gap:4px;flex-wrap:wrap}} nav button{{background:none;border:0;border-radius:99px;padding:7px 14px;color:var(--quiet);font-size:15px}}
nav button:hover{{color:#fff}} nav button[aria-pressed=true]{{background:#f0f0f2;color:#000}} #count{{margin-left:auto;color:var(--quiet);font-size:15px;font-variant-numeric:tabular-nums}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,430px),1fr));gap:52px 32px;padding-block:36px 100px}}
article{{min-width:0}} article[hidden]{{display:none}}
.shot{{width:100%;padding:0;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--b);margin-bottom:14px;display:block}} .shot:hover{{border-color:var(--a)}} .shot img{{display:block;width:100%;height:auto;aspect-ratio:989/602;object-fit:cover;object-position:top}}
html{{scroll-behavior:smooth}} @media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
h2{{font:600 18px/1.3 var(--mono);margin:0;letter-spacing:-.01em}} article p{{margin:2px 0 14px;color:var(--quiet);font-size:15px}}
.use{{width:100%;display:flex;justify-content:space-between;align-items:center;gap:14px;background:var(--b);color:var(--f);border:1px solid var(--line);border-radius:10px;padding:11px 15px;font:14px/1.4 var(--mono);text-align:left}} .use:hover{{border-color:var(--a)}}
.dots{{display:flex;gap:6px}} .dots i{{width:11px;height:11px;border-radius:50%}}
dialog{{border:0;padding:0;background:none;color:#fff;max-width:min(1100px,94vw);width:100%;margin:auto}} dialog::backdrop{{background:rgba(0,0,0,.88)}} dialog img{{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--line)}}
dialog div{{display:flex;gap:10px;align-items:center;padding-top:14px}} dialog b{{flex:1;font:600 17px var(--mono)}} dialog button{{background:#000;border:1px solid #4a4a52;border-radius:99px;padding:8px 18px}} dialog button:hover{{border-color:#fff}}
footer{{border-top:1px solid var(--line);padding:26px clamp(18px,4vw,56px);color:var(--quiet);font-size:15px;text-align:center}}
@media(max-width:560px){{dl div{{grid-template-columns:1fr}}nav{{position:static}}#count{{margin-left:0}}dialog b{{font-size:15px}}dialog button{{padding:8px 13px}}}}
</style>
</head>
<body>
<header>
<h1>Terminal Themes</h1>
<p>{N} illustrated themes for the terminal on Windows, Mac and Linux. Each one has its own background, colours, prompt and live readings, and styles Claude Code too.</p>
<ol class="steps">
<li><h2>Install</h2><button class="cmd" data-c="{e(INSTALL)}"><span>{e(INSTALL)}</span></button><p>The same on Windows, Mac and Linux. You need <a href="https://nodejs.org">Node.js</a> 18 or newer. On Windows, run it in PowerShell with Windows Terminal. On a Mac, use Terminal, iTerm2 or Ghostty. On Linux, Ghostty, kitty, Konsole and Xfce Terminal also show the pictures.</p><p>{'If PowerShell blocks it, use this instead:' if NPM_READY else 'npm is still checking this new package. Until it works, use this:'}</p><button class="cmd small" data-c="{e(SCRIPT)}"><span>{e(SCRIPT)}</span></button></li>
<li><h2>Set a theme</h2><button class="cmd" data-c="theme use lily"><span>theme use lily</span></button><p>Open a new tab, then use any name from this page. Open another tab to see all of it.</p></li>
<li><h2>Undo it</h2><button class="cmd" data-c="theme off"><span>theme off</span></button><p>Brings your own look back.</p></li>
</ol>
<p class="note">Click any command to copy it. <a href="#commands">All commands</a> <a href="#fixes">Fix a problem</a> <a href="{REPO}">GitHub</a></p>
</header>
<nav aria-label="Filter themes"><div><span id="groups"><button data-g="" aria-pressed="true">All</button>{chips}</span><span id="looks"><button data-l="black" aria-pressed="false">Black</button><button data-l="colour" aria-pressed="false">Colour</button></span><span id="count" aria-live="polite">{N} themes</span></div></nav>
<main>
{chr(10).join(card(g,n) for g,n in order)}
</main>
<div class="help">
<section id="commands"><h2>All commands</h2><dl>
{COMMANDS}
</dl></section>
<section id="fixes"><h2>Fix a problem</h2>
{FIXES}
</section>
</div>
<footer>Free and open source, <a href="{REPO}">on GitHub</a></footer>
<dialog aria-label="Theme preview"><img alt=""><div><b></b><button data-s="-1">Previous</button><button data-s="1">Next</button><button data-s="0">Close</button></div></dialog>
<script>
const $$=(q,r=document)=>[...r.querySelectorAll(q)], cards=$$('article'), box=document.querySelector('dialog'); let g='',l='',at=null
async function copy(b){{const t=b.dataset.c,s=b.firstElementChild||b,was=b.dataset.was||(b.dataset.was=s.textContent)
  try{{await navigator.clipboard.writeText(t)}}catch{{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}}
  s.textContent='Copied';clearTimeout(b.t);b.t=setTimeout(()=>s.textContent=was,1300)}}
$$('[data-c]').forEach(b=>b.onclick=()=>copy(b))
function filter(){{let n=0;for(const c of cards){{c.hidden=(g&&c.dataset.g!==g)||(l&&c.dataset.l!==l);n+=!c.hidden}}
  $$('#groups button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.g===g));$$('#looks button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l))
  document.getElementById('count').textContent=n?n+(n===1?' theme':' themes'):'None in this mix'}}
$$('#groups button').forEach(b=>b.onclick=()=>{{g=b.dataset.g;filter()}});$$('#looks button').forEach(b=>b.onclick=()=>{{l=l===b.dataset.l?'':b.dataset.l;filter()}})
function show(c){{at=c;const i=c.querySelector('img'),o=box.querySelector('img');o.src=i.src;o.alt=i.alt;box.querySelector('b').textContent=c.querySelector('h2').textContent;if(!box.open)box.showModal()}}
function step(n){{const v=cards.filter(c=>!c.hidden);show(v[(v.indexOf(at)+n+v.length)%v.length])}}
$$('.shot').forEach(b=>b.onclick=()=>show(b.parentElement))
$$('button',box).forEach(b=>b.onclick=()=>+b.dataset.s?step(+b.dataset.s):box.close())
box.onclick=e=>{{if(e.target===box)box.close()}};box.onkeydown=e=>{{if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)}}
</script>
</body>
</html>
'''
(R/'Themes.html').write_text(page,encoding='utf-8',newline='\n')
(R/'index.html').write_text('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Terminal Themes</title><meta http-equiv="refresh" content="0;url=Themes.html"><link rel="canonical" href="Themes.html"><a href="Themes.html">Terminal Themes</a></html>\n',encoding='utf-8',newline='\n')

# Cover: six of them side by side
pick=['lily','kapow','koi','mochi','ukiyo','redline']; w,h,gap=640,390,20; c=Image.new('RGB',(3*w+4*gap,2*h+3*gap),'black')
for k,n in enumerate(pick):
    im=Image.open(SHOTS/f'{n}.webp').convert('RGB').resize((w,h),Image.LANCZOS); m=Image.new('L',(w*4,h*4),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w*4-1,h*4-1],48,fill=255); c.paste(im,(gap+k%3*(w+gap),gap+k//3*(h+gap)),m.resize((w,h),Image.LANCZOS))
c.save(SHOTS/'cover.jpg',quality=88,optimize=True)

# README: every screenshot, two per row, colour next to black
def cell(n): return f'<td width="50%"><img src="screenshots/{n}.webp" alt="{n}"><br><b>{n}</b>: {e(T[n]["about"])}<br><code>theme use {n}</code></td>'
out=[]
for g,t,_ in GROUPS:
    ns=[n for k,n in order if k==g]; out+=[f'### {t}','','<table>']+['<tr>'+''.join(cell(n) for n in ns[i:i+2])+'</tr>' for i in range(0,len(ns),2)]+['</table>','']
p=R/'README.md'; s=p.read_text(encoding='utf-8'); a,b='<!-- themes -->','<!-- /themes -->'; i,j=s.index(a)+len(a),s.index(b)
p.write_text(s[:i]+'\n\n'+'\n'.join(out)+'\n'+s[j:],encoding='utf-8',newline='\n'); print(N,'themes')
