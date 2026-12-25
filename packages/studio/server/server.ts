import { createHash } from 'node:crypto'
import { readdirSync, readFileSync } from 'node:fs'
import { createServer, type IncomingMessage, type Server, type ServerResponse } from 'node:http'
import { extname, join } from 'node:path'
import { gzipSync } from 'node:zlib'
import { HEADERS } from './headers.ts'

const TYPES: Readonly<Record<string, string>> = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8', '.woff2': 'font/woff2', '.stl': 'model/stl', '.3mf': 'model/3mf', '.step': 'model/step',
}
/** These are compressed already. */
const PACKED = new Set(['.woff2', '.3mf'])

/** A name that carries the digest of its bytes, as `build/site.ts` and esbuild write it: such a file never changes. */
export const NAMED_BY_ITS_BYTES = /^\/assets\/[a-z]+-(?:[0-9a-f]{10}|[0-9A-Z]{8})\.(?:css|js|woff2)$/

// `no-transform`: nobody on the way adds a script to a page or changes a part's file. So the pages are compressed here.
const FOR_A_YEAR = 'public, max-age=31536000, immutable, no-transform'
const ASK_FIRST = 'no-cache, no-transform'
const NEVER = 'no-store'

const NOTHING_HERE = 'No hay nada en esta dirección. / There is nothing at this address.\n'

interface Body {
  readonly bytes: Uint8Array
  readonly etag: string
}
interface File {
  readonly type: string
  readonly cache: string
  readonly plain: Body
  readonly small: Body | null
}

const bodyOf = (bytes: Uint8Array): Body => ({ bytes, etag: `"${createHash('sha256').update(bytes).digest('hex').slice(0, 32)}"` })

/** Every file of a built site, by its address. */
export function readSite(folder: string): Map<string, Uint8Array> {
  const files = readdirSync(folder, { recursive: true, withFileTypes: true }).filter((entry) => entry.isFile())
  return new Map(files.map(({ parentPath, name }) => {
    const path = join(parentPath, name)
    return [path.slice(join(folder, '/').length - 1), readFileSync(path)]
  }))
}

/** Whether a visitor who sends this `Accept-Language` reads English before Spanish. With neither, the site opens in Spanish. */
export function prefersEnglish(accepted = ''): boolean {
  const weight = (language: string): number => Math.max(0, ...accepted.split(',').map((one) => {
    const [tag = '', ...rest] = one.trim().toLowerCase().split(';')
    if (tag.split('-')[0] !== language) return 0
    const q = rest.map((part) => part.trim()).find((part) => part.startsWith('q='))
    return q === undefined ? 1 : Number(q.slice(2)) || 0
  }))
  return weight('en') > weight('es')
}

const accepts = ({ headers }: IncomingMessage, coding: string): boolean =>
  String(headers['accept-encoding'] ?? '').split(',').some((one) => {
    const [name, q] = one.trim().toLowerCase().split(/\s*;\s*q=/)
    return name === coding && (q === undefined || Number(q) > 0)
  })

const has = ({ headers }: IncomingMessage, etag: string): boolean =>
  (headers['if-none-match'] ?? '').split(',').some((tag) => tag.trim().replace(/^W\//, '') === etag)

/**
 * Answers for a built site from memory. It reads no file once it is made, opens no connection, keeps nothing about a
 * visitor and does not listen by itself.
 */
export function createSiteServer(site: ReadonlyMap<string, Uint8Array>, revision: string | null): Server {
  const files = new Map([...site].map(([address, bytes]): [string, File] => {
    const end = extname(address)
    const type = TYPES[end]
    if (type === undefined) throw new Error(`${address}: no type is known for it`)
    const small = PACKED.has(end) ? null : bodyOf(gzipSync(bytes))
    return [address, { type, cache: NAMED_BY_ITS_BYTES.test(address) ? FOR_A_YEAR : ASK_FIRST, plain: bodyOf(bytes), small }]
  }))
  for (const page of ['/es/index.html', '/en/index.html']) if (!files.has(page)) throw new Error(`the site has no ${page}`)
  const health = JSON.stringify({ status: 'ok', revision })

  const say = (response: ServerResponse, status: number, text: string, headers: Record<string, string> = {}, type = 'text/plain; charset=utf-8'): void => {
    response.writeHead(status, { ...HEADERS, 'Cache-Control': NEVER, 'Content-Type': type, 'Content-Length': Buffer.byteLength(text), ...headers }).end(text)
  }

  return createServer((request, response) => {
    if (request.method !== 'GET' && request.method !== 'HEAD') return say(response, 405, 'GET, HEAD\n', { Allow: 'GET, HEAD' })
    const [address = '/'] = (request.url ?? '/').split('?')
    if (address === '/health') return say(response, 200, health, {}, 'application/json; charset=utf-8')
    if (address === '/') {
      const home = prefersEnglish(request.headers['accept-language']) ? '/en/' : '/es/'
      return say(response, 302, `${home}\n`, { Location: home, Vary: 'Accept-Language' })
    }

    // The addresses of the site are plain letters, so nothing is decoded: what is not a key of the map does not exist.
    const file = files.get(address.endsWith('/') ? `${address}index.html` : address)
    if (file === undefined) {
      return files.has(`${address}/index.html`) ? say(response, 308, `${address}/\n`, { Location: `${address}/` }) : say(response, 404, NOTHING_HERE)
    }
    const small = file.small !== null && accepts(request, 'gzip') ? file.small : null
    const { bytes, etag } = small ?? file.plain
    const headers = { ...HEADERS, 'Cache-Control': file.cache, ETag: etag, ...(file.small === null ? {} : { Vary: 'Accept-Encoding' }) }
    if (has(request, etag)) return void response.writeHead(304, headers).end()
    response.writeHead(200, { ...headers, 'Content-Type': file.type, 'Content-Length': bytes.length, ...(small === null ? {} : { 'Content-Encoding': 'gzip' }) }).end(bytes)
  })
}
