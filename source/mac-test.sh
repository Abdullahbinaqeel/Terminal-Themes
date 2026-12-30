#!/bin/bash
# Run by .github/workflows/mac.yml on a Mac made for one test. Don't run it on your own: it changes your terminals.
[ -n "$CI" ] || { echo "Only for test machines."; exit 1; }
out=$PWD/out; mkdir -p "$out"; bad=0; ok() { if eval "$2"; then echo "ok   $1"; else echo "BAD  $1"; bad=$((bad+1)); fi; }
sw_vers; node -v; zsh --version; export TERMINAL_THEMES_DEBUG=1
printf 'export MINE=1\n' > ~/.zshrc; mkdir -p ~/.claude; echo '{"theme":"dark"}' > ~/.claude/settings.json
(brew install --cask iterm2 ghostty > "$out/brew.txt" 2>&1; echo "brew $?")
npm pack --silent; tgz=$PWD/$(ls terminal-themes-*.tgz)
(cd /tmp && npx --yes "$tgz" koi); ok "npx install" "[ -f ~/.terminal-themes/theme.js ] && grep -q load.zsh ~/.zshrc && grep -q MINE ~/.zshrc"
ok "claude" "grep -q terminal-themes-koi ~/.claude/settings.json"
echo '{"workspace":{"current_dir":"'$PWD'"}}' | COLUMNS=120 node ~/.terminal-themes/themes/koi/statusline.js | tee "$out/claude-bar.txt"; echo; ok "claude bar" "grep -q disk '$out/claude-bar.txt'"

# a tab in zsh: greeting, git, failed command, a slow one, switching, no helper left behind
cat > /tmp/tab.exp <<'X'
set timeout 15; set env(TERM) xterm-256color; set env(COLORTERM) truecolor; set stty_init "rows 40 columns 110"
spawn zsh -il; log_file -noappend $env(OUT)/tab.txt; sleep 4
foreach c {"echo hi" "false" "sleep 3" "nosuchthing" "jobs" "theme use lily" "theme list" "echo done"} { send "$c\r"; sleep 3.5 }
send "exit\r"; expect eof
X
OUT=$out expect /tmp/tab.exp > /dev/null; for w in "Good" "main\|mac\|[0-9a-f]\{7\}" "changed" "failed" "3\.[0-9]s" "command not found" "Switched to" "memory" "disk"; do ok "tab shows $w" "grep -q '$w' '$out/tab.txt'"; done
ok "no errors" "! grep -qE 'load.zsh:|_tt_[a-z]+:|Error' '$out/tab.txt'"; sleep 3; ok "no helper left" "! pgrep -f 'draw.js serve'"

shot() { screencapture -x "$out/$1.png"; }
say() { osascript -e "tell application \"Terminal\" to do script \"$1\" in front window"; }
# Terminal
osascript -e "tell application \"Terminal\" to do script \"cd '$PWD'\"" -e 'delay 5' -e 'tell application "Terminal" to activate' || bad=$((bad+1)); shot terminal-0
for t in koi lily orbit mochi printout kapow-black; do say "theme use $t" > /dev/null; sleep 7; say "false" > /dev/null; sleep 2; shot "terminal-$t"; osascript -e 'tell application "Terminal" to get {name of current settings of selected tab of front window, name of default settings, count of windows}'; done
osascript -e 'tell application "Terminal" to get name of every settings set'; ok "Terminal profile" "osascript -e 'tell application \"Terminal\" to get name of default settings' | grep -q 'Terminal Themes kapow-black'"
osascript -e 'tell application "Terminal" to do script "echo second window"' > /dev/null; sleep 5; shot terminal-new
# iTerm2 and Ghostty
defaults write com.googlecode.iterm2 SUEnableAutomaticChecks -bool false; defaults write com.googlecode.iterm2 NoSyncTipsDisabled -bool true
osascript -e 'tell application "Terminal" to set miniaturized of every window to true'
for a in iTerm Ghostty; do open -a $a; sleep 12; shot "$a-1"; node ~/.terminal-themes/theme.js use lily; [ $a = iTerm ] && { osascript -e 'tell application "iTerm2" to create window with default profile'; }; sleep 5; shot "$a-2"; osascript -e "tell application \"$a\" to quit" > /dev/null 2>&1; pkill -x $a; sleep 2; done
/Applications/Ghostty.app/Contents/MacOS/ghostty +validate-config; ok "Ghostty config" "[ $? = 0 ]"

say "theme off" > /dev/null; sleep 6; osascript -e 'tell application "Terminal" to get name of every settings set'; osascript -e 'tell application "Terminal" to set miniaturized of front window to false'; sleep 1; shot terminal-off
ok "off: Terminal" "! osascript -e 'tell application \"Terminal\" to get name of default settings' | grep -q Themes"; ok "off: Claude" "grep -q '\"dark\"' ~/.claude/settings.json"
node ~/.terminal-themes/mac/install.js uninstall; ok "uninstall" "[ ! -e ~/.terminal-themes ] && [ \"\$(cat ~/.zshrc)\" = 'export MINE=1' ]"
echo "$bad problems"; [ $bad = 0 ]
