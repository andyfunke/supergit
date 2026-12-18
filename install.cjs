#!/usr/bin/env node
// Install project skills using the skills CLI so its normal lockfile stays authoritative.
const { existsSync, lstatSync } = require('node:fs')
const { spawnSync } = require('node:child_process')
const { join } = require('node:path')

const [consumer, ...extra] = process.argv.slice(2)
if (extra.length || !['trismegistus', 'triple-hecate'].includes(consumer)) {
  console.error('Choose trismegistus or triple-hecate')
  process.exit(2)
}

function ensure(name) {
  const dir = join('.agents', 'skills', name)
  const present = () => existsSync(join(dir, 'SKILL.md'))
  if (present()) {
    console.log('Keeping existing project skill', name)
    return
  }
  if (lstatSync(dir, { throwIfNoEntry: false })) {
    console.error('Incomplete project skill, refusing to overwrite', dir)
    process.exit(1)
  }
  const result = spawnSync(process.execPath, [
    require.resolve('skills/bin/cli.mjs'), 'add', 'andyfunke/' + name,
    '--skill', name, '--agent', 'codex', '--yes'
  ], { stdio: 'inherit' })
  if (result.status !== 0 || !present()) {
    console.error('Could not install', name, 'in', dir)
    process.exit(1)
  }
}

ensure('supergit')
ensure(consumer)
