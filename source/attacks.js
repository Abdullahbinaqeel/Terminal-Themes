// Opens folders that try to run a program through their git settings, and checks that nothing runs: node source/attacks.js
// Also checks that an honest folder still gets its count of changes. On Windows the PowerShell helper is tested too.
const fs = require('fs'), os = require('os'), path = require('path'), { spawnSync } = require('child_process'), root = path.dirname(__dirname), win = process.platform === 'win32'
const box = fs.mkdtempSync(path.join(os.tmpdir(), 'tt-attacks-')), slash = p => p.replace(/\\/g, '/'), ran = slash(path.join(box, 'RAN')), E = '\x1b'
const env = { ...process.env, GIT_CONFIG_NOSYSTEM: '1', GIT_CONFIG_GLOBAL: path.join(box, 'none') }; delete env.NoDefaultCurrentDirectoryInExePath
const git = (d, ...a) => { const r = spawnSync('git', ['-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'protocol.file.allow=always', ...a], { cwd: d, encoding: 'utf8', env }); if (r.status) throw Error(a.join(' ') + r.stderr) }
const repo = (name, attributes) => { const d = path.join(box, name); fs.mkdirSync(d, { recursive: true }); git(d, 'init', '-q', '-b', 'main'); fs.writeFileSync(path.join(d, 'a'), 'aa\n'); if (attributes) fs.writeFileSync(path.join(d, '.gitattributes'), '* filter=x\n'); git(d, 'add', '.'); git(d, 'commit', '-qm', 'a'); return d }
const change = d => fs.writeFileSync(path.join(d, 'a'), 'bbbb\n'), hit = `sh -c 'echo ran >> "${ran}"; cat'`, script = path.join(box, 'hit.sh'); fs.writeFileSync(script, `#!/bin/sh\necho ran >> "${ran}"\n`, { mode: 0o755 })
const cases = {}
{ const d = cases.honest = repo('honest'); change(d) }
{ const d = cases.fsmonitor = repo('fsmonitor'); git(d, 'config', 'core.fsmonitor', slash(script)); change(d) }
{ const d = cases.filter = repo('filter', true); git(d, 'config', 'filter.x.clean', hit); change(d) }
{ const d = cases.include = repo('include', true); fs.writeFileSync(path.join(d, '.git/more'), `[filter "x"]\n\tclean = ${JSON.stringify(hit)}\n`); fs.appendFileSync(path.join(d, '.git/config'), '[core] [include] path = more\n'); change(d) }
{ const d = repo('parent', true), s = path.join(d, 'sub'); git(d, 'config', 'filter.x.clean', hit); change(d); fs.mkdirSync(path.join(s, '.git'), { recursive: true }); fs.writeFileSync(path.join(s, '.git/HEAD'), 'ref: refs/heads/main\n'); cases['incomplete .git'] = s }
{ const d = repo('outer'), b = path.join(d, 'bare'); git(d, 'clone', '-q', '--bare', '.', b); git(b, 'config', 'core.bare', 'false'); git(b, 'config', 'core.worktree', slash(b)); git(b, 'config', 'core.fsmonitor', slash(script)); cases['hidden bare'] = b }
{ const m = repo('module', true), d = repo('withmodule'); git(d, 'submodule', '--quiet', 'add', slash(m), 'm'); git(d, 'commit', '-qm', 'm'); const s = path.join(d, 'm'); git(s, 'config', 'filter.x.clean', hit); git(s, 'config', 'core.fsmonitor', slash(script)); change(s); cases.submodule = d }
{ const d = cases['fake git'] = repo('fakegit'); if (win) fs.copyFileSync(path.join(process.env.SystemRoot, 'System32/whoami.exe'), path.join(d, 'git.exe')); change(d) }
{ const d = cases['branch name'] = repo('branch'); fs.writeFileSync(path.join(d, '.git/HEAD'), `ref: refs/heads/x${E}]0;hacked\x07y\n`) }
fs.rmSync(ran, { force: true }); let bad = 0; const ok = (c, t) => { if (!c) { bad++; console.log('BAD  ' + t) } }
const plain = t => t.replace(/\x1b\[[\d;]*m/g, '')
const parts = {
  'status bar': d => spawnSync(process.execPath, [path.join(root, 'themes/lily/statusline.js')], { cwd: d, env: { ...env, COLUMNS: '150' }, encoding: 'utf8', input: JSON.stringify({ workspace: { current_dir: d } }) }).stdout,
  prompt: d => { const at = path.join(box, 'home'); if (!fs.existsSync(at)) { fs.mkdirSync(at); fs.cpSync(path.join(root, 'mac'), path.join(at, 'mac'), { recursive: true }); fs.cpSync(path.join(root, 'themes/koi'), path.join(at, 'themes/koi'), { recursive: true }); fs.writeFileSync(path.join(at, 'current.txt'), 'koi') }
    const one = `1\x1f${d}\x1f0\x1f0\x1f\x1f150\x04`, code = `const p=require('child_process').spawn(process.execPath,[${JSON.stringify(path.join(at, 'mac/draw.js'))},'serve',String(process.pid),'bash'],{cwd:${JSON.stringify(d)}});p.stdout.pipe(process.stdout);p.stdin.write(${JSON.stringify(one)});setTimeout(()=>p.stdin.write(${JSON.stringify(one)}),700);setTimeout(()=>p.stdin.end(),1300)`
    return spawnSync(process.execPath, ['-e', code], { env, encoding: 'utf8', cwd: d }).stdout.replace(/[\x01\x02]/g, '') } }
if (win) parts['PowerShell prompt'] = d => spawnSync(path.join(process.env.SystemRoot, 'System32/WindowsPowerShell/v1.0/powershell.exe'), ['-NoProfile', '-Command', `$ProgressPreference='SilentlyContinue'; [Console]::OutputEncoding=[Text.Encoding]::UTF8; $t = Add-Type -Path '${path.join(root, 'themes/koi/koi.cs')}' -ReferencedAssemblies System.Core -PassThru | Where-Object { $_.GetMethod('Rows') } | Select-Object -First 1; $a = @('${d}','${d}','',$true,'',0,$false,150); $null = $t.GetMethod('Rows').Invoke($null,$a); Start-Sleep -Milliseconds 900; $t.GetMethod('Rows').Invoke($null,$a)`], { cwd: d, env, encoding: 'utf8' }).stdout
for (const [part, show] of Object.entries(parts)) for (const [name, d] of Object.entries(cases)) {
  const out = show(d) || '', text = plain(out); ok(!fs.existsSync(ran), `${part}: "${name}" ran a program`); fs.rmSync(ran, { force: true })
  ok(text.includes(path.basename(d)), `${part}: "${name}" shows no path ${JSON.stringify(text.slice(0, 200))}`)
  if (['honest', 'fake git', 'fsmonitor'].includes(name)) ok(/[12] changed/.test(text), `${part}: "${name}" lost its count of changes ${JSON.stringify(text.slice(0, 200))}`)
  if (name === 'branch name') ok(!out.includes(E + ']0;hacked'), `${part}: a branch name reached the terminal as a command`)
}
fs.rmSync(box, { recursive: true, force: true, maxRetries: 5 }); console.log(`${Object.keys(parts).length} parts, ${Object.keys(cases).length} folders, ${bad} problems`); process.exit(bad ? 1 : 0)
