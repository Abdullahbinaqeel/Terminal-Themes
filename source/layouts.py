# One design per theme: how the info rows are arranged (C#), the prompt mark, the greeting, and the Claude Code bar (JavaScript).
# C# helpers: L() starts a row; .T text .B bold .On with background .Cap pill .R repeat .Sp space .To column; Fit() sizes tiles; Place() puts path and git.
# js: bar(n, k, low) draws a bar n wide with k filled. mark: prompt sign. pre: text before it.
D={}
D['orbit']=dict(mark='›',pre='╰─ ',hello='Good {part}, {who}',sub='all systems in orbit',font=None,cs=r'''
    // Every reading is a planet travelling along its own path; path and input sit in a rounded frame.
    static readonly string[] Planets = { "FF8A3D", "D9553A", "F2C879", "6FC3D8", "B9A2EA", "9CC98A" };
    static void Layout(int w)
    {
        var items = Items(); int level, left = w < 84 ? 7 : 11, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock(w < 84 ? "d MMM" : "ddd d MMM")).To(2 + left);
        foreach (var x in items)
        {
            string c = Hot(x, Planets[i % Planets.Length]); int at = Cut(x.Share, tile - 1); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
            a.Add(Pair(x, tile, level, Dim, Text)); b.R(c, '\u2500', at).T(c, "\u25CF").R(Off, '\u00B7', tile - 1 - at);
        }
        Add(a); Add(b); Gap(); int end = Math.Max(a.N, b.N);
        Line path = L().T(Rail, "\u256D\u2500 ").Add(Where(shown, Dim, Text)), join = L().T(Rail, " \u2500 "); int tail = rightLen > 0 ? rightLen + 1 : 0; Line g = Git(false, Orange, Soft);
        if (2 + path.N + 3 + g.N + tail + 3 > w) { if (2 + shown.Length > w) Add(L().Sp(2).Add(Where(shown, Dim, Text))); else Add(L().Sp(2).Add(path)); if (g.N + tail == 0) return; if (7 + g.N + tail > w) g = Git(true, Orange, Soft); path = L().T(Rail, 2 + shown.Length > w ? "\u256D\u2500 " : "\u251C\u2500 "); join = L(); }
        var o = L().Sp(2).Add(path); if (g.N > 0) o.Add(join).Add(g); if (o.N + tail + 3 < end || tail > 0) { o.Sp(1).R(Rail, '\u2500', Math.Max(1, end - o.N - tail - 1)); if (tail > 0) o.Sp(1).Raw(right, rightLen); else o.T(Rail, "\u256E"); }
        Add(o);
    }''',js="(n,k,low,c)=>c(low||ITEM(['FF8A3D','D9553A','F2C879','6FC3D8','B9A2EA','9CC98A']),'─'.repeat(Math.min(k,n-1))+'●')+c(OFF,'·'.repeat(n-1-Math.min(k,n-1)))")

D['redline']=dict(mark='❯',pre='',hello='{who}, start your engine',sub='good {part}',font=None,cs=r'''
    // A rev counter as wide as the window shows the processor; the last fifth is the red zone. Thin gauges below for the rest.
    static void Layout(int w)
    {
        var items = Items(); int n = Math.Min(w - 3, 113) / 8 * 8 + 1, on = Cut(items[0].Share, n), step = (n - 1) / 8;
        var t = L().Sp(2); var s = L().Sp(2);
        for (int i = 0; i < n; i++)
        {
            bool red = i > n * 0.8, big = i % step == 0; string c = i < on ? (red ? Orange : i > n * 0.62 ? Red : Text) : red ? "7A1F27" : big ? Rail : Off;
            t.T(c, big ? "\u2503" : i < on ? "\u257B" : "\u2577"); if (big) s.To(2 + i).T(red ? Orange : i < on ? Text : Dim, (i / step).ToString());
        }
        Add(t); Add(s); Gap();
        int level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level); var a = L().Sp(2).B(Orange, Clock("HH:mm")).To(2 + left); var b = L().Sp(2 + left);
        for (int i = 0; i < items.Count; i++) { var x = items[i]; int at = Cut(x.Share, tile); if (i > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text)); b.R(Hot(x, i == 0 ? Orange : "C9CBD0"), '\u2594', at).R(Off, '\u2594', tile - at); }
        Add(a); Add(b); Place(w, Math.Max(a.N, 2 + n), Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, "  \u2503 "), null);
    }''',js="(n,k,low,c)=>c(low||'F4F4F2','▔'.repeat(Math.min(k,Math.round(n*.8))))+c('FF3B46','▔'.repeat(Math.max(0,k-Math.round(n*.8))))+c(OFF,'▔'.repeat(n-k))")

