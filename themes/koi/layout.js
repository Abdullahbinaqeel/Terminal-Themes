// koi: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from koi.cs and koi.ps1 - change the design there, not here.
const Mark = "◗"
// Fish scales as bars. The path floats on top, the readings swim below it.
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " ~ "), null); Gap();
    let a = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left); let b = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        for (let k = 0; k < tile; k++) a.T(k < at ? Hot(x, k % 2 == 0 ? "7FE0C0" : "54947F") : Off, "\u25E0"); b.Add(Pair(x, tile, level, Dim, Text));
    }
    Add(a); Add(b);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "EDFBF6", "Soft": "C5F1E3", "Dim": "8EBAAB", "Orange": "7FE0C0", "Surface": "0E1915", "Off": "223C34", "Red": "FFB45A", "Rail": "396556", "Fail": "FFB45A"},
  soft: 'C5F1E3', faint: '8EBAAB', markFail: 'FFB45A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `still water, clear mind`)}`
}
