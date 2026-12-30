# Run by your PowerShell profile in every new tab: adds the "theme" command and the current theme's prompt.
# The marked block that install.ps1 adds to the profile is the only thing that points here.
$global:TerminalThemes = $PSScriptRoot
function global:theme {
    if ($args.Count -and $args[0] -eq 'uninstall') { & "$TerminalThemes\uninstall.ps1"; return }
    node "$TerminalThemes\theme.js" @args
}
if (Test-Path "$PSScriptRoot\current.txt") {
    $ttName = "$(Get-Content "$PSScriptRoot\current.txt" -TotalCount 1)".Trim()
    if ($ttName -and (Test-Path "$PSScriptRoot\themes\$ttName\$ttName.ps1")) { . "$PSScriptRoot\themes\$ttName\$ttName.ps1" }
    Remove-Variable ttName -ErrorAction Ignore
}
