const test = require('node:test')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const { tmpdir } = require('node:os')
const { join } = require('node:path')
const { select, apply, requirement } = require('../install.cjs')
const tags = ['1.1.0', '1.2.3', '1.10.0', '1.11.0-beta.1', '2.0.0']
  .map(version => 'a'.repeat(40) + '\trefs/tags/supergit--v' + version).join('\n')

test('highest stable compatible tag by numeric version', () => {
  assert.equal(select(tags, ['^1.1.0']).version, '1.10.0')
  assert.equal(select(tags, ['^1.1.0', '~1.2.0']).version, '1.2.3')
  assert.throws(() => select(tags, ['^1.1.0', '^2.0.0']), /No stable/)
})
test('use the peeled commit for annotated tags', () => {
  const commit = 'b'.repeat(40)
  assert.equal(select(tags + '\n' + commit + '\trefs/tags/supergit--v1.10.0^{}',
    ['^1.0.0']).commit, commit)
})
test('failed second replacement restores both existing skills and lock', () => {
  const before = process.cwd()
  const temp = fs.mkdtempSync(join(tmpdir(), 'supergit-test-'))
  try {
    process.chdir(temp)
    fs.mkdirSync('stage/.agents/skills', { recursive: true })
    fs.mkdirSync('.agents/skills', { recursive: true })
    fs.writeFileSync('skills-lock.json', 'original')
    for (const name of ['supergit', 'trismegistus']) fs.writeFileSync('.agents/skills/' + name, name)
    fs.writeFileSync('stage/.agents/skills/supergit', 'new')
    assert.throws(() => apply('stage', ['supergit', 'trismegistus'], {}), /ENOENT/)
    for (const name of ['supergit', 'trismegistus']) assert.equal(fs.readFileSync('.agents/skills/' + name, 'utf8'), name)
    assert.equal(fs.readFileSync('skills-lock.json', 'utf8'), 'original')
    assert.equal(requirement('.'), '^1.0.0')
    fs.writeFileSync('supergit.json', '{"name":"supergit","version":"bad"}')
    assert.throws(() => requirement('.'), /Invalid/)
  } finally {
    process.chdir(before)
    fs.rmSync(temp, { recursive: true })
  }
})

test('modified consumer fails before fetching and retains local files', () => {
  const { spawnSync } = require('node:child_process')
  const root = fs.mkdtempSync(join(tmpdir(), 'supergit-edits-'))
  try {
    const dir = join(root, '.agents/skills/trismegistus')
    fs.mkdirSync(dir, { recursive: true })
    fs.writeFileSync(join(dir, 'SKILL.md'), 'local edit')
    const lock = JSON.stringify({ version: 2, skills: {
      trismegistus: { source: 'andyfunke/trismegistus', computedHash: 'old' }
    } })
    fs.writeFileSync(join(root, 'skills-lock.json'), lock)
    const result = spawnSync(process.execPath, [require.resolve('../install.cjs'), 'trismegistus', '--update'],
      { cwd: root, encoding: 'utf8' })
    assert.equal(result.status, 1)
    assert.match(result.stderr, /Preserving untracked or modified/)
    assert.equal(fs.readFileSync(join(dir, 'SKILL.md'), 'utf8'), 'local edit')
    assert.equal(fs.readFileSync(join(root, 'skills-lock.json'), 'utf8'), lock)
  } finally {
    fs.rmSync(root, { recursive: true })
  }
})

test('native packages contain exactly the indexed tree and a compatible release', () => {
  const { digest } = require('../install.cjs')
  const semver = require('semver')
  for (const name of ['trismegistus', 'triple-hecate']) {
    const dir = join(__dirname, '..', 'native', name)
    const skill = join(dir, 'skills', name)
    const { sources } = JSON.parse(fs.readFileSync(join(dir, 'build.json')))
    assert.equal(digest(skill), sources.digest)
    assert.ok(semver.satisfies(sources.supergit.version, requirement(skill)))
  }
})