D['blueprint']=dict(mark='◇',pre='',hello='Drawing board of {who}',sub='good {part}, scale 1:1',font=None,cs=r'''
    // The title block of a drawing. The heavy part of each bottom line is the reading.
    static void Layout(int w)
    {
        var items = Items(); int level, tile = Fit(items, w - 14, 3, out level); string r = Rail;
        var a = L().Sp(2).T(r, "\u250C\u2500\u2500\u2500\u2500\u2500\u2500\u2500"); var b = L().Sp(2).T(r, "\u2502 ").B(Text, Clock("HH:mm")).Sp(1); var c = L().Sp(2).T(r, "\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500");
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile + 2);
            a.T(r, "\u252C").R(r, '\u2500', tile + 2); b.T(r, "\u2502 ").Add(Pair(x, tile, level, Dim, Text)).Sp(1); c.T(r, "\u2534").R(Hot(x, Text), '\u2501', at).R(r, '\u2500', tile + 2 - at);
        }
        Add(a.T(r, "\u2510")); Add(b.T(r, "\u2502")); Add(c.T(r, "\u2518"));
        Place(w, b.N, L().T(Dim, "dwg ").Add(Where(shown, Soft, Text)), f => Git(f, Text, Soft).N == 0 ? L() : L().T(Dim, "rev ").Add(Git(f, "FFE08A", Soft)), L().Sp(3), n => n < 14 ? L().Sp(n) : L().T(Rail, "\u251C").R(Rail, '\u2500', n - 2).T(Rail, "\u2524"));
    }''',js="(n,k,low,c)=>k<2?c(low||'FFFFFF','━'.repeat(k))+c(RAIL,'─'.repeat(n-k)):c(low||'FFFFFF','├'+'━'.repeat(k-2)+'┤')+c(RAIL,'─'.repeat(n-k))")

D['touge']=dict(mark='»',pre='',hello='Good {part}, {who}',sub='the pass is clear tonight',font=None,cs=r'''
    // One mountain road with a stop for every reading. The car is where the reading is, the rest of the road is still ahead.
    static void Layout(int w)
    {
        var items = Items(); int level, left = 9, gap = 3, tile = Fit(items, w - 5 - left, gap, out level);
        Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2576\u2574 "), null); Gap();
        var a = L().Sp(2).B(Orange, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Orange, "\u25C9").R(Rail, '\u2501', left - 2).Sp(1);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile - 1);
            a.Add(Pair(x, tile, level, Dim, Text)).Sp(gap); b.R(Hot(x, "BFD9D6"), '\u2501', at).T(x.Low ? Red : "FF5A4E", "\u25D7").R(Off, '\u254C', tile - 1 - at).T(Rail, " \u25CB ");
        }
        a.S.Length -= gap; a.N -= gap; b.S.Length = b.S.Length; Add(a); Add(b);
    }''',js="(n,k,low,c)=>c(low||'BFD9D6','━'.repeat(Math.min(k,n-1)))+c('FF5A4E','◗')+c(OFF,'╌'.repeat(n-1-Math.min(k,n-1)))")

