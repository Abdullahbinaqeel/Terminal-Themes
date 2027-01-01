// Theme helper for station-black: draws the always-on info rows and the path/git row, and keeps them fresh.
// Updates every 3 seconds while you work, once a minute after 5 quiet minutes. station-black.ps1 compiles this when needed.
// Built by source\build.py - change the design there, not here.
using System; using System.Collections.Generic; using System.Diagnostics; using System.IO; using System.Linq;
using System.Runtime.InteropServices; using System.Text; using System.Text.RegularExpressions; using System.Threading;

public static class Monolith
{
    const string E = "\u001b", Text = "EFFBFF", Soft = "CDF2FF", Dim = "95BBC7", Orange = "8FE3FF", Surface = "10191C", Off = "273D45";
    const string Red = "FFB45A", Rail = "406673", Fail = "FFB45A";
    const int MarkColumn = 2;
    const char Mark = '\u2192';
    static readonly object gate = new object();
    static readonly Dictionary<string, string> notes = new Dictionary<string, string>();
    static Timer clock; static bool reading, dirty; static Process git; static bool admin; static int typed;
    static string shown = "", dir = "", branch = "", venv = "", state = Orange, right = ""; static int rightLen;

    static string Rgb(string h) { int n = Convert.ToInt32(h, 16); return (n >> 16) + ";" + ((n >> 8) & 255) + ";" + (n & 255); }
    public static string Color(string hex, string t) { return E + "[38;2;" + Rgb(hex) + "m" + t + E + "[39m"; }
    public static string Capsule(string inner, string fill)
    {
        string c = Rgb(fill);
        return E + "[38;2;" + c + "m\uE0B6" + E + "[48;2;" + c + "m" + inner + E + "[49m" + E + "[38;2;" + c + "m\uE0B4" + E + "[0m";
    }
    // Full path, current folder standing out
    public static string PathText(string p) { return Where(p, Dim, Text).S.ToString(); }
    static Line Where(string p, string quiet, string strong)
    {
        int cut = p.TrimEnd('\\').LastIndexOf('\\') + 1;
        return new Line().T(quiet, p.Substring(0, cut)).B(strong, p.Substring(cut));
    }
    // A row under construction that knows its visible width
    class Line
    {
        public StringBuilder S = new StringBuilder(); public int N;
        public Line T(string hex, string t) { if (t.Length > 0) S.Append(Color(hex, t)); N += t.Length; return this; }
        public Line B(string hex, string t) { S.Append(E + "[1m" + Color(hex, t) + E + "[22m"); N += t.Length; return this; }
        public Line On(string back, string hex, string t, bool bold = false) { S.Append(E + "[48;2;" + Rgb(back) + "m" + (bold ? E + "[1m" : "") + Color(hex, t) + (bold ? E + "[22m" : "") + E + "[49m"); N += t.Length; return this; }
        public Line R(string hex, char c, int n) { return n > 0 ? T(hex, new string(c, n)) : this; }
        public Line Sp(int n) { if (n > 0) { S.Append(' ', n); N += n; } return this; }
        public Line To(int col) { return Sp(col - N); }
        public Line Add(Line o) { S.Append(o.S); N += o.N; return this; }
        public Line Raw(string s, int n) { S.Append(s); N += n; return this; }
        public Line Cap(string back, Line inner) { S.Append(Capsule(inner.S.ToString(), back)); N += inner.N + 2; return this; }
        public Line Cap(string back, string hex, string t, bool bold = false) { return Cap(back, bold ? new Line().B(hex, t) : new Line().T(hex, t)); }
    }

    public static string Branch(string d)
    {
        try
        {
            for (; !string.IsNullOrEmpty(d); d = Path.GetDirectoryName(d))
            {
                string g = Path.Combine(d, ".git");
                if (File.Exists(g)) g = Path.GetFullPath(Path.Combine(d, Regex.Replace(File.ReadAllText(g).Trim(), @"^gitdir:\s*", "")));
                string head = Path.Combine(g, "HEAD");
                if (!File.Exists(head)) continue;
                string h = File.ReadAllText(head).Trim();
                return Regex.Replace(h.StartsWith("ref: refs/heads/") ? h.Substring(16) : h.Substring(0, Math.Min(7, h.Length)), @"[\x00-\x1f\x7f-\x9f]", "?");
            }
        }
        catch { }
        return "";
    }

