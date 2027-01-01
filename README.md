# Terminal Themes

44 illustrated themes for your terminal on **Windows**, **Mac** and **Linux**, switched with one command. If you use **Claude Code**, it gets the same look.

> **Installed before version 1.2.0? Please update:** `npx terminal-themes@latest`. Older versions could run a program hidden in a folder's git settings when you opened that folder.

**See them all: [abdullahbinaqeel.github.io/Terminal-Themes](https://abdullahbinaqeel.github.io/Terminal-Themes/)**

[![Six of the themes](screenshots/cover.jpg)](https://abdullahbinaqeel.github.io/Terminal-Themes/)

Each theme changes:

- **The window:** background picture, colours, font and tab bar
- **The prompt:** full path, git branch and changes, how long a command took
- **Live readings:** time, cpu, memory, disk space and battery, always in view
- **File lists and errors:** easier to read (Windows)
- **VS Code:** the theme's picture over the right side of its terminal, in the theme's colours
- **Claude Code:** matching colours and status line

Nothing glows or blinks. Only `station` and `cassette` move, for half a second, when you switch git branch: the departure board flips, or a new tape slides in.

## In VS Code

[![Six themes in the terminal of VS Code](screenshots/vscode.jpg)](screenshots/vscode.jpg)

The theme's picture fills the right side of VS Code's terminal, in the theme's colours, and text stays readable on top of it. Each new tab also greets you with a small part of it on the left. This works on Windows, Mac and Linux.

For this, the switcher turns on one VS Code setting, `terminal.integrated.enableImages`. `theme off` takes it out again.

Install as below, set a theme, then open a new terminal in VS Code.

## Install on Windows

You need Windows 10 or 11, [Windows Terminal](https://aka.ms/terminal) and [Node.js](https://nodejs.org) 18 or newer (`winget install OpenJS.NodeJS.LTS`). No administrator rights.

Run this in PowerShell:

```powershell
npx terminal-themes
```

If PowerShell blocks it, use this instead:

```powershell
irm https://raw.githubusercontent.com/Abdullahbinaqeel/Terminal-Themes/main/install.ps1 | iex
```

Open a new tab and set a theme:

```powershell
theme use lily
```

Open another tab to see all of it. To install and set a theme in one step: `npx terminal-themes lily`

<details>
<summary>Other ways to install</summary>

From a downloaded copy:

```powershell
git clone https://github.com/Abdullahbinaqeel/Terminal-Themes.git
cd Terminal-Themes
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Then open a new tab.

</details>

## Install on a Mac

Works with **Terminal**, **iTerm2** and **Ghostty**, in zsh, the shell every Mac starts with. You need [Node.js](https://nodejs.org) 18 or newer (`brew install node`).

```sh
npx terminal-themes
```

Open a new tab and set a theme with `theme use lily`. iTerm2 and Ghostty look best. Terminal shows the exact colours from macOS 26 on, and close ones before that.

## Install on Linux

Works in **bash** (5 or newer) and **zsh**. You need [Node.js](https://nodejs.org) 18 or newer.

```sh
npx terminal-themes
```

Open a new tab and set a theme with `theme use lily`.

| Terminal | Colours and prompt | Background picture |
| --- | --- | --- |
| Ghostty, kitty, Konsole, Xfce Terminal | yes | yes |
| GNOME Terminal, Ptyxis, Alacritty | yes | they cannot show one |

In any other terminal you still get the prompt.

## Commands

| Command | What it does |
| --- | --- |
| `theme list` | Lists every theme |
| `theme gallery` | Shows them all on the website (`--offline` opens the copy on your computer) |
| `theme use lily` | Switches to a theme |
| `theme random` | Picks one for you |
| `theme back` | Returns to the theme before |
| `theme off` | Brings your own look back |
| `theme save my-lily` | Keeps your own changes as a new theme (Windows) |
| `theme claude off` | Leaves Claude Code alone (`on` to undo) |
| `theme update` | Gets the newest version |
| `theme uninstall` | Removes everything |

`theme update` came with version 1.2.0. If you have an older one, run `npx terminal-themes@latest` once. Your theme and the ones you saved are kept.

## Is it safe?

- It changes only the look. Your other Windows Terminal, PowerShell and Claude Code settings stay.
- Your original look is remembered, and your settings files are copied to `~\.terminal-themes\backup` first.
- Your PowerShell profile gets one marked block of three lines. `theme uninstall` takes it out.
- Nothing is sent anywhere. Only `theme update` goes online, to get the new version from npm.

More in [how it works](docs/how-it-works.md). Something looks wrong? See [fixes](docs/fixes.md). Want your own? See [make a theme](docs/make-a-theme.md).

## All themes

<!-- themes -->

### Flowers

<table>
<tr><td width="50%"><img src="screenshots/lily.webp" alt="lily"><br><b>lily</b>: moonlit pond on black<br><code>theme use lily</code></td><td width="50%"><img src="screenshots/rose.webp" alt="rose"><br><b>rose</b>: climbing roses on black<br><code>theme use rose</code></td></tr>
<tr><td width="50%"><img src="screenshots/jasmine.webp" alt="jasmine"><br><b>jasmine</b>: hanging jasmine garlands on black<br><code>theme use jasmine</code></td><td width="50%"><img src="screenshots/sunflower.webp" alt="sunflower"><br><b>sunflower</b>: golden sunflowers on black<br><code>theme use sunflower</code></td></tr>
</table>

### Elegant

<table>
<tr><td width="50%"><img src="screenshots/koi.webp" alt="koi"><br><b>koi</b>: two koi circling in a lotus pond<br><code>theme use koi</code></td><td width="50%"><img src="screenshots/moth.webp" alt="moth"><br><b>moth</b>: luna moth under the phases of the moon<br><code>theme use moth</code></td></tr>
<tr><td width="50%"><img src="screenshots/tourbillon.webp" alt="tourbillon"><br><b>tourbillon</b>: open watch with all its gears<br><code>theme use tourbillon</code></td><td width="50%"><img src="screenshots/jaali.webp" alt="jaali"><br><b>jaali</b>: carved lattice window and lanterns<br><code>theme use jaali</code></td></tr>
<tr><td width="50%"><img src="screenshots/medusa.webp" alt="medusa"><br><b>medusa</b>: jellyfish in deep water<br><code>theme use medusa</code></td><td width="50%"><img src="screenshots/deco.webp" alt="deco"><br><b>deco</b>: art deco tower in champagne gold<br><code>theme use deco</code></td></tr>
</table>

### Cars

<table>
<tr><td width="50%"><img src="screenshots/redline.webp" alt="redline"><br><b>redline</b>: race car dashboard<br><code>theme use redline</code></td><td width="50%"><img src="screenshots/redline-black.webp" alt="redline-black"><br><b>redline-black</b>: race dashboard in fine red lines<br><code>theme use redline-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/blueprint.webp" alt="blueprint"><br><b>blueprint</b>: technical drawing of a sports car<br><code>theme use blueprint</code></td><td width="50%"><img src="screenshots/blueprint-black.webp" alt="blueprint-black"><br><b>blueprint-black</b>: sports car drawing in pale blue lines<br><code>theme use blueprint-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/touge.webp" alt="touge"><br><b>touge</b>: night drive on a mountain pass<br><code>theme use touge</code></td><td width="50%"><img src="screenshots/touge-black.webp" alt="touge-black"><br><b>touge-black</b>: moonlit mountain road in silver<br><code>theme use touge-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/truckart.webp" alt="truckart"><br><b>truckart</b>: painted truck with a peacock<br><code>theme use truckart</code></td><td width="50%"><img src="screenshots/truckart-black.webp" alt="truckart-black"><br><b>truckart-black</b>: turquoise peacock with every feather drawn<br><code>theme use truckart-black</code></td></tr>
</table>

### Code

<table>
<tr><td width="50%"><img src="screenshots/motherboard.webp" alt="motherboard"><br><b>motherboard</b>: green circuit board with gold pins<br><code>theme use motherboard</code></td><td width="50%"><img src="screenshots/motherboard-black.webp" alt="motherboard-black"><br><b>motherboard-black</b>: circuit board in copper<br><code>theme use motherboard-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/printout.webp" alt="printout"><br><b>printout</b>: striped printer paper with a coffee ring<br><code>theme use printout</code></td><td width="50%"><img src="screenshots/printout-black.webp" alt="printout-black"><br><b>printout-black</b>: old line printer at work<br><code>theme use printout-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/chalkboard.webp" alt="chalkboard"><br><b>chalkboard</b>: computer science on a school board<br><code>theme use chalkboard</code></td><td width="50%"><img src="screenshots/chalkboard-black.webp" alt="chalkboard-black"><br><b>chalkboard-black</b>: white chalk on black<br><code>theme use chalkboard-black</code></td></tr>
</table>

### Play

<table>
<tr><td width="50%"><img src="screenshots/mecha.webp" alt="mecha"><br><b>mecha</b>: giant robot and its cockpit<br><code>theme use mecha</code></td><td width="50%"><img src="screenshots/mecha-black.webp" alt="mecha-black"><br><b>mecha-black</b>: violet robot head<br><code>theme use mecha-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/kapow.webp" alt="kapow"><br><b>kapow</b>: comic book page<br><code>theme use kapow</code></td><td width="50%"><img src="screenshots/kapow-black.webp" alt="kapow-black"><br><b>kapow-black</b>: comic explosion in yellow lines<br><code>theme use kapow-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/pocket.webp" alt="pocket"><br><b>pocket</b>: handheld game in four greens<br><code>theme use pocket</code></td><td width="50%"><img src="screenshots/pocket-black.webp" alt="pocket-black"><br><b>pocket-black</b>: handheld game console<br><code>theme use pocket-black</code></td></tr>
</table>

### Cute

<table>
<tr><td width="50%"><img src="screenshots/mochi.webp" alt="mochi"><br><b>mochi</b>: a stack of soft cats<br><code>theme use mochi</code></td><td width="50%"><img src="screenshots/mochi-black.webp" alt="mochi-black"><br><b>mochi-black</b>: a stack of cats in soft pink lines<br><code>theme use mochi-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/boba.webp" alt="boba"><br><b>boba</b>: bubble tea and a bear<br><code>theme use boba</code></td><td width="50%"><img src="screenshots/boba-black.webp" alt="boba-black"><br><b>boba-black</b>: bubble tea and a bear in caramel<br><code>theme use boba-black</code></td></tr>
</table>

### Art

<table>
<tr><td width="50%"><img src="screenshots/ukiyo.webp" alt="ukiyo"><br><b>ukiyo</b>: japanese wave print<br><code>theme use ukiyo</code></td><td width="50%"><img src="screenshots/ukiyo-black.webp" alt="ukiyo-black"><br><b>ukiyo-black</b>: the great wave in vermilion<br><code>theme use ukiyo-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/groove.webp" alt="groove"><br><b>groove</b>: seventies stripes and a record<br><code>theme use groove</code></td><td width="50%"><img src="screenshots/groove-black.webp" alt="groove-black"><br><b>groove-black</b>: record player and stripes in orange<br><code>theme use groove-black</code></td></tr>
</table>

### Space

<table>
<tr><td width="50%"><img src="screenshots/orbit.webp" alt="orbit"><br><b>orbit</b>: colour planets on pure black<br><code>theme use orbit</code></td><td width="50%"><img src="screenshots/orbit-black.webp" alt="orbit-black"><br><b>orbit-black</b>: ringed planet in pale gold<br><code>theme use orbit-black</code></td></tr>
</table>

### Moves with git

<table>
<tr><td width="50%"><img src="screenshots/station.webp" alt="station"><br><b>station</b>: small japanese station, the board flips when you switch git branch<br><code>theme use station</code></td><td width="50%"><img src="screenshots/station-black.webp" alt="station-black"><br><b>station-black</b>: last train of the night in ice blue lines<br><code>theme use station-black</code></td></tr>
<tr><td width="50%"><img src="screenshots/cassette.webp" alt="cassette"><br><b>cassette</b>: mix tape, a new one slides in when you switch git branch<br><code>theme use cassette</code></td><td width="50%"><img src="screenshots/cassette-black.webp" alt="cassette-black"><br><b>cassette-black</b>: mix tape in magenta lines<br><code>theme use cassette-black</code></td></tr>
</table>

<!-- /themes -->

## License

[MIT](LICENSE). Free to use, change and share.