D['truckart']=dict(mark='❖',pre='',hello='Good {part}, {who}',sub='horn please, ok',font=None,cs=r'''
    // A painted border on top with the time in it, rows of coloured diamonds as bars.
    static readonly string[] Paint = { "FFC81F", "FF6FA8", "3FD0B0", "FF8A2B", "7DB6FF" };
    static Line Border(int n, int from) { var o = L(); for (int i = 0; i < n; i++) o.T(Paint[(i + from) % 5], (i + from) % 2 == 0 ? "\u25C6" : "\u2022"); return o; }
    static void Layout(int w)
    {
        var items = Items(); int level, gap = 3, tile = Fit(items, w - 2, gap, out level), end = 2 + items.Count * (tile + gap) - gap, i = 0;
        string now = Clock("HH:mm"), date = Clock("ddd d MMM"); int mid = now.Length + date.Length + 4, side = Math.Max(1, (end - 2 - mid) / 2);
        Add(L().Sp(2).Add(Border(side, 0)).Sp(1).B(Orange, now).Sp(2).T(Soft, date).Sp(1).Add(Border(Math.Max(1, end - 2 - mid - side), 1)));
        var a = L().Sp(2); var b = L().Sp(2);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile); if (i > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
            for (int k = 0; k < tile; k++) b.T(k < at ? (x.Low ? Red : Paint[(k + i * 2) % 5]) : Off, k < at ? "\u25C6" : "\u25C7"); i++;
        }
        Add(a); Add(b); Gap(); Place(w, end, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Paint[1], " \u2756 "), null);
    }''',js="(n,k,low,c)=>[...Array(n).keys()].map(i=>i<k?c(low||['FFC81F','FF6FA8','3FD0B0','FF8A2B','7DB6FF'][i%5],'◆'):c(OFF,'◇')).join('')")

D['motherboard']=dict(mark='⊙',pre='',hello='{who} connected',sub='good {part}, all pins ok',font=None,cs=r'''
    // Every reading is a chip; the gold pins under and over it light up with the value. A trace leads to the git branch.
    const string Chip = "0A1512", Pin = "E0B044";
    static void Layout(int w)
    {
        var items = Items(); int level, tile = Fit(items, w - 13, 4, out level);
        var p = L().Sp(11); var q = L().Sp(11); var b = L().Sp(2).Cap(Pin, "14110D", Clock("HH:mm"), true).Sp(2);
        foreach (var x in items)
        {
            int n = tile + 2, at = Cut(x.Share, n); string on = Hot(x, Pin); string v = x.Text(level), m = x.Name(tile, level);
            for (int k = 0; k < n; k++) { p.T(k < at ? on : Off, "\u257B"); q.T(k < at ? on : Off, "\u2579"); } p.Sp(2); q.Sp(2);
            b.On(Chip, Dim, " " + m + new string(' ', tile - m.Length - v.Length)).On(Chip, Hot(x, Text), v + " ").Sp(2);
        }
        p.S.Length -= 2; p.N -= 2; q.S.Length -= 2; q.N -= 2; b.S.Length -= 2; b.N -= 2; Add(p); Add(b); Add(q);
        Place(w, b.N, L().T(Pin, "\u25CB\u2500 ").Add(Where(shown, Dim, Text)), f => Git(f, Orange, Soft), L().T(Rail, " \u2500\u2500\u2500 "), n => L().R(Rail, '\u2500', n - 1).T(Pin, "\u25CB"));
    }''',js="(n,k,low,c)=>c(low||'E0B044','╹'.repeat(k))+c(OFF,'╹'.repeat(n-k))")

D['printout']=dict(mark='>',pre='',hello='JOB {WHO}  CLASS=A',sub='GOOD {PART}. READY.',font=('Consolas',12),cs=r'''
    // Printed by a line printer: capitals and plain signs only, with a tear line on top.
    static void Layout(int w)
    {
        var items = Items(); foreach (var x in items) { x.Label = x.Label.ToUpper(); x.Short = x.Short.ToUpper(); }
        int level, left = 9, gap = 2, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock("dd MMM").ToUpper()).To(2 + left);
        foreach (var x in items)
        {
            int n = tile - 2, at = Cut(x.Share, n); if (i++ > 0) { a.Sp(gap); b.Sp(gap); } string v = x.Text(level).ToUpper(), m = x.Name(tile, level);
            a.T(Soft, m).T(Off, new string('.', Math.Max(0, tile - m.Length - v.Length - 1))).Sp(1).B(Hot(x, Text), v); b.T(Dim, "[").T(Hot(x, Orange), new string('#', at)).T(Off, new string('-', n - at)).T(Dim, "]");
        }
        var t = L().Sp(2); while (t.N + 2 <= a.N) t.T(Off, "- "); Add(t); Add(a); Add(b); Gap();
        Place(w, a.N, Where(shown, Soft, Text), f => Git(f, Orange, Soft).N == 0 ? L() : L().T(Dim, "(").Add(Git(f, Orange, Soft, ", ")).T(Dim, ")"), L().Sp(2), null);
    }''',js="(n,k,low,c)=>(k=Math.min(k,n-2),c(DIM,'[')+c(low||'1F5FA8','#'.repeat(k))+c(OFF,'-'.repeat(n-2-k))+c(DIM,']'))",caps=True)

