// ukiyo-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from ukiyo-black.cs and ukiyo-black.ps1 - change the design there, not here.
const Mark = "●"
// The time is a red seal of two rows, like the signature on a print. Brush strokes as bars, with the sun at the tip.
function Layout(w)
{
    let items = Items(); let level, left = 10, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    let a = L().Sp(2).On("FF6A4A", "000000", " " + Clock("HH:mm") + " ", true).To(2 + left); let b = L().Sp(2).On("FF6A4A", "2A0E06", " " + Clock("dd.MM") + " ").To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile - 1); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        a.Add(Pair(x, tile, level, Dim, Text)); b.R(Hot(x, "CC553B"), '\u2582', at).T(Orange, "\u25CF").R("451D14", '\u2582', tile - 1 - at);
    }
    Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, "FF6A4A", Soft), L().T(Rail, "  \u25E0\u25E0  "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFEAE6", "Soft": "FFBCAE", "Dim": "C78476", "Orange": "FF6A4A", "Surface": "1C0C08", "Off": "451D14", "Red": "FFC04A", "Rail": "733021", "Fail": "FFC04A"},
  soft: 'FFBCAE', faint: 'C78476', markFail: 'FFC04A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `calm sea, steady hands`)}`
}
