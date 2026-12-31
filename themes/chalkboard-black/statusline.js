// Claude Code status line (chalkboard-black). Line 1: full path, git, model. Below: time, then readings for context, limits, drives, memory.
// Built by source\build.py - change the design there, not here.
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process')
let d = {}
try { d = JSON.parse(fs.readFileSync(0, 'utf8')) } catch {}
const rgb = hex => [0, 2, 4].map(i => parseInt(hex.substr(i, 2), 16)).join(';')
const c = (hex, t) => `\x1b[38;2;${rgb(hex)}m${t}\x1b[39m`
// These terminals draw the rounded ends themselves; elsewhere use plain text
const round = true && (process.env.WT_SESSION || process.env.ITERM_PROFILE === 'Terminal Themes' || /^(vscode|ghostty|WezTerm)$/.test(process.env.TERM_PROGRAM || '') || /kitty|ghostty/.test(process.env.TERM || ''))
const FILL = '1A1918', OFF = '3F3E3B', RAIL = '686863', DIM = 'BDBCB8', BAR = (n,k,low,c)=>{const g=Math.max(1,Math.floor((n+1)/5));let m=Math.round(k/n*g*5),o='',l=0;for(let i=0;i<g;i++,m-=5){if(i){o+=' ';l++}o+=m>=5?'\x1b[9m'+c(low||ITEM(['F0EFE9','ECEAE2','ECEAE2','ECEBE2','F3F2ED']),'||||')+'\x1b[29m':c(low||ITEM(['F0EFE9','ECEAE2','ECEAE2','ECEBE2','F3F2ED']),'|'.repeat(Math.max(0,m)))+c(OFF,'|'.repeat(4-Math.max(0,m)));l+=4}return o+' '.repeat(n-l)}
const capsule = t => round ? `\x1b[38;2;${rgb(FILL)}m\ue0b6\x1b[48;2;${rgb(FILL)}m${t}\x1b[49m\x1b[38;2;${rgb(FILL)}m\ue0b4\x1b[39m` : t
const cwd = d.workspace?.current_dir || d.cwd || process.cwd(), clean = t => t.replace(/[\x00-\x1f\x7f-\x9f]/g, '?')      // names may hold codes that steer the terminal

function branch(dir) {
  for (;;) {
    try {
      let git = path.join(dir, '.git')
      if (fs.statSync(git).isFile()) git = path.resolve(dir, fs.readFileSync(git, 'utf8').replace(/^gitdir:\s*/, '').trim())
      const head = fs.readFileSync(path.join(git, 'HEAD'), 'utf8').trim()
      return clean(head.startsWith('ref: refs/heads/') ? head.slice(16) : head.slice(0, 7))
    } catch {}
    const up = path.dirname(dir)
    if (up === dir) return ''
    dir = up
  }
}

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

const cut = cwd.replace(/[\\/]+$/, '').search(/[^\\/]*$/)
const parts = [capsule(c('BDBCB8', clean(cwd.slice(0, cut))) + '\x1b[1m' + c('FCFCFA', clean(cwd.slice(cut))) + '\x1b[22m')]
const b = branch(cwd)
if (b) {
  let note = []
  if (gitExe && gitSafe(cwd)) try {
    const out = execFileSync(gitExe, GIT, { cwd, env: gitEnv, timeout: 1500, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], windowsHide: true, maxBuffer: 1 << 25 }).split('\n').filter(Boolean)
    if (out.length > 1) note.push(`${out.length - 1} changed`)
    const push = /ahead (\d+)/.exec(out[0]), pull = /behind (\d+)/.exec(out[0])
    if (push) note.push(`${push[1]} to push`)
    if (pull) note.push(`${pull[1]} to pull`)
  } catch {}
  parts.push(capsule(c('E8E6DC', b) + (note.length ? c('F5F4EF', '  ' + note.join(', ')) : '')))
}
if (d.model?.display_name) parts.push(capsule(c('F5F4EF', d.model.display_name) + (d.effort?.level ? c('BDBCB8', '  ' + d.effort.level) : '')))

