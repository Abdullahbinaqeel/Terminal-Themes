// touge: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from touge.cs and touge.ps1 - change the design there, not here.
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
        a.Add(Pair(x, tile, level, Dim, Text)).Sp(gap); b.R(Hot(x, "BFD9D6"), '\u2501', at).T(x.Low ? Red : "FF5A4E", "\u25D7").R(Off, '\u254C', tile - 1 - at).T(Rail, " \u25CB ");
    }
    a.S.length -= gap; a.N -= gap; b.S.length = b.S.length; Add(a); Add(b);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "EAF6F3", "Soft": "BFD9D6", "Dim": "93B7B6", "Orange": "FFD98A", "Surface": "08212A", "Off": "2B5560", "Red": "FF8A7C", "Rail": "3F6E78", "Fail": "FF8A7C"},
  soft: 'BFD9D6', faint: '93B7B6', markFail: 'FF8A7C', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `the pass is clear tonight`)}`
}
