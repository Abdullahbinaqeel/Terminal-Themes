#!/bin/bash
# Temporary: which part of a profile does Terminal refuse?
[ -n "$CI" ] || exit 1; out=$PWD/out; mkdir -p "$out"
cat > /tmp/probe.js <<'X'
ObjC.import('AppKit')
function run([dir, pic]) {
  const log = [], T = Application('Terminal'), pack = o => $.NSKeyedArchiver.archivedDataWithRootObject(o), col = () => pack($.NSColor.colorWithSRGBRedGreenBlueAlpha(.1, .2, .3, 1)), old = () => pack($.NSColor.colorWithCalibratedRedGreenBlueAlpha(.1, .2, .3, 1))
  const err = $(), mark = $.NSURL.fileURLWithPath(pic).bookmarkDataWithOptionsIncludingResourceValuesForKeysRelativeToURLError(0, $(), $(), err)
  log.push('bookmark ' + typeof mark + ' nil=' + mark.isNil() + ' len=' + (mark.isNil() ? 0 : mark.length))
  const V = {
    minimal: [], version: [['ProfileCurrentVersion', $(2.07)]], colour: [['BackgroundColor', col()]], calibrated: [['BackgroundColor', old()]], font: [['Font', pack($.NSFont.fontWithNameSize('Menlo-Regular', 13))]],
    numbers: [['FontHeightSpacing', $(1.1)], ['FontWidthSpacing', $(1)], ['CursorType', $(2)], ['columnCount', $(120)], ['rowCount', $(32)], ['shellExitAction', $(1)]], bools: [['FontAntialias', $(true)], ['CursorBlink', $(false)], ['UseBrightBold', $(false)], ['ShowWindowSettingsNameInTitle', $(false)]],
    bookmark: mark.isNil() ? [] : [['BackgroundImageBookmark', mark]], path: [['BackgroundImagePath', $(pic)]]
  }
  for (const k in V) {
    const p = $.NSMutableDictionary.alloc.init, n = 'P ' + k; p.setObjectForKey($(n), $('name')); p.setObjectForKey($('Window Settings'), $('type')); for (const [a, b] of V[k]) p.setObjectForKey(b, $(a))
    const f = dir + '/' + n + '.terminal', wrote = p.writeToFileAtomically($(f), true); $.NSWorkspace.sharedWorkspace.openURL($.NSURL.fileURLWithPath(f)); delay(2.5)
    let have = '?'; try { have = T.settingsSets.name().includes(n) } catch (e) { have = String(e) } log.push(n + ' wrote=' + wrote + ' taken=' + have)
  }
  return log.join('\n')
}
X
pic=$(ls "$PWD"/themes/koi/*.png); cat > /tmp/p.command <<X
#!/bin/bash
osascript -l JavaScript /tmp/probe.js '$out' '$pic' > '$out/probe.txt' 2>&1; touch /tmp/done
X
chmod +x /tmp/p.command; open -a Terminal /tmp/p.command; for i in $(seq 1 90); do [ -e /tmp/done ] && break; sleep 1; done; screencapture -x "$out/probe.png"
cat "$out/probe.txt"; for f in "$out"/*.terminal; do echo "$f"; plutil -lint "$f"; plutil -p "$f" | cut -c1-160; done
sw_vers -productVersion; echo 0 problems
