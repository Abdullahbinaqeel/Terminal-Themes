// jasmine: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from jasmine.cs and jasmine.ps1 - change the design there, not here.
const Mark = "❀"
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
// Row 1: one garland across the window, its beads the values. Row 2: what each part means. Row 3: path, no boxes.
function Layout(w)
{
    let items = Items(); let level, gap = 3, left = 8, tile = Fit(items, w - 2 - left - 2, gap, $ => level = $); let now = DateTime.Now;
    let a = new SB("  " + Color(Rail, Rep('\u2500', left - 1) + "\u2500")); let b = new SB("  " + Bold(Color(Text, now.ToString("HH:mm"))) + Sp(left - 5));
    for (let i = 0; i < items.length; i++)
    {
        let x = items[i]; let at = M.Round(M.Max(0, M.Min(1, x.Share)) * (tile - 1)); let hex = x.Low ? Red : Orange;
        if (i > 0) { a.Append(Color(Rail, Rep('\u2500', gap))); b.Append(Sp(gap)); }
        a.Append(Color(x.Low ? Red : Stalk, Rep('\u2022', at)) + Color(hex, "\u2740") + Color(Off, Rep('\u00B7', tile - 1 - at)));
        let name = x.Name(tile, level), value = x.Text(level);
        b.Append(Color(Dim, name) + Sp(tile - name.length - value.length) + Color(x.Low ? Red : Text, value));
    }
    let end = 2 + left + items.length * (tile + gap) - gap; Add(a + Color(Rail, "\u2500\u2500"), end + 2); Add(b.toString(), end); Add("", 0);

    let g; let extra = Extra(false, $ => g = $), date = now.ToString("ddd d MMM"), join = Color(Rail, " \u2500\u2500 "); let p = shown.length, tail = rightLen > 0 ? rightLen + 1 : 0;
    let path = PathText(shown); if (g > 0) { extra = join + extra; g += 4; }
    if (2 + p + g + tail > w) { Add("  " + path, 2 + p); path = ""; p = 0; if (g + tail == 0) return; }
    if (2 + p + g + tail > w) { extra = join + Extra(true, $ => g = $); g += 4; }
    let len = 2 + p + g; end = M.Max(end, len + tail);
    let last = right; let l = rightLen; if (len + 2 + date.length + tail <= end) { last = Color(Dim, date) + (l > 0 ? " " + right : ""); l += date.length + (rightLen > 0 ? 1 : 0); }
    Add("  " + path + extra + (l > 0 ? Sp(end - len - l) + last : ""), l > 0 ? end : len);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFFFFF", "Soft": "DAD5C7", "Dim": "B8B3A5", "Orange": "FFF6DC", "Surface": "1B1A16", "Off": "3D3A32", "Red": "FF5A5F", "Stalk": "A8A28E", "Rail": "625E52", "Fail": "E5484D", "BranchInk": "FFF6DC"},
  soft: 'DAD5C7', faint: '928E81', markFail: 'E5484D', failInk: 'FFFFFF', failBack: 'B3363B',
  hello: (part, who) => `  ${[0, 1, 2].map(() => Color(Orange, Mark)).join(Color(Rail, '───'))}  ${Color(Soft, `Good ${part}, `)}${Bold(Color(Orange, who))}`
}
