// kapow-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from kapow-black.cs and kapow-black.ps1 - change the design there, not here.
const Mark = "★"
// Speech bubbles for the readings, printed ink that thins out into dots for the bars.
function Layout(w)
{
    let items = Items(); let level, tile = Fit(items, w - 12, 3, $ => level = $), i = 0; let ink = [ "FFD11A", "9E8210" ];
    let a = L().Sp(2).Cap("FFD11A", "000000", Clock("HH:mm"), true).Sp(1); let b = L().Sp(10);
    for (const x of items)
    {
        let n = tile, at = Cut(x.Share, n); let c = Hot(x, ink[i % 2]); if (i++ > 0) { a.Sp(1); b.Sp(3); }
        let v = x.Text(level), m = x.Name(tile, level); a.Cap("1C1703", L().T(Dim, m).Sp(tile - m.length - v.length).B(Hot(x, Text), v));
        b.Sp(i == 1 ? 1 : 0); for (let k = 0; k < n; k++) b.T(c, k < at - 1 ? "\u2588" : k == at - 1 ? "\u2593" : k == at ? "\u2592" : k == at + 1 ? "\u2591" : " ");
    }
    Add(a); Add(b); Gap(); let wide = shown.length + 4 <= w;
    Place(w, a.N, wide ? L().Cap("1C1703", Where(shown, Dim, Text)) : Where(shown, Dim, Text), f => { let g = Git(f, "FFD11A", Soft); return g.N == 0 || !wide ? g : L().Cap("302805", g); }, L().Sp(1), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFF9DF", "Soft": "FFEA98", "Dim": "C7B360", "Orange": "FFD11A", "Surface": "1C1703", "Off": "453807", "Red": "FF7A6A", "Rail": "735E0C", "Fail": "FF7A6A"},
  soft: 'FFEA98', faint: 'C7B360', markFail: 'FF7A6A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}!`))}\n  ${Color(Dim, `meanwhile, in the terminal...`)}`
}
