# Checks that the Mac draws exactly what Windows draws: every theme, many widths, paths, readings and git states, compared character by character.
param([string[]]$Names)
$ErrorActionPreference = 'Stop'; $root = Split-Path $PSScriptRoot; if (-not $Names) { $Names = (Get-ChildItem "$root\themes" -Directory).Name }
$tmp = Join-Path ([IO.Path]::GetTempPath()) "terminal-themes-same-$PID"; New-Item -ItemType Directory -Force $tmp | Out-Null
$use = $null; $all = foreach ($n in $Names) {
    $s = [IO.File]::ReadAllText("$root\themes\$n\$n.cs"); $at = $s.IndexOf('public static class Monolith'); if (-not $use) { $use = $s.Substring(0, $at) }
    $s = $s.Substring($at).Replace('DateTime.Now', 'Fixed.Now').Replace('static List<Item> Items()', 'static List<Item> Items() { return Fixed.Items.Select(x => new Item { Label = x[0], Short = x[1], Value = x[2], Unit = x[3], Share = double.Parse(x[4], System.Globalization.CultureInfo.InvariantCulture), Low = x[5] == "1" }).ToList(); } static List<Item> RealItems()')
    $s = $s.Replace('if (branch != "") StartGit(dir);', '').Replace('branch = dir != "" ? Branch(dir) : "";', 'branch = Fixed.Branch; notes[dir] = Fixed.Note;')
    $s = $s.Replace('turn = root != "" && root == lastRoot && branch != lastBranch ? 0 : -1; oldBranch = lastBranch;', 'turn = Fixed.Turn; oldBranch = Fixed.Old;')
    "namespace T_$($n.Replace('-', '_')) {`n$s`n}"
}
$fixed = 'public static class Fixed { public static DateTime Now = new DateTime(2026, 3, 7, 9, 5, 0); public static int Turn = -1; public static string Branch = "", Note = "", Old = ""; public static List<string[]> Items = new List<string[]>(); }'
$asm = Add-Type -TypeDefinition ($use + $fixed + ($all -join "`n")) -ReferencedAssemblies System.Core -PassThru; $F = $asm | Where-Object Name -eq 'Fixed'
$a = @(@('cpu', 'cpu', '37%', '', '0.37', '0'), @('memory', 'mem', '3.2 GB', ' free', '0.79', '0'), @('C:', 'C:', '15 GB', ' free', '0.85', '0'))
$b = @(@('cpu', 'cpu', '96%', '', '0.96', '1'), @('memory', 'mem', '0.9 GB', ' free', '0.95', '1'), @('C:', 'C:', '15 GB', ' free', '0.5', '0'), @('D:', 'D:', '118 GB', ' free', '0.002', '0'), @('charging', 'bat', '100%', '', '1', '0'))
$c = @(, @('cpu', 'cpu', '...', '', '0', '0')); $E = [string][char]27; $cases = @()
foreach ($i in $a, $b, $c) { foreach ($p in @(@('C:\Users\someone', '', '', '', '', 0, $true), @('D:\work\my-app', 'main', '3 changed, 1 to push', 'venv', "$E[1mtook$E[22m", 4, $false), @('D:\a rather long folder name\with another one\and one more to be sure\the end', 'feature/long-branch-name', '12 changed', '', '', 0, $true), @('C:\', 'main', '', '', 'xxxx', 4, $true))) { $cases += , @($i, $p) } }
$widths = @(30..60) + @(64, 70, 76, 83, 84, 89, 90, 97, 104, 112, 120, 133, 149, 150, 171, 200)
foreach ($n in $Names) {
    $t = $asm | Where-Object { $_.Namespace -eq "T_$($n.Replace('-', '_'))" -and $_.Name -eq 'Monolith' }; $m = $t.GetMethod('Rows'); $list = New-Object Collections.Generic.List[string]
    foreach ($k in $cases) {
        $F::Items.Clear(); foreach ($x in $k[0]) { $F::Items.Add([string[]]$x) }; $p = $k[1]; $F::Branch = $p[1]; $F::Note = $p[2]
        foreach ($w in $widths) { try { $list.Add($m.Invoke($null, [object[]]@([string]$p[0], [string]$p[0], [string]$p[3], [bool]$p[6], [string]$p[4], [int]$p[5], $false, [int]$w))) } catch { $list.Add('error') } }
    }
    # the pictures of a change of branch, for the themes that have them
    if ($t.GetField('turn', [Reflection.BindingFlags]'NonPublic,Static')) { foreach ($o in '', 'main', 'feature/a-rather-long-name') { foreach ($i in 0..8) { foreach ($k in $cases[1], $cases[6]) {
        $F::Items.Clear(); foreach ($x in $k[0]) { $F::Items.Add([string[]]$x) }; $p = $k[1]; $F::Branch = $p[1]; $F::Note = $p[2]; $F::Turn = $i; $F::Old = $o
        foreach ($w in $widths) { try { $list.Add($m.Invoke($null, [object[]]@([string]$p[0], [string]$p[0], [string]$p[3], [bool]$p[6], [string]$p[4], [int]$p[5], $false, [int]$w))) } catch { $list.Add('error') } }
    } } }; $F::Turn = -1; $F::Old = '' }
    [IO.File]::WriteAllText("$tmp\$n.txt", ($list -join [string][char]0))
}
$json = @{ widths = $widths; cases = @($cases | ForEach-Object { @{ items = $_[0]; at = $_[1] } }) } | ConvertTo-Json -Depth 8 -Compress
[IO.File]::WriteAllText("$tmp\cases.json", $json); node "$PSScriptRoot\same.js" $tmp; $code = $LASTEXITCODE; Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue; exit $code
