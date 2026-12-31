// The look of the Linux terminals: GNOME Terminal, Ptyxis, Konsole, Xfce Terminal, kitty, Ghostty and Alacritty.
// Your own profiles and settings are kept: a terminal gets a profile of ours next to yours, or one marked block that loads our file.
// Xfce Terminal has no profiles, so there each setting we change is remembered. "theme off" puts everything back. Your font stays.
const fs = require('fs'), path = require('path'), os = require('os'), { spawnSync } = require('child_process')
const { ghosttyText, strip, TAG, TAGEND } = require('../mac/look.js')
const env = process.env, home = env.HOME || os.homedir(), root = path.dirname(__dirname), NAME = 'Terminal Themes'
const config = env.XDG_CONFIG_HOME || path.join(home, '.config'), data = env.XDG_DATA_HOME || path.join(home, '.local/share')
const ANSI = ['black', 'red', 'green', 'yellow', 'blue', 'purple', 'cyan', 'white', 'brightBlack', 'brightRed', 'brightGreen', 'brightYellow', 'brightBlue', 'brightPurple', 'brightCyan', 'brightWhite']
const has = n => (env.PATH || '').split(':').some(d => d && fs.existsSync(path.join(d, n)))
const run = (cmd, ...a) => { const r = spawnSync(cmd, a, { encoding: 'utf8', timeout: 10000 }); if (r.status && env.TERMINAL_THEMES_DEBUG) console.error(cmd, a.join(' '), r.stderr); return r.status === 0 ? (r.stdout || '').trim() : undefined }
const put = (f, t) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(fs.existsSync(f) ? fs.realpathSync(f) : f, t) }      // keeps linked files linked
const get = f => { try { return fs.readFileSync(f, 'utf8') } catch { return '' } }
const gone = f => { try { fs.unlinkSync(f) } catch {} }
const colours = t => ANSI.map(k => t.terminal.scheme[k])

// --- one marked block at the end of your settings file loads ours ---
function link(f, line, on) {
  const there = fs.existsSync(f); if (!there && !on) return
  const old = get(f), own = strip(old), now = on ? `${own}${own && !own.endsWith('\n') ? '\n' : ''}${own ? '\n' : ''}${TAG}\n${line}\n${TAGEND}\n` : own
  if (now === '' && !on) gone(f); else if (now !== old) put(f, now)
}