    // Each reading becomes a tile: name and value on top, a bar as wide as the tile below
    class Item
    {
        public string Label, Short, Value, Unit = ""; public double Share; public bool Low;
        public string Name(int width, int level) { return level < 2 && Label.Length + 1 + Text(level).Length <= width ? Label : Short; }
        public string Text(int level) { return Unit == "" ? Value : level == 0 ? Value + (Low ? " low" : Unit) : (level == 1 ? Value : Value.Replace(" GB", "G")) + (Low ? "!" : ""); }
        public int Width(int level) { return (level == 0 ? Label : Short).Length + 1 + Text(level).Length; }
    }
    // Processor use since the last reading
    static long idle0, total0; static double cpu = -1; static int cpuAt = Environment.TickCount - 1000;
    static void ReadCpu()
    {
        long i, k, u; if (Environment.TickCount - cpuAt < 700 || !GetSystemTimes(out i, out k, out u)) return;
        long total = k + u; if (total0 > 0 && total > total0) cpu = Math.Max(0, Math.Min(1, 1 - (double)(i - idle0) / (total - total0)));
        idle0 = i; total0 = total; cpuAt = Environment.TickCount;
    }
    static Monolith() { ReadCpu(); }
    static string Gb(double bytes, string f) { return (bytes / 1073741824.0).ToString(f) + " GB"; }
    static List<Item> Items()
    {
        ReadCpu(); var list = new List<Item>();
        list.Add(new Item { Label = "cpu", Short = "cpu", Share = Math.Max(0, cpu), Value = cpu < 0 ? "..." : Math.Round(cpu * 100) + "%", Low = cpu > 0.9 });
        var drives = new List<string> { "C:" };
        if (dir.Length > 1 && dir[1] == ':' && char.ToUpper(dir[0]) != 'C') drives.Add(char.ToUpper(dir[0]) + ":");
        var m = new MemoryStatus(); m.Length = (uint)Marshal.SizeOf(m);
        if (GlobalMemoryStatusEx(ref m)) { double f = (double)m.AvailPhys / m.TotalPhys; list.Add(new Item { Label = "memory", Short = "mem", Share = 1 - f, Value = Gb(m.AvailPhys, "0.0"), Unit = " free", Low = f < 0.1 }); }
        foreach (string r in drives)
            try { var d = new DriveInfo(r + "\\"); double a = d.AvailableFreeSpace, f = a / d.TotalSize; list.Add(new Item { Label = r, Short = r, Share = 1 - f, Value = Gb(a, "0"), Unit = " free", Low = f < 0.1 }); } catch { }
        PowerStatus p;
        if (GetSystemPowerStatus(out p) && (p.BatteryFlag & 128) == 0 && p.Percent <= 100)
            list.Add(new Item { Label = (p.BatteryFlag & 8) != 0 ? "charging" : "battery", Short = "bat", Share = p.Percent / 100.0, Value = p.Percent + "%", Low = p.Percent < 20 && p.AC != 1 });
        return list;
    }
    static int Widest = 24;
    static readonly List<int> lens = new List<int>();   // visible width of every row drawn, to find them again
    static readonly List<string> rows = new List<string>();
    static void Add(string text, int len) { rows.Add(text); lens.Add(len); }
    static string Sp(int n) { return n > 0 ? new string(' ', n) : ""; }
    static string Bold(string t) { return E + "[1m" + t + E + "[22m"; }
    // Tile width for the readings, with wording as long as fits. Only tiny windows lose the last readings.
    static int Fit(List<Item> items, int room, int gap, out int level)
    {
        for (; ; items.RemoveAt(items.Count - 1))
        {
            int tile = Math.Min(Widest, (room + gap) / items.Count - gap);
            for (level = 0; level < 3; level++) { int v = level; if (tile >= items.Max(x => x.Width(v))) return tile; }
            level = 2; if (items.Count == 1) return Math.Max(1, tile);
        }
    }
    static Line L() { return new Line(); }
    static void Add(Line l) { Add(l.S.ToString(), l.N); }
    static void Gap() { Add("", 0); }
    static int Cut(double share, int n) { int v = (int)Math.Round(Math.Max(0, Math.Min(1, share)) * n); return v == 0 && share > 0 ? 1 : v; }
    static string Hot(Item x, string hex) { return x.Low ? Red : hex; }
    static string Clock(string f) { return DateTime.Now.ToString(f, System.Globalization.CultureInfo.InvariantCulture); }
    // name on the left, value on the right, together as wide as the tile
    static Line Pair(Item x, int tile, int level, string name, string value) { string v = x.Text(level), n = x.Name(tile, level); return L().T(name, n).Sp(tile - n.Length - v.Length).T(Hot(x, value), v); }
    // Git branch and changes, Python environment, admin. The brief form leaves the changes out.
    static Line Git(bool brief, string strong, string quiet, string gap = "  ")
    {
        string note; if (brief || hideNote || !notes.TryGetValue(dir, out note)) note = "";
        var o = L(); if (branch != "") { o.T(strong, branch); if (note != "") o.T(quiet, gap + note); }
        if (venv != "") o.T(quiet, (o.N > 0 ? gap : "") + venv); if (admin) o.T(Orange, (o.N > 0 ? gap : "") + "admin"); return o;
    }
    // Path, git, then the last run time or "failed" at the right edge. The path is never shortened: when too long it gets its own row.
    // run draws what lies between, as wide as asked.
    static void Place(int w, int end, Line path, Func<bool, Line> git, Line join, Func<int, Line> run)
    {
        Line g = git(false); int tail = rightLen; Func<int> rest = () => (g.N > 0 ? join.N + g.N : 0) + (tail > 0 ? tail + 2 : 0);
        var o = L().Sp(2);
        if (2 + path.N + rest() > w)
        {
            if (2 + path.N > w) path = Where(shown, Dim, Text);
            Add(L().Sp(2).Add(path)); if (g.N + tail == 0) return;
            if (2 + g.N + (tail > 0 ? tail + 2 : 0) > w) g = git(true); o.Add(g);
        }
        else { o.Add(path); if (g.N > 0) o.Add(join).Add(g); }
        if (tail > 0) { int room = Math.Max(end, o.N + tail + 2) - o.N - tail - 2; o.Sp(1).Add(run == null || room < 1 ? L().Sp(Math.Max(0, room)) : run(room)).Sp(1).Raw(right, tail); }
        else if (run != null && end - o.N > 2) o.Sp(1).Add(run(end - o.N - 1));
        Add(o);
    }
    // A departure board: clock and git branch on flaps, which turn over when the branch changes. Below them the stops of a line for every reading, the filled ones are behind the train.
    const string Board = "10191C", Flap = "1B2B30", Ink = "E9F9FF", Amber = "8FE3FF", Quiet = "95BBC7", Passed = "8FE3FF", Ahead = "406673", Alert = "FFB45A";
    // One flap after the other runs through a few letters until the new name stands there.
    static string Turned(string t)
    {
        if (turn < 0) return t; const string all = "abcdefghijklmnopqrstuvwxyz0123456789-_/"; string o = "";
        for (int i = 0; i < t.Length; i++) o += turn == 0 ? (i < oldBranch.Length ? oldBranch[i] : ' ') : turn >= 3 + i * 6 / t.Length ? t[i] : all[(i * 7 + turn * 11) % all.Length];
        return o;
    }
    static Line Flaps(string t, string ink, bool air) { var o = L(); for (int i = 0; i < t.Length; i++) { if (air && i > 0) o.On(Board, Ink, " "); o.On(Flap, ink, t.Substring(i, 1), true); } return o; }
    static void Wide(Line o, int inner) { Add(L().Sp(2).On(Board, Ink, "  ").Add(o).On(Board, Ink, Sp(inner - o.N + 2))); }
    static void Layout(int w)
    {
        var items = Items(); int level, gap = 3, tile = Fit(items, w - 6, gap, out level), inner = Math.Max(items.Count * (tile + gap) - gap, Math.Min(w - 6, 50)), first = 0;
        string note, name = branch != "" ? branch : Clock("ddd d MMM"); if (hideNote || !notes.TryGetValue(dir, out note)) note = "";
        bool air = 7 + Math.Max(name.Length, 12) * 2 - 1 <= inner; int cells = air ? Math.Max(name.Length, 12) : name.Length, room = inner - 7;
        name = Turned(name.PadRight(cells)); var o = Flaps(Clock("HH:mm"), Amber, false).On(Board, Ink, "  ");
        for (; name.Length - first > room; first += room) { Wide(o.Add(Flaps(name.Substring(first, room), Ink, false)), inner); o = L().On(Board, Ink, Sp(7)); }
        o.Add(Flaps(name.Substring(first), Ink, air));
        var more = new List<string>(); if (note != "") more.Add(note); if (venv != "") more.Add(venv); if (admin) more.Add("admin"); if (branch != "") more.Add(Clock("ddd d MMM"));
        for (int k = 0; k < more.Count; k++)
        {
            string t = more[k]; bool last = k == more.Count - 1 && branch != ""; if (t.Length > inner) t = t.Substring(0, inner);
            if (o.N + 3 + t.Length > inner) { Wide(o, inner); o = L(); } else o.On(Board, Ink, "   ");
            if (last) o.On(Board, Ink, Sp(inner - o.N - t.Length)); o.On(Board, last ? Quiet : k == 0 && note != "" ? Amber : Ink, t);
        }
        Wide(o, inner); var a = L(); var b = L();
        foreach (var x in items)
        {
            string v = x.Text(level), m = x.Name(tile, level), c = x.Low ? Alert : Passed; int at = Cut(x.Share, tile); if (a.N > 0) { a.On(Board, Ink, Sp(gap)); b.On(Board, Ink, Sp(gap)); }
            a.On(Board, Quiet, m).On(Board, Ink, Sp(tile - m.Length - v.Length)).On(Board, x.Low ? Alert : Ink, v);
            string y = "", n = ""; for (int k = 0; k < tile; k++) if (k < at) y += k % 3 == 0 ? "\u25CF" : "\u2501"; else n += k % 3 == 0 ? "\u25CB" : "\u2500"; b.On(Board, c, y).On(Board, Ahead, n);
        }
        Wide(a, inner); Wide(b, inner); Add(L()); Place(w, inner + 6, Where(shown, Dim, Text), f => L(), L(), null);
    }
    static bool hideNote;   // a live update may not add a row, so the change count then waits for the next prompt
    static void Build(int w)
    {
        rows.Clear(); lens.Clear(); Layout(w);
    }
    // Builds the rows above the input. The path is never shortened: when too long it gets its own line.
    public static string Rows(string path, string folder, string venvName, bool ok, string rightText, int rightLength, bool isAdmin, int w)
    {
        lock (gate)
        {
            reading = false; dirty = false; dir = folder ?? ""; venv = venvName ?? ""; state = ok ? Orange : Fail; right = rightText ?? ""; rightLen = rightLength; admin = isAdmin;
            branch = dir != "" ? Branch(dir) : ""; shown = path; Switched(); Build(w);
            if (branch != "") StartGit(dir);
            drawn = rows.ToArray(); return string.Join(E + "[0m\n", rows);
        }
    }
    // Screen rows those lines take at this window width; more than drawn when the window was made narrower
    static int Lines(int len, int width) { return Math.Max(1, (len + width - 1) / width); }
    public static int RowsAbove(int width) { lock (gate) return lens.Sum(x => Lines(x, width)); }

