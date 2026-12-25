import assert from 'node:assert/strict'
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs'
import { request, type IncomingHttpHeaders } from 'node:http'
import type { AddressInfo } from 'node:net'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { after, before, test } from 'node:test'
import { gunzipSync } from 'node:zlib'
import { HEADERS } from '../server/headers.ts'
import { createSiteServer, prefersEnglish, readSite } from '../server/server.ts'

const PAGE = `<!doctype html><title>x</title>${'<p>dead-beat</p>'.repeat(50)}`
const SITE: Readonly<Record<string, string>> = {
  '/es/index.html': PAGE, '/en/index.html': `${PAGE}en`, '/en/a/index.html': PAGE,
  '/assets/studio-0123456789.css': 'a{}', '/assets/solid-ABCD2345.js': 'x', '/assets/gabarito-licence.txt': 'OFL', '/parts/w/w.3mf': 'zip', '/parts/w/w.stl': 'solid',
}
const folder = mkdtempSync(join(tmpdir(), 'studio-'))
for (const [address, text] of Object.entries(SITE)) {
  mkdirSync(join(folder, address, '..'), { recursive: true })
  writeFileSync(join(folder, address), text)
}
const server = createSiteServer(readSite(folder), 'abc123')

interface Answer { status: number; headers: IncomingHttpHeaders; body: Buffer }
/** Asks with the address exactly as it is written: `fetch` would tidy it first. */
const ask = (path: string, headers: Record<string, string> = {}, method = 'GET'): Promise<Answer> => new Promise((resolve, reject) => {
  const { port } = server.address() as AddressInfo
  request({ host: '127.0.0.1', port, path, method, headers }, (answer) => {
    const chunks: Buffer[] = []
    answer.on('data', (chunk: Buffer) => chunks.push(chunk)).on('end', () => resolve({ status: answer.statusCode ?? 0, headers: answer.headers, body: Buffer.concat(chunks) }))
  }).on('error', reject).end()
})

before(() => new Promise<void>((resolve) => server.listen(0, '127.0.0.1', resolve)))
after(() => {
  server.close()
  server.closeAllConnections()
  rmSync(folder, { recursive: true })
})

test('it reads every file of the site by its address', () => {
  assert.deepEqual([...readSite(folder).keys()].sort(), Object.keys(SITE).sort())
  assert.deepEqual([...readSite(`${folder}/`).keys()].sort(), Object.keys(SITE).sort())
})

test('every answer carries the headers of the studio', async () => {
  for (const path of ['/', '/es/', '/en/a', '/health', '/nothing', '/parts/w/w.stl']) {
    const { headers } = await ask(path)
    for (const [name, value] of Object.entries(HEADERS)) assert.equal(headers[name.toLowerCase()], value, `${path} ${name}`)
    assert.equal(headers['set-cookie'], undefined)
  }
})

test('the first address leads to the language of the visitor, and to Spanish with neither', async () => {
  for (const [accepted, english] of [
    ['', false], ['es-MX,es;q=0.9,en;q=0.8', false], ['en-US,en;q=0.9', true], ['en;q=0.5,es;q=0.9', false],
    ['fr-FR,fr;q=0.9,en;q=0.8', true], ['fr', false], ['en;q=0,es;q=0.1', false], ['est', false],
  ] as const) {
    assert.equal(prefersEnglish(accepted), english, accepted)
    const { status, headers } = await ask('/', accepted === '' ? {} : { 'accept-language': accepted })
    assert.deepEqual([status, headers.location, headers.vary], [302, english ? '/en/' : '/es/', 'Accept-Language'])
  }
})

test('a page is sent compressed to who can read it so, and it is the same page', async () => {
  const plain = await ask('/es/')
  assert.deepEqual([plain.status, plain.headers['content-type'], plain.headers['content-encoding']], [200, 'text/html; charset=utf-8', undefined])
  assert.equal(String(plain.body), PAGE)
  const small = await ask('/es/', { 'accept-encoding': 'br, gzip' })
  assert.equal(small.headers['content-encoding'], 'gzip')
  assert.equal(String(gunzipSync(small.body)), PAGE)
  assert.notEqual(small.headers.etag, plain.headers.etag)
  assert.equal((await ask('/es/', { 'accept-encoding': 'gzip;q=0' })).headers['content-encoding'], undefined)
  assert.equal((await ask('/parts/w/w.3mf', { 'accept-encoding': 'gzip' })).headers['content-encoding'], undefined)
})

test('what never changes is kept for a year, and the rest is asked for each time', async () => {
  for (const path of ['/assets/studio-0123456789.css', '/assets/solid-ABCD2345.js']) assert.match((await ask(path)).headers['cache-control'] ?? '', /immutable/, path)
  for (const path of ['/es/', '/assets/gabarito-licence.txt', '/parts/w/w.stl']) {
    const { headers } = await ask(path)
    assert.match(headers['cache-control'] ?? '', /^no-cache/, path)
    const again = await ask(path, { 'if-none-match': `"other", W/${headers.etag}` })
    assert.deepEqual([again.status, again.body.length], [304, 0])
  }
})

test('a folder without its last slash leads to the page, and what is not there is said', async () => {
  const folderOf = await ask('/en/a?from=x')
  assert.deepEqual([folderOf.status, folderOf.headers.location], [308, '/en/a/'])
  for (const path of ['/nothing', '//example.org', '/../server/main.ts', '/es/%2e%2e/x', '/assets/', '/__proto__', '/%']) {
    assert.equal((await ask(path)).status, 404, path)
  }
})

test('it only reads', async () => {
  const head = await ask('/es/', {}, 'HEAD')
  assert.deepEqual([head.status, head.body.length, head.headers['content-length']], [200, 0, String(PAGE.length)])
  const post = await ask('/es/', {}, 'POST')
  assert.deepEqual([post.status, post.headers.allow], [405, 'GET, HEAD'])
})

test('its health says which commit it is', async () => {
  const { status, body, headers } = await ask('/health')
  assert.deepEqual([status, JSON.parse(String(body)), headers['cache-control']], [200, { status: 'ok', revision: 'abc123' }, 'no-store'])
})

test('a site that is not whole, or has a file it cannot name, does not start', () => {
  assert.throws(() => createSiteServer(new Map([['/es/index.html', Buffer.from('')]]), null), /\/en\/index\.html/)
  assert.throws(() => createSiteServer(new Map([...readSite(folder), ['/a.exe', Buffer.from('')]]), null), /a\.exe/)
})