D['chalkboard']=dict(mark='λ',pre='',hello='Good {part}, {who}',sub="today's lesson: ship it",font=None,cs=r'''
    // Readings are written like sums and counted with chalk tally marks, five to a bundle.
    static readonly string[] Chalk = { "FFE38A", "F7B8C6", "A6D8F2", "B2E0B0", "F3F1E8" };
    static void Layout(int w)
    {
        var items = Items(); int level; Widest = 23; int left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        foreach (var x in items) if (x.Name(tile, level).Length + 3 + x.Text(level).Length > tile && level < 2 && items.Max(y => y.Short.Length + 3 + y.Text(2).Length) <= tile) { level = 2; break; }
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left); int groups = Math.Max(1, (tile + 1) / 5);
        foreach (var x in items)
        {
            string c = Hot(x, Chalk[i % 5]), v = x.Text(level), m = x.Name(tile, level), eq = m.Length + 3 + v.Length <= tile ? " = " : " "; int col = 2 + left + i++ * (tile + gap), marks = Cut(x.Share, groups * 5);
            a.To(col).T(Dim, m + eq).T(Hot(x, Text), v); b.To(col);
            for (int g = 0; g < groups; g++, marks -= 5)
            {
                if (g > 0) b.Sp(1);
                if (marks >= 5) { b.S.Append(E + "[9m"); b.T(c, "||||"); b.S.Append(E + "[29m"); } else { b.R(c, '|', Math.Max(0, Math.Min(4, marks))); b.R(Off, '|', 4 - Math.Max(0, Math.Min(4, marks))); }
            }
        }
        Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Chalk[2], " \u2208 "), null); Gap(); Add(a); Add(b);
    }''',js="(n,k,low,c)=>{const g=Math.max(1,Math.floor((n+1)/5));let m=Math.round(k/n*g*5),o='',l=0;for(let i=0;i<g;i++,m-=5){if(i){o+=' ';l++}o+=m>=5?'\\x1b[9m'+c(low||ITEM(['FFE38A','F7B8C6','A6D8F2','B2E0B0','F3F1E8']),'||||')+'\\x1b[29m':c(low||ITEM(['FFE38A','F7B8C6','A6D8F2','B2E0B0','F3F1E8']),'|'.repeat(Math.max(0,m)))+c(OFF,'|'.repeat(4-Math.max(0,m)));l+=4}return o+' '.repeat(n-l)}")

