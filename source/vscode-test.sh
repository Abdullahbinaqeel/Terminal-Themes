#!/bin/bash
# The themes in a real VS Code, on a machine made for one test (Linux and Mac). Don't run it on your own.
[ -n "$CI" ] || { echo "Only for test machines."; exit 1; }
out=$PWD/out; mkdir -p "$out"; bad=0; export TERMINAL_THEMES_EDITORS=/tmp/eds; mkdir -p /tmp/eds /tmp/ud; ln -s /tmp/ud /tmp/eds/Code; T=~/.terminal-themes; W=/tmp/work; mkdir -p $W /tmp/ud/User ~/.claude; git config --global --add safe.directory "$PWD"
printf 'export MINE=1\n' > ~/.bashrc; cp ~/.bashrc ~/.zshrc; echo skip_global_compinit=1 > ~/.zshenv;      # Ubuntu's own setup would ask a question first
 tgz=$PWD/$(npm pack --silent)
if [ "$(uname)" = Darwin ]; then
  sudo chsh -s /bin/zsh "$USER"; export SHELL=/bin/zsh; SHELLS=zsh; os=osx
  curl -fsSL "https://update.code.visualstudio.com/latest/darwin-universal/stable" -o /tmp/c.zip && ditto -xk /tmp/c.zip /tmp/app; xattr -dr com.apple.quarantine /tmp/app; code=("/tmp/app/Visual Studio Code.app/Contents/MacOS/"*)
else
  SHELLS="bash zsh"; os=linux; curl -fsSL "https://update.code.visualstudio.com/latest/linux-x64/stable" -o /tmp/c.tgz && mkdir -p /tmp/app && tar -xzf /tmp/c.tgz -C /tmp/app --strip-components=1; code=(/tmp/app/code --no-sandbox --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist); openbox > /dev/null 2>&1 &
fi
ls -d "${code[0]}"; (cd /tmp && npx --yes --package "$tgz" terminal-themes koi) || bad=1
for sh in $SHELLS; do
  echo "{\"workbench.startupEditor\":\"none\",\"telemetry.telemetryLevel\":\"off\",\"update.mode\":\"none\",\"chat.disableAIFeatures\":true,\"terminal.integrated.gpuAcceleration\":\"on\",\"terminal.integrated.defaultProfile.$os\":\"$sh\"}" > /tmp/ud/User/settings.json; node $T/theme.js use koi > /dev/null; grep -q enableImages /tmp/ud/User/settings.json || { echo "BAD  setting"; bad=$((bad+1)); }
  "${code[@]}" --user-data-dir=/tmp/ud --extensions-dir=/tmp/ud/ext --remote-debugging-port=9333 --disable-extensions --skip-welcome --skip-release-notes --disable-workspace-trust $W > "$out/code-$sh.txt" 2>&1 & p=$!
  node source/vscode-test.js "$out/$sh" $T koi "touge=echo hi~nfalse~nclear~n" "orbit=sleep 6~r" "groove=ls /usr/bin~n" kapow cassette-black "station=git init -q; git switch -qc one~ngit switch -qc two~n" "mochi=theme use lily~n" "rose=theme off~n" | sed "s/^/$sh /"; [ ${PIPESTATUS[0]} = 0 ] || bad=$((bad+1))
  node $T/theme.js use koi > /dev/null; kill $p; wait $p 2>/dev/null; sleep 2
done
node $T/mac/install.js uninstall > /dev/null; grep enableImages /tmp/ud/User/settings.json && { echo "BAD  setting left behind"; bad=$((bad+1)); }; echo "$bad problems"; [ $bad = 0 ]
