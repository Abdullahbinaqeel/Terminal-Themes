#!/bin/bash
# Run by .github/workflows/mac.yml on a Mac made for one test. Don't run it on your own: it changes your terminals.
[ -n "$CI" ] || { echo "Only for test machines."; exit 1; }
out=$PWD/out; mkdir -p "$out"; bad=0; ok() { if eval "$2"; then echo "ok   $1"; else echo "BAD  $1"; bad=$((bad+1)); fi; }
sw_vers; node -v; zsh --version; export TERMINAL_THEMES_DEBUG=1
printf 'export MINE=1\n' > ~/.zshrc; mkdir -p ~/.claude; echo '{"theme":"dark"}' > ~/.claude/settings.json
sudo chsh -s /bin/zsh "$USER"; export SHELL=/bin/zsh
[ "$PART" = terminal ] || { brew install --cask iterm2 ghostty > "$out/brew.txt" 2>&1; echo "brew $?"; sudo xattr -dr com.apple.quarantine /Applications/iTerm.app /Applications/Ghostty.app; }
npm pack --silent; tgz=$PWD/$(ls terminal-themes-*.tgz)
(cd /tmp && npx --yes --package "$tgz" terminal-themes koi); ok "npx install" "[ -f ~/.terminal-themes/theme.js ] && grep -q load.zsh ~/.zshrc && grep -q MINE ~/.zshrc"
ok "every status bar" "node source/bars.js"; rm $HOME/.terminal-themes/Themes.html; (cd / && TERMINAL_THEMES_PACKAGE=$tgz node $HOME/.terminal-themes/theme.js update); ok "theme update" "[ -f $HOME/.terminal-themes/Themes.html ] && grep -q koi $HOME/.terminal-themes/current.txt && [ \$(grep -c 'terminal-themes >>>' ~/.zshrc) = 1 ]"; ok "attacks run nothing" "node source/attacks.js"; ok "claude" "grep -q terminal-themes-koi ~/.claude/settings.json"
echo '{"workspace":{"current_dir":"'$PWD'"}}' | COLUMNS=120 node ~/.terminal-themes/themes/koi/statusline.js | tee "$out/claude-bar.txt"; echo; ok "claude bar" "grep -q disk '$out/claude-bar.txt'"

# a tab in zsh: greeting, git, failed command, a slow one, switching, no helper left behind
cat > /tmp/tab.exp <<'X'
set timeout 15; set env(TERM) xterm-256color; set env(COLORTERM) truecolor; set stty_init "rows 40 columns 110"
spawn zsh -il; log_file -noappend $env(OUT)/tab.txt; sleep 4
foreach c {"echo hi" "false" "sleep 3" "nosuchthing" "jobs" "theme use lily" "theme list" "theme use station" "git switch -qC one" "git switch -qC two" "echo done"} { send "$c\r"; sleep 3.5 }
send "exit\r"; expect eof
X
OUT=$out expect /tmp/tab.exp > /dev/null; for w in "Good" "main\|mac\|linux\|[0-9a-f]\{7\}" "changed" "failed" "3\.[0-9]s" "command not found" "Switched to" "memory" "disk"; do ok "tab shows $w" "grep -q '$w' '$out/tab.txt'"; done
ok "board flips" "perl -pe 's/\e\[[0-9;]*[A-Za-z]//g' '$out/tab.txt' | grep -q 'l s z 6 a h'"
ok "no errors" "! grep -qE 'load.zsh:|_tt_[a-z]+:|Error' '$out/tab.txt'"; sleep 3; ok "no helper left" "! pgrep -f 'draw.js serve'"

