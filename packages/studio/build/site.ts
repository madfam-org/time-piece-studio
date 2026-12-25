import { createHash } from 'node:crypto'
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { gzipSync } from 'node:zlib'
import { build } from 'esbuild'
import { landingPage } from '../src/landing-page.ts'
import { LANGUAGES } from '../src/language.ts'
import { MECHANISM_PAGES } from '../src/pages.ts'
import { FILE_KINDS, PACK_FOLDER, readPack } from '../src/parts.ts'
import { LANDING_ADDRESS } from '../src/shell.ts'

/** Every file of the site, by its address. */
export async function site(): Promise<Map<string, Uint8Array | string>> {
  const files = new Map<string, Uint8Array | string>()
  const at = (path: string): string => fileURLToPath(new URL(`../${path}`, import.meta.url))

  const named = (name: string, end: string, data: Uint8Array): string => {
    const address = `/assets/${name}-${createHash('sha256').update(data).digest('hex').slice(0, 10)}.${end}`
    files.set(address, data)
    return address
  }
  const font = named('gabarito', 'woff2', readFileSync(at('assets/fonts/gabarito-latin.woff2')))
  files.set('/assets/gabarito-licence.txt', readFileSync(at('assets/fonts/OFL.txt')))
  const style = named('studio', 'css', Buffer.from(readFileSync(at('src/studio.css'), 'utf8').replace('/assets/gabarito.woff2', font)))

  /** One script with what it needs, and what it loads later in files of their own. */
  const scriptOf = async (name: string, source: string): Promise<string> => {
    const { outputFiles, metafile } = await build({
      entryPoints: { [name]: at(source) },
      outdir: '/assets',
      entryNames: '[name]-[hash]',
      chunkNames: '[name]-[hash]',
      bundle: true, splitting: true, format: 'esm', platform: 'browser', target: ['chrome120', 'firefox121', 'safari17.2'],
      minify: true, legalComments: 'eof', metafile: true, write: false, logLevel: 'warning',
    })
    for (const { path, contents } of outputFiles) files.set(`/assets/${path.split(/[\\/]/).at(-1)}`, contents)
    const entry = Object.entries(metafile.outputs).find(([, { entryPoint }]) => entryPoint?.endsWith(source))
    if (entry === undefined) throw new Error(`${source} came out with no entry`)
    return `/assets/${entry[0].split('/').at(-1)}`
  }
  const [script, landing] = await Promise.all([scriptOf('studio', 'src/client/main.ts'), scriptOf('landing', 'src/client/box.ts')])

  const pack = readPack()
  for (const [slug, part] of Object.entries(pack.parts)) {
    for (const kind of FILE_KINDS) {
      const data = readFileSync(new URL(`${slug}/${slug}.${kind}`, PACK_FOLDER))
      if (createHash('sha256').update(data).digest('hex') !== part.files[kind].sha256) throw new Error(`${slug}.${kind} is not the file the pack names`)
      files.set(`/parts/${slug}/${slug}.${kind}`, data)
    }
  }
  for (const language of LANGUAGES) {
    files.set(`${LANDING_ADDRESS[language]}index.html`, landingPage(language, pack, { style, script: landing, font }).markup)
    for (const { address, write } of Object.values(MECHANISM_PAGES)) files.set(`${address[language]}index.html`, write(language, pack, { style, script, font }).markup)
  }
  return files
}

/** `node build/site.ts <folder>` writes the site there, in place of what it held. */
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [, , folder] = process.argv
  if (folder === undefined) throw new Error('usage: node build/site.ts <folder>')
  const files = await site()
  rmSync(folder, { recursive: true, force: true })
  for (const [address, data] of files) {
    const file = join(folder, address)
    mkdirSync(dirname(file), { recursive: true })
    writeFileSync(file, data)
    if (/\.(js|css|html)$/.test(address)) console.log(`${address}: ${Math.round(gzipSync(data).length / 100) / 10} KB gzipped`)
  }
}
