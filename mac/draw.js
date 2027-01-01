// Draws the prompt on the Mac and on Linux. load.zsh or linux/load.bash starts one of these per tab and asks it for a prompt after every command;
// in zsh, while you type it sends a fresh one every 3 seconds when a reading changed, once a minute after 5 quiet minutes.
// The designs are in themes/<name>/layout.js; everything they use (L, Fit, Pair, Place, ...) is defined here.
const fs = require('fs'), os = require('os'), path = require('path'), { execFile, execFileSync } = require('child_process')
const G = globalThis, E = G.E = '\x1b', root = path.dirname(__dirname), env = process.env, mac = process.platform === 'darwin'

// --- What the designs are written with; the same names and results as in the Windows helper ---
const even = v => { const r = Math.round(v); return Math.abs(v % 1) === 0.5 && r % 2 ? r - 1 : r }      // .NET rounds halves to the even number
G.M = { Max: Math.max, Min: Math.min, Round: even, Floor: Math.floor, Ceiling: Math.ceil }
G.Div = (a, b) => Math.trunc(a / b)
G.Rep = (c, n) => c.repeat(n)
G.Rgb = h => [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16)).join(';')
G.Color = (hex, t) => `${E}[38;2;${Rgb(hex)}m${t}${E}[39m`
let square = false
G.Capsule = (inner, fill) => { if (square) return Color(Dim, '[') + inner + Color(Dim, ']'); const c = Rgb(fill); return `${E}[38;2;${c}m\uE0B6${E}[48;2;${c}m${inner}${E}[49m${E}[38;2;${c}m\uE0B4${E}[0m` }
G.Bold = t => `${E}[1m${t}${E}[22m`
G.Sp = n => n > 0 ? ' '.repeat(n) : ''
G.SB = class { constructor(t = '') { this.t = String(t) } Append(t, n = 1) { this.t += String(t).repeat(n); return this } get length() { return this.t.length } set length(n) { this.t = this.t.slice(0, n) } toString() { return this.t } }
class Line {
  constructor() { this.S = new SB(); this.N = 0 }
  T(hex, t) { if (t.length) this.S.Append(Color(hex, t)); this.N += t.length; return this }
  B(hex, t) { this.S.Append(Bold(Color(hex, t))); this.N += t.length; return this }
  On(back, hex, t, bold) { this.S.Append(`${E}[48;2;${Rgb(back)}m${bold ? Bold(Color(hex, t)) : Color(hex, t)}${E}[49m`); this.N += t.length; return this }
  R(hex, c, n) { return n > 0 ? this.T(hex, c.repeat(n)) : this }
  Sp(n) { if (n > 0) { this.S.Append(' ', n); this.N += n } return this }
  To(col) { return this.Sp(col - this.N) }
  Add(o) { this.S.Append(o.S); this.N += o.N; return this }
  Raw(s, n) { this.S.Append(s); this.N += n; return this }
  Cap(back, a, t, bold) { const o = typeof a === 'string' ? bold ? L().B(a, t) : L().T(a, t) : a; this.S.Append(Capsule(o.S, back)); this.N += o.N + 2; return this }
}
G.L = () => new Line()
class Item {
  constructor(o) { this.Unit = ''; this.Low = false; Object.assign(this, o) }
  // level: 0 long, 1 short, 2 shortest wording. Sunflower asks with true or false instead.
  Text(level) {
    if (typeof level === 'boolean') return this.Value + (this.Unit === '' ? '' : this.Low ? (level ? ' low' : '!') : level ? this.Unit : '')
    return this.Unit === '' ? this.Value : level === 0 ? this.Value + (this.Low ? ' low' : this.Unit) : (level === 1 ? this.Value : this.Value.replace(' GB', 'G')) + (this.Low ? '!' : '')
  }
  Name(width, level) { return (typeof level === 'boolean' || level < 2) && this.Label.length + 1 + this.Text(level).length <= width ? this.Label : this.Short }
  Width(level) { return (level === 0 || level === true ? this.Label : this.Short).length + 1 + this.Text(level).length }
}
for (const [k, f] of Object.entries({
  Skip(n) { return this.slice(n) }, Take(n) { return this.slice(0, n) }, Sum(f) { return this.reduce((a, x) => a + f(x), 0) }, Max(f) { return Math.max(...this.map(f)) },
  RemoveAt(i) { this.splice(i, 1) }, Add(x) { this.push(x) } })) Object.defineProperty(Array.prototype, k, { value: f })