D['pocket']=dict(mark='►',pre='',hello='PLAYER 1: {who}',sub='good {part}, press start',font=('Cascadia Mono',11,'semi-bold'),cs=r'''
    // A game's status box: time and date in the top edge, life bars inside, the current place in the bottom edge.
    static void Layout(int w)
    {
        var items = Items(); int level = 0, inner = Math.Min(w - 2, 120) - 4, bar; string r = Rail;
        Func<int, int, int> need = (l, k) => { int m = 0; for (int s = 0; s < items.Count; s += k) m = Math.Max(m, items.Skip(s).Take(k).Sum(x => x.Width(l) + 1) + 2 * (Math.Min(k, items.Count - s) - 1)); return m; };
        int per = items.Count; for (; ; ) { bar = 0; for (level = 0; level < 3; level++) { bar = (inner - need(level, per)) / per; if (bar >= 4) break; } if (bar >= 4 || per <= 2) break; per = per > 3 ? 3 : 2; }
        level = Math.Min(level, 2); bar = Math.Max(2, Math.Min(12, bar));
        string now = Clock("HH:mm"), date = Clock("ddd d MMM");
        Add(L().Sp(2).T(r, "\u2554\u2550 ").B(Text, now).Sp(1).R(r, '\u2550', inner - now.Length - date.Length - 4).Sp(1).T(Soft, date).T(r, " \u2550\u2557"));
        for (int s = 0; s < items.Count; s += per)
        {
            var o = L().Sp(2).T(r, "\u2551 "); int k = 0;
            foreach (var x in items.Skip(s).Take(per)) { int at = Cut(x.Share, bar); if (k++ > 0) o.Sp(2); o.T(Soft, level == 0 ? x.Label : x.Short).Sp(1).R(Hot(x, Text), '\u25A0', at).R("5E7A1C", '\u25A1', bar - at).Sp(1).B(Hot(x, Text), x.Text(level)); }
            Add(o.To(4 + inner).T(r, " \u2551"));
        }
        Line p = Where(shown, Soft, Text), g = Git(false, Text, Soft), last = L().Sp(2).T(r, "\u255A\u2550 "); int tail = rightLen > 0 ? rightLen + 2 : 0;
        if (p.N + (g.N > 0 ? g.N + 4 : 0) + tail > inner - 1)
        {
            if (g.N + tail + 1 > inner) g = Git(true, Text, Soft);
            if (g.N + tail == 0) last.R(r, '\u2550', inner - 1); else { last.Add(g).Sp(g.N > 0 ? 1 : 0).R(r, '\u2550', inner - (g.N > 0 ? 2 : 1) - g.N - tail); if (tail > 0) last.Sp(1).Raw(right, rightLen).Sp(1); }
            Add(last.To(4 + inner).T(r, "\u2550\u255D")); Add(L().Sp(2).Add(p)); return;
        }
        last.Add(p); if (g.N > 0) last.T(r, " \u2550\u2550 ").Add(g); last.Sp(1).R(r, '\u2550', 3 + inner - last.N - tail); if (tail > 0) last.Sp(1).Raw(right, rightLen).Sp(1);
        Add(last.R(r, '\u2550', 5 + inner - last.N).T(r, "\u255D"));
    }''',js="(n,k,low,c)=>c(low||'0C2E0D','■'.repeat(k))+c('5E7A1C','□'.repeat(n-k))")

D['mecha']=dict(mark='▸',pre='',hello='Pilot {who}, link ready',sub='good {part}',font=None,cs=r'''
    // Cockpit read-outs in two lines, slanted cells as bars, orange dividers.
    static void Layout(int w)
    {
        var items = Items(); int cols = (items.Count + 1) / 2, left = 9, level = 0, cell; if (w >= 150) cols = items.Count; else if (w < 56) cols = w < 40 ? 1 : 2;
        cell = Math.Min(38, (w - 2 - left - 2 - 3 * (cols - 1)) / cols); int name, val, bar;
        for (; ; level++) { name = items.Max(x => (level == 0 ? x.Label : x.Short).Length); val = items.Max(x => x.Text(level).Length); bar = cell - name - val - 2; if (bar >= 5 || level == 2) break; }
        if (bar < 2) bar = 2;
        for (int s = 0, r = 0; s < items.Count; s += cols, r++)
        {
            var o = L().Sp(2); if (r == 0) o.B(Text, Clock("HH:mm")); else o.T(Dim, Clock("d MMM")); o.To(2 + left).T(Rail, "\u2503 "); int k = 0;
            foreach (var x in items.Skip(s).Take(cols))
            {
                int at = Cut(x.Share, bar), from = o.N; if (k++ > 0) { o.T(Rail, " \u2503 "); from += 3; } string v = x.Text(level);
                o.T(Dim, level == 0 ? x.Label : x.Short).To(from + name + 1).R(Hot(x, Orange), '\u25B0', at).R(Off, '\u25B1', bar - at).To(from + name + 1 + bar + 1 + val - v.Length).T(Hot(x, Text), v);
            }
            Add(o);
        }
        Gap(); Place(w, lens[0], Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Rail, " \u2503 "), null);
    }''',js="(n,k,low,c)=>c(low||'A8FF3E','▰'.repeat(k))+c(OFF,'▱'.repeat(n-k))")

