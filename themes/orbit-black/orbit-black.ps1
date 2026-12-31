# orbit-black: ringed planet in pale gold
# Built by source\build.py - change the design there, not here.
# ASCII-only on purpose: Windows PowerShell 5.1 misreads UTF-8 files without a BOM.

$global:Mono = @{
    E = [string][char]27; Fancy = $env:WT_SESSION -or ($env:TERM_PROGRAM -eq 'vscode' -and $Host.Name -eq 'ConsoleHost'); Code = $env:TERM_PROGRAM -eq 'vscode'; Hello = ''; Art = $null; Full = $null; Up = 0; Plain = $false; LastId = 0; Admin = $false
    L = [string][char]0xE0B6; R = [string][char]0xE0B4      # capsule ends, drawn by Windows Terminal itself
    On = [string][char]0x2501; Off = [string][char]0x2500; Dot = [string][char]0x00B7; Mark = [string][char]0x203A; Pre = [string]([string][char]0x2570+[string][char]0x2500+[string][char]0x0020); Rail = '695D45'
    Soft = 'F5E9D2'; Dim = 'BEB29A'; Faint = 'BEB29A'; Orange = 'E9CF9A'; Red = 'FF9A8E'; Surface = '1A1711'; FailInk = 'FFFFFF'; FailBack = 'B3262B'
}
# The helper that draws the info rows. Compiled again only when its source changes.
if ($Mono.Fancy) {
    try {
        $cs = Get-Item "$PSScriptRoot\orbit-black.cs" -ErrorAction Stop
        $dll = "$PSScriptRoot\orbit-black-$($cs.LastWriteTimeUtc.Ticks)-$($PSVersionTable.PSVersion.Major).dll"
        if (-not (Test-Path $dll)) {
            # built under its own name first, so tabs opened at the same moment don't get in each other's way
            $new = "$PSScriptRoot\build-$PID.dll"
            $refs = if ($PSVersionTable.PSVersion.Major -lt 6) { @{ ReferencedAssemblies = 'System.Core' } } else { @{} }   # PowerShell 7 finds them itself
            Add-Type -Path $cs.FullName -OutputAssembly $new -ErrorAction Stop @refs
            try { [IO.File]::Move($new, $dll) } catch { if (-not (Test-Path $dll)) { throw }; try { [IO.File]::Delete($new) } catch {} }
        }
        [void][Reflection.Assembly]::LoadFrom($dll)
    } catch { $Mono.Fancy = $false }
}
$env:VIRTUAL_ENV_DISABLE_PROMPT = '1'   # the prompt shows the venv name itself

try { $Mono.Admin = (New-Object Security.Principal.WindowsPrincipal ([Security.Principal.WindowsIdentity]::GetCurrent())).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator) } catch {}

function global:Format-Mono([string]$hex, [string]$text) {
    $n = [Convert]::ToInt32($hex, 16); "$($Mono.E)[38;2;$($n -shr 16);$(($n -shr 8) -band 255);$($n -band 255)m$text$($Mono.E)[39m"
}

