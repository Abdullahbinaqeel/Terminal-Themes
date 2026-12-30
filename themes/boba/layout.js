// boba: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from boba.cs and boba.ps1 - change the design there, not here.
const Mark = "●"
// Every reading is a drink in its own flavour; the pearls inside show how full it is. Labels sit under the cups.
const Tea = [ "DDB58C", "BFD19C", "D3BEE0", "F2BFB0", "EBCB85" ];
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 2, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0; let wide = shown.length + 4 <= w;
    Place(w, 0, wide ? L().Cap(Surface, Where(shown, Dim, Text)) : Where(shown, Dim, Text), f => { let g = Git(f, Orange, Soft); return g.N == 0 || !wide ? g : L().Cap("EACFAE", g); }, L().Sp(1), null); Gap();
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
    for (const x of items)
    {
        let n = tile - 2, at = Cut(x.Share, n); let t = x.Low ? "EFA08C" : Tea[i % 5]; if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        let p = L(); for (let k = 0; k < n; k++) p.T(k < at ? "4A2A1C" : "FBF3E6", k < at ? "\u25CF" : "\u00B7"); a.Cap(t, p); b.Add(Pair(x, tile, level, Dim, Text));
    }
    Add(a); Add(b);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "43261A", "Soft": "64432F", "Dim": "76533C", "Orange": "97480F", "Surface": "FBF3E6", "Off": "D3B794", "Red": "B0302A", "Rail": "C9A67E", "Fail": "B0302A"},
  soft: '64432F', faint: '76533C', markFail: 'B0302A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `one large, extra pearls`)}`
}
