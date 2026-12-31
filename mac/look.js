// The look of the Mac terminals: Terminal, iTerm2 and Ghostty. Your own profiles and settings are kept;
// every terminal gets one of ours next to them, and "theme off" goes back to yours.
const fs = require('fs'), path = require('path'), os = require('os'), { spawnSync } = require('child_process')
const home = process.env.HOME || os.homedir(), root = path.dirname(__dirname), NAME = 'Terminal Themes', TAG = '# >>> terminal-themes >>>', TAGEND = '# <<< terminal-themes <<<'
const support = path.join(home, 'Library/Application Support'), itermFile = path.join(support, 'iTerm2/DynamicProfiles/terminal-themes.json'), ghosttyConf = path.join(root, 'ghostty.conf'), applied = path.join(root, 'terminal.txt')
const app = n => ['/Applications', path.join(home, 'Applications')].some(d => fs.existsSync(path.join(d, n)))
const ANSI = ['black', 'red', 'green', 'yellow', 'blue', 'purple', 'cyan', 'white', 'brightBlack', 'brightRed', 'brightGreen', 'brightYellow', 'brightBlue', 'brightPurple', 'brightCyan', 'brightWhite']
const has = { iterm: () => app('iTerm.app') || fs.existsSync(path.join(support, 'iTerm2')), ghostty: () => app('Ghostty.app') || !!ghosttyFile() }

// --- iTerm2: a dynamic profile, a file iTerm2 watches by itself ---
const part = hex => { const [r, g, b] = [1, 3, 5].map(i => parseInt(hex.substr(i, 2), 16) / 255); return { 'Red Component': r, 'Green Component': g, 'Blue Component': b, 'Alpha Component': 1, 'Color Space': 'sRGB' } }
const itermKey = (...a) => { const r = spawnSync('/usr/bin/defaults', [a[0], 'com.googlecode.iterm2', 'Default Bookmark Guid', ...a.slice(1)], { encoding: 'utf8' }); return r.status === 0 ? (r.stdout || '').trim() : '' }
function itermProfile(t, picture, parent) {
  const s = t.terminal.scheme, p = {
    Name: NAME, Guid: 'terminal-themes', ...(parent && { 'Dynamic Profile Parent GUID': parent }), 'Background Color': part(s.background), 'Foreground Color': part(s.foreground), 'Bold Color': part(s.foreground), 'Use Bright Bold': false, 'Brighten Bold Text': false,
    'Cursor Color': part(s.cursorColor), 'Cursor Text Color': part(s.background), 'Selection Color': part(s.selectionBackground), 'Selected Text Color': part(s.foreground), 'Use Selected Text Color': true, 'Link Color': part(s.cursorColor),
    'Use Separate Colors for Light and Dark Mode': false, 'Tab Color': part(s.background), 'Use Tab Color': true, 'Minimum Contrast': 0, 'Smart Cursor Color': false, 'Cursor Guide Color': part(s.selectionBackground), 'Badge Color': part(s.brightBlack),
    'Normal Font': 'Menlo-Regular 13', 'Use Non-ASCII Font': false, 'Vertical Spacing': 1.1, 'Horizontal Spacing': 1, 'Draw Powerline Glyphs': true, 'Cursor Type': 1, Transparency: 0, Blur: false,
    'Background Image Location': picture || '', 'Background Image Mode': 2, Blend: 1
  }
  ANSI.forEach((k, i) => { p[`Ansi ${i} Color`] = part(s[k]) }); return { Profiles: [p] }
}
// --- Ghostty: one line in your config loads our file ---
function ghosttyFile() { return [path.join(support, 'com.mitchellh.ghostty/config.ghostty'), path.join(support, 'com.mitchellh.ghostty/config'), path.join(process.env.XDG_CONFIG_HOME || path.join(home, '.config'), 'ghostty/config.ghostty'), path.join(process.env.XDG_CONFIG_HOME || path.join(home, '.config'), 'ghostty/config')].find(f => fs.existsSync(f)) }
function ghosttyText(t, picture) {
  const s = t.terminal.scheme, light = /^light/.test(t.claude.base || '')
  return [`# ${t.name}, written by Terminal Themes`, `background = ${s.background}`, `foreground = ${s.foreground}`, `cursor-color = ${s.cursorColor}`, `selection-background = ${s.selectionBackground}`, `selection-foreground = ${s.foreground}`,
    ...ANSI.map((k, i) => `palette = ${i}=${s[k]}`), 'cursor-style = bar', 'background-opacity = 1', `window-theme = ${light ? 'light' : 'dark'}`, 'adjust-cell-height = 12%', 'window-padding-x = 18', 'window-padding-y = 12',
    ...(picture ? [`background-image = ${picture}`, 'background-image-fit = cover', 'background-image-position = bottom-right', 'background-image-opacity = 1'] : [])].join('\n') + '\n'
}
const strip = text => { const a = text.indexOf(TAG), b = text.indexOf(TAGEND); return a < 0 || b < a ? text : text.slice(0, a).replace(/\n\n$/, '\n') + text.slice(b + TAGEND.length).replace(/^\n/, '') }
function ghosttyLink(on) {
  let f = ghosttyFile(); if (!f) { if (!on) return; f = path.join(process.env.XDG_CONFIG_HOME || path.join(home, '.config'), 'ghostty/config'); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, '') }
  const old = fs.readFileSync(f, 'utf8'), own = strip(old), now = on ? `${own}${own && !own.endsWith('\n') ? '\n' : ''}${own ? '\n' : ''}${TAG}\nconfig-file = ?${ghosttyConf}\n${TAGEND}\n` : own
  if (now !== old) fs.writeFileSync(fs.realpathSync(f), now)
}
// --- Terminal: asked through macOS itself, see terminal.js ---
function terminal(...args) {
  const r = spawnSync('/usr/bin/osascript', ['-l', 'JavaScript', path.join(__dirname, 'terminal.js'), ...args], { encoding: 'utf8', timeout: 120000 })
  if (r.status === 0) try { return JSON.parse(r.stdout) } catch {}
  if (process.env.TERMINAL_THEMES_DEBUG) console.error(r.error || r.stderr); return { failed: (r.stderr || r.error?.message || 'no answer').trim() }
}