function global:prompt {
    $ok = $?; $code = $global:LASTEXITCODE; $e = $Mono.E
    $loc = $ExecutionContext.SessionState.Path.CurrentLocation
    $isFs = $loc.Provider.Name -eq 'FileSystem'; $path = $loc.Path
    $state = if ($ok) { $Mono.Orange } else { $Mono.Red }
    $w = 0; if (-not [Console]::IsOutputRedirected) { try { $w = [Console]::WindowWidth - 1 } catch {} }
    if (-not $Mono.Fancy -or $w -lt 30) { $Mono.Up = 0; $global:LASTEXITCODE = $code; return "`n$(Format-Mono $Mono.Dim $path) $(Format-Mono $state '>') " }

    $right = ''; $rightLen = 0; $last = Get-History -Count 1
    if ($last -and $last.Id -ne $Mono.LastId) {
        $s = ($last.EndExecutionTime - $last.StartExecutionTime).TotalSeconds; $Mono.LastId = $last.Id
        if ($Mono.Code -and $last.CommandLine -match '^\s*(clear|cls|clear-host)\s*$') { Show-MonoHello $Mono.Hello }
        $took = if ($s -ge 60) { '{0}m {1}s' -f [Math]::Floor($s / 60), [Math]::Floor($s % 60) } elseif ($s -ge 2) { '{0:0.0}s' -f $s }
        if ($took) { $right += [Monolith]::Capsule((Format-Mono $Mono.Soft $took), $Mono.Surface); $rightLen += $took.Length + 2 }
    }
    if (-not $ok) { if ($right) { $right += ' '; $rightLen++ }; $right += [Monolith]::Capsule("$e[1m$(Format-Mono $Mono.FailInk 'failed')$e[22m", $Mono.FailBack); $rightLen += 8 }
    $venv = if ($env:VIRTUAL_ENV) { Split-Path $env:VIRTUAL_ENV -Leaf }
    $rows = [Monolith]::Rows($path, $(if ($isFs) { $loc.ProviderPath }), $venv, $ok, $right, $rightLen, $Mono.Admin, $w); $Mono.Up = 1

    $osc = ''
    if ($isFs) {
        $osc = "$e]9;9;`"$($loc.ProviderPath)`"$e\"   # duplicated tabs open in this folder
        try { $leaf = Split-Path $path -Leaf; $Host.UI.RawUI.WindowTitle = $(if ($leaf) { $leaf } else { $path }) } catch {}
    }
    $global:LASTEXITCODE = $code
    "$osc`n$e[J$rows`n  $(Format-Mono $Mono.Rail $Mono.Pre)$e[1m$(Format-Mono $state $Mono.Mark)$e[22m $(Get-MonoArt)"
}

if (Get-Module PSReadLine) {
    $e = $Mono.E
    # PowerShell would otherwise replace the prompt sign with '>' while a quote or bracket is still open
    try { Set-PSReadLineOption -PromptText '' } catch {}
    Set-PSReadLineOption -HistorySearchCursorMovesToEnd -ContinuationPrompt (' ' * (4 + $Mono.Pre.Length)) -Colors @{
        Command  = "$e[38;2;238;219;179m"
        Keyword  = "$e[38;2;185;162;234m"
        Parameter= "$e[38;2;190;178;154m"
        String   = "$e[38;2;156;201;138m"
        Number   = "$e[38;2;124;196;196m"
        Variable = "$e[38;2;127;183;212m"
        Operator = "$e[38;2;190;178;154m"
        Type     = "$e[38;2;127;183;212m"
        Member   = "$e[38;2;252;248;241m"
        Comment  = "$e[38;2;190;178;154m"
        Default  = "$e[38;2;252;248;241m"
        Error    = "$e[38;2;255;154;142m"
    }
    Set-PSReadLineKeyHandler -Key UpArrow   -Function HistorySearchBackward
    Set-PSReadLineKeyHandler -Key DownArrow -Function HistorySearchForward
    Set-PSReadLineKeyHandler -Key Tab       -Function MenuComplete

    if ($Mono.Fancy) {
        # After Enter the prompt becomes one line of a log: time, then the command
        # Newer PSReadLine versions want to know whether the last command worked, older ones don't
        $Mono.Ask = [bool][Microsoft.PowerShell.PSConsoleReadLine].GetMethod('ReadLine', [type[]]@([Management.Automation.Runspaces.Runspace], [Management.Automation.EngineIntrinsics], [Nullable[bool]]))
        function global:PSConsoleHostReadLine {
            $worked = $?
            [Monolith]::BeginInput(); if ($Mono.Full) { try { [Monolith]::Lay($Mono.Full, $Mono.Ratio) } catch {} }
            try { $line = if ($Mono.Ask) { [Microsoft.PowerShell.PSConsoleReadLine]::ReadLine($Host.Runspace, $ExecutionContext, $worked) } else { [Microsoft.PowerShell.PSConsoleReadLine]::ReadLine($Host.Runspace, $ExecutionContext) } } finally { [Monolith]::EndInput() }
            # output going to a file or variable gets plain, color-free text
            $Mono.Plain = $line -match '>|Out-File|Out-String|Tee-Object|Set-Content|Add-Content|Set-Clipboard|\bclip\b'
            $e = $Mono.E; $w = [Console]::WindowWidth; $rows = 0; $above = [Monolith]::RowsAbove($w); $fold = $Mono.Up -gt 0 -and $line -match '^[\x20-\x7E\r\n]*$'
            foreach ($l in $line.Split("`n")) { $n = 4 + $Mono.Pre.Length + $l.TrimEnd("`r").Length; if ($n % $w -eq 0) { $fold = $false }; $rows += [Math]::Floor($n / $w) + 1 }
            $up = $rows + $above
            if ($fold -and $up -lt [Console]::CursorTop - [Console]::WindowTop + 1) {
                $out = "`r$e[${up}A$e[J"
                if ($line.Trim()) {
                    $out += '  ' + (Format-Mono $Mono.Faint ([DateTime]::Now.ToString('HH:mm'))) + '  ' + (Format-Mono $Mono.Soft (($line -replace '\r?\n', "`r`n         "))) + "`r`n"
                } else { $out += "$e[1A" }
                $Host.UI.Write($out)   # not [Console]::Write, which loses special characters on 5.1
            }
            $line
        }
    }
}
try { $Host.PrivateData.ProgressBackgroundColor = 'Black'; $Host.PrivateData.ProgressForegroundColor = 'DarkYellow' } catch {}

# --- File lists: type tag, name, size, age ---
$Mono.Kinds = @{}
foreach ($k in @{ 32 = 'exe msi bat cmd ps1 sh com'; 35 = 'png jpg jpeg gif webp svg ico bmp psd mp4 mov mkv webm mp3 wav m4a'; 36 = 'zip rar 7z tar gz iso jar'
        34 = 'js jsx ts tsx py rs go java c cpp h cs php rb html css scss vue sql ipynb'; 93 = 'json yml yaml toml xml env ini lock config csv xlsx' }.GetEnumerator()) {
    foreach ($x in $k.Value.Split(' ')) { $Mono.Kinds[".$x"] = $k.Key }
}
function global:Format-MonoFolder($f) {
    $dir = if ($f -is [IO.DirectoryInfo]) { if ($f.Parent) { $f.Parent.FullName } else { $f.FullName } } else { $f.DirectoryName }
    if ($Mono.Plain) { "  $dir" } else { "$($Mono.E)[90m  $dir$($Mono.E)[39m" }
}
function global:Format-MonoItem($f) {
    $now = [DateTime]::Now; $t = $f.LastWriteTime; $m = ($now - $t).TotalMinutes
    $when = if ($m -lt 0) { $t.ToString('d MMM yyyy') } elseif ($m -lt 1) { 'just now' } elseif ($m -lt 60) { "$([int][Math]::Floor($m)) min ago" }
        elseif ($t.Date -eq $now.Date) { 'today ' + $t.ToString('HH:mm') } elseif ($t.Date -eq $now.Date.AddDays(-1)) { 'yesterday' }
        elseif ($t.Year -eq $now.Year) { $t.ToString('d MMM') } else { $t.ToString('d MMM yyyy') }
    $isDir = $f -is [IO.DirectoryInfo]; $size = ''; $level = 0
    if ($isDir) { $tag = 'DIR' } else {
        $n = [double]$f.Length; $u = 0; while ($n -ge 1000 -and $u -lt 4) { $n /= 1024; $u++ }
        $size = $(if ($u -and $n -lt 10) { '{0:0.0}' } else { '{0:0}' }) -f $n; $size += ' ' + ('B', 'KB', 'MB', 'GB', 'TB')[$u]
        $level = if ($f.Length -ge 1GB) { 5 } elseif ($f.Length -ge 100MB) { 4 } elseif ($f.Length -ge 10MB) { 3 } elseif ($f.Length -ge 1MB) { 2 } elseif ($f.Length -ge 100KB) { 1 } else { 0 }
        $tag = $f.Extension.TrimStart('.').ToUpper(); if ($tag.Length -gt 4) { $tag = $tag.Substring(0, 4) }
        if ($f.Name[0] -eq '.' -and $f.Name.LastIndexOf('.') -eq 0) { $tag = '' }
    }
    # Short palette codes only, and room left for them: 5.1 counts them as text when wrapping
    $w = 100; try { $w = [Console]::WindowWidth } catch {}
    $dots = $w -ge 88; $pad = [Math]::Max(10, [Math]::Min(42, $w - $(if ($dots) { 64 } else { 52 })))
    $a = '  {0,-5} ' -f $tag; $b = "{0,-$pad}" -f $f.Name; $c = '{0,8}  ' -f $size; $d = $when
    if ($Mono.Plain) { return "$a$b$c$d" }
    $e = $Mono.E; $k = if ($isDir) { 33 } elseif ($Mono.Kinds[$f.Extension]) { $Mono.Kinds[$f.Extension] } else { 90 }
    $quiet = $f.Name[0] -eq '.' -or ($f.Attributes -band [IO.FileAttributes]::Hidden)
    $meter = if (-not $dots) { '' } elseif ($isDir) { '       ' } else { ($Mono.On * $level) + ($Mono.Off * (5 - $level)) + '  ' }
    "$e[${k}m$a$e[$(if ($quiet) { 90 } elseif ($isDir) { 33 } else { 39 })m$b$e[90m$c$meter$d$e[39m"
}

# --- Errors: a flat red label, then the message in plain words ---
function global:Split-MonoText([string]$text, [int]$w) {
    foreach ($para in ($text.Trim() -split '\r?\n')) {
        $cur = ''
        foreach ($word in ($para.TrimEnd() -split ' ')) {
            while ($word.Length -gt $w) { if ($cur) { $cur; $cur = '' }; $word.Substring(0, $w); $word = $word.Substring($w) }
            if ($cur -and $cur.Length + 1 + $word.Length -gt $w) { $cur; $cur = $word } elseif ($cur) { $cur += ' ' + $word } else { $cur = $word }
        }
        $cur
    }
}
function global:Format-MonoError($r) {
    $ex = $r.Exception; $id = [string]$r.FullyQualifiedErrorId; $inv = $r.InvocationInfo
    $msg = if ($r.ErrorDetails -and $r.ErrorDetails.Message) { $r.ErrorDetails.Message } else { [string]$ex.Message }
    if ($id -like 'NativeCommandError*') { return $msg }   # stderr text of normal programs
    $name = if ($inv -and $inv.MyCommand) { [string]$inv.MyCommand.Name } else { '' }
    if ($Mono.Plain) { return "$(if ($name) { "$name : " })$msg`n$(if ($inv) { $inv.PositionMessage })`n    + $($r.CategoryInfo)`n    + $id`n" }

    $title = if ($name) { $name } else { 'error' }; $code = @(); $foot = @()
    if ($ex -is [Management.Automation.CommandNotFoundException]) {
        $title = 'command not found'; $msg = "'$($ex.CommandName)' is not a command, script or program on this PC."
    } elseif ($msg -match '(?s)^At [^\n]* char:\d+\r?\n\+ ([^\r\n]*)\r?\n\+ ([^\r\n]*)\r?\n(.+)$') {
        $title = 'syntax'; $code = @($Matches[1], $Matches[2]); $msg = ($Matches[3] -split '\r?\n')[0]
    } else {
        $cat = [string]$r.CategoryInfo.Category
        if ($cat -notin 'NotSpecified', 'OperationStopped') { $foot += ($cat -creplace '(?<!^)([A-Z])', ' $1').ToLower() }
    }
    if ($inv -and $inv.ScriptName) { $foot = @("$($inv.ScriptName):$($inv.ScriptLineNumber)") + $foot }

    $e = $Mono.E; $w = 76; try { $w = [Math]::Min(96, [Console]::WindowWidth - 18) } catch {}
    $out = @("  $e[31m$($Mono.L)$e[7m$title$e[27m$($Mono.R)$e[39m")
    foreach ($l in (Split-MonoText $msg $w)) { $out += "$e[39m   $l" }
    foreach ($l in $code) { $out += "$e[33m   $(if ($l.Length -gt $w) { $l.Substring(0, $w) } else { $l })" }
    if ($foot) { foreach ($l in (Split-MonoText ($foot -join "  $($Mono.Dot)  ") $w)) { $out += "$e[90m   $l" } }
    $out -join "`n"
}
if ($Mono.Fancy -and -not [Console]::IsOutputRedirected) {
    try { Update-FormatData -PrependPath "$PSScriptRoot\errors.format.ps1xml", "$PSScriptRoot\files.format.ps1xml" } catch {}
}

# --- VS Code has no background picture, so the theme's picture is laid over the right side with every prompt, see-through, and the cursor goes back ---
function global:Get-MonoArt {
    if (-not $Mono.Code) { return '' }
    try {
        if ($null -eq $Mono.Art) {
            $Mono.Art = ''
            if (Test-Path "$(if ($TerminalThemes) { $TerminalThemes } else { $PSScriptRoot })\vscode.txt") {
                $Mono.Ratio = [double]::Parse([IO.File]::ReadAllLines("$PSScriptRoot\small.txt")[2], [Globalization.CultureInfo]::InvariantCulture)
                if ($env:TERM_PROGRAM_VERSION -match '^1\.(\d+)' -and [int]$Matches[1] -ge 110 -and (Get-Module PSReadLine)) { $Mono.Full = [IO.File]::ReadAllBytes("$PSScriptRoot\full.png"); return '' }      # the helper puts it there, see Lay
                $png = [IO.File]::ReadAllBytes("$PSScriptRoot\wide.png"); $Mono.ArtSize = $png.Length; $Mono.Art = [Convert]::ToBase64String($png)
            }
        }
        $w = [Console]::WindowWidth; $h = [Console]::WindowHeight; if (-not $Mono.Art -or $w -lt 60 -or $h -lt 8) { return '' }
        $cols = [int][Math]::Floor([Math]::Min($h * $Mono.Ratio, $w * 0.6)); $rows = [int][Math]::Min($h, [Math]::Ceiling($cols / $Mono.Ratio)); $e = $Mono.E
        "${e}7$e[$($h - $rows + 1);$($w - $cols + 1)H$e]1337;File=inline=1;size=$($Mono.ArtSize);width=$cols;height=$rows;preserveAspectRatio=0:$($Mono.Art)$e\${e}8"
    } catch { '' }
}
# --- A small part of it is shown next to the greeting, in the theme's colours ---
function global:Show-MonoHello([string]$text) {
    $Mono.Hello = $text
    if ($Mono.Code) {
        try {
            $e = $Mono.E; $c = [Console]; $info = [IO.File]::ReadAllLines("$PSScriptRoot\small.txt"); $Host.UI.Write($info[1]); $cols, $need = $info[0].Split(' ')
            $high = [Math]::Min(7, [Math]::Max(5, 7 - [int]$need + $c::WindowHeight)); $wide = [int][Math]::Ceiling([int]$cols * $high / 7); $side = @($text.Trim("`n") -split "`n")
            $long = ($side | ForEach-Object { ($_ -replace "$e\[[\d;]*m").Length } | Measure-Object -Maximum).Maximum
            if ((Test-Path "$(if ($TerminalThemes) { $TerminalThemes } else { $PSScriptRoot })\vscode.txt") -and $c::WindowHeight -ge 11 -and $c::WindowWidth -gt $wide + $long + 6) {
                $png = [IO.File]::ReadAllBytes("$PSScriptRoot\small.png"); $rows = 1..$high | ForEach-Object { if ($_ -ge 3 -and $_ - 3 -lt $side.Count) { "$e[$($wide + 4)G$($side[$_ - 3])" } else { '' } }
                # The rows are there first. The picture is put on them and the cursor goes back, so PowerShell still knows where it is.
                $text = ($rows -join "`n") + "`r$e[$($high - 1)A$e[3G${e}7$e]1337;File=inline=1;size=$($png.Length);width=$wide;height=$high;preserveAspectRatio=1:$([Convert]::ToBase64String($png))$e\${e}8$e[$($high - 1)B`r`n"
            }
        } catch { $text = $Mono.Hello }
    }
    $Host.UI.Write($text)
}

# --- Opening panel, only in a real interactive tab ---
$monoArgs = [Environment]::GetCommandLineArgs()
if ($Mono.Fancy -and -not [Console]::IsOutputRedirected -and -not ($monoArgs -match '^[-/](c|command|f|file|e|ec|enc|encodedcommand|noni|noninteractive)$' -and -not ($Mono.Code -and $monoArgs -match 'shellIntegration'))) {
    $h = [DateTime]::Now.Hour; $e = $Mono.E
    $part = if ($h -ge 5 -and $h -lt 12) { 'morning' } elseif ($h -ge 12 -and $h -lt 18) { 'afternoon' } else { 'evening' }
    $who = (Get-Culture).TextInfo.ToTitleCase($env:USERNAME)
    Show-MonoHello ("`n  $e[1m$(Format-Mono $Mono.Orange "Good $part, $who")$e[22m`n  $(Format-Mono $Mono.Dim "all systems in orbit")`n")
}
