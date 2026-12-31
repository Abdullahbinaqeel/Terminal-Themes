// blueprint-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from blueprint-black.cs and blueprint-black.ps1 - change the design there, not here.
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
    Place(w, b.N, L().T(Dim, "dwg ").Add(Where(shown, Soft, Text)), f => Git(f, Text, Soft).N == 0 ? L() : L().T(Dim, "rev ").Add(Git(f, "A1C6FF", Soft)), L().Sp(3), n => n < 14 ? L().Sp(n) : L().T(Rail, "\u251C").R(Rail, '\u2500', n - 2).T(Rail, "\u2524"));
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "EBF3FF", "Soft": "BED8FF", "Dim": "87A0C7", "Orange": "6FA8FF", "Surface": "0C121C", "Off": "1E2D45", "Red": "FFB45A", "Rail": "324C73", "Fail": "FFB45A"},
  soft: 'BED8FF', faint: '87A0C7', markFail: 'FFB45A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Drawing board of ${who}`))}\n  ${Color(Dim, `good ${part}, scale 1:1`)}`
}
