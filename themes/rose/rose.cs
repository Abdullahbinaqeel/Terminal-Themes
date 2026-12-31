// Rose theme helper: draws the always-on info row and the path/git row, and keeps them fresh.
// Updates every 3 seconds while you work, once a minute after 5 quiet minutes. rose.ps1 compiles this when needed.
using System; using System.Collections.Generic; using System.Diagnostics; using System.IO; using System.Linq;
using System.Runtime.InteropServices; using System.Text; using System.Text.RegularExpressions; using System.Threading;

public static class Monolith
{
    const string E = "\u001b", Text = "FFFFFF", Soft = "E0BDC6", Dim = "CDA0AC", Orange = "FF4D7D", Surface = "220C13", Off = "4A1F2C";
    const string Red = "FFB238", Stalk = "8C2A4A", Rail = "7A2E45", Track = "2E0F1A", Stem = "5E1C33", LowFill = "8A4A00", Fail = "FFB238", BranchInk = "FFFFFF";
    const int MarkColumn = 2;
    const char Mark = '\u2765';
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
    public static string PathText(string p)
    {
        int cut = p.TrimEnd('\\').LastIndexOf('\\') + 1;
        return Color(Dim, p.Substring(0, cut)) + E + "[1m" + Color(Text, p.Substring(cut)) + E + "[22m";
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
    const int Widest = 24;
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
    // Git branch and changes, Python environment, admin: as text with its visible width
    static string Extra(bool brief, out int len)
    {
        string note; if (brief || hideNote || !notes.TryGetValue(dir, out note)) note = "";
        var o = new List<string>(); len = 0;
        if (branch != "") { o.Add(Color(ink, branch)); len += branch.Length; if (note != "") { o.Add(Color(Soft, note)); len += note.Length; } }
        if (venv != "") { o.Add(Color(Soft, venv)); len += venv.Length; }
        if (admin) { o.Add(Color(Orange, "admin")); len += 5; }
        len += 2 * Math.Max(0, o.Count - 1); return string.Join("  ", o);
    }
    // A rounded pill that fills from the left with the value
    static string Fill(string name, string value, int inner, double share, bool low)
    {
        string text = name + Sp(inner - name.Length - value.Length) + value, full = low ? LowFill : Stalk;
        int on = (int)Math.Round(Math.Max(0, Math.Min(1, share)) * (inner + 2)); if (on == 0 && share > 0) on = 1;
        int cut = Math.Max(0, Math.Min(inner, on - 1)), at = inner - value.Length;
        var o = new StringBuilder(E + "[38;2;" + Rgb(on > 0 ? full : Track) + "m\uE0B6");
        for (int i = 0; i < inner; i++)
        {
            if (i == 0 || i == cut) o.Append(E + "[48;2;" + Rgb(i < cut ? full : Track) + "m");
            if (i == 0) o.Append(E + "[38;2;" + Rgb(Soft) + "m"); if (i == at) o.Append(E + "[1m" + E + "[38;2;" + Rgb(Text) + "m");
            o.Append(text[i]);
        }
        return o + E + "[22;49m" + E + "[38;2;" + Rgb(on >= inner + 2 ? full : Track) + "m\uE0B4" + E + "[39m";
    }
    static string ink = BranchInk;
    // One small cell that fills from the bottom with the value
    static string Level(double share, bool low)
    {
        int n = Math.Max(1, Math.Min(8, (int)Math.Ceiling(share * 8)));
        return E + "[48;2;" + Rgb(Track) + "m" + Color(low ? Red : "B5385C", ((char)(0x2580 + n)).ToString()) + E + "[49m";
    }
    // Small windows: no pills, just one light line of readings and plain path and git
    static void LayoutLight(int w)
    {
        var items = Items(); var now = DateTime.Now; int level = 1, gap = 3;
        for (; ; )
        {
            Func<int, int, int> size = (l, s) => 7 + items.Sum(x => s + 2 + x.Width(l));
            if (size(level, gap) <= w) break;
            if (gap == 3) gap = 2; else if (level == 1) { level = 2; gap = 3; } else if (items.Count > 1) items.RemoveAt(items.Count - 1); else break;
        }
        var o = new StringBuilder("  " + Bold(Color(Orange, now.ToString("HH:mm")))); int end = 7;
        foreach (var x in items) { string v = x.Text(level); o.Append(Sp(gap) + Level(x.Share, x.Low) + " " + Color(Dim, x.Short) + " " + Color(x.Low ? Red : Text, v)); end += gap + 2 + x.Width(level); }
        Add(o.ToString(), end); Add("", 0);
        int g; string extra = Extra(false, out g), date = now.ToString("ddd d MMM"), path = PathText(shown); int p = shown.Length, tail = rightLen > 0 ? rightLen + 2 : 0; if (g > 0) { extra = "  " + extra; g += 2; }
        if (2 + p + g + tail > w) { Add("  " + path, 2 + p); path = ""; p = 0; if (g + tail == 0) return; if (g > 0) { extra = extra.Substring(2); g -= 2; } }
        if (2 + p + g + tail > w) extra = Extra(true, out g);
        int len = 2 + p + g; end = Math.Max(end, len + tail);
        string last = right; int c = rightLen; if (len + 2 + date.Length + tail <= end) { last = Color(Dim, date) + (c > 0 ? " " + right : ""); c += date.Length + (rightLen > 0 ? 1 : 0); }
        Add("  " + path + extra + (c > 0 ? Sp(end - len - c) + last : ""), c > 0 ? end : len);
    }
    // Row 1: time, then one filling pill per reading. Row 2: path and git as pills, date at the end.
    static void Layout(int w)
    {
        if (w < 90) { ink = Orange; LayoutLight(w); return; }
        ink = BranchInk; var items = Items(); int level, inner = Fit(items, w - 12, 3, out level); var now = DateTime.Now;
        var o = new StringBuilder("  " + Capsule(Bold(Color("000000", now.ToString("HH:mm"))), Orange));
        foreach (var x in items) o.Append(" " + Fill(x.Name(inner, level), x.Text(level), inner, x.Share, x.Low));
        int end = 9 + items.Count * (inner + 3); Add(o.ToString(), end); Add("", 0);

        int g; string extra = Extra(false, out g), date = now.ToString("ddd d MMM"); int p = shown.Length + 2, tail = rightLen > 0 ? rightLen + 1 : 0;
        string git = g > 0 ? " " + Capsule(extra, Stem) : ""; if (g > 0) g += 3;
        string pill = Capsule(PathText(shown), Surface);
        if (2 + p + g + tail > w) { Add("  " + PathText(shown), 2 + shown.Length); pill = ""; p = 0; if (g > 0) { git = git.Substring(1); g--; } if (g + tail == 0) return; }
        if (2 + p + g + tail > w) { extra = Extra(true, out g); git = (p > 0 ? " " : "") + Capsule(extra, Stem); g += p > 0 ? 3 : 2; }
        int len = 2 + p + g; end = Math.Max(end, len + tail);
        string last = right; int l = rightLen; if (len + 2 + date.Length + tail <= end) { last = Color(Dim, date) + (l > 0 ? " " + right : ""); l += date.Length + (rightLen > 0 ? 1 : 0); }
        Add("  " + pill + git + (l > 0 ? Sp(end - len - l) + last : ""), l > 0 ? end : len);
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
            branch = dir != "" ? Branch(dir) : ""; shown = path; Build(w);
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

    public static void BeginInput()
    {
        lock (gate)
        {
            reading = true; typed = Environment.TickCount;
            if (dirty) { dirty = false; Redraw(); }
            if (clock == null) clock = new Timer(delegate { try { lock (gate) { if (reading) Redraw(); } } catch { } finally { Next(); } }, null, Timeout.Infinite, Timeout.Infinite);
        }
        if (cpu < 0) clock.Change(900, Timeout.Infinite); else Next();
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