G.Widest = 24
G.Fit = (items, room, gap, level) => {
  for (; ; items.pop()) {
    const tile = Math.min(Widest, Div(room + gap, items.length) - gap)
    for (let l = 0; l < 3; l++) if (tile >= items.Max(x => x.Width(l))) { level(l); return tile }
    if (items.length === 1) { level(2); return Math.max(1, tile) }
  }
}
let rows = []
G.Add = (t, n) => { const line = t instanceof Line; rows.push(line ? String(t.S) : t); lens.push(line ? t.N : n) }
G.Gap = () => Add('', 0)
G.Cut = (share, n) => { const v = even(Math.max(0, Math.min(1, share)) * n); return v === 0 && share > 0 ? 1 : v }
G.Hot = (x, hex) => x.Low ? Red : hex
let fixed; const DAYS = 'Sun Mon Tue Wed Thu Fri Sat'.split(' '), MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' '), two = n => String(n).padStart(2, '0')
G.Clock = f => { const d = fixed || new Date(); return f.replace(/HH|mm|ddd|dd|d|MMM|MM/g, k => ({ HH: two(d.getHours()), mm: two(d.getMinutes()), ddd: DAYS[d.getDay()], dd: two(d.getDate()), d: d.getDate(), MMM: MONTHS[d.getMonth()], MM: two(d.getMonth() + 1) })[k]) }
G.DateTime = { Now: { ToString: f => Clock(f) } }
G.Pair = (x, tile, level, name, value) => { const v = x.Text(level), n = x.Name(tile, level); return L().T(name, n).Sp(tile - n.length - v.length).T(Hot(x, value), v) }
// Full path, current folder standing out
let sep = '/'
G.Where = (p, quiet, strong) => { let e = p.length; while (e && p[e - 1] === sep) e--; const cut = p.slice(0, e).lastIndexOf(sep) + 1; return L().T(quiet, p.slice(0, cut)).B(strong, p.slice(cut)) }
G.PathText = p => String(Where(p, Dim, Text).S)
const notes = G.notes = { TryGetValue: (d, out) => { out(notes.all[d]); return notes.all[d] !== undefined }, all: {} }; G.hideNote = false
G.Git = (brief, strong, quiet, gap = '  ') => {
  const note = brief ? '' : notes.all[dir] || '', o = L(); if (branch !== '') { o.T(strong, branch); if (note) o.T(quiet, gap + note) }
  if (venv !== '') o.T(quiet, (o.N > 0 ? gap : '') + venv); if (admin) o.T(Orange, (o.N > 0 ? gap : '') + 'admin'); return o
}
// Path, git, then the run time or "failed" at the right edge. The path is never shortened: when too long it gets its own row.
G.Place = (w, end, path, git, join, run) => {
  let g = git(false); const tail = rightLen, o = L().Sp(2)
  if (2 + path.N + (g.N > 0 ? join.N + g.N : 0) + (tail > 0 ? tail + 2 : 0) > w) {
    if (2 + path.N > w) path = Where(shown, Dim, Text)
    Add(L().Sp(2).Add(path)); if (g.N + tail === 0) return
    if (2 + g.N + (tail > 0 ? tail + 2 : 0) > w) g = git(true); o.Add(g)
  } else { o.Add(path); if (g.N > 0) o.Add(join).Add(g) }
  if (tail > 0) { const room = Math.max(end, o.N + tail + 2) - o.N - tail - 2; o.Sp(1).Add(!run || room < 1 ? L().Sp(Math.max(0, room)) : run(room)).Sp(1).Raw(right, tail) }
  else if (run && end - o.N > 2) o.Sp(1).Add(run(end - o.N - 1))
  Add(o)
}
function rowsFor(design, s, w) {
  Object.assign(G, { shown: s.path, dir: s.dir, branch: s.branch, venv: s.venv, right: s.right, rightLen: s.rightLen, admin: s.admin, state: s.ok ? Orange : Fail, Widest: design.Widest || 24, turn: s.turn ?? -1, oldBranch: s.oldBranch || '' })
  rows = []; G.lens = []; design.Layout(w); return rows
}

