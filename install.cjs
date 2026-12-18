#!/usr/bin/env node
const fs = require('node:fs')
const { join } = require('node:path')
const { execFileSync } = require('node:child_process')
const { createHash } = require('node:crypto')
const semver = require('semver')

const consumers = ['trismegistus', 'triple-hecate']
const lock = 'skills-lock.json'
const directory = name => join('.agents', 'skills', name)
const read = file => JSON.parse(fs.readFileSync(file, 'utf8'))
const exists = file => fs.lstatSync(file, { throwIfNoEntry: false })

function select(tags, ranges) {
  const releases = tags.split('\n').flatMap(line => {
    const match = line.match(/^([0-9a-f]{40})\s+refs\/tags\/(supergit--v(\d+\.\d+\.\d+))(?:\^\{\})?$/)
    if (!match) return []
    const [, commit, ref, version] = match
    return ranges.every(range => semver.satisfies(version, range)) ? [{ commit, ref, version }] : []
  })
  // An annotated tag's peeled commit follows its tag object in ls-remote.
  const best = releases.reverse().sort((a, b) => semver.rcompare(a.version, b.version))[0]
  if (!best) throw Error('No stable Supergit release satisfies ' + ranges.join(' and '))
  return best
}

// Match the skills CLI v2 lock digest. Refuse to replace local changes.
function digest(dir) {
  const hash = createHash('sha256')
  const paths = []
  function walk(relative) {
    for (const file of fs.readdirSync(join(dir, relative), { withFileTypes: true })) {
      const path = relative ? relative + '/' + file.name : file.name
      if (file.isDirectory()) walk(path)
      else if (file.isFile()) paths.push(Buffer.from(path))
      else throw Error('Unsupported file in ' + dir + '/' + path)
    }
  }
  walk('')
  for (const path of paths.sort(Buffer.compare)) {
    let data = fs.readFileSync(join(dir, path.toString()))
    if (!data.includes(0)) data = Buffer.from(data.toString('latin1').replaceAll('\r\n', '\n'), 'latin1')
    hash.update(path).update('\0' + data.length + '\0').update(data)
  }
  return hash.digest('hex')
}

function stage(root, name, release) {
  const source = 'andyfunke/' + name
  execFileSync(process.execPath, [
    require.resolve('skills/bin/cli.mjs'), 'add', source + (release ? '#' + release.ref : ''),
    '--skill', name, '--agent', 'codex', '--yes'
  ], { cwd: root, stdio: 'inherit' })
  const entry = read(join(root, lock)).skills[name]
  const dir = join(root, directory(name))
  if (entry.source !== source || !exists(join(dir, 'SKILL.md')) || entry.computedHash !== digest(dir) ||
      (release && entry.commit !== release.commit)) throw Error('Invalid staged skill ' + name)
  return entry
}

function requirement(dir) {
  const file = join(dir, 'supergit.json')
  if (!exists(file)) return '^1.0.0' // Installed before dependency metadata was introduced.
  const dep = read(file)
  if (dep.name !== 'supergit' || !dep.version || !semver.validRange(dep.version)) {
    throw Error('Invalid requirement in ' + file)
  }
  return dep.version
}

function apply(root, changes, current) {
  const backups = []
  fs.writeFileSync(join(root, 'new-lock'), JSON.stringify(current, null, 2) + '\n')
  try {
    for (const name of changes) {
      const dir = directory(name)
      const backup = join(root, 'old-' + name)
      if (exists(dir)) fs.renameSync(dir, backup)
      backups.push({ dir, backup })
      fs.renameSync(join(root, dir), dir)
    }
    fs.renameSync(join(root, 'new-lock'), lock)
  } catch (error) {
    for (const { dir, backup } of backups.reverse()) {
      if (exists(dir)) fs.renameSync(dir, join(root, dir))
      if (exists(backup)) fs.renameSync(backup, dir)
    }
    throw error
  }
}

function install(consumer, update) {
  for (const path of ['.agents', '.agents/skills', lock]) {
    if (exists(path)?.isSymbolicLink()) throw Error('Refusing linked path ' + path)
  }
  const current = exists(lock) ? read(lock) : { version: 2, skills: {} }
  if (current.version !== 2 || !current.skills) throw Error('Expected skills-lock.json v2')
  const active = consumers.filter(name => name === consumer || exists(directory(name)))
  for (const name of ['supergit', ...active]) {
    const dir = directory(name)
    if (!exists(dir)) continue
    if (exists(dir).isSymbolicLink() || !exists(join(dir, 'SKILL.md'))) throw Error('Check ' + dir)
    if (update && [consumer, 'supergit'].includes(name)) {
      const entry = current.skills[name]
      if (entry?.source !== 'andyfunke/' + name || entry.computedHash !== digest(dir)) {
        throw Error('Preserving untracked or modified skill ' + dir)
      }
    }
  }
  fs.mkdirSync('.agents/skills', { recursive: true })
  const root = fs.mkdtempSync('.agents/.supergit-')
  try {
    const changes = []
    const refresh = update || !exists(directory(consumer))
    if (refresh) {
      current.skills[consumer] = stage(root, consumer)
      changes.push(consumer)
    }
    const ranges = active.map(name => requirement(name === consumer && refresh
      ? join(root, directory(name)) : directory(name)))
    const sg = directory('supergit')
    const installed = exists(sg) && fs.readFileSync(join(sg, 'SKILL.md'), 'utf8')
      .match(/^# Supergit (\d+\.\d+\.\d+)$/m)?.[1]
    if (update || !installed || !ranges.every(range => semver.satisfies(installed, range))) {
      if (exists(sg) && !update && (current.skills.supergit?.source !== 'andyfunke/supergit' ||
          current.skills.supergit.computedHash !== digest(sg))) {
        throw Error('Preserving untracked or modified Supergit')
      }
      const tags = execFileSync('git', ['ls-remote', '--tags', 'https://github.com/andyfunke/supergit.git',
        'supergit--v*'], { encoding: 'utf8' })
      const release = select(tags, ranges)
      if (!exists(directory('supergit')) || current.skills.supergit?.commit !== release.commit) {
        current.skills.supergit = stage(root, 'supergit', release)
        changes.unshift('supergit')
      }
      console.log('Selected Supergit ' + release.version)
    }
    if (changes.length) apply(root, changes, current)
  } finally {
    if (!fs.readdirSync(root).some(file => file.startsWith('old-'))) {
      fs.rmSync(root, { recursive: true, force: true })
    } else {
      console.error('Previous files retained in ' + root)
    }
  }
}

if (require.main === module) {
  const [name, flag, ...extra] = process.argv.slice(2)
  if (!consumers.includes(name) || extra.length || (flag && flag !== '--update')) {
    console.error('Choose trismegistus or triple-hecate, optionally followed by --update')
    process.exit(2)
  }
  try {
    install(name, flag === '--update')
  } catch (error) {
    console.error(error.message)
    process.exitCode = 1
  }
}
module.exports = { select, digest, requirement, apply }
