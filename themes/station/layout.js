// station: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from station.cs and station.ps1 - change the design there, not here.
const Mark = "→"
// A departure board: clock and git branch on flaps, which turn over when the branch changes. Below them the stops of a line for every reading, the filled ones are behind the train.
const Board = "33444C", Flap = "50656E", Ink = "F7F8F2", Amber = "F9CB78", Quiet = "C3D0D1", Passed = "7FD9C4", Ahead = "71868D", Alert = "FFB3A0";
// One flap after the other runs through a few letters until the new name stands there.
function Turned(t)
{
    if (turn < 0) return t; const all = "abcdefghijklmnopqrstuvwxyz0123456789-_/"; let o = "";
    for (let i = 0; i < t.length; i++) o += turn == 0 ? (i < oldBranch.length ? oldBranch[i] : ' ') : turn >= 3 + Div(i * 6, t.length) ? t[i] : all[(i * 7 + turn * 11) % all.length];
    return o;
}
function Flaps(t, ink, air) { let o = L(); for (let i = 0; i < t.length; i++) { if (air && i > 0) o.On(Board, Ink, " "); o.On(Flap, ink, t.substr(i, 1), true); } return o; }
function Wide(o, inner) { Add(L().Sp(2).On(Board, Ink, "  ").Add(o).On(Board, Ink, Sp(inner - o.N + 2))); }
function Layout(w)
{
    let items = Items(); let level, gap = 3, tile = Fit(items, w - 6, gap, $ => level = $), inner = M.Max(items.length * (tile + gap) - gap, M.Min(w - 6, 50)), first = 0;
    let note, name = branch != "" ? branch : Clock("ddd d MMM"); if (hideNote || !notes.TryGetValue(dir, $ => note = $)) note = "";
    let air = 7 + M.Max(name.length, 12) * 2 - 1 <= inner; let cells = air ? M.Max(name.length, 12) : name.length, room = inner - 7;
    name = Turned(name.padEnd(cells)); let o = Flaps(Clock("HH:mm"), Amber, false).On(Board, Ink, "  ");
    for (; name.length - first > room; first += room) { Wide(o.Add(Flaps(name.substr(first, room), Ink, false)), inner); o = L().On(Board, Ink, Sp(7)); }
    o.Add(Flaps(name.substring(first), Ink, air));
    let more = []; if (note != "") more.Add(note); if (venv != "") more.Add(venv); if (admin) more.Add("admin"); if (branch != "") more.Add(Clock("ddd d MMM"));
    for (let k = 0; k < more.length; k++)
    {
        let t = more[k]; let last = k == more.length - 1 && branch != ""; if (t.length > inner) t = t.substring(0, inner);
        if (o.N + 3 + t.length > inner) { Wide(o, inner); o = L(); } else o.On(Board, Ink, "   ");
        if (last) o.On(Board, Ink, Sp(inner - o.N - t.length)); o.On(Board, last ? Quiet : k == 0 && note != "" ? Amber : Ink, t);
    }
    Wide(o, inner); let a = L(); let b = L();
    for (const x of items)
    {
        let v = x.Text(level), m = x.Name(tile, level), c = x.Low ? Alert : Passed; let at = Cut(x.Share, tile); if (a.N > 0) { a.On(Board, Ink, Sp(gap)); b.On(Board, Ink, Sp(gap)); }
        a.On(Board, Quiet, m).On(Board, Ink, Sp(tile - m.length - v.length)).On(Board, x.Low ? Alert : Ink, v);
        let y = "", n = ""; for (let k = 0; k < tile; k++) if (k < at) y += k % 3 == 0 ? "\u25CF" : "\u2501"; else n += k % 3 == 0 ? "\u25CB" : "\u2500"; b.On(Board, c, y).On(Board, Ahead, n);
    }
    Wide(a, inner); Wide(b, inner); Add(L()); Place(w, inner + 6, Where(shown, Dim, Text), f => L(), L(), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24, turns: true, solid: true,
  colors: {"Text": "1D3138", "Soft": "3A525A", "Dim": "4B626A", "Orange": "0B6E60", "Surface": "C6D9D6", "Off": "A9C0BF", "Red": "A8321F", "Rail": "7C979B", "Fail": "A8321F"},
  soft: '3A525A', faint: '4B626A', markFail: 'A8321F', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `the next train leaves from this terminal`)}`
}