    // git by its full path: Windows would otherwise start a git.exe that lies in the folder itself
    static readonly string gitExe = (Environment.GetEnvironmentVariable("PATH") ?? "").Split(';').Select(p => p.Trim().Trim('"')).Where(p => Regex.IsMatch(p, @"^([A-Za-z]:[\\/]|\\\\)")).Select(p => p.TrimEnd('\\', '/') + "\\git.exe").FirstOrDefault(File.Exists);
    // The settings inside a folder can name programs that "git status" would run. Such a folder gets no count of changes, so opening it never runs anything.
    static bool GitSafe(string d)
    {
        bool found = false;
        try
        {   // every level up to the top, because git skips a .git that is not complete
            for (; !string.IsNullOrEmpty(d); d = Path.GetDirectoryName(d))
            {
                string g = Path.Combine(d, ".git");
                if (File.Exists(g)) g = Path.GetFullPath(Path.Combine(d, Regex.Replace(File.ReadAllText(g).Trim(), @"^gitdir:\s*", "")));
                if (Directory.Exists(g))
                {
                    string common = Path.Combine(g, "commondir"), main = File.Exists(common) ? Path.GetFullPath(Path.Combine(g, File.ReadAllText(common).Trim())) : g;
                    if (new[] { Path.Combine(main, "config"), Path.Combine(g, "config.worktree") }.Any(f => File.Exists(f) && Regex.IsMatch(File.ReadAllText(f), @"\[\s*(filter|include)", RegexOptions.IgnoreCase))) return false;
                    found = true;
                }
                if (File.Exists(Path.Combine(d, "HEAD")) && Directory.Exists(Path.Combine(d, "objects"))) return false;
            }
        }
        catch { return false; }
        return found;
    }
    // Git runs in the background; its answer is drawn when it arrives
    static void StartGit(string d)
    {
        try { if (git != null && !git.HasExited) git.Kill(); } catch { }   // our own older check, now outdated
        if (gitExe == null || !GitSafe(d)) return;
        try
        {
            var i = new ProcessStartInfo(gitExe, "-c core.fsmonitor=false -c safe.bareRepository=explicit --no-optional-locks status --porcelain -b --ignore-submodules=dirty") { WorkingDirectory = d, UseShellExecute = false, CreateNoWindow = true, RedirectStandardOutput = true, RedirectStandardError = true };
            i.EnvironmentVariables["GIT_NO_LAZY_FETCH"] = "1"; var p = Process.Start(i); git = p; p.ErrorDataReceived += delegate { }; p.BeginErrorReadLine();
            ThreadPool.QueueUserWorkItem(delegate
            {
                try
                {
                    string[] lines = p.StandardOutput.ReadToEnd().Split(new[] { '\n' }, StringSplitOptions.RemoveEmptyEntries); p.WaitForExit();
                    bool good = p.ExitCode == 0; p.Dispose();
                    lock (gate)
                    {
                        if (git != p) return; git = null; if (!good || lines.Length == 0) return;
                        var n = new List<string>(); if (lines.Length > 1) n.Add((lines.Length - 1) + " changed");
                        var a = Regex.Match(lines[0], @"ahead (\d+)"); if (a.Success) n.Add(a.Groups[1].Value + " to push");
                        var b = Regex.Match(lines[0], @"behind (\d+)"); if (b.Success) n.Add(b.Groups[1].Value + " to pull");
                        string note = string.Join(", ", n), old; notes.TryGetValue(d, out old); notes[d] = note;
                        if (note == (old ?? "")) return;
                        if (reading) Redraw(); else dirty = true;
                    }
                }
                catch { }
            });
        }
        catch { git = null; }
    }

