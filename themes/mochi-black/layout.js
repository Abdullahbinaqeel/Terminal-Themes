// mochi-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from mochi-black.cs and mochi-black.ps1 - change the design there, not here.
const Mark = "♥"
// A small cat keeps an eye on the computer: relaxed, busy, or upset after a failed command. Hearts as bars.
const Sweet = [ "DA87A0", "E28CA6", "CB7E95", "D2829A", "DB87A0" ];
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
    Place(w, a.N, wide ? L().Cap(Surface, Where(shown, Dim, Text)) : Where(shown, Dim, Text), f => { let g = Git(f, Orange, Soft); return g.N == 0 || !wide ? g : L().Cap("301E24", g); }, L().Sp(1), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFF1F5", "Soft": "FFD3E0", "Dim": "C79CA9", "Orange": "FF9EBB", "Surface": "1C1115", "Off": "452B32", "Red": "FFC04A", "Rail": "734754", "Fail": "FFC04A"},
  soft: 'FFD3E0', faint: 'C79CA9', markFail: 'FFC04A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `hi ${who} (=^.^=)`))}\n  ${Color(Dim, `have a soft ${part}`)}`
}
