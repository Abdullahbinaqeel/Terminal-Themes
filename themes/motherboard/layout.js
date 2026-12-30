// motherboard: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from motherboard.cs and motherboard.ps1 - change the design there, not here.
const Mark = "⊙"
// Every reading is a chip; the gold pins under and over it light up with the value. A trace leads to the git branch.
const Chip = "0A1512", Pin = "E0B044";
function Layout(w)
{
    let items = Items(); let level, tile = Fit(items, w - 13, 4, $ => level = $);
    let p = L().Sp(11); let q = L().Sp(11); let b = L().Sp(2).Cap(Pin, "14110D", Clock("HH:mm"), true).Sp(2);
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
  colors: {"Text": "EFFAF2", "Soft": "C5DECF", "Dim": "9AC2AC", "Orange": "F0C04F", "Surface": "072619", "Off": "2E6B52", "Red": "FF9C88", "Rail": "A98436", "Fail": "FF9C88"},
  soft: 'C5DECF', faint: '9AC2AC', markFail: 'FF9C88', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `${who} connected`))}\n  ${Color(Dim, `good ${part}, all pins ok`)}`
}
