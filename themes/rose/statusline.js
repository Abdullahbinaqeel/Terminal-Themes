// Claude Code status line (Rose). Line 1: full path, git, model. Below: time, then readings for context, limits, drives, memory.
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process')
let d = {}
try { d = JSON.parse(fs.readFileSync(0, 'utf8')) } catch {}
const rgb = hex => [0, 2, 4].map(i => parseInt(hex.substr(i, 2), 16)).join(';')
const c = (hex, t) => `\x1b[38;2;${rgb(hex)}m${t}\x1b[39m`
// Windows Terminal and VS Code draw the rounded ends themselves; elsewhere use plain text
const round = !!process.env.WT_SESSION || process.env.ITERM_PROFILE === 'Terminal Themes' || /^(vscode|ghostty|WezTerm)$/.test(process.env.TERM_PROGRAM || '') || /kitty|ghostty/.test(process.env.TERM || '')
const FILL = '220C13'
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
const parts = [capsule(c('CDA0AC', clean(cwd.slice(0, cut))) + '\x1b[1m' + c('FFFFFF', clean(cwd.slice(cut))) + '\x1b[22m')]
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
  parts.push(capsule(c('FF4D7D', b) + (note.length ? c('E0BDC6', '  ' + note.join(', ')) : '')))
}
if (d.model?.display_name) parts.push(capsule(c('E0BDC6', d.model.display_name) + (d.effort?.level ? c('CDA0AC', '  ' + d.effort.level) : '')))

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
const RED = 'FFB238', GAP = 3, LEFT = 8
const text = ([, , value, low], free) => value + (!value.endsWith('GB') ? '' : low ? ' low' : free ? ' free' : '')
const widest = free => Math.max(...info.map(i => i[0].length + 1 + text(i, free).length))
const fit = n => Math.min(22, Math.floor((width - LEFT - 1) / n) - GAP)
const per = info.length, tile = fit(per), free = tile >= widest(true), light = width < 84 || tile < widest(false)   // light: small windows, no pills
const lines = [], at = (share, n) => Math.round(Math.max(0, Math.min(1, share)) * n)
if (light) {
  const len = t => t.replace(/\x1b\[[0-9;]*m/g, '').length, short = { context: 'ctx', '5h limit': '5h', 'week limit': 'week', memory: 'mem' }
  // one small cell per reading that fills from the bottom with the value
  const cell = (share, hex) => `\x1b[48;2;${rgb('2E0F1A')}m` + c(hex, String.fromCharCode(0x2580 + Math.max(1, Math.min(8, Math.ceil(share * 8))))) + '\x1b[49m'
  const row = brief => info.map(([label, share, value, low]) => cell(share, low ? RED : 'B5385C') + ' ' + c('CDA0AC', brief ? short[label] || label : label) + ' ' + c(low ? RED : 'FFFFFF', brief ? value.replace(' GB', 'G') : value))
  const clock = '\x1b[1m' + c('FF4D7D', time) + '\x1b[22m'
  let items = row(false); if (len([clock, ...items].join('   ')) > width) items = row(true)
  const gap = len([clock, ...items].join('   ')) > width ? '  ' : '   '
  lines.push(clock)
  for (const t of items) { const l = lines.length - 1; if (len(lines[l]) + gap.length + len(t) > width) lines.push(t); else lines[l] += gap + t }
  for (let i = 0; i < parts.length; i++) parts[i] = parts[i].replace(/\x1b\[48;[0-9;]*m|\x1b\[49m|\x1b\[38;[0-9;]*m[\ue0b6\ue0b4]/g, '')
} else for (let i = 0; i < info.length; i += per) {
  const row = info.slice(i, i + per)
  let a = i ? c('FFFFFF', ' '.repeat(LEFT)) : '\x1b[1m' + c('FFFFFF', time.padEnd(LEFT)) + '\x1b[22m'
  for (const item of row) {   // a rounded pill that fills with the value
    const [label, share, , low] = item, value = text(item, free), t = label + ' '.repeat(Math.max(1, tile - label.length - value.length)) + value
    const on = Math.max(share > 0 ? 1 : 0, at(share, tile + 2)), cut = Math.max(0, Math.min(tile, on - 1)), full = low ? '8A4A00' : '8C2A4A', none = '2E0F1A', v = t.length - value.length
    const part = (x, y, hex) => y > x ? `\x1b[48;2;${rgb(hex)}m` + (x < v ? c('E0BDC6', t.slice(x, Math.min(y, v))) : '') + (y > v ? '\x1b[1m' + c('FFFFFF', t.slice(Math.max(x, v), y)) + '\x1b[22m' : '') : ''
    a += (item === row[0] ? '' : ' ') + (round ? c(on ? full : none, '\ue0b6') : ' ') + part(0, cut, full) + part(cut, t.length, none) + '\x1b[49m' + (round ? c(on >= tile + 2 ? full : none, '\ue0b4') : ' ')
  }
  lines.push(a)
}
// Pills that don't fit move to the next line instead of being cut off
const plain = t => t.replace(/\x1b\[[0-9;]*m/g, '').length, join = round ? ' ' : c('7A2E45', '  \u00b7  ')
const top = [parts[0]], between = light ? '  ' : join
for (const p of parts.slice(1)) {
  const last = top.length - 1
  if (plain(top[last]) + plain(between) + plain(p) > width) top.push(p); else top[last] += between + p
}
process.stdout.write(top.concat(lines).join('\n'))
