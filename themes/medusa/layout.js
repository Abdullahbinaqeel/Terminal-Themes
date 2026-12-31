// medusa: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from medusa.cs and medusa.ps1 - change the design there, not here.
const Mark = "≈"
// Waves as bars: moving water up to the value, a flat sea after it.
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0; const wave = "\u2860\u2814\u280A\u2811\u2822\u2884";
    let a = L().Sp(2).B(Orange, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
        for (let k = 0; k < tile; k++) b.T(k < at ? Hot(x, "DEA6FF") : Rail, k < at ? wave[k % 6].toString() : "\u2824");
    }
    Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2822\u2884\u2860\u2814 "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "F7EAFF", "Soft": "E6BCFF", "Dim": "AF85C7", "Orange": "C86BFF", "Surface": "160C1C", "Off": "361D45", "Red": "FFB45A", "Rail": "5A3073", "Fail": "FFB45A"},
  soft: 'E6BCFF', faint: 'AF85C7', markFail: 'FFB45A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `drifting, all calm`)}`
}
