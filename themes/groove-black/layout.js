// groove-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from groove-black.cs and groove-black.ps1 - change the design there, not here.
const Mark = "◉"
// Volume ramps that rise to the right in the colours of the stripes, and one long stripe under everything.
const Stripe = [ "BC662D", "E47C37", "FF934C", "FFA76D", "CF7032" ];
function Layout(w)
{
    let items = Items(); let level, left = w < 84 ? 7 : 11, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Stripe[4], "  \u25CF "), null); Gap();
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock(w < 84 ? "d MMM" : "ddd d MMM")).To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        for (let k = 0; k < tile; k++) a.T(k < at ? (x.Low ? Red : Stripe[Div(k * 5, tile)]) : Off, String.fromCharCode(0x2581 + Div(k * 7, M.Max(1, tile - 1)))); b.Add(Pair(x, tile, level, Dim, Text));
    }
    Add(a); Add(b); let s = L().Sp(2); let n = b.N - 2; for (let k = 0; k < 5; k++) s.R(Stripe[k], '\u2501', Div(n * (k + 1), 5) - Div(n * k, 5)); Add(s);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFEFE4", "Soft": "FFCAA8", "Dim": "C79370", "Orange": "FF8A3D", "Surface": "1C0F07", "Off": "452510", "Red": "FF7A8A", "Rail": "733E1B", "Fail": "FF7A8A"},
  soft: 'FFCAA8', faint: 'C79370', markFail: 'FF7A8A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `side A is playing`)}`
}