D['kapow']=dict(mark='★',pre='',hello='Good {part}, {who}!',sub='meanwhile, in the terminal...',font=('Cascadia Mono',11,'semi-bold'),cs=r'''
    // Speech bubbles for the readings, printed ink that thins out into dots for the bars.
    static void Layout(int w)
    {
        var items = Items(); int level, tile = Fit(items, w - 12, 3, out level), i = 0; string[] ink = { "0046C7", "D9002A" };
        var a = L().Sp(2).Cap("D9002A", "FFFFFF", Clock("HH:mm"), true).Sp(1); var b = L().Sp(10);
        foreach (var x in items)
        {
            int n = tile, at = Cut(x.Share, n); string c = Hot(x, ink[i % 2]); if (i++ > 0) { a.Sp(1); b.Sp(3); }
            string v = x.Text(level), m = x.Name(tile, level); a.Cap("FFFFFF", L().T(Dim, m).Sp(tile - m.Length - v.Length).B(Hot(x, Text), v));
            b.Sp(i == 1 ? 1 : 0); for (int k = 0; k < n; k++) b.T(c, k < at - 1 ? "\u2588" : k == at - 1 ? "\u2593" : k == at ? "\u2592" : k == at + 1 ? "\u2591" : " ");
        }
        Add(a); Add(b); Gap(); bool wide = shown.Length + 4 <= w;
        Place(w, a.N, wide ? L().Cap("141414", Where(shown, "E6D27A", "FFD11A")) : Where(shown, Dim, Text), f => { var g = Git(f, wide ? "FFFFFF" : "0046C7", wide ? "CFE0FF" : Soft); return g.N == 0 || !wide ? g : L().Cap("0046C7", g); }, L().Sp(1), null);
    }''',js="(n,k,low,c)=>c(low||ITEM(['0046C7','D9002A']),('█'.repeat(Math.max(0,k-1))+'▓▒░').slice(0,n))+' '.repeat(Math.max(0,n-Math.max(0,k-1)-3))")

D['mochi']=dict(mark='♥',pre='',hello='hi {who} (=^.^=)',sub='have a soft {part}',font=None,cs=r'''
    // A small cat keeps an eye on the computer: relaxed, busy, or upset after a failed command. Hearts as bars.
    static readonly string[] Sweet = { "F0628F", "E58A2E", "3FA383", "7E7FD8", "D06BC0" };
    static void Layout(int w)
    {
        var items = Items(); int level, left = 10, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0; bool busy = items[0].Share > 0.6;
        var a = L().Sp(2).B(state == Fail ? Red : Orange, state == Fail ? "(=;.;=)" : busy ? "(=o.o=)" : "(=^.^=)").To(2 + left); var b = L().Sp(3).B(Text, Clock("HH:mm")).To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile); string c = Hot(x, Sweet[i % 5]); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
            a.Add(Pair(x, tile, level, Dim, Text)); b.R(c, '\u2665', at).R(Off, '\u2665', tile - at);
        }
        Add(a); Add(b); Gap(); bool wide = shown.Length + 4 <= w;
        Place(w, a.N, wide ? L().Cap(Surface, Where(shown, Dim, Text)) : Where(shown, Dim, Text), f => { var g = Git(f, Orange, Soft); return g.N == 0 || !wide ? g : L().Cap("FFD0DE", g); }, L().Sp(1), null);
    }''',js="(n,k,low,c)=>c(low||ITEM(['F0628F','E58A2E','3FA383','7E7FD8','D06BC0']),'♥'.repeat(k))+c(OFF,'♥'.repeat(n-k))")

