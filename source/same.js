// The second half of same.ps1: draws the same cases the Mac way and compares.
const D = require('../mac/draw.js'), fs = require('fs'), at = process.argv[2], want = JSON.parse(fs.readFileSync(at + '/cases.json', 'utf8')); let n = 0, bad = 0
const plain = t => t.replace(/\x1b\[0m|\x1b\[38;2;[\d;]+m\x1b\[39m/g, '')      // codes that colour nothing
for (const file of fs.readdirSync(at).filter(f => f.endsWith('.txt'))) {
  const name = file.slice(0, -4), list = fs.readFileSync(at + '/' + file, 'utf8').split('\0'), design = D.load(name); let i = 0, wrong = 0
  const cases = [...want.cases]; if (design.turns) for (const oldBranch of ['', 'main', 'feature/a-rather-long-name']) for (let turn = 0; turn < 9; turn++) for (const k of [1, 6]) cases.push({ ...want.cases[k], turn, oldBranch })
  for (const c of cases) for (const w of want.widths) {
    const [path, branch, note, venv, right, rightLen, ok] = c.at; D.notes.all[path] = note
    D.test({ now: new Date(2026, 2, 7, 9, 5), sep: '\\', items: c.items.map(x => ({ Label: x[0], Short: x[1], Value: x[2], Unit: x[3], Share: Number(x[4]), Low: x[5] === '1' })) })
    let got; try { got = D.rowsFor(design, { path, dir: path, branch, venv, right, rightLen, ok, admin: false, turn: c.turn, oldBranch: c.oldBranch }, w).join('\x1b[0m\n') } catch (e) { got = 'error ' + e.message }
    const should = list[i++]; n++
    if (should === 'error') { if (!wrong++) console.log(`${name}: Windows itself fails at width ${w}, ${path}, ${c.items.length} readings; Mac: ${got.slice(0, 60)}`) }
    else if (plain(got) !== plain(should)) { if (!wrong++) console.log(`${name}, width ${w}, ${path}${c.turn >= 0 ? ', picture ' + c.turn : ''}\n  Windows ${JSON.stringify(should).slice(0, 700)}\n  Mac     ${JSON.stringify(got).slice(0, 700)}`); bad++ }
  }
}
console.log(`${n} prompts compared, ${bad} different`); process.exit(bad ? 1 : 0)
