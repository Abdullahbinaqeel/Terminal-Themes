// The theme switcher. It changes the look only: colours, font and background of Windows Terminal (on a Mac of
// Terminal, iTerm2 and Ghostty, see mac/look.js, on Linux of seven terminals, see linux/look.js), the PowerShell, zsh or bash prompt, and Claude Code's colours and status line when Claude Code is installed.
// Your own look is remembered at the first switch, and "theme off" puts it back.
const fs = require('fs'), path = require('path'), os = require('os')
const root = __dirname, themes = path.join(root, 'themes'), stateFile = path.join(root, 'state.json'), currentFile = path.join(root, 'current.txt')
const env = process.env, system = env.TERMINAL_THEMES_OS || process.platform, look = system !== 'win32' && require(system === 'darwin' ? './mac/look.js' : './linux/look.js'), local = env.LOCALAPPDATA || path.join(os.homedir(), 'AppData/Local'), OURS = 'Terminal Themes', MARK = 'terminal-themes-'
// Windows Terminal from the Store, its Preview, and the unpackaged one
const terminals = (env.TERMINAL_THEMES_WT ? [env.TERMINAL_THEMES_WT] : [
  path.join(local, 'Packages/Microsoft.WindowsTerminal_8wekyb3d8bbwe/LocalState/settings.json'),
  path.join(local, 'Packages/Microsoft.WindowsTerminalPreview_8wekyb3d8bbwe/LocalState/settings.json'),
  path.join(local, 'Microsoft/Windows Terminal/settings.json')]).filter(f => fs.existsSync(f))
const claudeDir = env.CLAUDE_CONFIG_DIR || path.join(os.homedir(), '.claude'), claudeFile = path.join(claudeDir, 'settings.json')
const LOOK = ['colorScheme', 'font', 'cursorShape', 'padding', 'opacity', 'useAcrylic', 'backgroundImage', 'backgroundImageOpacity', 'backgroundImageStretchMode', 'backgroundImageAlignment', 'antialiasingMode', 'scrollbarState']

const die = t => { console.error('  ' + t); process.exit(1) }
// Windows Terminal allows comments and trailing commas in its settings; JSON.parse does not
function parse(text) {
  text = text.replace(/^\ufeff/, '')
  try { return JSON.parse(text) } catch {}
  const bare = text.replace(/"(?:\\.|[^"\\])*"|\/\/[^\r\n]*|\/\*[\s\S]*?\*\//g, m => m[0] === '"' ? m : ' ')
  return JSON.parse(bare.replace(/"(?:\\.|[^"\\])*"|,(?=\s*[}\]])/g, m => m[0] === '"' ? m : ''))
}
const read = f => { try { return parse(fs.readFileSync(f, 'utf8')) } catch (e) { die(`Could not read ${f}\n  ${e.message}\n  Nothing was changed.`) } }
function write(f, o, n = 2) {
  if (fs.existsSync(f)) f = fs.realpathSync(f)      // keeps linked settings files linked
  fs.writeFileSync(f + '.new', JSON.stringify(o, null, n) + '\n'); fs.renameSync(f + '.new', f)
}
const pick = (o, keys) => Object.fromEntries(keys.filter(k => o[k] !== undefined).map(k => [k, o[k]]))
const put = (o, keys, from) => { for (const k of keys) if (from[k] !== undefined) o[k] = from[k]; else delete o[k] }
const without = list => (list || []).filter(x => x.name !== OURS)

const load = n => read(path.join(themes, n, 'theme.json'))
const names = () => fs.existsSync(themes) ? fs.readdirSync(themes).filter(n => fs.existsSync(path.join(themes, n, 'theme.json'))) : []
const editors = require('./vscode.js')
const state = fs.existsSync(stateFile) ? read(stateFile) : {}
const claudeOn = () => state.claude !== false && fs.existsSync(claudeDir)

