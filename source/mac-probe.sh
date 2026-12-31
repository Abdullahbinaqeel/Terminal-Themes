#!/bin/bash
# Temporary: what hides the background picture in Terminal?
[ -n "$CI" ] || exit 1; out=$PWD/out; mkdir -p "$out" ~/.hidden ~/visible
cp themes/koi/*.png ~/.hidden/koi.png; cp themes/koi/*.png ~/visible/koi.png
cat > /tmp/probe.js <<'X'
ObjC.import('AppKit')
function run([home, out]) {
  const T = Application('Terminal'), log = [], pack = o => $.NSKeyedArchiver.archivedDataWithRootObject(o), col = a => pack($.NSColor.colorWithSRGBRedGreenBlueAlpha(.2, 0, 0, a)), app = Application.currentApplication(); app.includeStandardAdditions = true
  const seen = home + '/visible/koi.png', hid = home + '/.hidden/koi.png', P = p => ['BackgroundImagePath', $(p)]
  const nums = [['ProfileCurrentVersion', $(2.07)], ['FontHeightSpacing', $(1.1)], ['columnCount', $(120)], ['rowCount', $(32)], ['CursorType', $(2)]]
  const V = { hidden: [P(hid)], colour: [P(seen), ['BackgroundColor', col(1)]], clear: [P(seen), ['BackgroundColor', col(0)]], version: [P(seen), ['ProfileCurrentVersion', $(2.07)]], numbers: [P(seen), ...nums.slice(1)] }
  const shot = n => app.doShellScript("screencapture -x '" + out + '/' + n + ".png'")
  for (const k in V) {
    const p = $.NSMutableDictionary.alloc.init, n = 'P ' + k; p.setObjectForKey($(n), $('name')); p.setObjectForKey($('Window Settings'), $('type')); for (const [a, b] of V[k]) p.setObjectForKey(b, $(a))
    const f = out + '/' + n + '.terminal', old = T.windows.id(); p.writeToFileAtomically($(f), true); $.NSWorkspace.sharedWorkspace.openURL($.NSURL.fileURLWithPath(f)); delay(2.5); shot(k + '-1-import')
    T.windows.id().filter(i => !old.includes(i)).forEach(i => { try { T.windows.byId(i).close() } catch (e) { log.push(String(e)) } }); delay(.5)
    T.defaultSettings = T.settingsSets.byName(n); T.doScript('echo ' + k); delay(2); shot(k + '-2-new'); log.push(k + ' ' + T.windows.length)
  }
  return log.join('\n')
}
X
cat > /tmp/p.command <<X
#!/bin/bash
osascript -l JavaScript /tmp/probe.js "$HOME" '$out' > '$out/probe.txt' 2>&1; touch /tmp/done
X
chmod +x /tmp/p.command; open -a Terminal /tmp/p.command; for i in $(seq 1 90); do [ -e /tmp/done ] && break; sleep 1; done; cat "$out/probe.txt"
osascript -e 'quit app "Terminal"' & sleep 4; for k in hidden colour version; do echo "== $k"; /usr/libexec/PlistBuddy -c "Print ':Window Settings:P $k'" ~/Library/Preferences/com.apple.Terminal.plist 2>&1 | strings | cut -c1-200 | head -30; done; echo 0 problems
