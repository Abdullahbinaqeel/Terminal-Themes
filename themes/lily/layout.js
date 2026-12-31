// lily: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from lily.cs and lily.ps1 - change the design there, not here.
const Mark = "✾"
function Extra(brief, give)
{
    let len;
    let note; if (brief || hideNote || !notes.TryGetValue(dir, $ => note = $)) note = "";
    let o = []; len = 0;
    if (branch != "") { o.Add(Color(BranchInk, branch)); len += branch.length; if (note != "") { o.Add(Color(Soft, note)); len += note.length; } }
    if (venv != "") { o.Add(Color(Soft, venv)); len += venv.length; }
    if (admin) { o.Add(Color(Orange, "admin")); len += 5; }
    len += 2 * M.Max(0, o.length - 1); give(len); return o.join("  ");
}
// Row 1: path on the left, git on the right, calm ripples between. Below: readings, each over its own water line.
function Layout(w)
{
    let items = Items(); let level, left = w < 84 ? 6 : 10, gap = 3, tile = Fit(items, w - 2 - left - gap, gap, $ => level = $); let now = DateTime.Now;
    let end = 2 + left + items.length * (tile + gap);
    let g; let extra = Extra(false, $ => g = $); if (g > 0) { extra = Capsule(extra, Surface); g += 2; }
    let path = PathText(shown); let p = shown.length, tail = rightLen > 0 ? rightLen + 1 : 0;
    if (2 + p + 1 + g + tail > w) { Add("  " + path, 2 + p); path = ""; p = 0; }
    if (2 + p + 1 + g + tail > w) { extra = Capsule(Extra(true, $ => g = $), Surface); g += 2; }
    if (p + g + tail > 0)
    {
        let e = M.Max(end, 2 + p + 1 + g + tail), run = e - 2 - p - g - tail - (p > 0 ? 1 : 0) - (g + tail > 0 ? 1 : 0); let water = new SB();
        for (let i = 0; i < run; i++) water.Append(i % 9 < 1 + (Div(i * 7, M.Max(1, run))) ? '\u2500' : ' ');   // dashes grow towards the shore
        Add("  " + path + (p > 0 ? " " : "") + (run > 0 ? Color(Rail, water.toString()) + (g + tail > 0 ? " " : "") : "") + extra + (tail > 0 ? (g > 0 ? " " : "") + right : ""), e);
    }
    Add("", 0);
    let a = new SB("  " + Bold(Color(Text, now.ToString("HH:mm").padEnd(left)))); let b = new SB("  " + Color(Dim, now.ToString(left == 10 ? "ddd d MMM" : "d MMM").padEnd(left)));
    for (const x of items)
    {
        let at = M.Round(M.Max(0, M.Min(1, x.Share)) * (tile - 1)); let name = x.Name(tile, level), value = x.Text(level);
        a.Append(Sp(gap) + Color(Dim, name) + Sp(tile - name.length - value.length) + Color(x.Low ? Red : Text, value));
        b.Append(Sp(gap) + Color(x.Low ? Red : Stalk, Rep('\u2248', at)) + Color(x.Low ? Red : Orange, "\u273E") + Color(Off, Rep('\u2500', tile - 1 - at)));
    }
    Add(a.toString(), end); Add(b.toString(), end);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFFFFF", "Soft": "D0C7E6", "Dim": "B0A5CB", "Orange": "BCA0FF", "Surface": "181326", "Off": "352C52", "Red": "FF5A5F", "Stalk": "7C62C4", "Rail": "5A4B88", "Fail": "E5484D", "BranchInk": "BCA0FF"},
  soft: 'D0C7E6', faint: '8B80A6', markFail: 'E5484D', failInk: 'FFFFFF', failBack: 'B3363B',
  hello: (part, who) => `  ${Color(Soft, `Good ${part}, `)}${Bold(Color(Orange, who))}\n  ${Color(Rail, '≈'.repeat(part.length + who.length + 7))}`
}