function readTerminals() {
  return terminals.map(file => {
    const s = read(file)
    if (Array.isArray(s.profiles)) s.profiles = { defaults: {}, list: s.profiles }      // the format of very old versions
    s.profiles = s.profiles || {}; s.profiles.defaults = s.profiles.defaults || {}
    return { file, s }
  })
}
const readClaude = () => fs.existsSync(claudeFile) ? read(claudeFile) : {}
function backup(files) {
  const to = path.join(root, 'backup', new Date().toISOString().replace(/[:.]/g, '-')); fs.mkdirSync(to, { recursive: true })
  files.forEach((f, i) => fs.existsSync(f) && fs.copyFileSync(f, path.join(to, `${i + 1}-${path.basename(path.dirname(path.dirname(f)))}-settings.json`)))
}
const clearClaudeThemes = keep => { const d = path.join(claudeDir, 'themes'); if (fs.existsSync(d)) for (const f of fs.readdirSync(d)) if (f.startsWith(MARK) && f !== keep) fs.unlinkSync(path.join(d, f)) }

function use(name) {
  if (look) return useOther(name)
  const t = load(name), dir = path.join(themes, name), wts = readTerminals(), cl = claudeOn() ? readClaude() : null      // everything is read before anything is written
  if (!wts.length) die('Windows Terminal was not found. Open it once so it creates its settings, then try again.')
  if (!state.original) { state.original = { terminals: {} }; backup([...wts.map(w => w.file), claudeFile]) }
  for (const { file, s } of wts) state.original.terminals[file] = state.original.terminals[file] || { defaults: pick(s.profiles.defaults, LOOK), theme: s.theme }
  if (cl && !state.original.claude) state.original.claude = pick(cl, ['theme', 'statusLine'])
  if (state.current !== name) state.previous = state.current || ''
  state.current = name; write(stateFile, state)

  for (const { file, s } of wts) {
    put(s.profiles.defaults, LOOK, { ...t.terminal.defaults, colorScheme: OURS, backgroundImage: t.background && path.join(dir, t.background) })
    s.schemes = [...without(s.schemes), { name: OURS, ...t.terminal.scheme }]
    s.themes = [...without(s.themes), { name: OURS, ...t.terminal.theme }]; s.theme = OURS
    write(file, s, 4)
  }
  if (cl) dress(cl, t, name)
  fs.writeFileSync(currentFile, t.base || name)      // the prompt of new tabs, read by load.ps1
  editors.on(root, state); write(stateFile, state)
}
function dress(cl, t, name) {
  const file = MARK + name + '.json', bar = path.join(themes, t.base || name, 'statusline.js').replace(/\\/g, '/')
  fs.mkdirSync(path.join(claudeDir, 'themes'), { recursive: true })
  write(path.join(claudeDir, 'themes', file), { name: OURS + ': ' + name, ...t.claude })
  cl.theme = 'custom:' + MARK + name; cl.statusLine = { type: 'command', command: `node "${bar}"`, padding: 0, refreshInterval: 30 }
  write(claudeFile, cl); clearClaudeThemes(file)
}
function useOther(name) {
  const t = load(name), cl = claudeOn() ? readClaude() : null
  if (!state.original) { state.original = { terminals: {} }; backup([claudeFile]) }
  if (cl && !state.original.claude) state.original.claude = pick(cl, ['theme', 'statusLine'])
  if (state.current !== name) state.previous = state.current || ''
  state.current = name; write(stateFile, state); fs.writeFileSync(currentFile, t.base || name)
  const notes = look.use(t, path.join(themes, name), state); editors.on(root, state); write(stateFile, state); if (cl) dress(cl, t, name)
  for (const n of notes) console.log('  ' + n)
}

function claudeBack() {
  if (!state.original || !state.original.claude) return
  if (fs.existsSync(claudeFile)) { const cl = readClaude(); put(cl, ['theme', 'statusLine'], state.original.claude); write(claudeFile, cl) }
  clearClaudeThemes(); delete state.original.claude
}
function off() {
  if (!state.original) return false
  editors.off(root, state)
  if (look) look.off(state.original)
  else for (const { file, s } of readTerminals()) {
    const o = state.original.terminals[file]; if (!o) continue
    put(s.profiles.defaults, LOOK, o.defaults); put(s, ['theme'], o)
    for (const k of ['schemes', 'themes']) if (s[k]) s[k] = without(s[k])
    write(file, s, 4)
  }
  claudeBack(); state.previous = state.current; delete state.current; delete state.original
  write(stateFile, state); fs.writeFileSync(currentFile, ''); return true
}

