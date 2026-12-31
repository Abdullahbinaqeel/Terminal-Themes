// sunflower: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from sunflower.cs and sunflower.ps1 - change the design there, not here.
const Mark = "✿"
function Meter(share, width, hex)
{
    let at = M.Round(M.Max(0, M.Min(1, share)) * (width - 1));
    return Color(hex == Red ? Red : Stalk, Rep('\u2501', at)) + Color(hex, Bloom.toString()) + Color(Off, Rep('\u2500', width - 1 - at));
}
function Info(w)
{
    let items = Items(); let now = DateTime.Now; let left = 10, gap = 3, tile = 0; let full = true;
    for (let step = 0; ; step++)
    {
        left = step == 0 ? 10 : 6; full = step < 2; gap = step < 3 ? 3 : 2;
        tile = M.Min(Widest, Div((w - 2 - left), items.length) - gap);
        if (tile >= items.Max(x => x.Width(full)) || items.length == 1) break;
        if (step >= 3) items.RemoveAt(items.length - 1);
    }
    let a = new SB("  " + E + "[1m" + Color(Text, now.ToString("HH:mm").padEnd(left)) + E + "[22m");
    let b = new SB("  " + Color(Dim, now.ToString(left == 10 ? "ddd d MMM" : "d MMM").padEnd(left)));
    for (const x of items)
    {
        let space = Rep(' ', gap), name = x.Name(tile, full), text = x.Text(full);
        a.Append(space + Color(Dim, name) + Rep(' ', M.Max(1, tile - name.length - text.length)) + Color(x.Low ? Red : Text, text));
        b.Append(space + Meter(x.Share, M.Max(1, tile), x.Low ? Red : Orange));
    }
    infoLen = 2 + left + items.length * (gap + tile);
    return [ a.toString(), b.toString() ];
}
// State dot and full path, git, venv; time taken and "failed" on the right
function Bar(w)
{
    let note; if (!notes.TryGetValue(dir, $ => note = $)) note = "";
    let len = 4 + (shown != "" ? shown.length + 4 : 4); let link = Color(Rail, "\u2500"); let o = new SB("  " + Color(Rail, "\u256D\u2500"));
    let dot = Color(state, "\u2740"); o.Append(Capsule(shown != "" ? dot + " " + PathText(shown) : dot + " ", Surface));
    let v = venv != "" ? venv.length + 3 : 0;
    if (branch != "" && len + branch.length + 3 + v + rightLen + 1 <= w)
    {
        if (note != "" && len + branch.length + 3 + note.length + 2 + v + rightLen + 1 > w) note = "";
        o.Append(link + Capsule(Color(Orange, branch) + (note != "" ? Color(Soft, "  " + note) : ""), Surface));
        len += branch.length + 3 + (note != "" ? note.length + 2 : 0);
    }
    if (v > 0 && len + v + rightLen + 1 <= w) { o.Append(link + Capsule(Color(Soft, venv), Surface)); len += v; }
    if (admin && len + 8 + rightLen + 1 <= w) { o.Append(link + Capsule(Color(Orange, "admin"), Surface)); len += 8; }
    // The line runs on to where the bars end, then breaks up; time taken and "failed" sit at its end
    let end = infoLen >= len + rightLen + 1 ? infoLen : w, run = end - len - rightLen; const tail = "\u2500 \u273F";
    if (run > 0) o.Append(Color(Rail, rightLen > 0 || run < 16 ? Rep('\u2500', run) : Rep('\u2500', run - tail.length) + tail));
    o.Append(right); barLen = M.Max(end, len + rightLen);
    return o.toString();
}
let infoLen, barLen
function Layout(w)
{
    const path = shown, need = 4 + path.length + 4 + (branch ? branch.length + 3 : 0) + (venv ? venv.length + 3 : 0) + rightLen + 1, info = Info(w);
    Add(info[0]); Add(info[1]); Add('');
    if (need > w) { Add('  ' + PathText(path)); globalThis.shown = ''; }
    Add(Bar(w));
}
module.exports = {
  Layout, mark: Mark, pre: "╰─ ", square: false, Widest: 26,
  colors: {"Text": "FFFFFF", "Soft": "CDBF9C", "Dim": "B8AB8A", "Orange": "FFB81C", "Surface": "211A0B", "Off": "4A3D1E", "Red": "FF5A5F", "Stalk": "B07D12", "Rail": "6E5316", "Fail": "E5484D", "Bloom": "✿"},
  soft: 'CDBF9C', faint: '948768', markFail: 'E5484D', failInk: 'FFFFFF', failBack: 'B3363B',
  hello: (part, who) => `  ${Capsule(Bold(Color('000000', who)), Orange)}  ${Color(Soft, 'Good ' + part)}`
}