function use(t, dir, state) {
  const picture = t.background && path.join(dir, t.background), notes = []
  if (has.iterm()) {      // our profile becomes the default one; yours is remembered and stays its parent
    const now = itermKey('read'); if (!state.original.iterm) state.original.iterm = { guid: now === 'terminal-themes' ? '' : now }
    fs.mkdirSync(path.dirname(itermFile), { recursive: true }); fs.writeFileSync(itermFile, JSON.stringify(itermProfile(t, picture, state.original.iterm.guid), null, 2) + '\n')
    if (now !== 'terminal-themes') itermKey('write', '-string', 'terminal-themes')
    if (process.env.TERM_PROGRAM === 'iTerm.app' && process.env.ITERM_PROFILE !== NAME) notes.push('Quit iTerm2 and open it again to see the colours. Only needed this once.')
  }
  if (has.ghostty()) { fs.writeFileSync(ghosttyConf, ghosttyText(t, picture)); ghosttyLink(true); if (process.env.TERM_PROGRAM === 'ghostty') notes.push('Press Cmd+Shift+, to let Ghostty read it.') }
  if (process.env.TERM_PROGRAM === 'Apple_Terminal') {      // only from inside Terminal, so no other app has to ask for permission
    const r = terminal('use', path.join(dir, 'theme.json'), picture || '', t.name)
    if (r.failed) notes.push('Terminal did not take the colours: ' + r.failed.split('\n')[0])
    else { state.original.terminal = state.original.terminal || { default: r.default, startup: r.startup }; fs.writeFileSync(applied, t.name) }
  }
  return notes
}
function off(original) {
  if (fs.existsSync(itermFile)) fs.unlinkSync(itermFile)
  if (original.iterm) { if (original.iterm.guid) itermKey('write', '-string', original.iterm.guid); else itermKey('delete') }
  if (fs.existsSync(ghosttyConf)) { ghosttyLink(false); fs.unlinkSync(ghosttyConf) }
  if (original.terminal) { terminal('off', original.terminal.default || 'Basic', original.terminal.startup || 'Basic'); try { fs.unlinkSync(applied) } catch {} }
}
module.exports = { use, off, itermProfile, ghosttyText, strip, TAG, TAGEND, has }
