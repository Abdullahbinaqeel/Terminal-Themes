// moth: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from moth.cs and moth.ps1 - change the design there, not here.
const Mark = "◑"
// Moons as bars: full ones for what is used, the half moon is where it stands now.
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
    for (const x of items)
    {
        let n = Div((tile + 1), 2), h = Cut(x.Share, n * 2), at = 2 + left + i++ * (tile + gap); a.To(at).Add(Pair(x, tile, level, Dim, Text)); b.To(at);
        for (let k = 0; k < n; k++) { if (k > 0) b.Sp(1); let full = h >= 2 * k + 2, half = h == 2 * k + 1; b.T(full || half ? Hot(x, Orange) : Off, full ? "\u25CF" : half ? "\u25D0" : "\u25CB"); }
    }
    Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, "  \u2022  "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "F7FDF2", "Soft": "E4F8D4", "Dim": "ADC19D", "Orange": "C4F0A0", "Surface": "161A12", "Off": "35412B", "Red": "FFB45A", "Rail": "586C48", "Fail": "FFB45A"},
  soft: 'E4F8D4', faint: 'ADC19D', markFail: 'FFB45A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `follow the light`)}`
}
