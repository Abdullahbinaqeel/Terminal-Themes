// Sunflower theme helper: draws the always-on info row and the path/git row, and keeps them fresh.
// Updates every 3 seconds while you work, once a minute after 5 quiet minutes. sunflower.ps1 compiles this when needed.
using System; using System.Collections.Generic; using System.Diagnostics; using System.IO; using System.Linq;
using System.Runtime.InteropServices; using System.Text; using System.Text.RegularExpressions; using System.Threading;

public static class Monolith
{
    const string E = "\u001b", Text = "FFFFFF", Soft = "CDBF9C", Dim = "B8AB8A", Orange = "FFB81C", Surface = "211A0B", Off = "4A3D1E";
    const string Red = "FF5A5F", Stalk = "B07D12", Rail = "6E5316";
    const int MarkColumn = 5;
    const char Mark = '\u273F', Bloom = '\u273F';
    static readonly object gate = new object();
    static readonly Dictionary<string, string> notes = new Dictionary<string, string>();
    static Timer clock; static bool reading, dirty; static Process git; static bool admin; static int typed;
    static int infoLen, barLen, pathLen;
    static string shown = "", dir = "", branch = "", venv = "", state = Orange, right = ""; static int rightLen;

    static string Rgb(string h) { int n = Convert.ToInt32(h, 16); return (n >> 16) + ";" + ((n >> 8) & 255) + ";" + (n & 255); }
    public static string Color(string hex, string t) { return E + "[38;2;" + Rgb(hex) + "m" + t + E + "[39m"; }
    public static string Capsule(string inner, string fill)
    {
        string c = Rgb(fill);
        return E + "[38;2;" + c + "m\uE0B6" + E + "[48;2;" + c + "m" + inner + E + "[49m" + E + "[38;2;" + c + "m\uE0B4" + E + "[0m";
    }
    // A stalk that grows with the value, with the flower at its tip
    static string Meter(double share, int width, string hex)
    {
        int at = (int)Math.Round(Math.Max(0, Math.Min(1, share)) * (width - 1));
        return Color(hex == Red ? Red : Stalk, new string('\u2501', at)) + Color(hex, Bloom.ToString()) + Color(Off, new string('\u2500', width - 1 - at));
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
        public string Name(int width, bool full) { return Label.Length + 1 + Text(full).Length <= width ? Label : Short; }
        public string Text(bool full) { return Value + (Unit == "" ? "" : Low ? (full ? " low" : "!") : full ? Unit : ""); }
        public int Width(bool full) { return (full ? Label : Short).Length + 1 + Text(full).Length; }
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
    const int Widest = 26;
    // Two rows: clock and date, then the tiles. Wording gets shorter in small windows, the bars always stay.
    static string[] Info(int w)
    {
        var items = Items(); var now = DateTime.Now; int left = 10, gap = 3, tile = 0; bool full = true;
        for (int step = 0; ; step++)
        {
            left = step == 0 ? 10 : 6; full = step < 2; gap = step < 3 ? 3 : 2;
            tile = Math.Min(Widest, (w - 2 - left) / items.Count - gap);
            if (tile >= items.Max(x => x.Width(full)) || items.Count == 1) break;
            if (step >= 3) items.RemoveAt(items.Count - 1);
        }
        var a = new StringBuilder("  " + E + "[1m" + Color(Text, now.ToString("HH:mm").PadRight(left)) + E + "[22m");
        var b = new StringBuilder("  " + Color(Dim, now.ToString(left == 10 ? "ddd d MMM" : "d MMM").PadRight(left)));
        foreach (var x in items)
        {
            string space = new string(' ', gap), name = x.Name(tile, full), text = x.Text(full);
            a.Append(space + Color(Dim, name) + new string(' ', Math.Max(1, tile - name.Length - text.Length)) + Color(x.Low ? Red : Text, text));
            b.Append(space + Meter(x.Share, Math.Max(1, tile), x.Low ? Red : Orange));
        }
        infoLen = 2 + left + items.Count * (gap + tile);
        return new[] { a.ToString(), b.ToString() };
    }
    // State dot and full path, git, venv; time taken and "failed" on the right
    static string Bar(int w)
    {
        string note; if (!notes.TryGetValue(dir, out note)) note = "";
        int len = 4 + (shown != "" ? shown.Length + 4 : 4); string link = Color(Rail, "\u2500"); var o = new StringBuilder("  " + Color(Rail, "\u256D\u2500"));
        string dot = Color(state, "\u2740"); o.Append(Capsule(shown != "" ? dot + " " + PathText(shown) : dot + " ", Surface));
        int v = venv != "" ? venv.Length + 3 : 0;
        if (branch != "" && len + branch.Length + 3 + v + rightLen + 1 <= w)
        {
            if (note != "" && len + branch.Length + 3 + note.Length + 2 + v + rightLen + 1 > w) note = "";
            o.Append(link + Capsule(Color(Orange, branch) + (note != "" ? Color(Soft, "  " + note) : ""), Surface));
            len += branch.Length + 3 + (note != "" ? note.Length + 2 : 0);
        }
        if (v > 0 && len + v + rightLen + 1 <= w) { o.Append(link + Capsule(Color(Soft, venv), Surface)); len += v; }
        if (admin && len + 8 + rightLen + 1 <= w) { o.Append(link + Capsule(Color(Orange, "admin"), Surface)); len += 8; }
        // The line runs on to where the bars end, then breaks up; time taken and "failed" sit at its end
        int end = infoLen >= len + rightLen + 1 ? infoLen : w, run = end - len - rightLen; const string tail = "\u2500 \u273F";
        if (run > 0) o.Append(Color(Rail, rightLen > 0 || run < 16 ? new string('\u2500', run) : new string('\u2500', run - tail.Length) + tail));
        o.Append(right); barLen = Math.Max(end, len + rightLen);
        return o.ToString();
    }

    // Builds the rows above the input. The path is never shortened: when too long it gets its own line.
    public static string Rows(string path, string folder, string venvName, bool ok, string rightText, int rightLength, bool isAdmin, int w)
    {
        lock (gate)
        {
            reading = false; dirty = false; dir = folder ?? ""; venv = venvName ?? ""; state = ok ? Orange : "E5484D"; right = rightText ?? ""; rightLen = rightLength; admin = isAdmin;
            branch = dir != "" ? Branch(dir) : "";
            int need = 4 + path.Length + 4 + (branch != "" ? branch.Length + 3 : 0) + (venv != "" ? venv.Length + 3 : 0) + rightLen + 1;
            string[] info = Info(w); string top = info[0] + E + "[0m\n" + info[1] + E + "[0m\n\n"; shown = path; pathLen = 0;
            if (need > w) { top += "  " + PathText(path) + "\n"; pathLen = path.Length + 2; shown = ""; }
            string bar = Bar(w), all = top + bar; drawnInfo = info; drawnBar = bar;
            if (branch != "") StartGit(dir);
            return all;
        }
    }
    // Screen rows those lines take at this window width; more than drawn when the window was made narrower
    static int Lines(int len, int width) { return Math.Max(1, (len + width - 1) / width); }
    public static int RowsAbove(int width) { lock (gate) return 2 * Lines(infoLen, width) + 1 + (pathLen > 0 ? Lines(pathLen, width) : 0) + Lines(barLen, width); }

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
                        if (reading) Redraw(false); else dirty = true;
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
            if (dirty) { dirty = false; Redraw(false); }
            if (clock == null) clock = new Timer(delegate { try { lock (gate) { if (reading) Redraw(true); } } catch { } finally { Next(); } }, null, Timeout.Infinite, Timeout.Infinite);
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
    static string[] OwnRows() { return new string[0]; }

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

    static string[] drawnInfo; static string drawnBar;
    static void Redraw(bool info)
    {
        try
        {
            using (var h = CreateFile("CONOUT$", 0xC0000000, 3, IntPtr.Zero, 3, 0, IntPtr.Zero))
            {
                ScreenInfo s; if (h.IsInvalid || !GetConsoleScreenBufferInfo(h, out s)) return;
                // Only when the cursor is on the first input line: its mark must be there, or things have scrolled
                var c = new StringBuilder(2); uint n; if (!ReadConsoleOutputCharacter(h, c, 1, MarkColumn | (s.CursorY << 16), out n) || n < 1 || c[0] != Mark) return;
                int w = s.Right - s.Left; if (Lines(infoLen, w + 1) > 1 || Lines(barLen, w + 1) > 1) return;   // wrapped by a resize: wait for the next prompt
                int lines = info ? RowsAbove(w + 1) : 1; if (s.CursorY - lines < s.Top) return; uint mode; GetConsoleMode(h, out mode); if ((mode & 4) == 0) SetConsoleMode(h, mode | 5);
                string[] was = info ? drawnInfo : new[] { drawnBar }, now = info ? Info(w) : new[] { Bar(w) }; if (info) drawnInfo = now; else drawnBar = now[0];
                string t = E + "7" + E + "[" + lines + "A\r" + (code && was != null && was[0] != null && was.Length == now.Length ? Changes(was, now) : string.Join(E + "[0m" + E + "[K" + E + "[1B\r", now) + E + "[0m" + E + "[K") + E + "8";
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