    // When the branch of this folder changes, the rows above the input are drawn again a few times, for less than half a second, until the new name stands there. A key ends it at once.
    static int turn = -1; static string oldBranch = "", lastBranch = "", lastRoot = "";
    static void Switched()
    {
        string root = ""; if (branch != "") for (string d = dir; !string.IsNullOrEmpty(d); d = Path.GetDirectoryName(d)) if (File.Exists(Path.Combine(d, ".git")) || Directory.Exists(Path.Combine(d, ".git"))) { root = d; break; }
        turn = root != "" && root == lastRoot && branch != lastBranch ? 0 : -1; oldBranch = lastBranch; lastBranch = branch; lastRoot = root;
    }
    static void Turn()
    {
        while (turn >= 0)
        {
            bool key = true; Thread.Sleep(45); try { key = Console.KeyAvailable; } catch { }
            lock (gate) { turn = key || turn >= 8 ? -1 : turn + 1; Redraw(); }
        }
    }

    public static void BeginInput()
    {
        lock (gate)
        {
            reading = true; typed = Environment.TickCount;
            if (dirty) { dirty = false; Redraw(); }
            if (clock == null) clock = new Timer(delegate { try { lock (gate) { if (reading) Redraw(); } } catch { } finally { Next(); } }, null, Timeout.Infinite, Timeout.Infinite);
        }
        Turn(); if (cpu < 0) clock.Change(900, Timeout.Infinite); else Next();
    }
    public static void EndInput() { lock (gate) reading = false; }
    static void Next() { var n = DateTime.Now; int minute = 60050 - n.Second * 1000 - n.Millisecond; try { clock.Change(Environment.TickCount - typed < 300000 ? Math.Min(3000, minute) : minute, Timeout.Infinite); } catch { } }

