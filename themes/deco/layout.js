// deco: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from deco.cs and deco.ps1 - change the design there, not here.
const Mark = "▲"
// Columns of a facade: lit ones up to the value. The path is set into a double line like a name over a door.
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0, end = 2 + left + items.length * (tile + gap) - gap; let p = Where(shown, Dim, Text);
    if (p.N + 8 <= w) p = L().T(Rail, "\u2550\u2550 ").Add(p); Place(w, end, p, f => Git(f, Orange, Soft), L().T(Rail, " \u2550\u2550 "), n => L().R(Rail, '\u2550', n)); Gap();
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
        b.R(Hot(x, Orange), '\u2551', at).R(Rail, '\u2502', tile - at);
    }
    Add(a); Add(b);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FCF7EB", "Soft": "F5E6C0", "Dim": "BDAF88", "Orange": "E8C872", "Surface": "1A160D", "Off": "3F361F", "Red": "FF8A7A", "Rail": "685A33", "Fail": "FF8A7A"},
  soft: 'F5E6C0', faint: 'BDAF88', markFail: 'FF8A7A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `the city is yours`)}`
}
