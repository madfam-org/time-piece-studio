import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { MECHANISMS } from '@time-piece-studio/catalogue'
import { deadBeat } from '@time-piece-studio/motion'
import { site } from '../build/site.ts'
import { DEAD_BEAT_HISTORY } from '../src/dead-beat-words.ts'
import { LANGUAGES } from '../src/language.ts'
import { DEAD_BEAT_ADDRESS, partsOfTheLaw } from '../src/mechanism-page.ts'
import { FILE_KINDS, PACK_FOLDER, partOf, readPack } from '../src/parts.ts'

const pack = readPack()
const files = await site()
const page = (language: (typeof LANGUAGES)[number]): string => String(files.get(`${DEAD_BEAT_ADDRESS[language]}index.html`))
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
  const at = (slug: string): [number, number][] => [...partOf(pack, slug).outline.matchAll(/(-?[\d.]+) (-?[\d.]+)/g)].map(([, x, y]) => [Number(x), Number(y)])
  for (const slug of Object.keys(pack.parts)) {
    const xs = at(slug).map(([x]) => x)
    assert.ok(Math.abs(Math.max(...xs) - Math.min(...xs) - partOf(pack, slug).size[0]) < 0.1, slug)
  }
  const { teeth, outer_dia } = partsOfTheLaw(pack)
  const tips = at('escape-wheel').filter(([x, y]) => Math.hypot(x, y) > outer_dia / 2 - 0.05)
  assert.equal(new Set(tips.map(([x, y]) => Math.round((Math.atan2(y, x) * teeth) / (2 * Math.PI)) % teeth).map((i) => (i + teeth) % teeth)).size, teeth)
  assert.ok(deadBeat(partsOfTheLaw(pack)).centreDistance > outer_dia / 2)
})

for (const language of LANGUAGES) {
  test(`${language}: every address on the page is served, and every other host is a source or the commons`, () => {
    const text = page(language)
    const ids = all(text, / id="([^"]+)"/g)
    assert.equal(new Set(ids).size, ids.length)
    const addresses = [...all(text, /(?:href|src)="([^"]+)"/g)]
    assert.ok(addresses.length > 20)
    const outside = new Set<string>()
    for (const address of addresses) {
      if (address.startsWith('#')) assert.ok(ids.includes(address.slice(1)), address)
      else if (address.startsWith('/')) assert.ok(files.has(address.endsWith('/') ? `${address}index.html` : address), address)
      else outside.add(address.replaceAll('&amp;', '&'))
    }
    assert.deepEqual([...outside].sort(), [...DEAD_BEAT_HISTORY.map(({ source }) => source), `${pack.from}/tree/${pack.commit}`].sort())
    for (const name of all(text, /aria-labelledby="([^"]+)"/g)) assert.ok(ids.includes(name), name)
  })

  test(`${language}: nothing on the page needs a looser policy`, () => {
    const text = page(language)
    assert.doesNotMatch(text, / style="| on[a-z]+="|<style|<script(?![^>]* src=)|undefined|NaN|\[object/)
    assert.match(text, /<meta name="robots" content="noindex">/)
    assert.equal(all(text, /<(h1)[ >]/g).length, 1)
  })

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
  const [es, en] = LANGUAGES.map((language) => all(page(language), /<([a-z][a-z0-9]*)/g))
  assert.deepEqual(es, en)
})

test('the first script is small, and 3D waits in a file of its own', () => {
  const text = page('es')
  const [entry = ''] = all(text, /<script type="module" src="([^"]+)"/g)
  const size = (address: string): number => files.get(address)?.length ?? 0
  assert.ok(size(entry) > 0 && size(entry) < 12_000, `${size(entry)} bytes`)
  const scripts = [...files.keys()].filter((address) => address.endsWith('.js'))
  assert.ok(scripts.some((address) => size(address) > 200_000))
  assert.ok(scripts.some((address) => String(Buffer.from(files.get(address) as Uint8Array)).includes('Three.js Authors')))
})
