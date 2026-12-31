// mochi: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from mochi.cs and mochi.ps1 - change the design there, not here.
const Mark = "♥"
// A small cat keeps an eye on the computer: relaxed, busy, or upset after a failed command. Hearts as bars.
const Sweet = [ "F0628F", "E58A2E", "3FA383", "7E7FD8", "D06BC0" ];
function Layout(w)
{
    let items = Items(); let level, left = 10, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0; let busy = items[0].Share > 0.6;
    let a = L().Sp(2).B(state == Fail ? Red : Orange, state == Fail ? "(=;.;=)" : busy ? "(=o.o=)" : "(=^.^=)").To(2 + left); let b = L().Sp(3).B(Text, Clock("HH:mm")).To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile); let c = Hot(x, Sweet[i % 5]); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        a.Add(Pair(x, tile, level, Dim, Text)); b.R(c, '\u2665', at).R(Off, '\u2665', tile - at);
    }
    Add(a); Add(b); Gap(); let wide = shown.length + 4 <= w;
    Place(w, a.N, wide ? L().Cap(Surface, Where(shown, Dim, Text)) : Where(shown, Dim, Text), f => { let g = Git(f, Orange, Soft); return g.N == 0 || !wide ? g : L().Cap("FFD0DE", g); }, L().Sp(1), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "5A2438", "Soft": "763F54", "Dim": "894D63", "Orange": "C12A62", "Surface": "FFF6F9", "Off": "F7B7CB", "Red": "B3261E", "Rail": "F2A0BA", "Fail": "B3261E"},
  soft: '763F54', faint: '894D63', markFail: 'B3261E', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `hi ${who} (=^.^=)`))}\n  ${Color(Dim, `have a soft ${part}`)}`
}