    // VS Code 1.110 and newer: puts the theme's picture on the right side, only where no text is, so it hides nothing and keeps its full colours.
    // Free places of the same width in rows below each other are filled with one piece. VS Code drops a piece when its last row is erased, and may make it
    // a row taller: so none reaches across the first row of the prompt or the line you type in, and the last row of the screen stays empty.
    static string art; static int artId;
    public static void Lay(byte[] png, double ratio)
    {
        lock (gate)
        {
            using (var h = CreateFile("CONOUT$", 0xC0000000, 3, IntPtr.Zero, 3, 0, IntPtr.Zero))
            {
                ScreenInfo s; if (h.IsInvalid || !GetConsoleScreenBufferInfo(h, out s)) return;
                int width = s.Right - s.Left + 1, height = s.Bottom - s.Top + 1; if (width < 60 || height < 8) return;
                int cols = (int)Math.Min((height - 1) * ratio, width * 0.6), high = Math.Min(height - 1, (int)Math.Ceiling(cols / ratio)), left = width - cols, top = height - 1 - high;
                int pw = png[18] << 8 | png[19], ph = png[22] << 8 | png[23]; if (art == null) art = Convert.ToBase64String(png);
                string id = "i=" + (7000 + ++artId % 200) + ",q=2"; var t = new StringBuilder(E + "7");
                for (int i = 0; i < art.Length; i += 4096) t.Append(E + "_G" + (i == 0 ? "a=t,f=100," + id + "," : "") + "m=" + (i + 4096 < art.Length ? 1 : 0) + ";" + art.Substring(i, Math.Min(4096, art.Length - i)) + E + "\\");
                string[] mine = OwnRows(); int typing = s.CursorY - s.Top, first = typing - RowsAbove(width); if (typing - first != mine.Length) mine = new string[0];
                var open = new Dictionary<int, int>(); uint n;     // start and end of a free place -> the row it began in
                for (int y = 0; y <= high; y++)
                {
                    var free = new HashSet<int>(); bool cut = top + y == first || top + y == typing + 1;
                    if (y < high)
                    {
                        var c = new StringBuilder(cols + 1); var a = new ushort[cols]; int at = s.Left + left | s.Top + top + y << 16; var busy = new bool[cols + 1]; busy[cols] = true;
                        if (!ReadConsoleOutputCharacter(h, c, (uint)cols, at, out n) || !ReadConsoleOutputAttribute(h, a, (uint)cols, at, out n)) return;
                        int k = top + y - first; var own = k >= 0 && k < mine.Length ? Cells(mine[k]) : null;
                        for (int x = 0; x < cols; x++) busy[x] = x < c.Length && c[x] != ' ' && c[x] != '\0' || (a[x] & 0xF0) != 0 || own != null && left + x < own.Count && own[left + x] != " ";
                        for (int x = 0, from = 0; x <= cols; x++) if (busy[x])
                        {
                            int b = from > 0 ? from + 1 : 0, e = x < cols ? x - 1 : x; if (e - b >= (from > 0 && x < cols ? 12 : 3)) free.Add(b << 12 | e); from = x + 1;     // one column of air next to text
                        }
                    }
                    foreach (int f in open.Keys.ToArray()) if (cut || !free.Contains(f))
                    {
                        int b = f >> 12, e = f & 4095, r = open[f], px = b * pw / cols, py = r * ph / high; open.Remove(f);
                        t.Append(E + "[" + (top + r + 1) + ";" + (left + b + 1) + "H" + E + "_Ga=p," + id + ",C=1,c=" + (e - b) + ",r=" + (y - r) + ",x=" + px + ",y=" + py + ",w=" + Math.Max(1, e * pw / cols - px) + ",h=" + Math.Max(1, y * ph / high - py) + E + "\\");
                    }
                    foreach (int f in free) if (!open.ContainsKey(f)) open[f] = y;
                }
                t.Append(E + "8"); uint mode; GetConsoleMode(h, out mode); if ((mode & 4) == 0) SetConsoleMode(h, mode | 5);
                string all = t.ToString(); for (int i = 0; i < all.Length; i += 16000) { string p = all.Substring(i, Math.Min(16000, all.Length - i)); WriteConsole(h, p, (uint)p.Length, out n, IntPtr.Zero); }
                if ((mode & 4) == 0) SetConsoleMode(h, mode);
            }
        }
    }
    static string[] OwnRows() { return drawn ?? new string[0]; }

