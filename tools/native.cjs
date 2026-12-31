// Build native plugin caches from committed skill trees. Only the source repositories are edited by hand.
const fs = require('node:fs')
const { join, dirname, resolve } = require('node:path')
const { execFileSync } = require('node:child_process')
const semver = require('semver')
const { select, digest } = require('../install.cjs')

const root = resolve(__dirname, '..')
const names = ['trismegistus', 'triple-hecate']
const git = (cwd, ...args) => execFileSync('git', args, { cwd })
const read = p => JSON.parse(fs.readFileSync(p, 'utf8'))
function write(p, content) {
  fs.mkdirSync(dirname(p), { recursive: true })
  fs.writeFileSync(p, content)
}
const json = (p, data) => write(p, JSON.stringify(data, null, 2) + '\n')

function copySkill(repo, commit, name, dest) {
  const prefix = 'skills/' + name + '/'
  const files = git(repo, 'ls-tree', '-rz', commit, '--', prefix).toString().split('\0').filter(Boolean)
  for (const entry of files) {
    const match = entry.match(/^100(?:644|755) blob ([a-f0-9]+)\t(.+)$/)
    if (!match || !match[2].startsWith(prefix)) throw Error('Unexpected source ' + entry)
    const file = match[2].slice(prefix.length)
    if (!/^[a-zA-Z0-9_./-]+$/.test(file) || file.split('/').some(x => x.startsWith('.'))) {
      throw Error('Invalid skill path ' + file)
    }
    const destFile = join(dest, file === 'SKILL.md' && name === 'supergit' ? 'SUPERGIT.md' : file)
    if (fs.existsSync(destFile)) throw Error('Conflicting package path ' + destFile)
    write(destFile, git(repo, 'cat-file', 'blob', match[1]))
  }
}

function build(sources, out, tags) {
  const catalog = read(join(root, '.claude-plugin/marketplace.json'))
  const codex = read(join(root, '.agents/plugins/marketplace.json'))
  codex.plugins = codex.plugins.filter(p => p.name === 'supergit')
  const inputs = names.map(name => {
    const repo = join(sources, name)
    const commit = git(repo, 'rev-parse', 'HEAD').toString().trim()
    const manifest = JSON.parse(git(repo, 'show', commit + ':.claude-plugin/plugin.json'))
    const dep = JSON.parse(git(repo, 'show', commit + ':skills/' + name + '/supergit.json'))
    if (manifest.name !== name || dep.name !== 'supergit' || !semver.validRange(dep.version) ||
        manifest.dependencies[0].version !== dep.version) throw Error('Invalid dependency for ' + name)
    return { name, repo, commit, manifest, dep }
  })
  const release = select(tags, inputs.map(item => item.dep.version))
  const sg = JSON.parse(git(root, 'show', release.commit + ':.claude-plugin/plugin.json'))
  if (sg.name !== 'supergit' || sg.version !== release.version) throw Error('Release tag mismatch')
  for (const { name, repo, commit, manifest, dep } of inputs) {
    const path = './native/' + name
    const dir = join(out, path)
    const skill = join(dir, 'skills', name)
    copySkill(repo, commit, name, skill)
    copySkill(root, release.commit, 'supergit', skill)
    const start = join(skill, 'SKILL.md')
    const text = fs.readFileSync(start, 'utf8')
    const invocation = /Use the installed \*\*Supergit v1\*\* skill or read its .*? before each pass\./
    if (!invocation.test(text)) throw Error('Review Supergit instructions for ' + name)
    write(start, text.replace(invocation,
      'Before each pass, read [Supergit ' + release.version + '](SUPERGIT.md) and use its bundled doctrine and scripts relative to this directory.'))
    const notice = name === 'triple-hecate' ? 'LICENSE' : 'NOTICE.md'
    // Only ship notices present in the selected upstream revision.
    if (git(repo, 'ls-tree', '--name-only', commit, '--', notice).length) {
      write(join(dir, notice), git(repo, 'show', commit + ':' + notice).toString().trimEnd() + '\n')
    }
    const metadata = {
      consumer: manifest.repository, version: manifest.version,
      tree: git(repo, 'rev-parse', commit + ':skills/' + name).toString().trim(),
      supergit: release, digest: digest(skill)
    }
    const previous = join(root, path, 'build.json')
    const old = fs.existsSync(previous) ? read(previous) : null
    const version = old && JSON.stringify(old.sources) === JSON.stringify(metadata)
      ? old.version : semver.inc(old && semver.gt(old.version, manifest.version) ? old.version : manifest.version, 'patch')
    json(join(dir, 'build.json'), { version, sources: metadata })
    const common = { name, version, description: manifest.description, author: manifest.author,
      repository: manifest.repository }
    json(join(dir, '.claude-plugin/plugin.json'), { ...common, dependencies: [{ ...dep, marketplace: 'supergit' }] })
    json(join(dir, '.codex-plugin/plugin.json'), { ...common, skills: './skills/' })
    const entry = catalog.plugins.find(p => p.name === name)
    Object.assign(entry, { source: path, description: manifest.description, dependencies: [dep] })
    codex.plugins.push({ ...codex.plugins[0], name, source: { source: 'local', path } })
    console.log(name, version, 'Supergit', release.version)
  }
  json(join(out, '.agents/plugins/marketplace.json'), codex)
  json(join(out, '.claude-plugin/marketplace.json'), catalog)
}

const tmp = fs.mkdtempSync(join(root, '.native-build-'))
try {
  const tags = git(root, 'show-ref', '--tags', '--dereference').toString()
  build(resolve(process.argv[2] || join(root, '..')), tmp, tags)
  for (const name of names) {
    const dest = join(root, 'native', name)
    fs.mkdirSync(dirname(dest), { recursive: true })
    if (fs.existsSync(dest)) fs.renameSync(dest, join(tmp, 'old-' + name))
    fs.renameSync(join(tmp, 'native', name), dest)
  }
  for (const file of ['.agents/plugins/marketplace.json', '.claude-plugin/marketplace.json']) {
    fs.renameSync(join(tmp, file), join(root, file))
  }
} finally {
  fs.rmSync(tmp, { recursive: true, force: true })
}
