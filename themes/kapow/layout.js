// kapow: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from kapow.cs and kapow.ps1 - change the design there, not here.
const Mark = "★"
// Speech bubbles for the readings, printed ink that thins out into dots for the bars.
function Layout(w)
{
    let items = Items(); let level, tile = Fit(items, w - 12, 3, $ => level = $), i = 0; let ink = [ "0046C7", "D9002A" ];
    let a = L().Sp(2).Cap("D9002A", "FFFFFF", Clock("HH:mm"), true).Sp(1); let b = L().Sp(10);
    for (const x of items)
    {
        let n = tile, at = Cut(x.Share, n); let c = Hot(x, ink[i % 2]); if (i++ > 0) { a.Sp(1); b.Sp(3); }
        let v = x.Text(level), m = x.Name(tile, level); a.Cap("FFFFFF", L().T(Dim, m).Sp(tile - m.length - v.length).B(Hot(x, Text), v));
        b.Sp(i == 1 ? 1 : 0); for (let k = 0; k < n; k++) b.T(c, k < at - 1 ? "\u2588" : k == at - 1 ? "\u2593" : k == at ? "\u2592" : k == at + 1 ? "\u2591" : " ");
    }
    Add(a); Add(b); Gap(); let wide = shown.length + 4 <= w;
    Place(w, a.N, wide ? L().Cap("141414", Where(shown, "E6D27A", "FFD11A")) : Where(shown, Dim, Text), f => { let g = Git(f, wide ? "FFFFFF" : "0046C7", wide ? "CFE0FF" : Soft); return g.N == 0 || !wide ? g : L().Cap("0046C7", g); }, L().Sp(1), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "141414", "Soft": "3A3208", "Dim": "564A06", "Orange": "B80022", "Surface": "FFFFFF", "Off": "E0A800", "Red": "B80022", "Rail": "141414", "Fail": "B80022"},
  soft: '3A3208', faint: '564A06', markFail: 'B80022', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}!`))}\n  ${Color(Dim, `meanwhile, in the terminal...`)}`
}
