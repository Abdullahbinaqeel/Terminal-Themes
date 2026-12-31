// VS Code shows pictures in its terminal once "terminal.integrated.enableImages" is on. This turns it on in the settings of
// VS Code and the editors made from it, and "theme off" takes it out again. The rest of the file, comments too, stays as it is.
const fs = require('fs'), path = require('path'), os = require('os'), KEY = 'terminal.integrated.enableImages', EDITORS = ['Code', 'Code - Insiders', 'VSCodium', 'Cursor', 'Windsurf']
const env = process.env, home = env.HOME || os.homedir(), system = env.TERMINAL_THEMES_OS || process.platform
const base = env.TERMINAL_THEMES_EDITORS || (env.TERMINAL_THEMES_WT ? '' : system === 'win32' ? env.APPDATA || path.join(os.homedir(), 'AppData/Roaming') : system === 'darwin' ? path.join(home, 'Library/Application Support') : env.XDG_CONFIG_HOME || path.join(home, '.config'))
// Comments as spaces, so every place in the text stays the same
const bare = t => t.replace(/"(?:\\.|[^"\\])*"|\/\/[^\r\n]*|\/\*[\s\S]*?\*\//g, m => m[0] === '"' ? m : m.replace(/[^\r\n]/g, ' '))
const setting = t => /"terminal\.integrated\.enableImages"\s*:\s*(true|false)/.exec(bare(t))
function write(f, t) { if (fs.existsSync(f)) f = fs.realpathSync(f); fs.writeFileSync(f + '.new', t); fs.renameSync(f + '.new', f) }

function on(root, state) {
  let shown = false; if (!base) return
  for (const e of EDITORS) try {
    const dir = path.join(base, e, 'User'), f = path.join(dir, 'settings.json'); if (!fs.existsSync(dir)) continue
    const there = fs.existsSync(f), t = there ? fs.readFileSync(f, 'utf8') : '', now = setting(t); if (now) { shown = shown || now[1] === 'true'; continue }      // your own choice stays
    const b = bare(t).replace(/^\ufeff/, ' '), at = b.search(/\S/); if (at >= 0 && b[at] !== '{') continue
    const line = `    "${KEY}": true`, eol = t.includes('\r\n') ? '\r\n' : '\n'
    if (at < 0) write(f, t + `{${eol}${line}${eol}}${eol}`)
    else { const rest = b.slice(at + 1), empty = /^\s*\}/.test(rest); write(f, t.slice(0, at + 1) + eol + line + (empty ? '' : ',') + (empty && !/^\s*[\r\n]/.test(rest) ? eol : '') + t.slice(at + 1)) }
    state.editors = { ...state.editors, [f]: there }; shown = true
  } catch {}      // an editor whose settings cannot be written keeps its plain greeting
  const mark = path.join(root, 'vscode.txt'); if (shown) fs.writeFileSync(mark, 'on\n'); else fs.rmSync(mark, { force: true })
}
function off(root, state) {
  for (const [f, there] of Object.entries(state.editors || {})) try {
    const t = fs.readFileSync(f, 'utf8'), m = setting(t); if (!m || m[1] !== 'true') continue
    const start = t.slice(0, m.index).search(/\r?\n[ \t]*$/), left = t.slice(0, start < 0 ? m.index : start) + t.slice(m.index + m[0].length).replace(/^\s*,/, '')
    if (!there && /^\s*\{\s*\}\s*$/.test(left)) fs.rmSync(f); else write(f, left)
  } catch {}
  delete state.editors; fs.rmSync(path.join(root, 'vscode.txt'), { force: true })
}
module.exports = { on, off }
