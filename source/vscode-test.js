// Drives a VS Code that was started with --remote-debugging-port=9333 and keeps pictures of its terminal panel.
// node vscode-test.js <folder for pictures> <folder with current.txt> theme[=text to type, ~n is Enter, ~r Enter and look while it runs] ...
const fs = require('fs'), zlib = require('zlib'), path = require('path'), [out, root, ...names] = process.argv.slice(2), wait = t => new Promise(r => setTimeout(r, t)), SLOW = Number(process.env.SLOW) || 7000
fs.mkdirSync(out, { recursive: true }); let bad = 0, grey = 0
function pixels(b) {      // a PNG as rows of colours
  let i = 8, w, h, n, d = []; while (i < b.length) { const l = b.readUInt32BE(i), k = b.toString('latin1', i + 4, i + 8), c = b.subarray(i + 8, i + 8 + l); if (k === 'IHDR') { w = c.readUInt32BE(0); h = c.readUInt32BE(4); n = c[9] === 6 ? 4 : 3 } if (k === 'IDAT') d.push(c); i += l + 12 }
  const r = zlib.inflateSync(Buffer.concat(d)), s = w * n, o = Buffer.alloc(s * h)
  for (let y = 0; y < h; y++) for (let x = 0; x < s; x++) {
    const f = r[y * (s + 1)], a = x < n ? 0 : o[y * s + x - n], u = y ? o[(y - 1) * s + x] : 0, c = x < n || !y ? 0 : o[(y - 1) * s + x - n], p = a + u - c, A = Math.abs(p - a), U = Math.abs(p - u), C = Math.abs(p - c)
    o[y * s + x] = r[y * (s + 1) + 1 + x] + [0, a, u, (a + u) >> 1, A <= U && A <= C ? a : U <= C ? u : c][f]
  }
  const m = {}; for (let k = 0; k < o.length; k += n) { const c = o.toString('hex', k, k + 3); m[c] = (m[c] || 0) + 1 } return { m, all: w * h, at: (x, y) => o.toString('hex', y * s + x * n, y * s + x * n + 3), w, h }
}
;(async () => {
  let t; for (let i = 0; i < 80 && !t; i++) { try { t = (await (await fetch('http://127.0.0.1:9333/json')).json()).find(x => x.type === 'page' && /workbench/.test(x.url)) } catch {} if (!t) await wait(500) }
  if (!t) { console.log('BAD  VS Code did not open'); process.exit(1) }
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let id = 0; const q = {}; ws.onmessage = m => { const o = JSON.parse(m.data); if (q[o.id]) { q[o.id](o.result || o.error); delete q[o.id] } }
  const cmd = (method, params = {}) => new Promise(r => { q[++id] = r; ws.send(JSON.stringify({ id, method, params })) }), ev = async e => (await cmd('Runtime.evaluate', { expression: e, returnByValue: true })).result?.value
  const key = async (k, vk, text) => { await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: k, windowsVirtualKeyCode: vk, text }); await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: k, windowsVirtualKeyCode: vk }) }
  const run = async c => { await key('F1', 112); await wait(700); await cmd('Input.insertText', { text: c }); await wait(900); await key('Enter', 13, '\r') }
  for (let i = 0; i < 60 && !await ev("!!document.querySelector('.monaco-workbench .part.statusbar')"); i++) await wait(500); await wait(2000)
  for (const n of names) {
    const [name, typed = ''] = n.split('='), last = typed.match(/theme use ([\w-]+)|theme (off)/); await run('Terminal: Kill All Terminals'); await wait(600)
    if (name !== 'off') fs.writeFileSync(path.join(root, 'current.txt'), name); await run('Terminal: Create New Terminal'); await wait(1500)
    const small = n => { try { return fs.readFileSync(path.join(root, 'themes', n, 'small.txt'), 'utf8') } catch {} }, near = (a, b) => [0, 2, 4].every(i => Math.abs(parseInt(a.slice(i, i + 2), 16) - parseInt(b.slice(i, i + 2), 16)) < 7)
    const photo = async () => {
      await ev("document.querySelectorAll('.notifications-toasts').forEach(e => e.style.display = 'none')")
      const b = await ev("(() => { const e = document.querySelector('.part.panel'); if (!e) return; const r = e.getBoundingClientRect(); return JSON.stringify({ x: r.x, y: r.y + 36, width: r.width, height: r.height - 36, scale: 1 }) })()")
      return b && Buffer.from((await cmd('Page.captureScreenshot', { format: 'png', clip: JSON.parse(b) })).data, 'base64')
    }
    // the panel has the theme's background, a picture at the top left and one over the right side
    const look = (png, now) => {
      const back = /\]11;#(\w{6})/i.exec(small(now))[1].toLowerCase(), { m, all, at, w, h } = pixels(png); let n = 0, every = 0
      for (let y = 10; y < Math.min(h, 125); y++) for (let x = 45; x < Math.min(w, 170); x++) { every++; if (!near(at(x, y), back)) n++ }
      let right = 0, sum = 0; for (let y = 8; y < h - 30; y += 2) for (let x = Math.round(w * .84); x < w - 30; x += 2) { sum++; if (at(x, y) !== back) right++ }
      for (let y = 0; y < h; y++) for (let x = 0; x < w - 3; x++) if (at(x, y) === 'ffffff' && at(x + 1, y) === '000000' && at(x + 2, y) === 'ffffff' && at(x + 3, y) === '000000') grey++      // VS Code's sign for a lost picture
      return [Object.entries(m).filter(([c]) => near(c, back)).reduce((s, x) => s + x[1], 0) / all, n / every, right / sum]
    }
    const until = async (now, picture) => { let png, a = [0, 0]; for (let i = 0; i < 25; i++) { png = await photo(); if (png && small(now)) { a = look(png, now); if (a[0] > .35 && (!picture || a[1] > .1 && a[2] > .1)) { await wait(1500); png = await photo(); return [png, look(png, now), true] } } await wait(1000) } return [png, a, false] }
    let [png, a, good] = name === 'off' ? [await wait(SLOW), 0, true] : await until(name, true)
    grey = 0; for (const c of typed.replace(/~n/g, '\n').replace(/~r/g, '\r')) if (c < ' ') { await key('Enter', 13, '\r'); await wait(c === '\r' ? 1500 : 2500) } else await cmd('Input.insertText', { text: c })
    if (last && last[1]) { const r = await until(last[1], false); png = r[0]; good = good && r[2]; a = r[1] } else if (typed || !png) { png = await photo(); if (typed && small(name)) { a = look(png, name); good = good && (a[2] > .1 || typed.endsWith('~r')) && (!typed.endsWith('clear~n') || a[1] > .1) } }
    if (png && small(name)) { grey = 0; look(png, name); if (grey > 100) { good = false; console.log('     a lost picture') } }
    if (!good || !png) bad++; if (png) fs.writeFileSync(path.join(out, name + (last ? '-then' : '') + '.png'), png)
    console.log(`${good && png ? 'ok  ' : 'BAD '} ${n}` + (a ? `: background ${Math.round(a[0] * 100)}%, picture ${Math.round(a[1] * 100)}%, right side ${Math.round(a[2] * 100)}%` : ''))
  }
  console.log(`VS Code: ${bad} problems`); process.exit(bad ? 1 : 0)
})()
