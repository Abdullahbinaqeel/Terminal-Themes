// blueprint: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from blueprint.cs and blueprint.ps1 - change the design there, not here.
const Mark = "◇"
// The title block of a drawing. The heavy part of each bottom line is the reading.
function Layout(w)
{
    let items = Items(); let level, tile = Fit(items, w - 14, 3, $ => level = $); let r = Rail;
    let a = L().Sp(2).T(r, "\u250C\u2500\u2500\u2500\u2500\u2500\u2500\u2500"); let b = L().Sp(2).T(r, "\u2502 ").B(Text, Clock("HH:mm")).Sp(1); let c = L().Sp(2).T(r, "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500");
    for (const x of items)
    {
        let at = Cut(x.Share, tile + 2);
        a.T(r, "\u252C").R(r, '\u2500', tile + 2); b.T(r, "\u2502 ").Add(Pair(x, tile, level, Dim, Text)).Sp(1); c.T(r, "\u2534").R(Hot(x, Text), '\u2501', at).R(r, '\u2500', tile + 2 - at);
    }
    Add(a.T(r, "\u2510")); Add(b.T(r, "\u2502")); Add(c.T(r, "\u2518"));
    Place(w, b.N, L().T(Dim, "dwg ").Add(Where(shown, Soft, Text)), f => Git(f, Text, Soft).N == 0 ? L() : L().T(Dim, "rev ").Add(Git(f, "FFE08A", Soft)), L().Sp(3), n => n < 14 ? L().Sp(n) : L().T(Rail, "\u251C").R(Rail, '\u2500', n - 2).T(Rail, "\u2524"));
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "F2F7FF", "Soft": "D3E3F8", "Dim": "AFCAED", "Orange": "FFFFFF", "Surface": "0E2F60", "Off": "4877B4", "Red": "FFD25E", "Rail": "7FA8DC", "Fail": "FFD25E"},
  soft: 'D3E3F8', faint: 'AFCAED', markFail: 'FFD25E', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Drawing board of ${who}`))}\n  ${Color(Dim, `good ${part}, scale 1:1`)}`
}
