import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { KINDS, MECHANISMS, type Mechanism } from '@time-piece-studio/catalogue'
import { deadBeat } from '@time-piece-studio/motion'
import { site } from '../build/site.ts'
import { createSiteServer, NAMED_BY_ITS_BYTES } from '../server/server.ts'
import { DEAD_BEAT_HISTORY } from '../src/dead-beat-words.ts'
import { across, lettersOf, widths } from '../src/landing-page.ts'
import { LANGUAGES } from '../src/language.ts'
import { DEAD_BEAT_ADDRESS, partsOfTheLaw } from '../src/mechanism-page.ts'
import { FILE_KINDS, PACK_FOLDER, partOf, readPack } from '../src/parts.ts'
import { type Address, LANDING_ADDRESS } from '../src/shell.ts'

const pack = readPack()
const files = await site()
type Language = (typeof LANGUAGES)[number]
const at = (address: Address, language: Language): string => String(files.get(`${address[language]}index.html`))
const page = (language: Language): string => at(DEAD_BEAT_ADDRESS, language)
const landing = (language: Language): string => at(LANDING_ADDRESS, language)
const COMMONS = `${pack.from}/tree/${pack.commit}`
const PAGES: readonly (readonly [string, Address, readonly string[]])[] = [
  ['landing', LANDING_ADDRESS, [COMMONS]],
  ['dead-beat', DEAD_BEAT_ADDRESS, [...DEAD_BEAT_HISTORY.map(({ source }) => source), COMMONS]],
]
const all = (text: string, pattern: RegExp): string[] => [...text.matchAll(pattern)].map(([, found]) => found ?? '')

test('the pack holds the files it names, from one commit', () => {
  assert.match(pack.commit, /^[0-9a-f]{40}$/)
  assert.deepEqual(Object.keys(pack.parts).sort(), ['escape-wheel', 'escapement-pallets'])
  for (const [slug, part] of Object.entries(pack.parts)) {
    for (const kind of FILE_KINDS) {
      const data = readFileSync(new URL(`${slug}/${slug}.${kind}`, PACK_FOLDER))
      assert.equal(data.length, part.files[kind].bytes)
      assert.equal(createHash('sha256').update(data).digest('hex'), part.files[kind].sha256)
    }
  }
})

test('the outlines are the parts: as wide as the solids, and the wheel has all its teeth', () => {
  const outline = (slug: string): [number, number][] => [...partOf(pack, slug).outline.matchAll(/(-?[\d.]+) (-?[\d.]+)/g)].map(([, x, y]) => [Number(x), Number(y)])
  for (const slug of Object.keys(pack.parts)) {
    const xs = outline(slug).map(([x]) => x)
    assert.ok(Math.abs(Math.max(...xs) - Math.min(...xs) - partOf(pack, slug).size[0]) < 0.1, slug)
  }
  const { teeth, outer_dia } = partsOfTheLaw(pack)
  const tips = outline('escape-wheel').filter(([x, y]) => Math.hypot(x, y) > outer_dia / 2 - 0.05)
  assert.equal(new Set(tips.map(([x, y]) => Math.round((Math.atan2(y, x) * teeth) / (2 * Math.PI)) % teeth).map((i) => (i + teeth) % teeth)).size, teeth)
  assert.ok(deadBeat(partsOfTheLaw(pack)).centreDistance > outer_dia / 2)
})

for (const [name, address, sources] of PAGES) for (const language of LANGUAGES) {
  test(`${name}, ${language}: every address on the page is served, and every other host is a source or the commons`, () => {
    const text = at(address, language)
    const ids = all(text, / id="([^"]+)"/g)
    assert.equal(new Set(ids).size, ids.length)
    const addresses = [...all(text, /(?:href|src)="([^"]+)"/g)]
    assert.ok(addresses.length > 20)
    const outside = new Set<string>()
    for (const address of addresses) {
      if (address.startsWith('#')) assert.ok(ids.includes(address.slice(1)), address)
      else if (address.startsWith('/')) {
        const [path = '', part] = address.split('#')
        const file = files.get(path.endsWith('/') ? `${path}index.html` : path)
        assert.ok(file !== undefined && (part === undefined || String(file).includes(` id="${part}"`)), address)
      }
      else outside.add(address.replaceAll('&amp;', '&'))
    }
    assert.deepEqual([...outside].sort(), [...sources].sort())
    for (const name of all(text, /aria-labelledby="([^"]+)"/g)) assert.ok(ids.includes(name), name)
  })

  test(`${name}, ${language}: nothing on the page needs a looser policy`, () => {
    const text = at(address, language)
    assert.doesNotMatch(text, / style="| on[a-z]+="|<style|<script(?![^>]* src=)|undefined|NaN|\[object/)
    assert.match(text, /<meta name="robots" content="noindex">/)
    assert.equal(all(text, /<(h1)[ >]/g).length, 1)
  })
}

for (const language of LANGUAGES) {
  test(`${language}: the page says that nobody has made the parts, and lists what is missing`, () => {
    const text = page(language)
    assert.match(text, language === 'es' ? /Nadie ha hecho todavía estas piezas/ : /Nobody has made these parts yet/)
    for (const { slice, page: own, name } of Object.values(MECHANISMS) as unknown as { slice: number; page?: string; name: Record<string, string> }[]) {
      assert.equal(text.includes(`<li>${name[language]}</li>`), slice === 1 && own === undefined, name[language])
    }
  })
}

