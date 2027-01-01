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

`station` and `cassette` also move for half a second when the branch changes inside the same repository. Typing ends it at once, so it never holds you up.

## On a Mac

Everything is in `~/.terminal-themes`, and one marked block at the end of `~/.zshrc` loads it.

| Where | What a switch changes |
| --- | --- |
| Terminal | Adds a profile called "Terminal Themes <name>" and makes it the default. Your profiles stay. |
| iTerm2 | Writes one dynamic profile, "Terminal Themes", and makes it the default. Your profiles stay. |
| Ghostty | Adds one marked line to your config that loads `~/.terminal-themes/ghostty.conf`. |
| Claude Code | `theme` and `statusLine`, as on Windows. |

`mac/draw.js` draws the prompt, one small Node process per tab that ends with the tab. Each design comes from the same source as on Windows: `source/mac.py` translates `<name>.cs` into `layout.js`, and `source/same.ps1` checks that both draw exactly the same.

## On Linux

Everything is in `~/.terminal-themes`. One marked block at the end of `~/.bashrc` loads it, and one in `~/.zshrc` when you use zsh. Your font stays.

| Where | What a switch changes |
| --- | --- |
| GNOME Terminal, Ptyxis | Adds a profile called "Terminal Themes" and makes it the default. Your profiles stay. |
| Konsole | Adds a colour scheme and a copy of your profile that uses it, and makes that the default. |
| Xfce Terminal | Changes its colour and picture settings. It has no profiles, so yours are remembered one by one. |
| kitty, Ghostty, Alacritty | Adds one marked block to your config that loads our file. |
| Claude Code | `theme` and `statusLine`, as on Windows. |

The prompt is drawn by the same `mac/draw.js` as on a Mac. `linux/load.bash` connects it to bash, `linux/look.js` colours the terminals.

## In VS Code

VS Code's terminal has no background picture, but it can show pictures in the text once `terminal.integrated.enableImages` is on. `vscode.js` adds that line to the settings of VS Code, Insiders, VSCodium, Cursor and Windsurf when they are there, and `theme off` removes it. If you set it yourself, your choice stays.

The right side of the terminal gets the theme's picture with every prompt, as high as the panel and at most 60% as wide. There are two ways, because VS Code can only put a picture over the text, not behind it:

- **Windows:** the helper reads which places hold text and puts the picture (`full.png`, full colours) only on the free ones.
- **Mac and Linux:** a shell can't read the screen. So `wide.png` is see-through, never stronger than half, and lies over the text, which stays readable. Depending on the screen scaling you may see faint lines in it, because VS Code draws each row a little over the next.

Both use the kitty graphics protocol, which VS Code has since version 1.110. Older versions only show the small picture. VS Code drops a picture when its last row is erased, and paints grey where the rest of it was. So it is put there in pieces: on Windows none reaches across the start of the prompt, on Mac and Linux each row is a piece of its own. The last row of the screen stays empty.

New text takes away the part it is written on until the next prompt. On Windows the live readings therefore write only the signs that changed.

`themes/<name>/small.png` is a part of the theme's own picture. `small.txt` says how many columns it takes, how many rows a tab needs for it, and the theme's colours. The prompt prints both once in a new tab, when `TERM_PROGRAM` is `vscode`. The colours only count for that tab.

After a change to a theme's picture, run `python source/small.py`.
