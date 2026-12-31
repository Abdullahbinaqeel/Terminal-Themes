// Every Claude Code status bar on this system: it must show disk and memory. Used by the Mac and Linux tests: node source/bars.js
const fs = require('fs'), os = require('os'), path = require('path'), { spawn } = require('child_process'), root = path.dirname(__dirname)
const words = [process.platform === 'win32' ? 'C:' : 'disk', 'memory', 'context', 'opus'], list = fs.readdirSync(path.join(root, 'themes')), all = list.length; let bad = 0
const input = JSON.stringify({ workspace: { current_dir: os.homedir() }, model: { display_name: 'Opus' }, context_window: { used_percentage: 40 } })
const next = () => new Promise(done => {
  const name = list.shift(); if (!name) return done()
  const p = spawn(process.execPath, [path.join(root, 'themes', name, 'statusline.js')], { env: { ...process.env, COLUMNS: '120' } }); let out = ''
  p.stdout.on('data', t => { out += t }); p.stderr.on('data', t => { out += t }); p.stdin.end(input)
  p.on('close', () => { const plain = out.replace(/\x1b\[[\d;]*m/g, '').toLowerCase(), miss = words.filter(w => !plain.includes(w.toLowerCase())); if (miss.length) { bad++; console.log(`BAD  ${name} has no ${miss.join(', ')}`) } done(next()) })
})
Promise.all(Array.from({ length: 4 }, next)).then(() => { console.log(`${all} status bars, ${bad} problems`); process.exit(bad ? 1 : 0) })