// --- GNOME Terminal and Ptyxis: a profile of ours in their settings ---
const list = t => [...(t || '').matchAll(/'([^']*)'/g)].map(m => m[1]), quoted = a => `[${a.map(x => `'${x}'`).join(', ')}]`
let schemas; const schema = n => { schemas ??= has('gsettings') ? new Set(`${run('gsettings', 'list-schemas') || ''}\n${run('gsettings', 'list-relocatable-schemas') || ''}`.split('\n')) : new Set(); return schemas.has(n) }
const gnome = {
  id: '5f0c8a52-7d1e-4b39-9a64-2e7b1c40d3f8', lists: 'org.gnome.Terminal.ProfilesList', first: 'b1dcc9dd-5262-4d8d-a863-c897e6d979b9',
  here: () => schema('org.gnome.Terminal.ProfilesList'), at: id => `org.gnome.Terminal.Legacy.Profile:/org/gnome/terminal/legacy/profiles:/:${id}/`,
  use(t, picture, o) {
    const was = { list: run('gsettings', 'get', this.lists, 'list'), default: run('gsettings', 'get', this.lists, 'default') }; if (was.list === undefined) return 'no answer'
    if (!o.gnome) o.gnome = was
    const s = t.terminal.scheme, theirs = list(o.gnome.default)[0] || this.first, set = (k, v) => run('gsettings', 'set', this.at(this.id), k, v), str = v => `'${v}'`
    if (!list(was.list).includes(this.id)) for (const k of ['font', 'use-system-font', 'default-size-columns', 'default-size-rows', 'audible-bell', 'scrollback-lines', 'scrollback-unlimited', 'login-shell', 'cell-height-scale']) { const v = run('gsettings', 'get', this.at(theirs), k); if (v !== undefined) set(k, v) }
    for (const [k, v] of Object.entries({ 'visible-name': str(NAME), 'use-theme-colors': 'false', 'background-color': str(s.background), 'foreground-color': str(s.foreground), 'bold-color-same-as-fg': 'true', 'bold-is-bright': 'false', palette: quoted(colours(t)), 'cursor-shape': "'ibeam'",
      'cursor-colors-set': 'true', 'cursor-background-color': str(s.cursorColor), 'cursor-foreground-color': str(s.background), 'highlight-colors-set': 'true', 'highlight-background-color': str(s.selectionBackground), 'highlight-foreground-color': str(s.foreground), 'scrollbar-policy': "'never'" })) set(k, v)
    const all = list(was.list); if (!all.includes(this.id)) run('gsettings', 'set', this.lists, 'list', quoted([...(all.length ? all : [this.first]), this.id]))
    run('gsettings', 'set', this.lists, 'default', str(this.id))
  },
  off(o) {
    const rest = list(run('gsettings', 'get', this.lists, 'list')).filter(x => x !== this.id)
    if (list(o.list).length) run('gsettings', 'set', this.lists, 'list', quoted(rest)); else run('gsettings', 'reset', this.lists, 'list')
    if (list(o.default)[0]) run('gsettings', 'set', this.lists, 'default', o.default); else run('gsettings', 'reset', this.lists, 'default')
    run('gsettings', 'reset-recursively', this.at(this.id))
  }
}
const ptyxis = {
  id: '5f0c8a527d1e4b399a642e7b1c40d3f8', main: 'org.gnome.Ptyxis', dir: path.join(data, 'org.gnome.Ptyxis/palettes'),
  here: () => schema('org.gnome.Ptyxis'), at: id => `org.gnome.Ptyxis.Profile:/org/gnome/Ptyxis/Profiles/${id}/`,
  clear(keep) { try { for (const f of fs.readdirSync(this.dir)) if (f.startsWith('terminal-themes-') && f !== keep) gone(path.join(this.dir, f)) } catch {} },
  use(t, picture, o) {
    const was = { list: run('gsettings', 'get', this.main, 'profile-uuids'), default: run('gsettings', 'get', this.main, 'default-profile-uuid') }; if (was.list === undefined) return 'no answer'
    if (!o.ptyxis) o.ptyxis = was
    const s = t.terminal.scheme, id = 'terminal-themes-' + t.name
    put(path.join(this.dir, id + '.palette'), ['[Palette]', `Name=${NAME}: ${t.name}`, `Background=${s.background}`, `Foreground=${s.foreground}`, `CursorBackground=${s.cursorColor}`, `CursorForeground=${s.background}`, `TitlebarBackground=${s.background}`, `TitlebarForeground=${s.foreground}`, ...colours(t).map((c, i) => `Color${i}=${c}`)].join('\n') + '\n')
    run('gsettings', 'set', this.at(this.id), 'label', `'${NAME}'`); run('gsettings', 'set', this.at(this.id), 'palette', `'${id}'`)
    const all = list(was.list); if (!all.includes(this.id)) run('gsettings', 'set', this.main, 'profile-uuids', quoted([...all, this.id]))
    run('gsettings', 'set', this.main, 'default-profile-uuid', `'${this.id}'`); this.clear(id + '.palette')
  },
  off(o) {
    const rest = list(run('gsettings', 'get', this.main, 'profile-uuids')).filter(x => x !== this.id)
    if (rest.length) run('gsettings', 'set', this.main, 'profile-uuids', quoted(rest)); else run('gsettings', 'reset', this.main, 'profile-uuids')
    if (list(o.default)[0]) run('gsettings', 'set', this.main, 'default-profile-uuid', o.default); else run('gsettings', 'reset', this.main, 'default-profile-uuid')
    run('gsettings', 'reset-recursively', this.at(this.id)); this.clear()
  }
}

