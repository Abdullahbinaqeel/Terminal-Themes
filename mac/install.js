// Puts Terminal Themes on a Mac or on Linux: npx terminal-themes [name] [--no-claude]. Everything lives in ~/.terminal-themes;
// besides that only one marked block is added to ~/.zshrc, on Linux to ~/.bashrc and, when you use zsh, to ~/.zshrc. "theme uninstall" takes it all out again.
const fs = require('fs'), path = require('path'), os = require('os'), { spawnSync } = require('child_process')
const from = path.dirname(__dirname), env = process.env, home = env.HOME || os.homedir(), root = env.TERMINAL_THEMES_HOME || path.join(home, '.terminal-themes'), mac = (env.TERMINAL_THEMES_OS || process.platform) === 'darwin'
const shell = path.basename(env.SHELL || (mac ? 'zsh' : 'bash')), zrc = path.join(env.ZDOTDIR || home, '.zshrc'), brc = path.join(home, '.bashrc')
const zsh = [zrc, 'mac/load.zsh', 'zshrc.before'], bash = [brc, 'linux/load.bash', 'bashrc.before'], rcs = mac ? [zsh] : [...(shell === 'bash' || fs.existsSync(brc) ? [bash] : []), ...(shell === 'zsh' || fs.existsSync(zrc) ? [zsh] : [])]
const { strip, TAG, TAGEND } = require('./look.js'), args = process.argv.slice(2), say = t => console.log('  ' + t), die = t => { console.error('  ' + t); process.exit(1) }
const node = (...a) => spawnSync(process.execPath, a, { stdio: 'inherit', env }).status
const write = (f, t) => fs.writeFileSync(fs.existsSync(f) ? fs.realpathSync(f) : f, t)      // keeps a linked .zshrc linked
const quote = t => "'" + t.replace(/'/g, "'\\''") + "'"

if (args[0] === 'uninstall') {
  if (node(path.join(from, 'theme.js'), 'off')) die('Your own look could not be put back, so nothing was removed.')
  for (const rc of [zrc, brc]) if (fs.existsSync(rc)) { const old = fs.readFileSync(rc, 'utf8'), now = strip(old); if (now !== old) write(rc, now) }
  if (path.basename(from) === '.terminal-themes' || env.TERMINAL_THEMES_HOME === from) fs.rmSync(from, { recursive: true, force: true })
  say('Terminal Themes is gone and your own look is back.'); process.exit(0)
}
const name = args.find(a => !a.startsWith('-')), themes = path.join(from, 'themes'), good = n => fs.existsSync(path.join(themes, path.basename(n), 'theme.json'))
if (name && !good(name) && !fs.existsSync(path.join(root, 'themes', path.basename(name), 'theme.json'))) die(`There is no theme called "${name}". See them at https://abdullahbinaqeel.github.io/Terminal-Themes/`)
if (from !== root) {
  const windows = /\.(cs|ps1|ps1xml|dll|terminal)$/
  for (const n of fs.readdirSync(themes)) { const to = path.join(root, 'themes', n); fs.rmSync(to, { recursive: true, force: true }); fs.cpSync(path.join(themes, n), to, { recursive: true, filter: f => !windows.test(f) }) }
  for (const n of ['mac', 'linux', 'screenshots', 'theme.js', 'vscode.js', 'Themes.html']) if (fs.existsSync(path.join(from, n))) { const to = path.join(root, n); fs.rmSync(to, { recursive: true, force: true }); fs.cpSync(path.join(from, n), to, { recursive: true }) }
}
fs.writeFileSync(path.join(root, 'node.txt'), process.execPath + '\n')
for (const [rc, load, copy] of rcs) {
  const old = fs.existsSync(rc) ? fs.readFileSync(rc, 'utf8') : '', own = strip(old)
  if (old && !old.includes(TAG)) fs.writeFileSync(path.join(root, copy), old)      // a copy, just in case
  write(rc, `${own}${own && !own.endsWith('\n') ? '\n' : ''}${own ? '\n' : ''}${TAG}\n[[ -r ${quote(path.join(root, load))} ]] && source ${quote(path.join(root, load))}\n${TAGEND}\n`)
}

const switcher = path.join(root, 'theme.js'); let current = ''; try { current = JSON.parse(fs.readFileSync(path.join(root, 'state.json'), 'utf8')).current } catch {}
if (args.some(a => /^--?no-?claude$/i.test(a))) node(switcher, 'claude', 'off')
if (node(switcher, 'use', name || (current && fs.existsSync(path.join(root, 'themes', current, 'theme.json')) ? current : 'lily'))) process.exit(1)
if (!mac && shell === 'bash') { const v = Number(spawnSync(env.SHELL || 'bash', ['-c', 'echo $BASH_VERSINFO'], { encoding: 'utf8' }).stdout); if (v && v < 5) say(`Your bash is version ${v}. The prompt needs bash 5 or zsh.`) }
if (!mac && !['bash', 'zsh'].includes(shell)) say(`Your shell is ${shell}. The colours work in it, the prompt needs bash or zsh.`)
if (mac && shell !== 'zsh') say('Your shell is ' + env.SHELL + '. The prompt needs zsh, the one macOS starts by default: chsh -s /bin/zsh')
console.log('\n  Open a new tab. Then:\n    theme list         every theme\n    theme gallery      see them all\n    theme use rose     switch\n    theme off          your own look again\n')
