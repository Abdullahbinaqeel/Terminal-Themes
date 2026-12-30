// boba-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from boba-black.cs and boba-black.ps1 - change the design there, not here.
const Mark = "●"
// Every reading is a drink in its own flavour; the pearls inside show how full it is. Labels sit under the cups.
const Tea = [ "5D4531", "423223", "503B2A", "392B1E", "58422E" ];
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 2, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0; let wide = shown.length + 4 <= w;
    Place(w, 0, wide ? L().Cap(Surface, Where(shown, Dim, Text)) : Where(shown, Dim, Text), f => { let g = Git(f, Orange, Soft); return g.N == 0 || !wide ? g : L().Cap("2A1F16", g); }, L().Sp(1), null); Gap();
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
    for (const x of items)
    {
        let n = tile - 2, at = Cut(x.Share, n); let t = x.Low ? "5E2A1E" : Tea[i % 5]; if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        let p = L(); for (let k = 0; k < n; k++) p.T(k < at ? "E9C4A5" : "896648", k < at ? "\u25CF" : "\u00B7"); a.Cap(t, p); b.Add(Pair(x, tile, level, Dim, Text));
    }
    Add(a); Add(b);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FAF2EC", "Soft": "F0D6C0", "Dim": "B89F89", "Orange": "DDA574", "Surface": "18120D", "Off": "3C2D1F", "Red": "FF8A7A", "Rail": "634A34", "Fail": "FF8A7A"},
  soft: 'F0D6C0', faint: 'B89F89', markFail: 'FF8A7A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `one large, extra pearls`)}`
}