D['boba']=dict(mark='●',pre='',hello='Good {part}, {who}',sub='one large, extra pearls',font=None,cs=r'''
    // Every reading is a drink in its own flavour; the pearls inside show how full it is. Labels sit under the cups.
    static readonly string[] Tea = { "DDB58C", "BFD19C", "D3BEE0", "F2BFB0", "EBCB85" };
    static void Layout(int w)
    {
        var items = Items(); int level, left = 8, gap = 2, tile = Fit(items, w - 2 - left, gap, out level), i = 0; bool wide = shown.Length + 4 <= w;
        Place(w, 0, wide ? L().Cap(Surface, Where(shown, Dim, Text)) : Where(shown, Dim, Text), f => { var g = Git(f, Orange, Soft); return g.N == 0 || !wide ? g : L().Cap("EACFAE", g); }, L().Sp(1), null); Gap();
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
        foreach (var x in items)
        {
            int n = tile - 2, at = Cut(x.Share, n); string t = x.Low ? "EFA08C" : Tea[i % 5]; if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
            var p = L(); for (int k = 0; k < n; k++) p.T(k < at ? "4A2A1C" : "FBF3E6", k < at ? "\u25CF" : "\u00B7"); a.Cap(t, p); b.Add(Pair(x, tile, level, Dim, Text));
        }
        Add(a); Add(b);
    }''',js="(n,k,low,c)=>{const t=low?'EFA08C':ITEM(['DDB58C','BFD19C','D3BEE0','F2BFB0','EBCB85']);k=Math.min(k,n-2);return (round?`\\x1b[38;2;${rgb(t)}m\\ue0b6`:' ')+`\\x1b[48;2;${rgb(t)}m`+c('4A2A1C','●'.repeat(k))+c('FBF3E6','·'.repeat(n-2-k))+'\\x1b[49m'+(round?`\\x1b[38;2;${rgb(t)}m\\ue0b4\\x1b[39m`:' ')}")

D['groove']=dict(mark='◉',pre='',hello='Good {part}, {who}',sub='side A is playing',font=None,cs=r'''
    // Volume ramps that rise to the right in the colours of the stripes, and one long stripe under everything.
    static readonly string[] Stripe = { "D9482B", "F08A24", "F4BF3A", "E8D3A4", "3FA796" };
    static void Layout(int w)
    {
        var items = Items(); int level, left = w < 84 ? 7 : 11, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        Place(w, 0, Where(shown, Dim, Text), f => Git(f, Orange, Soft), L().T(Stripe[4], "  \u25CF "), null); Gap();
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock(w < 84 ? "d MMM" : "ddd d MMM")).To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
            for (int k = 0; k < tile; k++) a.T(k < at ? (x.Low ? Red : Stripe[k * 5 / tile]) : Off, ((char)(0x2581 + k * 7 / Math.Max(1, tile - 1))).ToString()); b.Add(Pair(x, tile, level, Dim, Text));
        }
        Add(a); Add(b); var s = L().Sp(2); int n = b.N - 2; for (int k = 0; k < 5; k++) s.R(Stripe[k], '\u2501', n * (k + 1) / 5 - n * k / 5); Add(s);
    }''',js="(n,k,low,c)=>[...Array(n).keys()].map(i=>c(i<k?low||['D9482B','F08A24','F4BF3A','E8D3A4','3FA796'][Math.floor(i*5/n)]:OFF,String.fromCharCode(0x2581+Math.floor(i*7/Math.max(1,n-1))))).join('')")

D['ukiyo']=dict(mark='●',pre='',hello='Good {part}, {who}',sub='calm sea, steady hands',font=None,cs=r'''
    // The time is a red seal of two rows, like the signature on a print. Brush strokes as bars, with the sun at the tip.
    static void Layout(int w)
    {
        var items = Items(); int level, left = 10, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        var a = L().Sp(2).On("B9301A", "FBF3E2", " " + Clock("HH:mm") + " ", true).To(2 + left); var b = L().Sp(2).On("B9301A", "F6D9C8", " " + Clock("dd.MM") + " ").To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile - 1); if (i++ > 0) { a.Sp(gap); b.Sp(gap); }
            a.Add(Pair(x, tile, level, Dim, Text)); b.R(Hot(x, "2C6590"), '\u2582', at).T(Orange, "\u25CF").R("A9B9BA", '\u2582', tile - 1 - at);
        }
        Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Git(f, "1B4F86", Soft), L().T(Rail, "  \u25E0\u25E0  "), null);
    }''',js="(n,k,low,c)=>c(low||'2C6590','▂'.repeat(Math.min(k,n-1)))+c('B9301A','●')+c('A9B9BA','▂'.repeat(n-1-Math.min(k,n-1)))")

