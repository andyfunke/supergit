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
