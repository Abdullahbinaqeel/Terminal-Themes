# Fixes

See also [on a Mac](#on-a-mac) and [on Linux](#on-linux).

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

**VS Code shows no picture**
It came with version 1.3.0: run `theme update`, then open a new terminal. The big one needs VS Code 1.110 or newer. The panel must be at least 8 rows high and 60 columns wide (11 rows for the small picture on the left). In VS Code's settings, `terminal.integrated.enableImages` must be on. The switcher does that, unless you turned it off yourself. If you use bash or zsh in VS Code on Windows, only the PowerShell terminal has the theme.

**`theme update` says "Unknown command"**
You have a version before 1.2.0. Run `npx terminal-themes@latest` once, then `theme update` works.

**I want everything back as it was**
`theme off` brings your look back. `theme uninstall` removes the rest.

## On a Mac

**`theme` is not found**
Open a new tab. If that does not help, run `echo $0`. It should say `zsh`. If not, switch to it with `chsh -s /bin/zsh` and open a new tab.

**Ghostty kept its old colours**
Press Cmd+Shift+, so it reads its settings again. Background pictures need Ghostty 1.2 or newer.

**The prompt comes from Oh My Zsh, Starship or Powerlevel10k**
Only one prompt can be active, and the one that loads last wins. Move the `terminal-themes` block to the end of `~/.zshrc`.

**iTerm2 kept its old colours**
Quit it and open it again. This is only needed after the first theme.

**macOS asks whether one app may control Terminal**
Say yes, or run `theme use` inside Terminal itself. Terminal takes its colours only this way.

## On Linux

**`theme` is not found**
Open a new tab. The prompt needs bash 5 or newer, or zsh. See which one you use with `echo $0`, and its version with `bash --version`.

**There is no background picture**
GNOME Terminal, Ptyxis and Alacritty cannot show one. Ghostty (1.2 or newer), kitty, Konsole and Xfce Terminal can.

**The colours did not change**
Open a new window. In Ghostty press Ctrl+Shift+, and in kitty Ctrl+Shift+F5. Alacritty uses the colours in your own `alacritty.toml` first, so remove them there.

**The readings do not move while I type**
In bash they are fresh after every command. In zsh they also update while you type.

**I use Linux inside Windows (WSL)**
Run `npx terminal-themes` in both. Windows gives the colours and pictures, Linux the prompt.

**The prompt comes from Starship or Oh My Bash**
Only one prompt can be active, and the one that loads last wins. Move the `terminal-themes` block to the end of `~/.bashrc`.
