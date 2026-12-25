import type { AddressInfo } from 'node:net'
import { createSiteServer, readSite } from './server.ts'

/**
 * Serves a built site. With no settings it is for this machine only, to look at the site and to check it. In place, the
 * image sets where it listens and which commit it is (`Dockerfile`).
 */
const { SITE = 'dist/site', LISTEN = '127.0.0.1', PORT = '4186', REVISION } = process.env
const site = readSite(SITE)
const server = createSiteServer(site, REVISION || null)
server.listen(Number(PORT), LISTEN, () => {
  const { address, port } = server.address() as AddressInfo
  console.log(`http://${address}:${port}/es/: ${site.size} files, revision ${REVISION || 'not given'}`)
})

for (const signal of ['SIGTERM', 'SIGINT'] as const) {
  process.once(signal, () => {
    server.close(() => console.log(`stopped by ${signal}`))
    server.closeIdleConnections()
    // The answers under way have this long to end.
    setTimeout(() => server.closeAllConnections(), 10_000).unref()
  })
}
