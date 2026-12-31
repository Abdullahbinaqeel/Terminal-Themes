// rose: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from rose.cs and rose.ps1 - change the design there, not here.
const Mark = "❥"
function Extra(brief, give)
{
    let len;
    let note; if (brief || hideNote || !notes.TryGetValue(dir, $ => note = $)) note = "";
    let o = []; len = 0;
    if (branch != "") { o.Add(Color(ink, branch)); len += branch.length; if (note != "") { o.Add(Color(Soft, note)); len += note.length; } }
    if (venv != "") { o.Add(Color(Soft, venv)); len += venv.length; }
    if (admin) { o.Add(Color(Orange, "admin")); len += 5; }
    len += 2 * M.Max(0, o.length - 1); give(len); return o.join("  ");
}
// A rounded pill that fills from the left with the value
function Fill(name, value, inner, share, low)
{
    let text = name + Sp(inner - name.length - value.length) + value, full = low ? LowFill : Stalk;
    let on = M.Round(M.Max(0, M.Min(1, share)) * (inner + 2)); if (on == 0 && share > 0) on = 1;
    let cut = M.Max(0, M.Min(inner, on - 1)), at = inner - value.length;
    let o = new SB(E + "[38;2;" + Rgb(on > 0 ? full : Track) + "m\uE0B6");
    for (let i = 0; i < inner; i++)
    {
        if (i == 0 || i == cut) o.Append(E + "[48;2;" + Rgb(i < cut ? full : Track) + "m");
        if (i == 0) o.Append(E + "[38;2;" + Rgb(Soft) + "m"); if (i == at) o.Append(E + "[1m" + E + "[38;2;" + Rgb(Text) + "m");
        o.Append(text[i]);
    }
    return o + E + "[22;49m" + E + "[38;2;" + Rgb(on >= inner + 2 ? full : Track) + "m\uE0B4" + E + "[39m";
}
let ink;
// One small cell that fills from the bottom with the value
function Level(share, low)
{
    let n = M.Max(1, M.Min(8, M.Ceiling(share * 8)));
    return E + "[48;2;" + Rgb(Track) + "m" + Color(low ? Red : "B5385C", String.fromCharCode(0x2580 + n)) + E + "[49m";
}
// Small windows: no pills, just one light line of readings and plain path and git
function LayoutLight(w)
{
    let items = Items(); let now = DateTime.Now; let level = 1, gap = 3;
    for (; ; )
    {
        let size = (l, s) => 7 + items.Sum(x => s + 2 + x.Width(l));
        if (size(level, gap) <= w) break;
        if (gap == 3) gap = 2; else if (level == 1) { level = 2; gap = 3; } else if (items.length > 1) items.RemoveAt(items.length - 1); else break;
    }
    let o = new SB("  " + Bold(Color(Orange, now.ToString("HH:mm")))); let end = 7;
    for (const x of items) { let v = x.Text(level); o.Append(Sp(gap) + Level(x.Share, x.Low) + " " + Color(Dim, x.Short) + " " + Color(x.Low ? Red : Text, v)); end += gap + 2 + x.Width(level); }
    Add(o.toString(), end); Add("", 0);
    let g; let extra = Extra(false, $ => g = $), date = now.ToString("ddd d MMM"), path = PathText(shown); let p = shown.length, tail = rightLen > 0 ? rightLen + 2 : 0; if (g > 0) { extra = "  " + extra; g += 2; }
    if (2 + p + g + tail > w) { Add("  " + path, 2 + p); path = ""; p = 0; if (g + tail == 0) return; if (g > 0) { extra = extra.substring(2); g -= 2; } }
    if (2 + p + g + tail > w) extra = Extra(true, $ => g = $);
    let len = 2 + p + g; end = M.Max(end, len + tail);
    let last = right; let c = rightLen; if (len + 2 + date.length + tail <= end) { last = Color(Dim, date) + (c > 0 ? " " + right : ""); c += date.length + (rightLen > 0 ? 1 : 0); }
    Add("  " + path + extra + (c > 0 ? Sp(end - len - c) + last : ""), c > 0 ? end : len);
}
// Row 1: time, then one filling pill per reading. Row 2: path and git as pills, date at the end.
function Layout(w)
{
    if (w < 90) { ink = Orange; LayoutLight(w); return; }
    ink = BranchInk; let items = Items(); let level, inner = Fit(items, w - 12, 3, $ => level = $); let now = DateTime.Now;
    let o = new SB("  " + Capsule(Bold(Color("000000", now.ToString("HH:mm"))), Orange));
    for (const x of items) o.Append(" " + Fill(x.Name(inner, level), x.Text(level), inner, x.Share, x.Low));
    let end = 9 + items.length * (inner + 3); Add(o.toString(), end); Add("", 0);

    let g; let extra = Extra(false, $ => g = $), date = now.ToString("ddd d MMM"); let p = shown.length + 2, tail = rightLen > 0 ? rightLen + 1 : 0;
    let git = g > 0 ? " " + Capsule(extra, Stem) : ""; if (g > 0) g += 3;
    let pill = Capsule(PathText(shown), Surface);
    if (2 + p + g + tail > w) { Add("  " + PathText(shown), 2 + shown.length); pill = ""; p = 0; if (g > 0) { git = git.substring(1); g--; } if (g + tail == 0) return; }
    if (2 + p + g + tail > w) { extra = Extra(true, $ => g = $); git = (p > 0 ? " " : "") + Capsule(extra, Stem); g += p > 0 ? 3 : 2; }
    let len = 2 + p + g; end = M.Max(end, len + tail);
    let last = right; let l = rightLen; if (len + 2 + date.length + tail <= end) { last = Color(Dim, date) + (l > 0 ? " " + right : ""); l += date.length + (rightLen > 0 ? 1 : 0); }
    Add("  " + pill + git + (l > 0 ? Sp(end - len - l) + last : ""), l > 0 ? end : len);
}
module.exports = {
  Layout, mark: Mark, pre: "", square: false, Widest: 24,
  colors: {"Text": "FFFFFF", "Soft": "E0BDC6", "Dim": "CDA0AC", "Orange": "FF4D7D", "Surface": "220C13", "Off": "4A1F2C", "Red": "FFB238", "Stalk": "8C2A4A", "Rail": "7A2E45", "Track": "2E0F1A", "Stem": "5E1C33", "LowFill": "8A4A00", "Fail": "FFB238", "BranchInk": "FFFFFF"},
  soft: 'E0BDC6', faint: 'A07884', markFail: 'FFB238', failInk: 'FFFFFF', failBack: 'A85400',
  hello: (part, who) => `  ${Capsule(Bold(Color('000000', `${Mark} Good ${part}, ${who}`)), Orange)}`
}