// Keeps your own changes to the current theme (font, colours, background...) as a new theme
function save(name) {
  if (look) die('Saving your own changes only works on Windows so far.')
  if (!state.current) die('Switch to a theme first, change what you like in Windows Terminal, then save it.')
  const from = load(state.current), { s } = readTerminals()[0] || die('Windows Terminal was not found.'), d = s.profiles.defaults, dir = path.join(themes, name)
  const clean = (list, n) => { const { name: _, ...rest } = (list || []).find(x => x.name === n) || {}; return rest }
  const scheme = clean(s.schemes, d.colorScheme), theme = clean(s.themes, s.theme), { colorScheme, backgroundImage, ...defaults } = pick(d, LOOK)
  let picture
  if (backgroundImage) {
    const file = backgroundImage.replace(/%([^%]+)%/g, (m, v) => env[v] || m)
    if (!fs.existsSync(file)) die(`The background picture was not found: ${file}`)
    picture = path.basename(file); fs.mkdirSync(dir, { recursive: true })
    if (path.resolve(file) !== path.resolve(dir, picture)) fs.copyFileSync(file, path.join(dir, picture))
  }
  fs.mkdirSync(dir, { recursive: true })
  write(path.join(dir, 'theme.json'), { name, about: 'your own, based on ' + (from.base || from.name), base: from.base || from.name, background: picture,
    terminal: { defaults, theme: Object.keys(theme).length ? theme : from.terminal.theme, scheme: Object.keys(scheme).length ? scheme : from.terminal.scheme }, claude: from.claude })
}

// VS Code on Mac and Linux: the open tab changes at once, its prompt does too. On Windows a new tab brings both.
function tabColours() {
  if (!look || env.TERM_PROGRAM !== 'vscode' || !process.stdout.isTTY) return
  const t = state.current && names().includes(state.current) && load(state.current), f = t && path.join(themes, t.base || t.name, 'small.txt')
  process.stdout.write(f && fs.existsSync(f) ? fs.readFileSync(f, 'utf8').split('\n')[1] : '\x1b]104\x1b\\\x1b]110\x1b\\\x1b]111\x1b\\\x1b]112\x1b\\')
}

