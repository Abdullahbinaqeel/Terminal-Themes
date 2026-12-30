// jaali: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from jaali.cs and jaali.ps1 - change the design there, not here.
const Mark = "◈"
// Carved lattice: a row of stones for every reading between two fine rails, path and branch on the sill below.
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0, end = 2 + left + items.length * (tile + gap) - gap;
    let a = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left); let b = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
        for (let k = 0; k < tile; k++) b.T(k < at ? Hot(x, k % 2 == 0 ? "2FCB7E" : "82E0B2") : Off, k % 2 == 0 ? "\u25C8" : "\u25CA");
    }
    Add(a); Add(b); Add(L().Sp(2).R(Rail, '\u2550', end - 2)); Place(w, end, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, "  \u25CA  "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "E2F8ED", "Soft": "A1E8C5", "Dim": "6AB08D", "Orange": "2FCB7E", "Surface": "05160E", "Off": "0D3722", "Red": "FFB45A", "Rail": "155B39", "Fail": "FFB45A"},
  soft: 'A1E8C5', faint: '6AB08D', markFail: 'FFB45A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Salam, ${who}`))}\n  ${Color(Dim, `good ${part}`)}`
}