shot() { screencapture -x "$out/$1.png"; }
await() { for i in $(seq 1 ${2:-45}); do [ -e "$1" ] && return 0; sleep 1; done; echo "BAD  waited too long for $1"; bad=$((bad+1)); return 1; }
# Everything in Terminal runs inside Terminal, like for a real user: only then macOS allows it to change its own profiles.
# New windows type the commands in /tmp/queue by themselves.
cat > /tmp/rc <<'X'
export MINE=1
autoload -Uz add-zle-hook-widget; _q() { [[ -s /tmp/queue ]] || return 0; BUFFER=$(head -1 /tmp/queue); sed -i '' 1d /tmp/queue; zle accept-line }; zle -N _q; add-zle-hook-widget line-init _q
X
{ cat /tmp/rc; sed 1d ~/.zshrc; } > /tmp/rc2; cp /tmp/rc2 ~/.zshrc; queue() { printf '%s\n' "git status --short | head -3" "sleep 2" "false" > /tmp/queue; }
if [ "$PART" != apps ]; then
cat > /tmp/inside.command <<X
#!/bin/bash
export TERMINAL_THEMES_DEBUG=1; N='$(command -v node)'; T=\$HOME/.terminal-themes; exec > '$out/inside.txt' 2>&1; echo "\$TERM_PROGRAM \$TERM_PROGRAM_VERSION colours: \$COLORTERM"
ask() { osascript -e 'with timeout of 10 seconds' -e "tell application \"Terminal\" to \$1" -e 'end timeout'; }
ask 'get {name of default settings, name of startup settings, name of every settings set}'
for t in koi lily orbit mochi printout kapow-black off; do
  if [ \$t = off ]; then time "\$N" \$T/theme.js off; else time "\$N" \$T/theme.js use \$t; fi; ask 'get {name of default settings, count of windows, name of current settings of selected tab of front window}'
  touch /tmp/ready-\$t; for i in \$(seq 1 40); do [ -e /tmp/seen-\$t ] && break; sleep 1; done
done
ask 'get name of every settings set'; touch /tmp/inside-done
X
chmod +x /tmp/inside.command; open -a Terminal /tmp/inside.command; sleep 6; shot terminal-0
for t in koi lily orbit mochi printout kapow-black off; do await /tmp/ready-$t || break; queue; open -a Terminal "$PWD"; sleep 9; shot "terminal-$t"; touch /tmp/seen-$t; done
await /tmp/inside-done 20; cat "$out/inside.txt"
for t in koi lily orbit mochi printout kapow-black; do ok "Terminal takes $t" "grep -q '^Terminal Themes $t, ' '$out/inside.txt'"; done
ok "off: Terminal" "tail -1 '$out/inside.txt' | grep -vq 'Terminal Themes'"; ok "off: Claude" "grep -q '\"dark\"' ~/.claude/settings.json"
ok "no windows left behind" "grep -q '^Terminal Themes kapow-black, 6,' '$out/inside.txt'"
fi
if [ "$PART" != terminal ]; then
# iTerm2 and Ghostty
node ~/.terminal-themes/theme.js use koi; defaults write com.googlecode.iterm2 SUEnableAutomaticChecks -bool false; defaults write com.googlecode.iterm2 NoSyncTipsDisabled -bool true
defaults write com.googlecode.iterm2 NSQuitAlwaysKeepsWindows -bool false
for a in iTerm Ghostty; do for t in koi mochi rose; do node ~/.terminal-themes/theme.js use $t; queue; (open -a /Applications/$a.app "$PWD" &) ; sleep 14; ok "$a runs" "pgrep -qix 'iTerm2|ghostty'"; shot "$a-$t"
  [ $t = rose ] && { node ~/.terminal-themes/theme.js use orbit; sleep 4; shot "$a-live"; }; pkill -x iTerm2; pkill -f iTermServer; pkill -ix ghostty; sleep 2; done; done
/Applications/Ghostty.app/Contents/MacOS/ghostty +validate-config; ok "Ghostty config" "[ $? = 0 ]"
fi
node ~/.terminal-themes/mac/install.js uninstall; ok "iTerm default back" "! defaults read com.googlecode.iterm2 'Default Bookmark Guid' 2>/dev/null | grep -q terminal-themes"; ok "uninstall" "[ ! -e ~/.terminal-themes ] && cmp -s ~/.zshrc /tmp/rc"
echo "$bad problems"; [ $bad = 0 ]