// --- Readings ---
const GB = 2 ** 30; let cpu = -1, before, cpuAt = 0, memory, battery, slow = 0
function readCpu() {
  if (Date.now() - cpuAt < 700) return
  const now = os.cpus().reduce((a, c) => { a.idle += c.times.idle; for (const t of Object.values(c.times)) a.all += t; return a }, { idle: 0, all: 0 })
  if (before && now.all > before.all) cpu = Math.max(0, Math.min(1, 1 - (now.idle - before.idle) / (now.all - before.all)))
  before = now; cpuAt = Date.now()
}
// Used memory the way Activity Monitor counts it: apps, wired and compressed. os.freemem() leaves out what macOS would give back.
function memoryFrom(text) {
  const page = Number(/page size of (\d+)/.exec(text)?.[1]), n = k => Number(new RegExp(k + ':\\s+(\\d+)').exec(text)?.[1] || 0)
  return page ? Math.max(0, os.totalmem() - page * (n('Anonymous pages') - n('Pages purgeable') + n('Pages wired down') + n('Pages occupied by compressor'))) : undefined
}
function batteryFrom(text) { const m = /(\d+)%;\s*([^;]+)/.exec(text); return m && { percent: Number(m[1]), charging: /^(charging|finishing)/.test(m[2]), plugged: /AC Power/.test(text) } }
// Linux: every battery of the computer itself is a folder; those of a mouse or headset are left out
function batteryIn(at) {
  try {
    const read = (d, f) => { try { return fs.readFileSync(path.join(at, d, f), 'utf8').trim() } catch { return '' } }, all = fs.readdirSync(at), own = all.filter(d => read(d, 'type') === 'Battery' && read(d, 'scope') !== 'Device' && read(d, 'capacity') !== '')
    if (!own.length) return
    const state = own.map(d => read(d, 'status')), charging = state.includes('Charging')
    return { percent: Math.round(own.reduce((a, d) => a + Number(read(d, 'capacity')), 0) / own.length), charging, plugged: charging || !state.includes('Discharging') }
  } catch {}
}
const ask = (cmd, args, done) => execFile(cmd, args, { timeout: 4000 }, (e, out) => { if (!e) done(out) })
function readSystem(first) {
  readCpu(); if (!mac) { memory = os.freemem(); battery = batteryIn('/sys/class/power_supply'); return }
  if (first) { try { memory = memoryFrom(execFileSync('/usr/bin/vm_stat', { encoding: 'utf8', timeout: 1000 })) } catch {} } else ask('/usr/bin/vm_stat', [], t => { memory = memoryFrom(t) })
  if (first) { try { battery = batteryFrom(execFileSync('/usr/bin/pmset', ['-g', 'batt'], { encoding: 'utf8', timeout: 1000 })) } catch {}; slow = Date.now() } else if (Date.now() - slow > 30000) { slow = Date.now(); ask('/usr/bin/pmset', ['-g', 'batt'], t => { battery = batteryFrom(t) }) }
}
function readings() {
  const list = [new Item({ Label: 'cpu', Short: 'cpu', Share: Math.max(0, cpu), Value: cpu < 0 ? '...' : even(cpu * 100) + '%', Low: cpu > 0.9 })]
  if (memory !== undefined) { const f = memory / os.totalmem(); list.push(new Item({ Label: 'memory', Short: 'mem', Share: 1 - f, Value: (memory / GB).toFixed(1) + ' GB', Unit: ' free', Low: f < 0.1 })) }
  const other = (mac ? /^\/Volumes\/[^/]+/ : /^\/(?:mnt|media\/[^/]+|run\/media\/[^/]+)\/[^/]+/).exec(dir), disks = [['disk', '/']]; if (other) disks.push([clean(path.basename(other[0])).slice(0, 8), other[0]])
  for (const [name, at] of disks) try { const s = fs.statfsSync(at), f = s.bavail / s.blocks; list.push(new Item({ Label: name, Short: name, Share: 1 - f, Value: even(s.bavail * s.bsize / GB) + ' GB', Unit: ' free', Low: f < 0.1 })) } catch {}
  if (battery) list.push(new Item({ Label: battery.charging ? 'charging' : 'battery', Short: 'bat', Share: battery.percent / 100, Value: battery.percent + '%', Low: battery.percent < 20 && !battery.plugged }))
  return list
}
G.Items = readings