D['station']=dict(mark='→',pre='',hello='Good {part}, {who}',sub='the next train leaves from this terminal',font=None,turns=True,cs=r'''
    // A departure board: clock and git branch on flaps, which turn over when the branch changes. Below them the stops of a line for every reading, the filled ones are behind the train.
    const string Board = "33444C", Flap = "50656E", Ink = "F7F8F2", Amber = "F9CB78", Quiet = "C3D0D1", Passed = "7FD9C4", Ahead = "71868D", Alert = "FFB3A0";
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
    }''',js="(n,k,low,c)=>[...Array(n).keys()].map(i=>i<k?c(low||'2FA58F',i%3?'━':'●'):c(OFF,i%3?'─':'○')).join('')")

D['cassette']=dict(mark='▸',pre='',hello='Side A, {who}',sub='good {part}, press play',font=None,turns=True,cs=r'''
    // A tape deck: a level meter for every reading and a tape with the git branch on its label. Another branch slides in as a new tape. Files that are not committed yet turn on REC.
    const string Shell = "B5432E", Reel = "FFF6E2", Paper = "FFF9EC", Pen = "2A2344", Rec = "B3202B", Low1 = "2F9185", Mid1 = "D1901A", High1 = "DB5636";
    // The new tape pushes the old one out.
    static string Slid(string t)
    {
        int n = Math.Max(t.Length, 10); t = t.PadRight(n); if (turn < 0) return t;
        return (oldBranch.PadRight(n).Substring(0, n) + "  " + t).Substring((n + 2) * turn / 8, n);
    }
    static Line Tape(bool brief, int w)
    {
        if (branch == "" || brief && Math.Max(branch.Length, 10) + venv.Length + rightLen + 22 > w) return Git(brief, Orange, Soft); string note; if (brief || hideNote || !notes.TryGetValue(dir, out note)) note = "";
        var o = L().T(Shell, "\uE0B6").On(Shell, Reel, "\u25CF ").On(Paper, Pen, " " + Slid(branch) + " ", true).On(Shell, Reel, " \u25CF").T(Shell, "\uE0B4");
        if (note != "") { if (note.IndexOf("changed") > 0) o.Sp(2).T(Rec, "\u25CF ").B(Rec, "REC"); o.Sp(2).T(Soft, note); }
        if (venv != "") o.Sp(2).T(Soft, venv); if (admin) o.Sp(2).T(Orange, "admin"); return o;
    }
    static void Layout(int w)
    {
        var items = Items(); int level, left = 8, gap = 3, tile = Fit(items, w - 2 - left, gap, out level), i = 0;
        var a = L().Sp(2).B(Text, Clock("HH:mm")).To(2 + left); var b = L().Sp(2).T(Dim, Clock("d MMM")).To(2 + left);
        foreach (var x in items)
        {
            int at = Cut(x.Share, tile), p = tile * 6 / 10, q = tile * 85 / 100; if (i++ > 0) { a.Sp(gap); b.Sp(gap); } a.Add(Pair(x, tile, level, Dim, Text));
            b.R(Hot(x, Low1), '\u258C', Math.Min(at, p)).R(Hot(x, Mid1), '\u258C', Math.Min(at, q) - p).R(Hot(x, High1), '\u258C', at - q).R(Off, '\u258C', tile - at);
        }
        Add(a); Add(b); Gap(); Place(w, a.N, Where(shown, Dim, Text), f => Tape(f, w), L().Sp(2), null);
    }''',js="(n,k,low,c)=>{const p=Math.floor(n*.6),q=Math.floor(n*.85),b=(h,m)=>m>0?c(h,'▌'.repeat(m)):'';return b(low||'2F9185',Math.min(k,p))+b(low||'D1901A',Math.min(k,q)-p)+b(low||'DB5636',k-q)+b(OFF,n-k)}")
