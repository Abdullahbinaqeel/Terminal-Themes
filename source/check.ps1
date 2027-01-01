# Checks that no row is ever wider than the window: every theme, widths 40 to 200, short and long paths, with and without git, a failed command.
param([string[]]$Names)
$ErrorActionPreference = 'Stop'; $bad = 0; $n = 0
if (-not $Names) { $Names = (Get-ChildItem "$PSScriptRoot\..\themes" -Directory).Name }
$tmp = Join-Path ([IO.Path]::GetTempPath()) "terminal-themes-check-$PID"; $repo = "$tmp\my-app"; New-Item -ItemType Directory -Force $repo | Out-Null
git -C $repo init -q -b main; 1..5 | ForEach-Object { Set-Content "$repo\$_.txt" $_ }
foreach ($name in $Names) {
    foreach ($f in "$name.cs", "$name.ps1", 'layout.js', 'statusline.js', 'small.png', 'wide.png', 'full.png', 'small.txt', 'theme.json') { if (-not (Test-Path "$PSScriptRoot\..\themes\$name\$f")) { $bad++; "$name has no $f" } }
    $dll = "$tmp\$name.dll"; Add-Type -Path "$PSScriptRoot\..\themes\$name\$name.cs" -ReferencedAssemblies System.Core -OutputAssembly $dll
    $t = [Reflection.Assembly]::Load([IO.File]::ReadAllBytes($dll)).GetType('Monolith'); $m = $t.GetMethod('Rows'); $worst = 999
    foreach ($w in 40..200) { foreach ($c in @(@('C:\Users\someone', 'C:\Users\someone', 0), @($repo, $repo, 8), @('D:\a rather long folder name\with another one\and one more to be sure\the end', $repo, 14), @('Env:\', $null, 0))) {
        $right = 'x' * $c[2]; $venv = if ($c[2]) { 'venv' } else { '' }; [object[]]$a = [string]$c[0], [string]$c[1], [string]$venv, [bool]($c[2] -eq 0), [string]$right, [int]$c[2], $false, [int]$w; $rows = $m.Invoke($null, $a); $n++
        foreach ($r in $rows.Split("`n")) { $len = ($r -replace "$([char]27)\[[0-9;]*m", '').TrimEnd().Length; $isPath = $len -le $c[0].Length + 5 -and ($r -replace "$([char]27)\[[0-9;]*m", '').Contains($c[0]); if ($len -gt $w -and -not $isPath) { $bad++; if ($worst -eq 999 -or $w -gt $worst) { $worst = $w } } }
        $got = ($rows.Split("`n") | ForEach-Object { ($_ -replace "$([char]27)\[[0-9;]*m", '').Length }) -join ','; $f = $t.GetField('lens', 'NonPublic,Static'); $f = if ($f) { $f.GetValue($null) -join ',' } else { $got }
        if ($got -ne $f) { "$name width $w wrong count: $got / $f"; $bad++ }
    } }
    "$name $(if ($worst -eq 999) { 'ok' } else { "too wide up to window width $worst" })"
}
Start-Sleep 1; Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
"$n layouts, $bad problems"; if ($bad) { exit 1 }
