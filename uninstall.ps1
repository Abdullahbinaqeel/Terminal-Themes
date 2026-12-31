# Puts your own look back and removes Terminal Themes. Themes you saved yourself are kept.
# Usually run as:  theme uninstall
param([string]$Root = $PSScriptRoot, [string[]]$ProfilePath, [switch]$Yes)
if (-not (Test-Path "$Root\theme.js") -or (Test-Path "$Root\source")) { Write-Host '  This is not an installed copy. Run: theme uninstall'; return }
if (-not $Yes -and (Read-Host '  Remove Terminal Themes and put your own look back? [y/N]') -notmatch '^\s*y') { Write-Host '  Nothing was changed.'; return }

node "$Root\theme.js" off
if ($LASTEXITCODE) { Write-Host '  Stopped, so nothing was removed.'; return }

if (-not $ProfilePath) { $docs = [Environment]::GetFolderPath('MyDocuments'); $ProfilePath = 'WindowsPowerShell', 'PowerShell' | ForEach-Object { "$docs\$_\Microsoft.PowerShell_profile.ps1" } }
foreach ($p in $ProfilePath) {
    if (-not (Test-Path $p)) { continue }
    $b = [IO.File]::ReadAllBytes($p); $enc = [Text.Encoding]::GetEncoding(28591)
    if ($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254) { $enc = [Text.Encoding]::Unicode } elseif ($b.Length -ge 2 -and $b[0] -eq 254 -and $b[1] -eq 255) { $enc = [Text.Encoding]::BigEndianUnicode }
    $old = $enc.GetString($b); $new = [regex]::Replace($old, '(?s)# >>> terminal-themes >>>.*?# <<< terminal-themes <<<(\r?\n)?', '')
    if ($new -eq $old) { continue }
    if ($new.Trim()) { [IO.File]::WriteAllBytes($p, $enc.GetBytes($new)) } else { Remove-Item $p }
}

# Our own files only; backup\ (your first settings) and themes you saved stay
$own = @(Get-ChildItem "$Root\themes" -Directory | Where-Object { -not (Test-Path "$($_.FullName)\theme.json") -or (Get-Content "$($_.FullName)\theme.json" -Raw) -notmatch '"builtin": true' })
Get-ChildItem "$Root\themes" -Directory | Where-Object { $_.FullName -notin $own.FullName } | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
foreach ($f in 'theme.js', 'vscode.js', 'load.ps1', 'Themes.html', 'LICENSE', 'state.json', 'current.txt', 'screenshots', 'uninstall.ps1') { Remove-Item "$Root\$f" -Recurse -Force -ErrorAction SilentlyContinue }
Remove-Item Function:\theme -ErrorAction SilentlyContinue
Write-Host "  Removed. Open a new tab."
if ($own.Count) { Write-Host "  Kept the themes you saved: $Root\themes" }
Write-Host "  A copy of your first settings, and files still in use by open tabs, are in $Root. You can delete that folder when all tabs are closed."
