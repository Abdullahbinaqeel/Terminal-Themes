// chalkboard-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from chalkboard-black.cs and chalkboard-black.ps1 - change the design there, not here.
const Mark = "λ"
// Readings are written like sums and counted with chalk tally marks, five to a bundle.
const Chalk = [ "F0EFE9", "ECEAE2", "ECEAE2", "ECEBE2", "F3F2ED" ];
function Layout(w)
{
    let items = Items(); let level; Widest = 23; let left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    for (const x of items) if (x.Name(tile, level).length + 3 + x.Text(level).length > tile && level < 2 && items.Max(y => y.Short.length + 3 + y.Text(2).length) <= tile) { level = 2; break; }
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left); let groups = M.Max(1, Div((tile + 1), 5));
    for (const x of items)
    {
        let c = Hot(x, Chalk[i % 5]), v = x.Text(level), m = x.Name(tile, level), eq = m.length + 3 + v.length <= tile ? " = " : " "; let col = 2 + left + i++ * (tile + gap), marks = Cut(x.Share, groups * 5);
        a.To(col).T(Dim, m + eq).T(Hot(x, Text), v); b.To(col);
        for (let g = 0; g < groups; g++, marks -= 5)
        {
            if (g > 0) b.Sp(1);
            if (marks >= 5) { b.S.Append(E + "[9m"); b.T(c, "||||"); b.S.Append(E + "[29m"); } else { b.R(c, '|', M.Max(0, M.Min(4, marks))); b.R(Off, '|', 4 - M.Max(0, M.Min(4, marks))); }
        }
    }
    Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Chalk[2], " \u2208 "), null); Gap(); Add(a); Add(b);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FCFCFA", "Soft": "F5F4EF", "Dim": "BDBCB8", "Orange": "E8E6DC", "Surface": "1A1918", "Off": "3F3E3B", "Red": "FF9A8E", "Rail": "686863", "Fail": "FF9A8E"},
  soft: 'F5F4EF', faint: 'BDBCB8', markFail: 'FF9A8E', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `today's lesson: ship it`)}`
}
