#!/usr/bin/env node
// npx terminal-themes          installs or updates the themes
// npx terminal-themes lily     the same, and switches to lily
const { spawnSync } = require('child_process'), path = require('path'), fs = require('fs')
if (['darwin', 'linux'].includes(process.platform)) { require('./mac/install.js'); return }
if (process.platform !== 'win32') { console.error('  Terminal Themes works on Windows, macOS and Linux.'); process.exit(1) }
const [first, ...rest] = process.argv.slice(2), args = first && !first.startsWith('-') ? ['-Theme', first, ...rest] : process.argv.slice(2)
if (args[0] === '-Theme' && !fs.existsSync(path.join(__dirname, 'themes', path.basename(args[1] || ''), 'theme.json'))) { console.error(`  There is no theme called "${args[1]}". See them at https://abdullahbinaqeel.github.io/Terminal-Themes/`); process.exit(1) }
const env = { ...process.env }; for (const k of Object.keys(env)) if (k.toLowerCase() === 'psmodulepath') delete env[k]   // PowerShell 7's modules would confuse PowerShell 5
const r = spawnSync(path.join(process.env.SystemRoot || 'C:\\Windows', 'System32/WindowsPowerShell/v1.0/powershell.exe'), ['-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', path.join(__dirname, 'install.ps1'), ...args], { stdio: 'inherit', env })
if (r.error) console.error('  Could not start PowerShell: ' + r.error.message)
process.exit(r.status ?? 1)