    // VS Code: the theme's picture lies over the rows and writing over it takes it away, so only the signs that changed are written there
    static readonly bool code = Environment.GetEnvironmentVariable("TERM_PROGRAM") == "vscode";
    static string Changes(string[] a, string[] b)
    {
        var t = new StringBuilder();
        for (int i = 0; i < b.Length; i++)
        {
            if (i > 0) t.Append(E + "[1B"); if (a[i] == b[i]) continue;
            var x = Cells(a[i]); var y = Cells(b[i]); if (x == null || y == null) { t.Append("\r" + b[i] + E + "[0m" + E + "[K"); continue; }
            for (int k = 0; k < Math.Max(x.Count, y.Count); k++) { string c = k < y.Count ? y[k] : " "; if (k >= x.Count || x[k] != c) t.Append(E + "[" + (k + 1) + "G" + c + E + "[0m"); }
        }
        return t.ToString();
    }
    // One entry for each column: its colours and its sign. Nothing when a sign takes more than one column.
    static List<string> Cells(string t)
    {
        var l = new List<string>(); string ink = "", back = "", bold = "", line = "";
        for (int i = 0; i < t.Length; i++)
        {
            char c = t[i]; if (c != '\x1b') { if (c < ' ' || c >= 0x300 && c < 0x370 || c >= 0x1100 && c < 0x2000 || c >= 0x2E80 && (c < 0xE000 || c > 0xF8FF)) return null; l.Add(ink + back + bold + line + c); continue; }
            var m = Regex.Match(t.Substring(i), @"^\x1b\[([\d;]*)m"); if (!m.Success) return null; i += m.Length - 1; string[] p = m.Groups[1].Value.Split(';');
            for (int k = 0; k < p.Length; k++)
            {
                if (p[k] == "" || p[k] == "0") ink = back = bold = line = "";
                else if (p[k] == "1") bold = E + "[1m"; else if (p[k] == "22") bold = ""; else if (p[k] == "9") line = E + "[9m"; else if (p[k] == "29") line = "";
                else if (p[k] == "39") ink = ""; else if (p[k] == "49") back = "";
                else if ((p[k] == "38" || p[k] == "48") && k + 4 < p.Length && p[k + 1] == "2") { string v = E + "[" + string.Join(";", p, k, 5) + "m"; if (p[k] == "38") ink = v; else back = v; k += 4; }
                else return null;
            }
        }
        return l;
    }