// label, share used 0..1, value, needs attention
const info = [], gb = n => n / 2 ** 30
const used = d.context_window?.used_percentage
if (typeof used === 'number') info.push(['context', used / 100, `${Math.round(used)}%`, used >= 80])
for (const [key, label] of [['five_hour', '5h limit'], ['seven_day', 'week limit']]) {
  const u = d.rate_limits?.[key]?.used_percentage
  if (typeof u === 'number') info.push([label, u / 100, `${Math.round(u)}%`, u >= 80])
}
const mac = process.platform === 'darwin', win = process.platform === 'win32', roots = win ? ['C:\\'] : ['/'], here = path.parse(cwd).root.toUpperCase().replace('/', '\\')
if (/^[A-Z]:\\$/.test(here) && here !== 'C:\\') roots.push(here)
for (const r of roots) {
  try { const s = fs.statfsSync(r), f = s.bavail / s.blocks; info.push([win ? r.slice(0, 2) : 'disk', 1 - f, `${Math.round(gb(s.bavail * s.bsize))} GB`, f < 0.1]) } catch {}
}
let left = os.freemem()
if (mac) try {      // counted like Activity Monitor does; the plain number leaves out what macOS would give back
  const t = execFileSync('/usr/bin/vm_stat', { encoding: 'utf8', timeout: 1000 }), n = k => Number(new RegExp(k + ':\\s+(\\d+)').exec(t)?.[1] || 0)
  left = Math.max(0, os.totalmem() - Number(/page size of (\d+)/.exec(t)[1]) * (n('Anonymous pages') - n('Pages purgeable') + n('Pages wired down') + n('Pages occupied by compressor')))
} catch {}
info.push(['memory', 1 - left / os.totalmem(), `${gb(left).toFixed(1)} GB`, left / os.totalmem() < 0.1])
const now = new Date(), time = [now.getHours(), now.getMinutes()].map(n => String(n).padStart(2, '0')).join(':')
const width = (Number(process.env.COLUMNS) || 120) - 6
// Tiles: name and value on top, a thin bar below. More rows of tiles when the window is narrow; nothing is dropped.
const RED = 'FF9A8E', GAP = 3, LEFT = 8
const text = ([, , value, low], free) => value + (!value.endsWith('GB') ? '' : low ? ' low' : free ? ' free' : '')
const widest = free => Math.max(...info.map(i => i[0].length + 1 + text(i, free).length))
const fit = n => Math.min(22, Math.floor((width - LEFT - 1) / n) - GAP)
let per = info.length
while (per > 1 && fit(per) < widest(false)) per--
if (per < info.length) per = Math.ceil(info.length / Math.ceil(info.length / per))   // even rows
const tile = fit(per), free = tile >= widest(true)
const date = now.toLocaleDateString('en-GB', { day: 'numeric', month: 'short' })
let index = 0
const ITEM = list => list[index % list.length]
const lines = [], at = (share, n) => Math.round(Math.max(0, Math.min(1, share)) * n)
for (let i = 0; i < info.length; i += per) {
  const row = info.slice(i, i + per)
  let a = i ? c('FCFCFA', ' '.repeat(LEFT)) : '\x1b[1m' + c('FCFCFA', time.padEnd(LEFT)) + '\x1b[22m', b = c('BDBCB8', (i ? '' : date).padEnd(LEFT))
  for (const item of row) {
    const [label, share, , low] = item, value = text(item, free), n = at(share, tile)
    a += (item === row[0] ? '' : ' '.repeat(GAP)) + c('BDBCB8', label) + ' '.repeat(Math.max(1, tile - label.length - value.length)) + c(low ? RED : 'FCFCFA', value)
    index = info.indexOf(item)
    b += (item === row[0] ? '' : ' '.repeat(GAP)) + BAR(tile, share > 0 ? Math.max(1, n) : 0, low && RED, c)
  }
  lines.push(a, b)
}
// Pills that don't fit move to the next line instead of being cut off
const plain = t => t.replace(/\x1b\[[0-9;]*m/g, '').length, join = round ? ' ' : c('686863', '  \u00b7  ')
const top = [parts[0]]
for (const p of parts.slice(1)) {
  const last = top.length - 1
  if (plain(top[last]) + plain(join) + plain(p) > width) top.push(p); else top[last] += join + p
}
process.stdout.write(top.concat(lines).join('\n'))
