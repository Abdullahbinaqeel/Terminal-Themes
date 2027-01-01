// cassette-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from cassette-black.cs and cassette-black.ps1 - change the design there, not here.
const Mark = "▸"
// A tape deck: a level meter for every reading and a tape with the git branch on its label. Another branch slides in as a new tape. Files that are not committed yet turn on REC.
const Shell = "663057", Reel = "FBC7EC", Paper = "F8A3E0", Pen = "000000", Rec = "FFC04A", Low1 = "7A3968", Mid1 = "B7569C", High1 = "F8A3E0";
// The new tape pushes the old one out.
function Slid(t)
{
    let n = M.Max(t.length, 10); t = t.padEnd(n); if (turn < 0) return t;
    return (oldBranch.padEnd(n).substring(0, n) + "  " + t).substr(Div((n + 2) * turn, 8), n);
}
function Tape(brief, w)
{
    if (branch == "" || brief && M.Max(branch.length, 10) + venv.length + rightLen + 22 > w) return Git(brief, Orange, Soft); let note; if (brief || hideNote || !notes.TryGetValue(dir, $ => note = $)) note = "";
    let o = L().T(Shell, "\uE0B6").On(Shell, Reel, "\u25C9 ").On(Paper, Pen, " " + Slid(branch) + " ", true).On(Shell, Reel, " \u25C9").T(Shell, "\uE0B4");
    if (note != "") { if (note.indexOf("changed") > 0) o.Sp(2).T(Rec, "\u25CF ").B(Rec, "REC"); o.Sp(2).T(Soft, note); }
    if (venv != "") o.Sp(2).T(Soft, venv); if (admin) o.Sp(2).T(Orange, "admin"); return o;
}
function Layout(w)
{
    let items = Items(); let level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
    for (const x of items)
    {
        let at = Cut(x.Share, tile), p = Div(tile * 6, 10), q = Div(tile * 85, 100); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
        b.R(Hot(x, Low1), '\u258C', M.Min(at, p)).R(Hot(x, Mid1), '\u258C', M.Min(at, q) - p).R(Hot(x, High1), '\u258C', at - q).R(Off, '\u258C', tile - at);
    }
    Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Tape(f, w), L().Sp(2), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24, turns: true,
  colors: {"Text": "FDEBF8", "Soft": "FAC0EA", "Dim": "C288B2", "Orange": "F472D0", "Surface": "1B0D17", "Off": "421F38", "Red": "FFC04A", "Rail": "6E335E", "Fail": "FFC04A"},
  soft: 'FAC0EA', faint: 'C288B2', markFail: 'FFC04A', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Side A, ${who}`))}\n  ${Color(Dim, `good ${part}, press play`)}`
}
