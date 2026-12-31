// redline-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from redline-black.cs and redline-black.ps1 - change the design there, not here.
const Mark = "❯"
// A rev counter as wide as the window shows the processor; the last fifth is the red zone. Thin gauges below for the rest.
function Layout(w)
{
    let items = Items(); let n = Div(M.Min(w - 3, 113), 8) * 8 + 1, on = Cut(items[0].Share, n), step = Div((n - 1), 8);
    let t = L().Sp(2); let s = L().Sp(2);
    for (let i = 0; i < n; i++)
    {
        let red = i > n * 0.8, big = i % step == 0; let c = i < on ? (red ? Orange : i > n * 0.62 ? Red : Text) : red ? "802525" : big ? Rail : Off;
        t.T(c, big ? "\u2503" : i < on ? "\u257B" : "\u2577"); if (big) s.To(2 + i).T(red ? Orange : i < on ? Text : Dim, (Div(i, step)).toString());
    }
    Add(t); Add(s); Gap();
    let level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $); let a = L().Sp(2).B(Orange, Clock("HH:mm")).To(2 + left); let b = L().Sp(2 + left);
    for (let i = 0; i < items.length; i++) { let x = items[i]; let at = Cut(x.Share, tile); if (i > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text)); b.R(Hot(x, i == 0 ? Orange : "FF6868"), '\u2594', at).R(Off, '\u2594', tile - at); }
    Add(a); Add(b); Place(w, M.Max(a.N, 2 + n), Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, "  \u2503 "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFE6E6", "Soft": "FFAEAE", "Dim": "C87979", "Orange": "FF4A4A", "Surface": "1C0808", "Off": "451414", "Red": "FFC04A", "Rail": "732121", "Fail": "FFC04A"},
  soft: 'FFAEAE', faint: 'C87979', markFail: 'FFC04A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `${who}, start your engine`))}\n  ${Color(Dim, `good ${part}`)}`
}
