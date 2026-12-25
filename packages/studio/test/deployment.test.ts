import assert from 'node:assert/strict'
import { readdirSync, readFileSync } from 'node:fs'
import { test } from 'node:test'

/** A file of the repository without its comments. */
const read = (path: string): string => readFileSync(new URL(`../../../${path}`, import.meta.url), 'utf8').split('\n').filter((line) => !/^\s*#/.test(line)).join('\n')
const all = (text: string, pattern: RegExp): string[] => [...text.matchAll(pattern)].map(([, found]) => found ?? '')

const PLACE = 'infra/k8s/production/'
const declared = read('enclii.yaml')
const web = read(`${PLACE}web.yaml`)

/** The addresses that the owner has given his word for. The platform makes an address as soon as `main` names it. */
const ADDRESSES: readonly string[] = ['tps.madfam.io']

test('nothing is built or put in place by itself', () => {
  const triggers = read('.github/workflows/build-deploy.yml').split(/^on:$/m)[1]?.split(/^\S/m)[0] ?? ''
  assert.deepEqual(all(triggers, /^ {2}(\w+):/gm), ['workflow_dispatch'])
  assert.deepEqual(all(declared, /autoDeploy: (\w+)/g), ['false'])
})

test('no address is declared but those that the owner gave his word for', () => {
  const domains = declared.split(/^ {2}domains:$/m)[1]?.split(/^ {2}\S/m)[0] ?? ''
  assert.equal(domains, ADDRESSES.map((name) => `\n    - name: ${name}\n      environment: production\n      port: 80`).join('') + (ADDRESSES.length > 0 ? '\n' : ''))
  assert.deepEqual([...new Set(all(declared + web, /\b([\w-]+\.madfam\.io)\b/g))], ADDRESSES)
})

test('the folder is one that the platform takes: flat, listed whole, and with nothing that is the platform\'s to write', () => {
  const list = read(`${PLACE}kustomization.yaml`)
  assert.deepEqual(all(list, /^- (\S+\.yaml)$/gm).sort(), readdirSync(new URL(`../../../${PLACE}`, import.meta.url)).filter((name) => name !== 'kustomization.yaml').sort())
  assert.deepEqual(all(list, /^(\w+):/gm), ['apiVersion', 'kind', 'namespace', 'resources', 'images'])
  assert.deepEqual(all(web, /^kind: (\w+)$/gm), ['Deployment', 'Service'])
})

test('what is declared is what runs', () => {
  for (const [name, inPlace, inDeclaration] of [
    ['replicas', / {2}replicas: (\d+)/, / {4}replicas: (\d+)/],
    ['port', /containerPort: (\d+)/, /^ {4}port: (\d+)/m],
    ['cpu asked', /requests: \{ cpu: (\w+)/, /requests: \{ cpu: "(\w+)"/],
    ['memory asked', /requests: .*memory: (\w+)/, /requests: .*memory: "(\w+)"/],
    ['memory at most', /limits: .*memory: (\w+)/, /limits: .*memory: "(\w+)"/],
  ] as const) {
    const found = web.match(inPlace)?.[1]
    assert.ok(found !== undefined, name)
    assert.equal(declared.match(inDeclaration)?.[1], found, name)
  }
  assert.match(read('Dockerfile'), new RegExp(`PORT=${web.match(/containerPort: (\d+)/)?.[1]}\\b`))
  assert.match(declared, /^ {2}status: \{ enabled: false \}$/m)
})