    static string[] drawn;
    static void Redraw()
    {
        try
        {
            using (var h = CreateFile("CONOUT$", 0xC0000000, 3, IntPtr.Zero, 3, 0, IntPtr.Zero))
            {
                ScreenInfo s; if (h.IsInvalid || !GetConsoleScreenBufferInfo(h, out s)) return;
                // Only when the cursor is on the first input line: its mark must be there, or things have scrolled
                var c = new StringBuilder(2); uint n; if (!ReadConsoleOutputCharacter(h, c, 1, MarkColumn | (s.CursorY << 16), out n) || n < 1 || c[0] != Mark) return;
                int w = s.Right - s.Left, lines = RowsAbove(w + 1); var before = lens.ToArray(); if (s.CursorY - lines < s.Top) return;
                Build(w);
                if (RowsAbove(w + 1) != lines) { hideNote = true; try { Build(w); } finally { hideNote = false; } }
                if (RowsAbove(w + 1) != lines) { lens.Clear(); lens.AddRange(before); return; }   // would need more or fewer rows: wait for the next prompt
                uint mode; GetConsoleMode(h, out mode); if ((mode & 4) == 0) SetConsoleMode(h, mode | 5);
                string[] was = drawn, now = drawn = rows.ToArray();
                string t = E + "7" + E + "[" + lines + "A\r" + (code && was != null && was.Length == now.Length && lines == now.Length ? Changes(was, now) : string.Join(E + "[0m" + E + "[K\r\n", now) + E + "[0m" + E + "[K") + E + "8";
                WriteConsole(h, t, (uint)t.Length, out n, IntPtr.Zero); if ((mode & 4) == 0) SetConsoleMode(h, mode);
            }
        }
        catch { }
    }

