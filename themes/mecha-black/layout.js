// mecha-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from mecha-black.cs and mecha-black.ps1 - change the design there, not here.
const Mark = "▸"
// Cockpit read-outs in two lines, slanted cells as bars, orange dividers.
function Layout(w)
{
    let items = Items(); let cols = Div((items.length + 1), 2), left = 9, level = 0, cell; if (w >= 150) cols = items.length; else if (w < 56) cols = w < 40 ? 1 : 2;
    cell = M.Min(38, Div((w - 2 - left - 2 - 3 * (cols - 1)), cols)); let name, val, bar;
    for (; ; level++) { name = items.Max(x => (level == 0 ? x.Label : x.Short).length); val = items.Max(x => x.Text(level).length); bar = cell - name - val - 2; if (bar >= 5 || level == 2) break; }
    if (bar < 2) bar = 2;
    for (let s = 0, r = 0; s < items.length; s += cols, r++)
    {
        let o = L().Sp(2); if (r == 0) o.B(Text, Clock("HH:mm")); else o.T(Dim, Clock("d MMM")); o.To(2 + left).T(Rail, "\u2503 "); let k = 0;
        for (const x of items.Skip(s).Take(cols))
        {
            let at = Cut(x.Share, bar), from = o.N; if (k++ > 0) { o.T(Rail, " \u2503 "); from += 3; } let v = x.Text(level);
            o.T(Dim, level == 0 ? x.Label : x.Short).To(from + name + 1).R(Hot(x, Orange), '\u25B0', at).R(Off, '\u25B1', bar - at).To(from + name + 1 + bar + 1 + val - v.length).T(Hot(x, Text), v);
        }
        Add(o);
    }
    Gap(); Place(w, lens[0], Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2503 "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "EFECFF", "Soft": "CBC2FF", "Dim": "938BC7", "Orange": "8B78FF", "Surface": "0F0D1C", "Off": "262045", "Red": "FFB45A", "Rail": "3F3673", "Fail": "FFB45A"},
  soft: 'CBC2FF', faint: '938BC7', markFail: 'FFB45A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Pilot ${who}, link ready`))}\n  ${Color(Dim, `good ${part}`)}`
}
