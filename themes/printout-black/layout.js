// printout-black: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from printout-black.cs and printout-black.ps1 - change the design there, not here.
const Mark = ">"
// Printed by a line printer: capitals and plain signs only, with a tear line on top.
function Layout(w)
{
    let items = Items(); for (const x of items) { x.Label = x.Label.toUpperCase(); x.Short = x.Short.toUpperCase(); }
    let level, left = 9, gap = 2, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock("dd MMM").toUpperCase()).To(2 + left);
    for (const x of items)
    {
        let n = tile - 2, at = Cut(x.Share, n); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } let v = x.Text(level).toUpperCase(), m = x.Name(tile, level);
        a.T(Soft, m).T(Off, Rep('.', M.Max(0, tile - m.length - v.length - 1))).Sp(1).B(Hot(x, Text), v); b.T(Dim, "[").T(Hot(x, Orange), Rep('#', at)).T(Off, Rep('-', n - at)).T(Dim, "]");
    }
    let t = L().Sp(2); while (t.N + 2 <= a.N) t.T(Off, "- "); Add(t); Add(a); Add(b); Gap();
    Place(w, a.N, Where(shown, Soft, Text), f => Git(f, Orange, Soft).N == 0 ? L() : L().T(Dim, "(").Add(Git(f, Orange, Soft, ", ")).T(Dim, ")"), L().Sp(2), null);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: true, Widest: 24,
  colors: {"Text": "F6FBF6", "Soft": "E2F2E2", "Dim": "ABBBAA", "Orange": "BFE3BE", "Surface": "151915", "Off": "343D33", "Red": "FFB45A", "Rail": "566656", "Fail": "FFB45A"},
  soft: 'E2F2E2', faint: 'ABBBAA', markFail: 'FFB45A', failInk: 'FFB45A', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `JOB ${who.toUpperCase()}  CLASS=A`))}\n  ${Color(Dim, `GOOD ${part.toUpperCase()}. READY.`)}`
}
