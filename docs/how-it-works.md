# How it works

Everything is installed in `C:\Users\<you>\.terminal-themes`.

| Part | What it does |
| --- | --- |
| `theme.js` | The `theme` command. Switches the look and remembers your own. |
| `load.ps1` | Run by your PowerShell profile in each new tab. Adds the `theme` command and the prompt. |
| `themes\<name>\` | One folder per theme. |
| `state.json` | The current theme, and your original look. |
| `backup\` | Copies of your settings files from before the first switch. |

## What a switch changes

| Where | What |
| --- | --- |
| Windows Terminal `settings.json` | In `profiles.defaults`: colours, font, cursor, padding, opacity, background picture, scrollbar. It also adds one colour scheme and one window theme, both called "Terminal Themes". |
| PowerShell profile | Nothing. The installer added its three lines once, and they load whichever theme is current. |
| Claude Code `settings.json` | `theme` and `statusLine`, only when Claude Code is installed. |

`theme off` puts those values back. If your Windows Terminal settings file has comments in it, they are lost when it is rewritten. The copy in `backup\` still has them.

## What is in a theme

| File | What it is |
| --- | --- |
| `theme.json` | Colours, font and window settings for Windows Terminal and Claude Code |
| `<name>.ps1` | Prompt, file lists and error messages |
| `<name>.cs` | Draws the live readings above the prompt |
| `statusline.js` | Claude Code status line |
| `*.format.ps1xml` | Connects the file lists and errors to PowerShell |
| `*.png` | Background picture |

The `.cs` file is compiled on your own PC the first time you open a tab with that theme, so that tab takes a second or two longer. There are no ready-made programs in this repository.

The readings refresh every 3 seconds, and once a minute after 5 quiet minutes.
