// truckart: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from truckart.cs and truckart.ps1 - change the design there, not here.
const Mark = "❖"
// A painted border on top with the time in it, rows of coloured diamonds as bars.
const Paint = [ "FFC81F", "FF6FA8", "3FD0B0", "FF8A2B", "7DB6FF" ];
function Border(n, from) { let o = L(); for (let i = 0; i < n; i++) o.T(Paint[(i + from) % 5], (i + from) % 2 == 0 ? "\u25C6" : "\u2022"); return o; }
function Layout(w)
{
    let items = Items(); let level, gap = 3, tile = Fit(items, w - 2, gap, $ => level = $), end = 2 + items.length * (tile + gap) - gap, i = 0;
    let now = Clock("HH:mm"), date = Clock("ddd d MMM"); let mid = now.length + date.length + 4, side = M.Max(1, Div((end - 2 - mid), 2));
    Add(L().Sp(2).Add(Border(side, 0)).Sp(1).B(Orange, now).Sp(2).T(Soft, date).Sp(1).Add(Border(M.Max(1, end - 2 - mid - side), 1)));
    let a = L().Sp(2); let b = L().Sp(2);
    for (const x of items)
    {
        let at = Cut(x.Share, tile); if (i > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
        for (let k = 0; k < tile; k++) b.T(k < at ? (x.Low ? Red : Paint[(k + i * 2) % 5]) : Off, k < at ? "\u25C6" : "\u25C7"); i++;
    }
    Add(a); Add(b); Gap(); Place(w, end, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Paint[1], " \u2756 "), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFF3DC", "Soft": "F2D6B6", "Dim": "DDAF98", "Orange": "FFC81F", "Surface": "330816", "Off": "7A2F42", "Red": "FF9B6A", "Rail": "A0475A", "Fail": "FF9B6A"},
  soft: 'F2D6B6', faint: 'DDAF98', markFail: 'FF9B6A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `horn please, ok`)}`
}
