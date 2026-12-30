// pocket-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from pocket-black.cs and pocket-black.ps1 - change the design there, not here.
const Mark = "►"
// A game's status box: time and date in the top edge, life bars inside, the current place in the bottom edge.
function Layout(w)
{
    let items = Items(); let level = 0, inner = M.Min(w - 2, 120) - 4, bar; let r = Rail;
    let need = (l, k) => { let m = 0; for (let s = 0; s < items.length; s += k) m = M.Max(m, items.Skip(s).Take(k).Sum(x => x.Width(l) + 1) + 2 * (M.Min(k, items.length - s) - 1)); return m; };
    let per = items.length; for (; ; ) { bar = 0; for (level = 0; level < 3; level++) { bar = Div((inner - need(level, per)), per); if (bar >= 4) break; } if (bar >= 4 || per <= 2) break; per = per > 3 ? 3 : 2; }
    level = M.Min(level, 2); bar = M.Max(2, M.Min(12, bar));
    let now = Clock("HH:mm"), date = Clock("ddd d MMM");
    Add(L().Sp(2).T(r, "\u2554\u2550 ").B(Text, now).Sp(1).R(r, '\u2550', inner - now.length - date.length - 4).Sp(1).T(Soft, date).T(r, " \u2550\u2557"));
    for (let s = 0; s < items.length; s += per)
    {
        let o = L().Sp(2).T(r, "\u2551 "); let k = 0;
        for (const x of items.Skip(s).Take(per)) { let at = Cut(x.Share, bar); if (k++ > 0) o.Sp(2); o.T(Soft, level == 0 ? x.Label : x.Short).Sp(1).R(Hot(x, Text), '\u25A0', at).R("31390E", '\u25A1', bar - at).Sp(1).B(Hot(x, Text), x.Text(level)); }
        Add(o.To(4 + inner).T(r, " \u2551"));
    }
    let p = Where(shown, Soft, Text), g = Git(false, Text, Soft), last = L().Sp(2).T(r, "\u255A\u2550 "); let tail = rightLen > 0 ? rightLen + 2 : 0;
    if (p.N + (g.N > 0 ? g.N + 4 : 0) + tail > inner - 1)
    {
        if (g.N + tail + 1 > inner) g = Git(true, Text, Soft);
        if (g.N + tail == 0) last.R(r, '\u2550', inner - 1); else { last.Add(g).Sp(g.N > 0 ? 1 : 0).R(r, '\u2550', inner - (g.N > 0 ? 2 : 1) - g.N - tail); if (tail > 0) last.Sp(1).Raw(right, rightLen).Sp(1); }
        Add(last.To(4 + inner).T(r, "\u2550\u255D")); Add(L().Sp(2).Add(p)); return;
    }
    last.Add(p); if (g.N > 0) last.T(r, " \u2550\u2550 ").Add(g); last.Sp(1).R(r, '\u2550', 3 + inner - last.N - tail); if (tail > 0) last.Sp(1).Raw(right, rightLen).Sp(1);
    Add(last.R(r, '\u2550', 5 + inner - last.N).T(r, "\u255D"));
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "F5F9E3", "Soft": "DEEBA4", "Dim": "A7B46C", "Orange": "B6D334", "Surface": "141706", "Off": "31390E", "Red": "FF8A6A", "Rail": "525F17", "Fail": "FF8A6A"},
  soft: 'DEEBA4', faint: 'A7B46C', markFail: 'FF8A6A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `PLAYER 1: ${who}`))}\n  ${Color(Dim, `good ${part}, press start`)}`
}