// --- Konsole: a colour scheme with the picture, and a copy of your profile that uses it ---
const ini = { // one value in a [group] of an ini file
  get(text, group, key) { let g = ''; for (const l of text.split('\n')) { if (/^\[.*\]\s*$/.test(l)) g = l.trim().slice(1, -1); else if (g === group && l.startsWith(key + '=')) return l.slice(key.length + 1) } },
  set(text, group, key, value) {      // undefined removes it
    const lines = text.split('\n'), start = lines.findIndex(l => l.trim() === `[${group}]`)
    if (start < 0) return value === undefined ? text : `${text}${text && !text.endsWith('\n') ? '\n' : ''}${text ? '\n' : ''}[${group}]\n${key}=${value}\n`
    let end = lines.findIndex((l, i) => i > start && /^\[.*\]\s*$/.test(l)); if (end < 0) end = lines.length
    const at = lines.findIndex((l, i) => i > start && i < end && l.startsWith(key + '='))
    if (at >= 0) lines.splice(at, 1, ...(value === undefined ? [] : [`${key}=${value}`])); else if (value !== undefined) lines.splice(start + 1, 0, `${key}=${value}`)
    return lines.join('\n')
  }
}
const konsole = {
  dir: path.join(data, 'konsole'), rc: path.join(config, 'konsolerc'), file: NAME + '.profile',
  here: () => has('konsole'),
  clear(keep) { try { for (const f of fs.readdirSync(this.dir)) if (f.startsWith('TerminalThemes-') && f !== keep) gone(path.join(this.dir, f)) } catch {} },
  use(t, picture, o) {
    const s = t.terminal.scheme, id = 'TerminalThemes-' + t.name, rgb = h => [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16)).join(','), had = fs.existsSync(this.rc), rc = get(this.rc)
    const now = ini.get(rc, 'Desktop Entry', 'DefaultProfile'); if (!o.konsole) o.konsole = { had, default: now === this.file ? undefined : now }
    const part = (n, c) => ['', 'Intense', 'Faint'].map(k => `[${n}${k}]\nColor=${rgb(k === 'Intense' && Array.isArray(c) ? c[1] : [].concat(c)[0])}\n`).join('\n'), c = colours(t)
    put(path.join(this.dir, id + '.colorscheme'), [part('Background', s.background), part('Foreground', s.foreground), ...c.slice(0, 8).map((x, i) => part('Color' + i, [x, c[i + 8]])),
      `[General]\nDescription=${NAME}: ${t.name}\nOpacity=1\nBlur=false\nWallpaper=${picture || ''}\nFillStyle=Crop\nAnchor=1,1\nWallpaperOpacity=1\n`].join('\n'))
    let p = o.konsole.default && get(path.join(this.dir, o.konsole.default)) || '[General]\nParent=FALLBACK/\n'
    for (const [g, k, v] of [['General', 'Name', NAME], ['Appearance', 'ColorScheme', id], ['Appearance', 'BoldIntense', 'true'], ['Cursor Options', 'CursorShape', '1'], ['Cursor Options', 'UseCustomCursorColor', 'true'], ['Cursor Options', 'CustomCursorColor', rgb(s.cursorColor)], ['Scrolling', 'ScrollBarPosition', '2']]) p = ini.set(p, g, k, v)
    put(path.join(this.dir, this.file), p); if (now !== this.file) put(this.rc, ini.set(rc, 'Desktop Entry', 'DefaultProfile', this.file))
    this.clear(id + '.colorscheme'); if (env.KONSOLE_VERSION && process.stdout.isTTY) process.stdout.write(`\x1b]50;ColorScheme=${id}\x07`)      // this tab at once
  },
  off(o) {
    const rc = get(this.rc); if (ini.get(rc, 'Desktop Entry', 'DefaultProfile') === this.file) { const own = ini.set(rc, 'Desktop Entry', 'DefaultProfile', o.default); if (!o.had && !own.replace(/\[Desktop Entry\]/, '').trim()) gone(this.rc); else put(this.rc, own) }
    gone(path.join(this.dir, this.file)); this.clear()
  }
}

