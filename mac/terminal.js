// Gives Apple's Terminal a profile for a theme. Run by look.js: osascript -l JavaScript terminal.js use <theme.json> <picture> <name> | off <default> <startup>
ObjC.import('AppKit')
const PREFIX = 'Terminal Themes '
function run([what, a, b, name]) {
  const T = Application('Terminal'), sets = () => T.settingsSets.name(), named = n => T.settingsSets.byName(n)
  const nameOf = f => { try { return f().name() } catch (e) { return '' } }, own = n => n && n.indexOf(PREFIX) !== 0 ? n : ''
  const before = { default: own(nameOf(() => T.defaultSettings)), startup: own(nameOf(() => T.startupSettings)) }
  // Tabs that show one of our profiles, and the one in front
  const recolour = (n, all) => { T.windows().forEach((w, i) => { try { w.tabs().forEach(t => { let now = ''; try { now = t.currentSettings().name() } catch (e) {} if ((all && now.indexOf(PREFIX) === 0) || (!all && (now.indexOf(PREFIX) === 0 || (i === 0 && t.selected())))) t.currentSettings = named(n) }) } catch (e) {} }) }
  if (what === 'off') {
    const have = sets(), d = have.includes(a) ? a : 'Basic', s = have.includes(b) ? b : d
    T.defaultSettings = named(d); T.startupSettings = named(s); recolour(d, true)
    for (const n of sets().filter(n => n.indexOf(PREFIX) === 0)) try { T.delete(named(n)) } catch (e) {}
    return JSON.stringify({ ok: true })
  }
  const theme = JSON.parse($.NSString.stringWithContentsOfFileEncodingError(a, $.NSUTF8StringEncoding, null).js), s = theme.terminal.scheme, profile = PREFIX + name
  if (!sets().includes(profile)) {
    const pack = o => $.NSKeyedArchiver.archivedDataWithRootObject(o), p = $.NSMutableDictionary.alloc.init, set = (k, v) => p.setObjectForKey(v, k)
    const colour = hex => { const [r, g, l] = [1, 3, 5].map(i => parseInt(hex.substr(i, 2), 16) / 255); return pack($.NSColor.colorWithSRGBRedGreenBlueAlpha(r, g, l, 1)) }
    const KEYS = { BackgroundColor: 'background', TextColor: 'foreground', TextBoldColor: 'foreground', CursorColor: 'cursorColor', SelectionColor: 'selectionBackground', ANSIBlackColor: 'black', ANSIRedColor: 'red', ANSIGreenColor: 'green', ANSIYellowColor: 'yellow', ANSIBlueColor: 'blue', ANSIMagentaColor: 'purple', ANSICyanColor: 'cyan', ANSIWhiteColor: 'white',
      ANSIBrightBlackColor: 'brightBlack', ANSIBrightRedColor: 'brightRed', ANSIBrightGreenColor: 'brightGreen', ANSIBrightYellowColor: 'brightYellow', ANSIBrightBlueColor: 'brightBlue', ANSIBrightMagentaColor: 'brightPurple', ANSIBrightCyanColor: 'brightCyan', ANSIBrightWhiteColor: 'brightWhite' }
    for (const k in KEYS) set(k, colour(s[KEYS[k]]))
    set('name', $(profile)); set('type', $('Window Settings')); set('Font', pack($.NSFont.fontWithNameSize('Menlo-Regular', 13)))
    set('FontAntialias', $(true)); set('FontHeightSpacing', $(1.1)); set('FontWidthSpacing', $(1)); set('CursorType', $(2)); set('CursorBlink', $(false)); set('UseBrightBold', $(false)); set('columnCount', $(120)); set('rowCount', $(32)); set('shellExitAction', $(1)); set('ShowWindowSettingsNameInTitle', $(false))
    if (b) set('BackgroundImagePath', $(b))      // Terminal turns this into its own kind of link, but only without a ProfileCurrentVersion
    const file = a.replace(/[^/]*$/, '') + profile + '.terminal'; p.writeToFileAtomically(file, true)
    // Terminal takes a profile in by opening it, which also opens a window; that window is closed again
    const old = T.windows.id(); $.NSWorkspace.sharedWorkspace.openURL($.NSURL.fileURLWithPath(file))
    for (let i = 0; i < 40 && !sets().includes(profile); i++) delay(0.25)
    if (!sets().includes(profile)) throw new Error('the profile was not added')
    const extra = () => T.windows.id().filter(i => !old.includes(i))
    for (let i = 0; i < 12 && !extra().length; i++) delay(0.25)
    for (let i = 0; i < 20 && extra().length; i++) { extra().forEach(id => { try { const w = T.windows.byId(id); if (i > 12 || !w.tabs[0].busy()) w.close({ saving: 'no' }) } catch (e) {} }); delay(0.25) }
    $.NSFileManager.defaultManager.removeItemAtPathError(file, null)
  }
  T.defaultSettings = named(profile); T.startupSettings = named(profile); recolour(profile, false)
  return JSON.stringify(before)
}
