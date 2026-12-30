// tourbillon: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from tourbillon.cs and tourbillon.ps1 - change the design there, not here.
const Mark = "◎"
// Every reading is a scale with fine marks and a hand that stands on the value.
function Layout(w)
{
    let items = Items(); let level, tile = Fit(items, w - 12, 3, $ => level = $), i = 0;
    let a = L().Sp(2).Cap(Orange, "000000", Clock("HH:mm"), true).To(12); let b = L().Sp(3).T(Dim, Clock("d MMM")).To(12);
    for (const x of items)
    {
        let at = M.Min(tile - 1, Cut(x.Share, tile)); if (i++ > 0) { a.Sp(3); b.Sp(3); } a.Add(Pair(x, tile, level, Dim, Text));
        for (let k = 0; k < tile; k++) b.T(k == at ? Hot(x, "F1D2C6") : k < at ? Hot(x, "99776A") : Rail, k == at ? "\u25C6" : k % 3 == 0 ? "\u253C" : "\u2500");
    }
    Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2500\u253C\u2500 "), n => { let o = L(); for (let k = 0; k < n; k++) o.T(Off, k % 3 == 0 ? "\u253C" : "\u2500"); return o; });
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FCF4F2", "Soft": "F5DDD4", "Dim": "BDA69D", "Orange": "E8B4A0", "Surface": "1A1412", "Off": "3F312B", "Red": "FF8A7A", "Rail": "685148", "Fail": "FF8A7A"},
  soft: 'F5DDD4', faint: 'BDA69D', markFail: 'FF8A7A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `wound and running`)}`
}
