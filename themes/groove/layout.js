// groove: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from groove.cs and groove.ps1 - change the design there, not here.
const Mark = "◉"
// Volume ramps that rise to the right in the colours of the stripes, and one long stripe under everything.
const Stripe = [ "D9482B", "F08A24", "F4BF3A", "E8D3A4", "3FA796" ];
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
  colors: {"Text": "FBE9CB", "Soft": "E0C49F", "Dim": "BD9C7F", "Orange": "F59A2A", "Surface": "1E0E0A", "Off": "5C3A2C", "Red": "FF8F70", "Rail": "7A4A36", "Fail": "FF8F70"},
  soft: 'E0C49F', faint: 'BD9C7F', markFail: 'FF8F70', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `side A is playing`)}`
}