function branchOf(d) {
  for (; d; d = path.dirname(d) === d ? '' : path.dirname(d)) try {
    let g = path.join(d, '.git'); if (fs.statSync(g).isFile()) g = path.resolve(d, fs.readFileSync(g, 'utf8').trim().replace(/^gitdir:\s*/, ''))
    const h = fs.readFileSync(path.join(g, 'HEAD'), 'utf8').trim(); return clean(h.startsWith('ref: refs/heads/') ? h.slice(16) : h.slice(0, 7))
  } catch {}
  return ''
}
// Without Apple's developer tools /usr/bin/git only opens an install window, so it is left alone then
let gitWorks; const canGit = () => gitWorks ??= !mac || (env.PATH || '').split(':').some(p => p !== '/usr/bin' && fs.existsSync(path.join(p, 'git'))) || (() => { try { execFileSync('/usr/bin/xcode-select', ['-p'], { stdio: 'ignore' }); return true } catch { return false } })()
// git by its full path: Windows would otherwise start a git.exe that lies in the folder itself
const gitExe = (process.env.PATH || '').split(path.delimiter).map(p => p.replace(/"/g, '')).filter(p => path.isAbsolute(p)).map(p => path.join(p, process.platform === 'win32' ? 'git.exe' : 'git')).find(f => fs.existsSync(f))
const GIT = ['-c', 'core.fsmonitor=false', '-c', 'safe.bareRepository=explicit', '--no-optional-locks', 'status', '--porcelain', '-b', '--ignore-submodules=dirty'], gitEnv = { ...process.env, GIT_NO_LAZY_FETCH: '1' }
// The settings inside a folder can name programs that "git status" would run. Such a folder gets no count of changes, so opening it never runs anything.
function gitSafe(d) {
  let found = false
  try {      // every level up to the top, because git skips a .git that is not complete
    for (; ; d = path.dirname(d)) {
      let g = path.join(d, '.git')
      if (fs.existsSync(g)) {
        if (fs.statSync(g).isFile()) g = path.resolve(d, fs.readFileSync(g, 'utf8').trim().replace(/^gitdir:\s*/, ''))
        const common = path.join(g, 'commondir'), main = fs.existsSync(common) ? path.resolve(g, fs.readFileSync(common, 'utf8').trim()) : g
        if ([path.join(main, 'config'), path.join(g, 'config.worktree')].some(f => fs.existsSync(f) && /\[\s*(filter|include)/i.test(fs.readFileSync(f, 'utf8')))) return false
        found = true
      }
      if (fs.existsSync(path.join(d, 'HEAD')) && fs.existsSync(path.join(d, 'objects'))) return false
      if (path.dirname(d) === d) return found
    }
  } catch { return false }
}
let gitNow
function startGit(d, done, end = () => {}) {
  if (gitNow) gitNow.kill(); if (!gitExe || !canGit() || !gitSafe(d)) return end()
  const p = gitNow = execFile(gitExe, GIT, { cwd: d, env: gitEnv, maxBuffer: 1 << 26, windowsHide: true }, (e, out) => {
    if (gitNow !== p) return; gitNow = undefined; if (e) return end()
    const lines = out.split('\n').filter(Boolean), n = [], up = /ahead (\d+)/.exec(lines[0]), down = /behind (\d+)/.exec(lines[0])
    if (lines.length > 1) n.push(lines.length - 1 + ' changed'); if (up) n.push(up[1] + ' to push'); if (down) n.push(down[1] + ' to pull')
    if (n.join(', ') !== (notes.all[d] || '')) { notes.all[d] = n.join(', '); done() } end()
  })
}

// --- Colours for terminals that know fewer, square ends where the font has no round ones ---
const near = (r, g, b) => {
  const at = v => v < 48 ? 0 : v < 115 ? 1 : Math.min(5, Math.floor((v - 35) / 40)), up = i => i ? 55 + i * 40 : 0, c = [r, g, b].map(at), grey = Math.max(0, Math.min(23, Math.round(((r + g + b) / 3 - 8) / 10)))
  const far = (x, y, z) => (x - r) ** 2 + (y - g) ** 2 + (z - b) ** 2, v = 8 + grey * 10
  return far(v, v, v) < far(...c.map(up)) ? 232 + grey : 16 + 36 * c[0] + 6 * c[1] + c[2]
}
const app = env.TERM_PROGRAM || '', full = !!env.WT_SESSION || /truecolor|24bit/i.test(env.COLORTERM || '') || (app === 'Apple_Terminal' && Number(env.TERM_PROGRAM_VERSION) >= 464)      // Terminal knows all colours since macOS 26
   || /^(iTerm\.app|ghostty|vscode|WezTerm|WarpTerminal|Hyper)$/.test(app) || /kitty|ghostty|direct/.test(env.TERM || '')
const round = !!env.WT_SESSION || /^(ghostty|vscode|WezTerm)$/.test(app) || env.ITERM_PROFILE === 'Terminal Themes' || /kitty|ghostty/.test(env.TERM || '')
function suit(t, isFull = full, isRound = round) {
  if (!isRound) t = t.replace(/\x1b\[38;2;([\d;]+)m[\uE0B6\uE0B4]/g, '\x1b[48;2;$1m \x1b[49m')
  return isFull ? t : t.replace(/([34])8;2;(\d+);(\d+);(\d+)/g, (m, k, r, g, b) => `${k}8;5;${near(+r, +g, +b)}`)
}
const clean = t => t.normalize('NFC').replace(/[\x00-\x1f\x7f-\x9f]/g, '?')
// zsh must know which characters take no room, and % is special in prompts
const forZsh = t => t.replace(/%/g, '%%').replace(/(?:\x1b\[[\d;]*m)+/g, '%{$&%}')
// bash wants the same between two marks of its own
const forBash = t => t.replace(/(?:\x1b\[[\d;]*m)+/g, '\x01$&\x02')
const wide = /[\u1100-\u115f\u2e80-\u303e\u3041-\ua4cf\uac00-\ud7a3\uf900-\ufaff\ufe30-\ufe6f\uff00-\uff60\uffe0-\uffe6\u{1f300}-\u{1f64f}\u{1f680}-\u{1f6ff}\u{1f900}-\u{1faff}\u{20000}-\u{3fffd}]/u
const widthOf = t => [...t].reduce((n, c) => n + (/[\p{Mn}\p{Me}\p{Cf}]/u.test(c) ? 0 : wide.test(c) ? 2 : 1), 0)
const visible = t => t.replace(/\x1b\[[\d;]*m/g, '').length

function load(name) {
  const file = path.join(root, 'themes', path.basename(name), 'layout.js'), design = require(file)
  Object.assign(G, design.colors); square = design.square; return design
}
const current = () => { try { return fs.readFileSync(path.join(root, 'current.txt'), 'utf8').trim() } catch { return '' } }
const partOfDay = h => h >= 5 && h < 12 ? 'morning' : h >= 12 && h < 18 ? 'afternoon' : 'evening'
function hello(design) {
  const user = os.userInfo().username, who = clean(user.toLowerCase().replace(/(^|[^a-z0-9'])([a-z])/g, (m, a, b) => a + b.toUpperCase()))
  return design.hello(partOfDay(new Date().getHours()), who)
}

// VS Code has no background picture, so a part of the theme's picture is shown next to the greeting, in the theme's colours.
// bash reads very slowly from here, so it gets "theme \x03 text \x03 text" and puts the picture in itself
function greeting(design, name, q, bash) {
  const text = '\n' + suit(hello(design)) + '\n'; if (app !== 'vscode') return text
  try {
    const dir = path.join(root, 'themes', path.basename(name)), [size, colours] = fs.readFileSync(path.join(dir, 'small.txt'), 'utf8').split('\n'), [cols, need] = size.split(' ').map(Number)
    const high = Math.min(7, Math.max(5, 7 - need + q.rows)), wide = Math.ceil(cols * high / 7), side = text.replace(/^\n+|\n+$/g, '').split('\n'), long = Math.max(...side.map(t => widthOf(t.replace(/\x1b\[[\d;]*m/g, ''))))
    if (!fs.existsSync(path.join(root, 'vscode.txt')) || q.rows < 11 || q.columns <= wide + long + 6) return colours + text
    const png = fs.readFileSync(path.join(dir, 'small.png')), rows = Array.from({ length: high }, (_, i) => side[i - 2] === undefined ? '' : `${E}[${wide + 4}G${side[i - 2]}`)
    // The rows are there first. The picture is put on them and the cursor goes back to where it was.
    const fresh = q.again === 2 ? `${E}[${q.rows};1H${'\n'.repeat(q.rows)}${E}[H` : ''
    return `${bash ? path.basename(name) + '\x03' : ''}${fresh}${colours}${rows.join('\n')}\r${E}[${high - 1}A${E}[3G${E}7${E}]1337;File=inline=1;size=${png.length};width=${wide};height=${high};preserveAspectRatio=1:${bash ? '\x03' : png.toString('base64')}${E}\\${E}8${E}[${high - 1}B\r\n`
  } catch { return text }
}

// The same picture for the right side of the whole terminal, see-through, laid over it with every prompt: "theme US number US codes that place it".
// One piece for each row, because VS Code drops a piece when its last row is erased. A piece may come out a row taller, so the last row stays empty.
// A board with a ground of its own stays in front of the picture: its rows are written once more, counted up from the input. zsh leaves that out (after \x03) while you type more than one row.
function board(name, q, bash) {
  if (!load(name)?.solid) return ''; const below = k => lens.slice(k).reduce((a, x) => a + Math.max(1, Math.ceil(x / q.columns)), 0); if (below(0) + 2 > q.rows) return ''
  const t = rows.map((r, k) => r.includes(E + '[48;') ? `${E}8${E}[${below(k)}A\r${suit(r)}${E}[0m` : '').join(''); return t && `${bash ? '' : '\x03'}${t}${E}8`
}
let laid = 0; const NONE = '\x1f\x1f'
function art(name, q, bash) {
  try {
    const at = /^1\.(\d+)/.exec(env.TERM_PROGRAM_VERSION || ''); if (app !== 'vscode' || !at || at[1] < 110 || q.columns < 60 || q.rows < 8 || !fs.existsSync(path.join(root, 'vscode.txt'))) return NONE
    const dir = path.join(root, 'themes', path.basename(name)), ratio = Number(fs.readFileSync(path.join(dir, 'small.txt'), 'utf8').split('\n')[2]), png = fs.readFileSync(path.join(dir, 'wide.png')), w = png.readUInt32BE(16), h = png.readUInt32BE(20)
    const cols = Math.floor(Math.min((q.rows - 1) * ratio, q.columns * .6)), high = Math.min(q.rows - 1, Math.ceil(cols / ratio)), id = 7000 + ++laid % 200; if (!(cols > 0)) return NONE
    const rows = Array.from({ length: high }, (_, y) => { const from = Math.round(y * h / high); return `${E}[${q.rows - high + y};${q.columns - cols + 1}H${E}_Ga=p,i=${id},q=2,C=1,c=${cols},r=1,x=0,y=${from},w=${w},h=${Math.round((y + 1) * h / high) - from}${E}\\` })
    return [path.basename(name), id, `${rows.join('')}${E}8${board(name, q, bash)}`].join(US)
  } catch { return NONE }
}

function took(ms) { const s = ms / 1000; return s >= 60 ? `${Math.floor(s / 60)}m ${Math.floor(s % 60)}s` : s >= 2 ? s.toFixed(1) + 's' : '' }
function promptFor(design, q, turn, oldBranch) {
  let text = '', n = 0; const t = took(q.ms)
  if (t) { text = Capsule(Color(design.soft, t), design.colors.Surface); n = t.length + 2 }
  if (!q.ok) { if (n) { text += ' '; n++ } text += Capsule(Bold(Color(design.failInk, 'failed')), design.failBack); n += 8 }
  const w = q.columns - 1, mark = '  ' + (design.pre ? Color(design.colors.Rail, design.pre) : '') + Bold(Color(q.ok ? design.colors.Orange : design.markFail, design.mark)) + ' '
  if (w < 30) return '\n' + Color(design.colors.Dim, clean(q.cwd)) + ' ' + Color(q.ok ? design.colors.Orange : design.markFail, '>') + ' '
  G.dir = q.cwd
  return '\n' + rowsFor(design, { path: clean(q.cwd), dir: q.cwd, branch: branchOf(q.cwd), venv: clean(path.basename(q.venv)), right: text, rightLen: n, ok: q.ok, admin: process.getuid?.() === 0, turn, oldBranch }, w).join(E + '[0m\n') + E + '[0m\n' + mark
}

// Some themes show it when the branch of a folder changes: the pictures of that, a few of the rows above the input, for the shell to print one after the other.
// The last one takes everything away again, then the prompt comes as always.
let lastBranch = '', lastRoot = ''
// Only the part of a row that is different, because bash reads slowly
function cells(t) {      // colours and sign of every column
  let back = '', ink = '', bold = ''; const list = []
  for (const [m] of t.matchAll(/\x1b\[[\d;]*m|[^\x1b]/gu)) {
    const k = m[0] === E && parseInt(m.slice(2)); if (k === false) list.push([back + ink + bold, m])
    else if (k === 48) back = m; else if (k === 38) ink = m; else if (k === 1) bold = m; else if (k === 49) back = ''; else if (k === 39) ink = ''; else if (k === 22) bold = ''; else back = ink = bold = ''
  }
  return list
}
function changed(a, b) {
  const x = cells(a), y = cells(b), same = i => x[i] && y[i] && x[i][0] === y[i][0] && x[i][1] === y[i][1]; if (x.length !== y.length) return b
  let from = 0, to = y.length, t = '', ink; while (from < to && same(from)) from++; while (to > from && same(to - 1)) to--; if (from === to) return ''
  for (const [k, c] of y.slice(from, to)) { if (k !== ink) t += `${E}[0m${k}`; ink = k; t += c }
  return `${E}[${from + 1}G${t}${E}[0m`
}
function turning(design, q) {
  let root = q.cwd; const now = branchOf(root), old = lastBranch; while (now && !fs.existsSync(path.join(root, '.git'))) { if (path.dirname(root) === root) break; root = path.dirname(root) }
  const same = now && old && now !== old && root === lastRoot; lastBranch = now; lastRoot = root; if (!design.turns || !same || q.columns < 31) return ''
  const pictures = Array.from({ length: 9 }, (_, i) => suit(promptFor(design, q, i, old)).split('\n').slice(1, -1)), below = k => lens.slice(k).reduce((a, x) => a + Math.max(1, Math.ceil(x / q.columns)), 0), n = below(0); if (n + 2 > q.rows) return ''      // a long path takes more than one row
  return pictures.map((p, i) => i ? p.map((row, k) => { const t = changed(pictures[i - 1][k], row); return t && `${E}[${below(k)}A\r${t}${E}[${below(k)}B\r` }).join('') : `\n${p.join('\n')}\n`).concat(`${E}[${n + 1}A\r${E}[J`).join('\x03')
}

// zsh writes: id US cwd US exit code US milliseconds US venv US columns US rows US 1 to get the greeting again, 2 on an empty screen EOT, or "stop", or "size" US columns US rows.
// It gets back: id US prompt US the short line that stays after Enter US the colour of the command in it US the greeting, once US the picture (see art, three parts) US a change of branch (see turning) EOT
// bash also gets the number of rows above the input and the width before it. It cannot take news while you type, so git is waited for a moment.
// Its "width" US text is answered with the room the text takes.
const US = '\x1f', END = '\x04'
function serve(parent, bash) {
  let name, design, q, last = '', timer, asked = 0, reading = false, greeted = false
  const send = force => {
    const now = current(); if (now !== name) { name = now; design = now ? load(now) : undefined }
    if (!design) { process.stdout.write([q.id, '', '', ''].join(US) + END); return }
    const turns = force ? turning(design, q) : ''
    if (bash) {
      const p = suit(promptFor(design, q)), rows = p.split('\n'), greet = greeted && !q.again ? '' : greeting(design, name, q, true); greeted = true; q.again = false
      process.stdout.write([q.id, forBash(p), suit('  ' + Color(design.faint, '\x02') + '  '), suit(Color(design.soft, '\x02')), greet, rows.length - 1, widthOf(rows.at(-1).replace(/\x1b\[[\d;]*m/g, '')), art(name, q, true), turns].join(US) + END); return
    }
    const p = forZsh(suit(promptFor(design, q))), greet = greeted && !q.again ? '' : greeting(design, name, q); q.again = false; if (!force && p === last) return; last = p; greeted = true
    process.stdout.write([q.id, p, forZsh(suit('  ' + Color(design.faint, '\x01') + '  ')), forZsh(suit(Color(design.soft, '\x01'))), greet, art(name, q), turns].join(US) + END)
  }
  const again = () => { try { if (reading && !bash) send(false) } catch {} }
  const next = () => {
    clearTimeout(timer); const d = new Date(), minute = 60050 - d.getSeconds() * 1000 - d.getMilliseconds()
    timer = setTimeout(() => { alive(); if (reading) { readSystem(); setTimeout(() => { again(); next() }, 150) } else next() }, cpu < 0 ? 900 : Date.now() - asked < 300000 && reading && !(name && art(name, q) !== NONE) ? Math.min(3000, minute) : minute)
  }
  const answer = asked => {
    let left = 1 + (cpu < 0), over = false; const done = () => { if (over || --left > 0) return; over = true; clearTimeout(late); if (asked !== q) return; try { send(true) } catch (e) { process.stdout.write([q.id, '', '', '', ''].join(US) + END) } }
    const late = setTimeout(() => { left = 0; done() }, 300)
    if (cpu < 0) setTimeout(() => { cpuAt = 0; readCpu(); done() }, 120)
    if (branchOf(q.cwd)) startGit(q.cwd, () => {}, done); else done()
  }
  const alive = () => { try { process.kill(parent, 0) } catch (e) { if (e.code === 'ESRCH') process.exit() } }
  let rest = ''
  process.stdin.setEncoding('utf8'); process.stdin.on('data', t => {
    const list = (rest + t).split(END); rest = list.pop()
    for (const m of list) {
      const f = m.split(US)
      if (f[0] === 'stop') { reading = false; continue }
      if (f[0] === 'width') { process.stdout.write(['width', widthOf(f[1] || '')].join(US) + END); continue }
      if (f[0] === 'size') { if (q) { q.columns = Number(f[1]) || q.columns; q.rows = Number(f[2]) || q.rows; again() } continue }
      q = { id: f[0], cwd: f[1], ok: ['0', '130', '148'].includes(f[2]), ms: Number(f[3]) || 0, venv: f[4] || '', columns: Number(f[5]) || 80, rows: Number(f[6]) || 24, again: Number(f[7]) || 0 }
      asked = Date.now(); reading = true; readCpu()
      // VS Code starts to take pictures a moment after a tab opens, so the first prompt with its greeting waits a little there
      if (bash || app === 'vscode' && (!greeted || q.again)) { answer(q); next(); continue }
      try { send(true) } catch (e) { process.stdout.write([q.id, '', '', ''].join(US) + END); if (env.TERMINAL_THEMES_DEBUG) console.error(e) }
      if (branch) startGit(q.cwd, again); next()
    }
  })
  process.stdin.on('end', () => process.exit()); process.stdout.on('error', () => process.exit())
  for (const s of ['SIGINT', 'SIGQUIT', 'SIGTSTP']) try { process.on(s, () => {}) } catch {}      // meant for your commands, not for this
  readSystem(true)
}

if (require.main === module) {
  const [cmd, a, shell] = process.argv.slice(2)
  if (cmd === 'serve') serve(Number(a), shell === 'bash')
} else module.exports = { load, rowsFor, turning, Item, promptFor, hello, greeting, art, suit, forZsh, visible, memoryFrom, batteryFrom, batteryIn, widthOf, near, test: o => { fixed = o.now; sep = o.sep; G.Items = () => o.items.map(x => new Item(x)) }, notes }