// Gets the newest version from npm and installs it over this one. Your theme and the ones you saved stay.
// npx is started by its full path and from our own folder, so nothing in the folder you are in has a say in it.
function update(more) {
  const { spawnSync } = require('child_process'), win = process.platform === 'win32'
  const npx = (env.PATH || '').split(path.delimiter).map(p => p.replace(/"/g, '')).concat(path.dirname(process.execPath)).filter(p => path.isAbsolute(p))
    .map(p => win ? path.join(p, 'node_modules/npm/bin/npx-cli.js') : path.join(p, 'npx')).find(f => fs.existsSync(f))
  if (!npx) die('npx was not found. It comes with Node.js from https://nodejs.org')
  console.log('  Getting the newest version...')
  const args = ['--yes', '--prefer-online', '--package', env.TERMINAL_THEMES_PACKAGE || 'terminal-themes@latest', 'terminal-themes', ...more]
  if (win && root !== path.join(os.homedir(), '.terminal-themes') && !more.some(a => /^-root$/i.test(a))) args.push('-Root', root)
  const r = spawnSync(win ? process.execPath : npx, win ? [npx, ...args] : args, { stdio: 'inherit', cwd: root, env: { ...env, TERMINAL_THEMES_HOME: root } })
  if (r.status !== 0) die('It could not be updated. Check your internet connection and try again. Your themes still work.')
}

const TAB = look ? '' : 'Open a new tab to see all of it.'
const HELP = `
  theme list            every theme
  theme gallery         see them all on the website (--offline: the copy on your computer)
  theme use <name>      switch
  theme random          a surprise
  theme back            the one you had before
  theme off             your own look again
${look ? '' : '  theme save <name>     keep your own changes as a new theme\n'}  theme claude on|off   also style Claude Code (on by default)
  theme update          get the newest version
  theme uninstall       remove everything
`
function main([cmd = 'help', name]) {
  if (cmd === 'list') {
    const all = names().map(load), groups = [...new Set(['flowers', 'elegant', 'cars', 'code', 'play', 'cute', 'art', 'space', 'git', ...all.map(t => t.group)])]
    for (const g of groups) {
      const list = all.filter(t => t.group === g); if (!list.length) continue
      console.log('\n  ' + (g || 'your own')); for (const t of list) console.log((t.name === state.current ? '  * ' : '    ') + t.name.padEnd(20) + t.about)
    }
    return console.log('\n  theme use <name> to switch, theme gallery to see them\n')
  }
  if (cmd === 'gallery') {
    const page = name === '--offline' ? path.join(root, 'Themes.html') : 'https://abdullahbinaqeel.github.io/Terminal-Themes/'; if (name === '--offline' && !fs.existsSync(page)) die('The gallery is missing: ' + page)
    require('child_process').spawn(system === 'darwin' ? 'open' : look ? 'xdg-open' : path.join(env.SystemRoot || 'C:\\Windows', 'explorer.exe'), [page], { detached: true, stdio: 'ignore' }).on('error', () => console.log('  Open it yourself: ' + page)).unref(); return console.log('  Opened in your browser.')
  }
  if (cmd === 'use') {
    if (!name) die('Which one? For example: theme use lily. See them with: theme list')
    if (!names().includes(name)) { const near = names().filter(n => n.includes(name) || name.includes(n)); die(`There is no theme called "${name}".` + (near.length ? ` Did you mean ${near.join(' or ')}?` : ' See them with: theme list')) }
    use(name); return console.log(`  Switched to "${name}". ${TAB}`)
  }
  if (cmd === 'random') { const all = names().filter(n => n !== state.current), n = all[Math.floor(Math.random() * all.length)]; use(n); return console.log(`  Surprise: "${n}". ${TAB}`) }
  if (cmd === 'back') {
    if (!state.previous) return console.log(off() ? '  Your own look is back. Open a new tab.' : '  There is nothing to go back to yet.')
    if (!names().includes(state.previous)) die(`"${state.previous}" is no longer here.`)
    const n = state.previous; use(n); return console.log(`  Back to "${n}". ${TAB}`)
  }
  if (cmd === 'off') return console.log(off() ? '  Your own look is back. Open a new tab.' : '  No theme is on.')
  if (cmd === 'save') {
    if (!/^[a-z0-9][a-z0-9_-]*$/i.test(name || '')) die('Give it a name made of letters, numbers and dashes, like: theme save my-lily')
    if (names().includes(name)) die(`"${name}" already exists. Pick another name.`)
    save(name); return console.log(`  Saved. Switch to it any time with: theme use ${name}`)
  }
  if (cmd === 'update') return update(process.argv.slice(3))
  if (cmd === 'vscode') { if (state.current) { editors.on(root, state); write(stateFile, state) } return }      // for an update that keeps the theme
  if (cmd === 'sync' && system === 'darwin') return state.current && look.use(load(state.current), path.join(themes, state.current), state).forEach(n => console.log('  ' + n)), state.current && write(stateFile, state)
  if (cmd === 'claude') {
    if (!['on', 'off'].includes(name)) die('Use: theme claude on, or: theme claude off')
    if (name === 'off') claudeBack()
    state.claude = name === 'on'; write(stateFile, state); if (state.claude && state.current) use(state.current)
    return console.log(name === 'on' ? '  Claude Code follows your theme now.' : '  Claude Code keeps its own look now.')
  }
  if (cmd !== 'help') console.log(`  Unknown command: ${cmd}`)
  console.log(HELP)
}
main(process.argv.slice(2))
if (['use', 'random', 'back', 'off'].includes(process.argv[2])) tabColours()
