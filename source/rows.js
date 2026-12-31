// How many rows each theme's prompt takes, for small.py: {"koi": 6, ...}
const d = require('../mac/draw.js'), out = {}, item = (Label, Share, Value, Unit = '') => ({ Label, Short: Label, Value, Unit, Share: Share / 100, Low: false })
d.test({ now: new Date(2026, 11, 31, 18, 45), sep: '\\', items: [item('cpu', 40, '40%'), item('memory', 60, '5.1 GB', ' free'), item('C:', 70, '13 GB', ' free'), item('D:', 90, '5 GB', ' free'), item('battery', 100, '100%')] })
for (const n of require('fs').readdirSync(__dirname + '/../themes')) out[n] = d.promptFor(d.load(n), { cwd: 'D:\\work\\project', ok: true, ms: 0, venv: '', columns: 112 }).split('\n').length
console.log(JSON.stringify(out))