    [StructLayout(LayoutKind.Sequential)] struct ScreenInfo { public short SizeX, SizeY, CursorX, CursorY; public ushort Attr; public short Left, Top, Right, Bottom, MaxX, MaxY; }
    [StructLayout(LayoutKind.Sequential)] struct MemoryStatus { public uint Length, Load; public ulong TotalPhys, AvailPhys, TotalPage, AvailPage, TotalVirtual, AvailVirtual, AvailExtended; }
    [StructLayout(LayoutKind.Sequential)] struct PowerStatus { public byte AC, BatteryFlag, Percent, Saver; public int Life, FullLife; }
    [DllImport("kernel32.dll")] static extern bool GlobalMemoryStatusEx(ref MemoryStatus m);
    [DllImport("kernel32.dll")] static extern bool GetSystemTimes(out long idle, out long kernel, out long user);
    [DllImport("kernel32.dll")] static extern bool GetSystemPowerStatus(out PowerStatus p);
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode)] static extern Microsoft.Win32.SafeHandles.SafeFileHandle CreateFile(string n, uint a, uint s, IntPtr x, uint c, uint f, IntPtr t);
    [DllImport("kernel32.dll")] static extern bool GetConsoleScreenBufferInfo(Microsoft.Win32.SafeHandles.SafeFileHandle h, out ScreenInfo s);
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode)] static extern bool ReadConsoleOutputCharacter(Microsoft.Win32.SafeHandles.SafeFileHandle h, StringBuilder b, uint n, int xy, out uint r);
    [DllImport("kernel32.dll")] static extern bool ReadConsoleOutputAttribute(Microsoft.Win32.SafeHandles.SafeFileHandle h, [Out] ushort[] b, uint n, int xy, out uint r);
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode)] static extern bool WriteConsole(Microsoft.Win32.SafeHandles.SafeFileHandle h, string t, uint n, out uint w, IntPtr r);
    [DllImport("kernel32.dll")] static extern bool GetConsoleMode(Microsoft.Win32.SafeHandles.SafeFileHandle h, out uint m);
    [DllImport("kernel32.dll")] static extern bool SetConsoleMode(Microsoft.Win32.SafeHandles.SafeFileHandle h, uint m);
}
