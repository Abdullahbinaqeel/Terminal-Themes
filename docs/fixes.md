# Fixes

**`npx` cannot be loaded because running scripts is disabled**
Use this line instead. It installs the same thing:

```powershell
irm https://raw.githubusercontent.com/Abdullahbinaqeel/Terminal-Themes/main/install.ps1 | iex
```

**`theme` is not recognized**
Open a new tab. If that does not help, run the install line again.

**The colours changed but the prompt did not**
Open a new tab. If it still looks plain, PowerShell may not be allowed to load your profile. Run this, then open a new tab:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**One profile keeps its old colours or background**
That profile has its own colour scheme, font or background, and those win over the defaults. In Windows Terminal, open Settings, pick the profile, then Appearance, and reset the values you want the theme to control.

**The prompt is plain in VS Code or another terminal**
That is on purpose. The full prompt is only used in Windows Terminal.

**It does not work with Oh My Posh, Starship or another prompt**
Only one prompt can be active. The one that loads last in your profile wins. Move the `terminal-themes` block to the end to use this one, or to the start to keep yours and use only the colours and backgrounds.

**Small boxes instead of symbols**
Update Windows Terminal. It comes with the font the themes use, Cascadia Mono.

**Claude Code did not change**
Restart it. It needs `node` to draw the status line.

**I want everything back as it was**
`theme off` brings your look back. `theme uninstall` removes the rest.