test('every drawing shows the pair at one moment of its motion, never the wheel of one with the anchor of another', () => {
  const law = deadBeat(partsOfTheLaw(pack))
  const moments = Array.from({ length: 4000 }, (_, i) => law.at(i / 4000))
  const pairs = [...page('es').matchAll(/href="#o-wheel" transform="rotate\((-?[\d.]+)\)"\/>\s*<use class="anchor" href="#o-anchor" transform="translate\(0 -?[\d.]+\) rotate\((-?[\d.]+)\)"/g)]
  assert.equal(pairs.length, 6)
  // The wheel looks the same after each tooth.
  const apart = (a: number, b: number): number => Math.abs(((((a - b) % law.pitch) + law.pitch * 1.5) % law.pitch) - law.pitch / 2)
  for (const [, wheel, anchor] of pairs) {
    assert.ok(moments.some((at) => apart(at.wheel - 90, Number(wheel)) < 0.03 && Math.abs(-at.anchor - Number(anchor)) < 0.03), `${wheel} ${anchor}`)
  }
})

test('both languages have the same shape', () => {
  for (const [name, address] of PAGES) {
    const [es, en] = LANGUAGES.map((language) => all(at(address, language), /<([a-z][a-z0-9]*)/g))
    assert.deepEqual(es, en, name)
  }
})

for (const language of LANGUAGES) {
  test(`${language}: the landing has a box for every kind of clock, and says how many of its mechanisms have a page`, () => {
    const text = landing(language)
    const of = language === 'es' ? 'de' : 'of'
    for (const [id, { name, mechanisms }] of Object.entries(KINDS)) {
      assert.ok(text.includes(` id="${id}"`), id)
      assert.ok(text.includes(`href="#${id}"`), id)
      assert.ok(text.includes(name[language]), id)
      const box = text.slice(text.indexOf(`id="box-${id}"`)).split('</a>')[0] ?? ''
      const made = (mechanisms as readonly (keyof typeof MECHANISMS)[]).filter((one) => 'page' in MECHANISMS[one]).length
      if (id !== 'pendulum-clock') assert.ok(mechanisms.length === 0 || box.includes(`<span>${made} ${of} ${mechanisms.length}<`), id)
    }
    assert.match(text, new RegExp(`, 1 ${of} 5 `))
    // The lead says that one mechanism can be turned: change its words when a second one can.
    assert.equal(Object.values(MECHANISMS).filter((one) => 'page' in one).length, 1)
  })

  test(`${language}: the landing lists every mechanism once, and only what has a page is a link`, () => {
    const list = landing(language).split('<div class="groups">')[1]?.split('</section>')[0] ?? ''
    const mechanisms = Object.values<Mechanism>(MECHANISMS)
    assert.equal(all(list, /<(li)[ >]/g).length, mechanisms.length)
    for (const { name } of mechanisms) assert.ok(list.includes(`>${name[language]}<`), name.en)
    assert.deepEqual(all(list, /<a href="([^"]+)"/g), [DEAD_BEAT_ADDRESS[language]])
    assert.equal(all(list, /<li class="(next)">/g).length, mechanisms.filter(({ slice, page: own }) => slice === 1 && own === undefined).length)
    assert.match(landing(language), language === 'es' ? /Nadie ha hecho todavía estas piezas/ : /Nobody has made these parts yet/)
  })

  test(`${language}: every row of a shelf is full, and no box is too narrow or too wide for the style sheet`, () => {
    for (const worn of [true, false]) {
      const letters = Object.values(KINDS).filter((kind) => kind.worn === worn).map((kind) => lettersOf(kind, language))
      for (const [columns, first] of [[24, 14], [24, 24], [12, 12]] as const) {
        const taken = widths(letters, columns, first)
        assert.equal(taken.length, letters.length)
        assert.ok(taken.every((width) => width >= 3 && width <= 8), taken.join())
        let room: number = first
        for (const width of taken) {
          if (room === 0) room = columns
          assert.ok(width <= room, `${taken.join()} leaves a gap in a row of ${columns}`)
          room -= width
        }
      }
    }
  })
}

test('an open box has a full row of cells, or two of the same length', () => {
  for (const { mechanisms: { length } } of Object.values(KINDS)) {
    if (length > 0) assert.ok(across(length) <= 5 && length % across(length) === 0, `${length} cells`)
  }
})

test('the first script is small, and 3D waits in a file of its own', () => {
  const size = (address: string): number => files.get(address)?.length ?? 0
  for (const text of [page('es'), landing('es')]) {
    const [entry = ''] = all(text, /<script type="module" src="([^"]+)"/g)
    assert.ok(size(entry) > 0 && size(entry) < 12_000, `${size(entry)} bytes`)
  }
  const scripts = [...files.keys()].filter((address) => address.endsWith('.js'))
  assert.ok(scripts.some((address) => size(address) > 200_000))
  assert.ok(scripts.some((address) => String(Buffer.from(files.get(address) as Uint8Array)).includes('Three.js Authors')))
})

test('the server knows every file of the site, and which of them never change', () => {
  assert.doesNotThrow(() => createSiteServer(new Map([...files].map(([address, data]) => [address, Buffer.from(data)])), null))
  for (const address of files.keys()) assert.equal(NAMED_BY_ITS_BYTES.test(address), /\.(?:css|js|woff2)$/.test(address), address)
})
