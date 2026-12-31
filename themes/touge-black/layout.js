// touge-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from touge-black.cs and touge-black.ps1 - change the design there, not here.
const Mark = "»"
// One mountain road with a stop for every reading. The car is where the reading is, the rest of the road is still ahead.
function Layout(w)
{
    let items = Items(); let level, left = 9, gap = 3, tile = Fit(items, w - 5 - left, gap, $ => level = $);
    Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2576\u2574 "), null); Gap();
    let a = L().Sp(2).B(Orange, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Orange, "\u25C9").R(Rail, '\u2501', left - 2).Sp(1);
    for (const x of items)
    {
        let at = Cut(x.Share, tile - 1);
        a.Add(Pair(x, tile, level, Dim, Text)).Sp(gap); b.R(Hot(x, "B0C7E1"), '\u2501', at).T(x.Low ? Red : "7F98B3", "\u25D7").R(Off, '\u254C', tile - 1 - at).T(Rail, " \u25CB ");
    }
    a.S.length -= gap; a.N -= gap; b.S.length = b.S.length; Add(a); Add(b);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "F1F5FA", "Soft": "D2DFED", "Dim": "9AA8B6", "Orange": "9AB8D8", "Surface": "111418", "Off": "2A323A", "Red": "FFB45A", "Rail": "455361", "Fail": "FFB45A"},
  soft: 'D2DFED', faint: '9AA8B6', markFail: 'FFB45A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `the pass is clear tonight`)}`
}
