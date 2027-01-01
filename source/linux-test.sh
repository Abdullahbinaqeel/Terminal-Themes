#!/bin/bash
# Run by .github/workflows/linux.yml on a machine made for one test. Don't run it on your own: it changes your terminals.
[ -n "$CI" ] || { echo "Only for test machines."; exit 1; }
out=$PWD/out; mkdir -p "$out"; bad=0; ok() { if eval "$2"; then echo "ok   $1"; else echo "BAD  $1"; bad=$((bad+1)); fi; }
. /etc/os-release; echo "$PRETTY_NAME, node $(node -v), $(bash --version | head -1), $(zsh --version)"; export TERMINAL_THEMES_DEBUG=1 SHELL=${SHELL:-/bin/bash}; T=~/.terminal-themes; git config --global --add safe.directory "$PWD"
printf 'export MINE=1\n' > ~/.bashrc; printf 'export MINE=1\n' > ~/.zshrc; cp ~/.bashrc /tmp/rc; mkdir -p ~/.claude; echo '{"theme":"dark"}' > ~/.claude/settings.json
npm pack --silent; tgz=$PWD/$(ls terminal-themes-*.tgz)
install() { (cd /tmp && npx --yes --package "$tgz" terminal-themes koi); ok "npx install" "[ -f $T/theme.js ] && grep -q load.bash ~/.bashrc && grep -q load.zsh ~/.zshrc && grep -q MINE ~/.bashrc"; }
uninstall() { node $T/mac/install.js uninstall; ok "uninstall" "[ ! -e $T ] && cmp -s ~/.bashrc /tmp/rc && cmp -s ~/.zshrc /tmp/rc"; ok "Claude back" "grep -q '\"dark\"' ~/.claude/settings.json"; }

if [ "$PART" = shell ]; then
install; ok "every status bar" "node source/bars.js"; rm $HOME/.terminal-themes/Themes.html; (cd / && TERMINAL_THEMES_PACKAGE=$tgz node $HOME/.terminal-themes/theme.js update); ok "theme update" "[ -f $HOME/.terminal-themes/Themes.html ] && grep -q koi $HOME/.terminal-themes/current.txt && [ \$(grep -c 'terminal-themes >>>' ~/.zshrc) = 1 ]"; ok "attacks run nothing" "node source/attacks.js"
cat > /tmp/tab.exp <<'X'
set timeout 15; set env(TERM) xterm-256color; set env(COLORTERM) truecolor; set stty_init "rows 40 columns 110"; set sh $env(SH)
spawn $sh -i; log_file -noappend $env(OUT)/tab-$sh.txt; sleep 3
foreach c {"echo hi" "false" "sleep 3" "nosuchthing" "jobs" "theme use lily" "theme list" "theme off" "echo own" "theme use station" "git switch -qC one" "git switch -qC two" "theme use rose" "echo done"} { send "$c\r"; sleep 3.4 }
send "exit\r"; expect eof
X
for sh in bash zsh; do (SH=$sh OUT=$out expect /tmp/tab.exp > /dev/null) & [ $sh = zsh ] || sleep 1; wait; f="$out/tab-$sh.txt"
for w in "Good" "changed" "failed" "3\.[0-9]s" "not found" "Switched to" "memory" "disk" "own look is back"; do ok "$sh shows $w" "grep -q '$w' '$f'"; done
ok "$sh board flips" "perl -pe 's/\e\[[0-9;]*[A-Za-z]//g' '$f' | grep -q 'l s z 6 a h'"
ok "$sh no errors" "! grep -qE 'load\.(zsh|bash):|_tt_[a-z]+:|Error|setsid|coproc' '$f'"; done
sleep 3; ok "no helper left" "! pgrep -f 'draw.js serve'"; uninstall; echo "$bad problems"; [ $bad = 0 ]; exit
fi

# real terminals on a pretend screen
shot() { import -window root "$out/$1.png"; }
say() { xdotool type --delay 12 -- "$1"; xdotool key Return; sleep "${2:-1.2}"; }
begin() { case $1 in
  gnome) gnome-terminal --working-directory="$PWD" ;; konsole) konsole --workdir "$PWD" & ;; xfce) xfce4-terminal --disable-server --working-directory="$PWD" & ;;
  kitty) kitty -d "$PWD" & ;; alacritty) alacritty --working-directory "$PWD" & ;; ghostty) ghostty --working-directory="$PWD" & ;; ptyxis) ptyxis --new-window -d "$PWD" & ;; esac > "$out/$1.log" 2>&1; }
finish() { pkill -f 'gnome-terminal-server|^konsole|xfce4-terminal|^kitty|^alacritty|ghostty|ptyxis'; sleep 1.5; }
openbox > /dev/null 2>&1 & sleep 1; gsettings list-recursively > "$out/g-before.txt" 2>/dev/null
[[ " $APPS " != *" xfce "* ]] || { xfconf-query -c xfce4-terminal -p /color-background -n -t string -s '#123456'; }
install; cat "$out/npx.txt" 2>/dev/null
for a in $APPS; do for t in koi mochi rose; do
  node $T/theme.js use $t > "$out/use-$a-$t.txt" 2>&1; begin $a; sleep 6; [ $t != koi ] || xdotool mousemove 500 300 click 1; say "git status --short | head -3"; say "sleep 2" 3; say "false" 2; shot "$a-$t"
  # the lower part of the window has many colours only when the picture is really there
  [ $t != mochi ] || { import -window "$(xdotool getactivewindow)" /tmp/win.png; n=$(convert /tmp/win.png -gravity south -crop 100%x35%+0+12 +repage -format %k info:); echo "$a: $n colours below"; case $a in gnome|ptyxis|alacritty) ok "$a opens" "[ ${n:-0} -ge 1 ]" ;; *) ok "$a shows the picture" "[ ${n:-0} -gt 60 ]" ;; esac; }
  [ $t = rose ] && { say "theme use orbit" 4; shot "$a-live"; }; finish
done; done
cat "$out"/use-*.txt | sort | uniq -c
[[ " $APPS " != *" gnome "* ]] || ok "GNOME Terminal profile" "gsettings get org.gnome.Terminal.ProfilesList default | grep -q 5f0c8a52"
[[ " $APPS " != *" ptyxis "* ]] || ok "Ptyxis profile" "gsettings get org.gnome.Ptyxis default-profile-uuid | grep -q 5f0c8a52"
[[ " $APPS " != *" xfce "* ]] || ok "Xfce picture" "xfconf-query -c xfce4-terminal -p /background-image-file | grep -q orbit"
[[ " $APPS " != *" ghostty "* ]] || ok "Ghostty config" "ghostty +validate-config"
node $T/theme.js off; [[ " $APPS " != *" xfce "* ]] || ok "Xfce colour back" "[ \$(xfconf-query -c xfce4-terminal -p /color-background) = '#123456' ] && ! xfconf-query -c xfce4-terminal -p /background-image-file 2>/dev/null"
gsettings list-recursively > "$out/g-after.txt" 2>/dev/null; ok "GNOME settings back" "! diff <(grep -iE 'org.gnome.(terminal|ptyxis)' '$out/g-before.txt') <(grep -iE 'org.gnome.(terminal|ptyxis)' '$out/g-after.txt') | grep -iE 'profile|uuid|palette'"
for a in $APPS; do begin $a; sleep 5; say "echo my own look"; shot "$a-off"; finish; done
uninstall; echo "$bad problems"; [ $bad = 0 ]
