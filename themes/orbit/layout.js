// orbit: how the prompt is drawn on the Mac, with the tools from mac/draw.js.
// Built by source/mac.py from orbit.cs and orbit.ps1 - change the design there, not here.
const Mark = "›"
// Every reading is a planet travelling along its own path; path and input sit in a rounded frame.
const Planets = [ "FF8A3D", "D9553A", "F2C879", "6FC3D8", "B9A2EA", "9CC98A" ];
function Layout(w)
{
    let items = Items(); let level, left = w < 84 ? 7 : 11, gap = 3, tile = Fit(items, w - 2 - left, gap, $ => level = $), i = 0;
    let a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); let b = L().Sp(2).T(Dim, Clock(w < 84 ? "d MMM" : "ddd d MMM")).To(2 + left);
    for (const x of items)
    {
        let c = Hot(x, Planets[i % Planets.length]); let at = Cut(x.Share, tile - 1); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
        a.Add(Pair(x, tile, level, Dim, Text)); b.R(c, '\u2500', at).T(c, "\u25CF").R(Off, '\u00B7', tile - 1 - at);
    }
    Add(a); Add(b); Gap(); let end = M.Max(a.N, b.N);
    let path = L().T(Rail, "\u256D\u2500 ").Add(Where(shown, Dim, Text)), join = L().T(Rail, " \u2500 "); let tail = rightLen > 0 ? rightLen + 1 : 0; let g = Git(false, Orange, Soft);
    if (2 + path.N + 3 + g.N + tail + 3 > w) { if (2 + shown.length > w) Add(L().Sp(2).Add(Where(shown, Dim, Text))); else Add(L().Sp(2).Add(path)); if (g.N + tail == 0) return; if (7 + g.N + tail > w) g = Git(true, Orange, Soft); path = L().T(Rail, 2 + shown.length > w ? "\u256D\u2500 " : "\u251C\u2500 "); join = L(); }
    let o = L().Sp(2).Add(path); if (g.N > 0) o.Add(join).Add(g); if (o.N + tail + 3 < end || tail > 0) { o.Sp(1).R(Rail, '\u2500', M.Max(1, end - o.N - tail - 1)); if (tail > 0) o.Sp(1).Raw(right, rightLen); else o.T(Rail, "\u256E"); }
    Add(o);
}
module.exports = {
  Layout, mark: Mark, pre: "╰─ ", square: false, Widest: 24,
  colors: {"Text": "F1EDE4", "Soft": "C9C4B8", "Dim": "9C978C", "Orange": "FF8A3D", "Surface": "17161A", "Off": "35333A", "Red": "FF9A8E", "Rail": "4F4B55", "Fail": "FF9A8E"},
  soft: 'C9C4B8', faint: '9C978C', markFail: 'FF9A8E', failInk: 'FFFFFF', failBack: 'B3262B',
  hello: (part, who) => `  ${Bold(Color(Orange, `Good ${part}, ${who}`))}\n  ${Color(Dim, `all systems in orbit`)}`
}
