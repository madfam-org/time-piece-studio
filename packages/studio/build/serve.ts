import { readFile, realpath } from 'node:fs/promises'
import { createServer } from 'node:http'
import { extname, join, resolve, sep } from 'node:path'
import { HEADERS } from '../src/headers.ts'

const TYPES: Readonly<Record<string, string>> = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8', '.woff2': 'font/woff2', '.stl': 'model/stl', '.3mf': 'model/3mf', '.step': 'model/step',
}

/** A server for this machine only, to look at the site and to check it with the headers it will be sent with. */
const [, , folder = 'dist/site', port = '4186'] = process.argv
const root = await realpath(resolve(folder))
createServer((request, response) => {
  const send = async (): Promise<void> => {
    const path = decodeURIComponent((request.url ?? '/').split('?')[0] ?? '/')
    const file = await realpath(join(root, path.endsWith('/') ? `${path}index.html` : path))
    if (!file.startsWith(root + sep)) throw new Error('outside the site')
    const data = await readFile(file)
    response.writeHead(200, { ...HEADERS, 'Content-Type': TYPES[extname(file)] ?? 'application/octet-stream' }).end(data)
  }
  send().catch(() => response.writeHead(404, HEADERS).end())
}).listen(Number(port), '127.0.0.1', () => console.log(`http://127.0.0.1:${port}/es/mecanismos/ancora-de-reposo/`))