// --- Xfce Terminal: its settings live in xfconf, before version 1.1 in terminalrc ---
const xfce = {
  rc: path.join(config, 'xfce4/terminal/terminalrc'), here: () => has('xfce4-terminal'),
  values(t, picture) {
    const s = t.terminal.scheme
    return { 'background-mode': picture ? 'TERMINAL_BACKGROUND_IMAGE' : 'TERMINAL_BACKGROUND_SOLID', 'background-image-file': picture || '', 'background-image-style': 'TERMINAL_BACKGROUND_STYLE_FILLED', 'background-image-shading': '0', 'background-darkness': '1', 'color-background': s.background, 'color-foreground': s.foreground, 'color-cursor': s.cursorColor, 'color-cursor-foreground': s.background, 'color-cursor-use-default': 'false',
      'color-selection': s.foreground, 'color-selection-background': s.selectionBackground, 'color-selection-use-default': 'false', 'color-bold-use-default': 'true', 'color-bold-is-bright': 'false', 'color-use-theme': 'false', 'color-background-vary': 'false', 'color-palette': colours(t).join(';'), 'misc-cursor-shape': 'TERMINAL_CURSOR_SHAPE_IBEAM' }
  },
  old() { const m = /(\d+)\.(\d+)/.exec(run('xfce4-terminal', '--version') || ''); return m && Number(m[1]) < 2 && Number(m[2]) < 1 },
  camel: k => k.replace(/(^|-)([a-z])/g, (m, a, b) => b.toUpperCase()),
  type: v => /^(true|false)$/.test(v) ? 'bool' : /^\d+(\.\d+)?$/.test(v) ? 'double' : 'string',
  use(t, picture, o) {
    const v = this.values(t, picture)
    if (this.old()) {
      let text = get(this.rc); if (!o.xfce) o.xfce = { rc: Object.fromEntries(Object.keys(v).map(k => [k, ini.get(text, 'Configuration', this.camel(k)) ?? null])), had: fs.existsSync(this.rc) }
      for (const [k, x] of Object.entries(v)) text = ini.set(text, 'Configuration', this.camel(k), x.toUpperCase() === 'TRUE' || x.toUpperCase() === 'FALSE' ? x.toUpperCase() : x)
      put(this.rc, text); return
    }
    if (!has('xfconf-query')) return 'xfconf-query is missing'
    const ask = k => run('xfconf-query', '-c', 'xfce4-terminal', '-p', '/' + k), debug = env.TERMINAL_THEMES_DEBUG
    if (!o.xfce) { delete env.TERMINAL_THEMES_DEBUG; o.xfce = { conf: Object.fromEntries(Object.keys(v).map(k => [k, ask(k) ?? null])) }; if (debug) env.TERMINAL_THEMES_DEBUG = debug }
    for (const [k, x] of Object.entries(v)) if (run('xfconf-query', '-c', 'xfce4-terminal', '-p', '/' + k, '-n', '-t', this.type(x), '-s', x) === undefined) return 'xfconf-query did not answer'
  },
  off(o) {
    if (o.rc) { let text = get(this.rc); for (const [k, x] of Object.entries(o.rc)) text = ini.set(text, 'Configuration', this.camel(k), x ?? undefined); if (!o.had && !text.replace(/\[Configuration\]/, '').trim()) gone(this.rc); else put(this.rc, text); return }
    for (const [k, x] of Object.entries(o.conf)) if (x === null) run('xfconf-query', '-c', 'xfce4-terminal', '-p', '/' + k, '-r'); else run('xfconf-query', '-c', 'xfce4-terminal', '-p', '/' + k, '-n', '-t', this.type(x), '-s', x)
  }
}

