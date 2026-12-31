// ukiyo: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from ukiyo.cs and ukiyo.ps1 - change the design there, not here.
const Mark = "●"
// The time is a red seal of two rows, like the signature on a print. Brush strokes as bars, with the sun at the tip.
function Layout(w)
{
    let items = Items(); let level, left = 10, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    let a = L().Sp(2).On("B9301A", "FBF3E2", " " + Clock("HH:mm") + " ", true).To(2 + left); let b = L().Sp(2).On("B9301A", "F6D9C8", " " + Clock("dd.MM") + " ").To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile - 1); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        a.Add(Pair(x, tile, level, Dim, Text)); b.R(Hot(x, "2C6590"), '\u2582', at).T(Orange, "\u25CF").R("A9B9BA", '\u2582', tile - 1 - at);
    }
    Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, "1B4F86", Soft), L().T(Rail, "  \u25E0\u25E0  "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "17304F", "Soft": "34496A", "Dim": "4D5E77", "Orange": "B9301A", "Surface": "E2D3B2", "Off": "B5BFBC", "Red": "B9301A", "Rail": "7C9FB3", "Fail": "B9301A"},
  soft: '34496A', faint: '4D5E77', markFail: 'B9301A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `calm sea, steady hands`)}`
}
