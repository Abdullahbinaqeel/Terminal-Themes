// motherboard-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from motherboard-black.cs and motherboard-black.ps1 - change the design there, not here.
const Mark = "⊙"
// Every reading is a chip; the gold pins under and over it light up with the value. A trace leads to the git branch.
const Chip = "19100A", Pin = "E0935C";
function Layout(w)
{
    let items = Items(); let level, tile = Fit(items, w - 13, 4, $ => level = $);
    let p = L().Sp(11); let q = L().Sp(11); let b = L().Sp(2).Cap(Pin, "000000", Clock("HH:mm"), true).Sp(2);
    for (const x of items)
    {
        let n = tile + 2, at = Cut(x.Share, n); let on = Hot(x, Pin); let v = x.Text(level), m = x.Name(tile, level);
        for (let k = 0; k < n; k++) { p.T(k < at ? on : Off, "\u257B"); q.T(k < at ? on : Off, "\u2579"); } p.Sp(2); q.Sp(2);
        b.On(Chip, Dim, " " + m + Rep(' ', tile - m.length - v.length)).On(Chip, Hot(x, Text), v + " ").Sp(2);
    }
    p.S.length -= 2; p.N -= 2; q.S.length -= 2; q.N -= 2; b.S.length -= 2; b.N -= 2; Add(p); Add(b); Add(q);
    Place(w, b.N, L().T(Pin, "\u25CB\u2500 ").Add(Where(shown, Dim, Text)), f => Git(f, Orange, Soft), L().T(Rail, " \u2500\u2500\u2500 "), n => L().R(Rail, '\u2500', n - 1).T(Pin, "\u25CB"));
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FBF0E8", "Soft": "F1CEB6", "Dim": "BA977E", "Orange": "E0935C", "Surface": "19100A", "Off": "3C2819", "Red": "FF7A7A", "Rail": "654229", "Fail": "FF7A7A"},
  soft: 'F1CEB6', faint: 'BA977E', markFail: 'FF7A7A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `${who} connected`))}\n  ${Color(Dim, `good ${part}, all pins ok`)}`
}