// --- kitty ---
const kitty = {
  conf: path.join(env.KITTY_CONFIG_DIRECTORY || path.join(config, 'kitty'), 'kitty.conf'), ours: path.join(root, 'kitty.conf'), here: () => has('kitty') || fs.existsSync(path.join(config, 'kitty')),
  text(t, picture) {
    const s = t.terminal.scheme
    return [`# ${t.name}, written by Terminal Themes`, `background ${s.background}`, `foreground ${s.foreground}`, `cursor ${s.cursorColor}`, `cursor_text_color ${s.background}`, 'cursor_shape beam', `selection_background ${s.selectionBackground}`, `selection_foreground ${s.foreground}`, `url_color ${s.cursorColor}`, ...colours(t).map((c, i) => `color${i} ${c}`),
      `active_tab_background ${s.selectionBackground}`, `active_tab_foreground ${s.foreground}`, `inactive_tab_background ${s.background}`, `inactive_tab_foreground ${s.brightBlack}`, `tab_bar_background ${s.background}`, 'background_opacity 1', 'window_padding_width 10 14',
      `background_image ${picture || 'none'}`, 'background_image_layout cscaled', 'background_image_linear yes', 'background_tint 0'].join('\n') + '\n'
  },
  reload() { const pid = Number(env.KITTY_PID), m = /(\d+)\.(\d+)/.exec(run('kitty', '--version') || ''); if (!pid || !m || Number(m[1]) === 0 && Number(m[2]) < 24) return; try { process.kill(pid, 'SIGUSR1') } catch {} },
  use(t, picture, o) { o.kitty = true; put(this.ours, this.text(t, picture)); link(this.conf, 'include ' + this.ours, true); this.reload() },
  off() { link(this.conf, '', false); gone(this.ours); this.reload() }
}
// --- Ghostty ---
const ghostty = {
  conf() { const d = path.join(config, 'ghostty'); return ['config.ghostty', 'config'].map(n => path.join(d, n)).find(f => fs.existsSync(f)) || path.join(d, 'config') }, ours: path.join(root, 'ghostty.conf'), here: () => has('ghostty') || fs.existsSync(path.join(config, 'ghostty')),
  use(t, picture, o) { o.ghostty = true; put(this.ours, ghosttyText(t, picture)); link(this.conf(), 'config-file = ?' + this.ours, true) },
  off() { link(this.conf(), '', false); gone(this.ours) }
}
// --- Alacritty: "import" may stand only once, so ours goes into yours when you have one ---
const alacritty = {
  conf: () => [path.join(config, 'alacritty/alacritty.toml'), path.join(home, '.alacritty.toml')].find(f => fs.existsSync(f)) || path.join(config, 'alacritty/alacritty.toml'), ours: path.join(root, 'alacritty.toml'), here: () => has('alacritty'),
  text(t) {
    const s = t.terminal.scheme, names = ['black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white'], c = colours(t), group = (n, l) => `[colors.${n}]\n${names.map((k, i) => `${k} = "${l[i]}"`).join('\n')}\n`
    return `# ${t.name}, written by Terminal Themes\n[colors.primary]\nbackground = "${s.background}"\nforeground = "${s.foreground}"\n\n[colors.cursor]\ncursor = "${s.cursorColor}"\ntext = "${s.background}"\n\n[colors.selection]\nbackground = "${s.selectionBackground}"\ntext = "${s.foreground}"\n\n${group('normal', c.slice(0, 8))}\n${group('bright', c.slice(8))}\n[cursor.style]\nshape = "Beam"\n\n[window]\npadding = { x = 14, y = 10 }\n`
  },
  add(text, older) {
    const mine = JSON.stringify(this.ours), block = (a, b = '') => `${TAG}\n${a}\n${TAGEND}\n${b}`, bare = text.replace(/"(?:\\.|[^"\\\n])*"|'[^'\n]*'|#[^\n]*/g, m => m[0] === '#' ? ' '.repeat(m.length) : m[0] + '_'.repeat(m.length - 2) + m[0])      // same length, so places match
    const m = /^[ \t]*import\s*=\s*\[/m.exec(bare)
    if (m) { const start = m.index + m[0].length, end = bare.indexOf(']', start); if (end < 0) return; const before = bare.slice(start, end).trim(); return `${text.slice(0, end)}\n${block((before && !before.endsWith(',') ? ', ' : '') + mine)}${text.slice(end)}` }
    if (older) return block(`import = [${mine}]`, text)      // before 0.14 it stands above all [tables]
    const g = /^[ \t]*\[general\][^\n]*\n?/m.exec(bare); if (g) { const at = g.index + g[0].length; return `${text.slice(0, at)}${text[at - 1] === '\n' ? '' : '\n'}${block(`import = [${mine}]`)}${text.slice(at)}` }
    return `${text}${text && !text.endsWith('\n') ? '\n' : ''}${block(`[general]\nimport = [${mine}]`)}`
  },
  remove: text => { const a = text.indexOf(TAG), b = text.indexOf(TAGEND); if (a < 0 || b < a) return text; const cut = text.slice(0, a), rest = text.slice(b + TAGEND.length).replace(/^\n/, ''); return (rest.startsWith(']') || /^[ \t]*\]/.test(rest) ? cut.replace(/\n$/, '') : cut) + rest },
  use(t, picture, o) {
    const m = /(\d+)\.(\d+)/.exec(run('alacritty', '--version') || ''), older = m && Number(m[1]) === 0 && Number(m[2]) < 14
    if (m && Number(m[1]) === 0 && Number(m[2]) < 13) return 'it needs Alacritty 0.13 or newer'
    const f = this.conf(), old = get(f), own = this.remove(old), now = this.add(own, older); if (!now) return 'its settings could not be read'
    if (!o.alacritty) o.alacritty = { had: fs.existsSync(f) }
    put(this.ours, this.text(t)); if (now !== old) put(f, now)
    if (/^[ \t]*\[colors\b/m.test(own)) return 'your own colours in alacritty.toml come first. Remove them there to see the theme'
  },
  off(o) { const f = this.conf(), old = get(f), own = this.remove(old); if (own === '' && !o.had) gone(f); else if (own !== old) put(f, own); gone(this.ours) }
}

