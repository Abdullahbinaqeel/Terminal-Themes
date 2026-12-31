# Installs Terminal Themes for the current user. No administrator rights needed.
#   npx terminal-themes
#   irm https://raw.githubusercontent.com/Abdullahbinaqeel/Terminal-Themes/main/install.ps1 | iex
# or, from a downloaded copy:
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 [-Theme lily] [-NoClaude]
# Running it again updates the themes and keeps the ones you saved yourself.
param([string]$Theme, [switch]$NoClaude, [string]$Root = "$HOME\.terminal-themes", [string[]]$ProfilePath)

function Install-TerminalThemes($Source, $Theme, $NoClaude, $Root, $ProfilePath) {
    $ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'
    $say = { param($t) Write-Host "  $t" }
    & $say ''; & $say 'Terminal Themes'

    $node = Get-Command node -ErrorAction SilentlyContinue
    if (-not $node) { & $say 'Node.js is needed first. Install it with:  winget install OpenJS.NodeJS.LTS'; & $say 'Then open a new tab and run this again.'; return }
    if ([int]((& node -v) -replace '^v(\d+).*', '$1') -lt 18) { & $say 'Node.js 18 or newer is needed. Update it with:  winget upgrade OpenJS.NodeJS.LTS'; return }

    # Files: from this folder, or downloaded
    $temp = $null
    try {
        if (-not $Source -or -not (Test-Path "$Source\themes")) {
            & $say 'Downloading (about 20 MB)...'
            $temp = Join-Path ([IO.Path]::GetTempPath()) ('terminal-themes-' + [Guid]::NewGuid().ToString('N')); New-Item -ItemType Directory $temp | Out-Null
            [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
            Invoke-WebRequest 'https://github.com/Abdullahbinaqeel/Terminal-Themes/archive/refs/heads/main.zip' -OutFile "$temp\main.zip" -UseBasicParsing
            Expand-Archive "$temp\main.zip" "$temp\files"
            $Source = (Get-ChildItem "$temp\files" -Directory | Select-Object -First 1).FullName
        }
        if ([IO.Path]::GetFullPath($Source).TrimEnd('\') -ne [IO.Path]::GetFullPath($Root).TrimEnd('\')) {
            New-Item -ItemType Directory -Force $Root, "$Root\themes", "$Root\screenshots" | Out-Null
            foreach ($f in 'theme.js', 'vscode.js', 'load.ps1', 'uninstall.ps1', 'Themes.html', 'LICENSE') { Copy-Item "$Source\$f" $Root -Force }
            Copy-Item "$Source\screenshots\*" "$Root\screenshots" -Recurse -Force
            Copy-Item "$Source\themes\*" "$Root\themes" -Recurse -Force
            # Downloaded files can all carry the same old date. A new one makes each theme compile its fresh version.
            foreach ($t in Get-ChildItem "$Source\themes" -Directory) {
                Get-ChildItem "$Root\themes\$($t.Name)" -Filter *.dll | Remove-Item -Force -ErrorAction SilentlyContinue
                Get-ChildItem "$Root\themes\$($t.Name)" -Filter *.cs | ForEach-Object { $_.LastWriteTime = Get-Date }
            }
        }
        Get-ChildItem $Root -Recurse -File -Include *.ps1, *.ps1xml, *.cs, *.js, *.html | Unblock-File
    } finally { if ($temp -and (Test-Path $temp)) { Remove-Item $temp -Recurse -Force } }

    # Windows PowerShell 5 blocks profile scripts until the user allows them (PowerShell 7 allows them from the start)
    if (-not $ProfilePath) {
        $docs = [Environment]::GetFolderPath('MyDocuments'); $ProfilePath = @()
        $list = "@(Get-ExecutionPolicy -List | Where-Object { `$_.Scope -ne 'Process' -and `$_.ExecutionPolicy -ne 'Undefined' } | ForEach-Object { [string]`$_.ExecutionPolicy }) + 'Restricted' | Select-Object -First 1"
        $policy = [string](powershell.exe -NoProfile -Command $list); $ok = $policy -notin 'Restricted', 'AllSigned'
        if (-not $ok) {
            & $say "Windows does not let PowerShell load a profile on this PC yet (policy: $policy). The prompt needs that."
            if ((Read-Host '  Allow it for your user only (RemoteSigned)? [Y/n]') -notmatch '^\s*n') {
                powershell.exe -NoProfile -Command 'try { Set-ExecutionPolicy RemoteSigned -Scope CurrentUser -Force -ErrorAction Stop } catch {}'
                $policy = [string](powershell.exe -NoProfile -Command $list); $ok = $policy -notin 'Restricted', 'AllSigned'
                if (-not $ok) { & $say 'It is set by your organization and could not be changed.' }
            }
            if (-not $ok) { & $say 'Going on without the prompt in Windows PowerShell. Colours and backgrounds will work.' }
        }
        if ($ok) { $ProfilePath += "$docs\WindowsPowerShell\Microsoft.PowerShell_profile.ps1" }
        if ($PSVersionTable.PSVersion.Major -ge 6 -or (Get-Command pwsh -ErrorAction SilentlyContinue)) { $ProfilePath += "$docs\PowerShell\Microsoft.PowerShell_profile.ps1" }
    }

    # One marked block in the PowerShell profile. Everything else in it stays as it is.
    $where = if ($Root -eq "$HOME\.terminal-themes") { '$HOME\.terminal-themes' } else { $Root -replace '([`$"])', '`$1' }
    $block = "# >>> terminal-themes >>>  (to remove: theme uninstall)`r`nif (Test-Path `"$where\load.ps1`") { . `"$where\load.ps1`" }`r`n# <<< terminal-themes <<<"
    foreach ($p in $ProfilePath) {
        $enc = [Text.Encoding]::GetEncoding(28591); $old = ''      # keeps every byte of the profile as it was
        if (Test-Path $p) {
            $b = [IO.File]::ReadAllBytes($p)
            if ($b.Length -ge 2 -and $b[0] -eq 255 -and $b[1] -eq 254) { $enc = [Text.Encoding]::Unicode } elseif ($b.Length -ge 2 -and $b[0] -eq 254 -and $b[1] -eq 255) { $enc = [Text.Encoding]::BigEndianUnicode }
            $old = $enc.GetString($b)
        } else { New-Item -ItemType Directory -Force (Split-Path $p) | Out-Null }
        $mine = '(?s)# >>> terminal-themes >>>.*?# <<< terminal-themes <<<'
        $new = if ($old -match $mine) { [regex]::Replace($old, $mine, [Text.RegularExpressions.MatchEvaluator] { $block }) } else { $old + $(if ($old -and -not $old.EndsWith("`n")) { "`r`n" }) + $block + "`r`n" }
        if ($new -ne $old) { [IO.File]::WriteAllBytes($p, $enc.GetBytes($new)) }
    }

    # Sets up the "theme" command for this tab too, without changing its prompt
    $global:TerminalThemes = $Root
    function global:theme { if ($args.Count -and $args[0] -eq 'uninstall') { & "$TerminalThemes\uninstall.ps1"; return }; node "$TerminalThemes\theme.js" @args }
    if ($NoClaude) { theme claude off }
    if (-not $Theme -and (Test-Path "$Root\current.txt")) { theme vscode; & $say 'Updated. Open a new tab to see it.'; return }
    if ($Theme) { theme use $Theme } else { & $say 'Installed. Open a new tab, then try one:'; & $say ''; & $say '  theme random         a surprise'; & $say '  theme gallery        see all of them'; & $say '  theme use lily       pick one'; & $say '' }
}
Install-TerminalThemes $PSScriptRoot $Theme $NoClaude $Root $ProfilePath