const ALL = { gnome: ['GNOME Terminal', gnome], ptyxis: ['Ptyxis', ptyxis], konsole: ['Konsole', konsole], xfce: ['Xfce Terminal', xfce], kitty: ['kitty', kitty], ghostty: ['Ghostty', ghostty], alacritty: ['Alacritty', alacritty] }
function use(t, dir, state) {
  const picture = t.background && path.join(dir, t.background), notes = [], done = [], o = state.original
  for (const [name, x] of Object.values(ALL)) if (x.here()) { let problem; try { problem = x.use(t, picture, o) } catch (e) { problem = e.message } if (problem) notes.push(`${name}: ${problem}.`); else done.push(name) }
  if (env.TERM_PROGRAM === 'ghostty') notes.push('Press Ctrl+Shift+, to let Ghostty read it.')
  if (!state.told) {      // once
    state.told = true; const wsl = /microsoft/i.test(get('/proc/version'))
    if (done.length) notes.push('Coloured: ' + done.join(', ') + '.'); else if (env.TERM_PROGRAM !== 'vscode') notes.push(wsl ? 'The prompt is ready. For the colours and pictures, run  npx terminal-themes  in Windows too.' : 'No terminal that can be coloured was found here, so only the prompt changes.')
    const plain = done.filter(n => /GNOME|Ptyxis|Alacritty/.test(n)); if (plain.length) notes.push(`${plain.join(' and ')} cannot show pictures. For those use Ghostty, kitty, Konsole or Xfce Terminal.`)
  }
  return notes
}
function off(o) { for (const [k, [, x]] of Object.entries(ALL)) if (o[k]) x.off(o[k]) }
module.exports = { use, off, ini, kitty, konsole, alacritty, xfce, gnome, ptyxis }
