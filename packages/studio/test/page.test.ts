import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { KINDS, MECHANISMS, type Mechanism } from '@time-piece-studio/catalogue'
import { site } from '../build/site.ts'
import { createSiteServer, NAMED_BY_ITS_BYTES } from '../server/server.ts'
import { DEAD_BEAT_ADDRESS, deadBeatKit } from '../src/dead-beat.ts'
import { DEAD_BEAT_HISTORY } from '../src/dead-beat-words.ts'
import { halfWidthAt, type Kit, partsOf } from '../src/figures.ts'
import { GOING_TRAIN_ADDRESS, goingTrainKit } from '../src/going-train.ts'
import { GOING_TRAIN_HISTORY } from '../src/going-train-words.ts'
import { across, lettersOf, widths } from '../src/landing-page.ts'
import { LANGUAGES } from '../src/language.ts'
import { middleOf } from '../src/models.ts'
import { MECHANISM_PAGES } from '../src/pages.ts'
import { FILE_KINDS, numberOf, PACK_FOLDER, partOf, readPack, sayingOf } from '../src/parts.ts'
import { type Address, LANDING_ADDRESS } from '../src/shell.ts'
import { stopsOf, SWISS_LEVER_ADDRESS, swissLeverKit } from '../src/swiss-lever.ts'
import { SWISS_LEVER_HISTORY } from '../src/swiss-lever-words.ts'

const pack = readPack()
const files = await site()
type Language = (typeof LANGUAGES)[number]
const at = (address: Address, language: Language): string => String(files.get(`${address[language]}index.html`))
const landing = (language: Language): string => at(LANDING_ADDRESS, language)
const COMMONS = `${pack.from}/tree/${pack.commit}`
const PAGES: readonly (readonly [string, Address, readonly string[]])[] = [
  ['landing', LANDING_ADDRESS, [COMMONS]],
  ['dead-beat', DEAD_BEAT_ADDRESS, [...DEAD_BEAT_HISTORY.map(({ source }) => source), COMMONS]],
  ['swiss-lever', SWISS_LEVER_ADDRESS, [...SWISS_LEVER_HISTORY.map(({ source }) => source), COMMONS]],
  ['going-train', GOING_TRAIN_ADDRESS, [...GOING_TRAIN_HISTORY.map(({ source }) => source), COMMONS]],
]
const MECHANISM_ONLY = PAGES.slice(1)
const KITS: readonly (readonly [string, Address, Kit, drawings: number])[] = [
  ['dead-beat', DEAD_BEAT_ADDRESS, deadBeatKit(pack), 6],
  ['swiss-lever', SWISS_LEVER_ADDRESS, swissLeverKit(pack), 8],
  ['going-train', GOING_TRAIN_ADDRESS, goingTrainKit(pack), 8],
]
const all = (text: string, pattern: RegExp): string[] => [...text.matchAll(pattern)].map(([, found]) => found ?? '')

test('the pack holds the files it names, from one commit', () => {
  assert.match(pack.commit, /^[0-9a-f]{40}$/)
  assert.deepEqual(Object.keys(pack.parts).sort(), [
    'escape-wheel', 'escapement-pallets', 'going-train-centre_wheel', 'going-train-seconds_pinion', 'going-train-third_wheel',
    'lever-escapement-lever', 'lever-escapement-roller', 'lever-escapement-wheel', 'mainspring-barrel-barrel',
    'motion-work-cannon_pinion', 'motion-work-hour_wheel', 'motion-work-minute_wheel', 'watch-hands-hour', 'watch-hands-minute', 'watch-hands-seconds',
  ])
  for (const [slug, part] of Object.entries(pack.parts)) {
    for (const kind of FILE_KINDS) {
      const data = readFileSync(new URL(`${slug}/${slug}.${kind}`, PACK_FOLDER))
      assert.equal(data.length, part.files[kind].bytes)
      assert.equal(createHash('sha256').update(data).digest('hex'), part.files[kind].sha256)
    }
  }
})

test('the outlines are the parts: as wide as the solids, and each wheel has all its teeth', () => {
  const outline = (slug: string): [number, number][] => [...partOf(pack, slug).outline.matchAll(/(-?[\d.]+) (-?[\d.]+)/g)].map(([, x, y]) => [Number(x), Number(y)])
  for (const slug of Object.keys(pack.parts)) {
    const xs = outline(slug).map(([x]) => x)
    assert.ok(Math.abs(Math.max(...xs) - Math.min(...xs) - partOf(pack, slug).size[0]) < 0.1, slug)
  }
  // The wheels of the train have as many teeth as the page says that they have.
  for (const [slug, teeth] of [
    ...['escape-wheel', 'lever-escapement-wheel'].map((one) => [one, numberOf(partOf(pack, one), 'teeth')] as const),
    ['mainspring-barrel-barrel', 72], ['going-train-centre_wheel', 64], ['going-train-third_wheel', 60], ['motion-work-minute_wheel', 36], ['motion-work-hour_wheel', 40],
  ] as const) {
    const across = partOf(pack, slug).size[0]
    const tips = outline(slug).filter(([x, y]) => Math.hypot(x, y) > across / 2 - 0.05)
    assert.equal(new Set(tips.map(([x, y]) => Math.round((Math.atan2(y, x) * teeth) / (2 * Math.PI)) % teeth).map((i) => (i + teeth) % teeth)).size, teeth, slug)
  }
  for (const [name, , { model, built, stacked }] of KITS) if (stacked !== true) assert.ok((model.parts[1]?.at[1] ?? 0) > (built[0]?.size[0] ?? 1e9) / 2, name)
})

test('a number that only picks from a list says the name of what it picks, and an option that is off says nothing', () => {
  const said = (slug: string, language: Language): (string | null)[] => partOf(pack, slug).numbers.map((number) => sayingOf(number, language))
  assert.deepEqual(said('watch-hands-hour', 'es'), ['dauphine', '36 mm', '6 mm', '1.2 mm', null, '9.2 mm'])
  assert.deepEqual(said('escape-wheel', 'en').slice(0, 2), ['30', '80 mm'])
  for (const slug of Object.keys(pack.parts)) for (const language of LANGUAGES) for (const one of said(slug, language)) assert.doesNotMatch(one ?? 'none', /[,;:]|^$/, slug)
})

test('a part that is not the same all the way up has its levels in order, and they reach from its lowest face to its highest', () => {
  for (const [slug, { levels, size }] of Object.entries(pack.parts)) {
    if (levels === undefined) continue
    for (const [i, { from, to }] of levels.entries()) assert.ok(from < to && from >= (levels[i - 1]?.to ?? -Infinity), slug)
    assert.ok(Math.abs((levels.at(-1)?.to ?? 0) - (levels[0]?.from ?? 0) - size[2]) < 0.05, slug)
  }
})

test('the lever comes to rest on its stops: at each end of its swing its bar touches one, and only one', () => {
  const { model, built } = swissLeverKit(pack)
  const [, lever] = built
  const arbor = model.parts[1]?.at[1] ?? 0
  assert.ok(lever !== undefined)
  const radius = numberOf(lever, 'bore') / 2
  // How far each stop stands from the bar's side, on the line across the bar at the height where they meet.
  const gaps = (stage: number): number[] => {
    const turn = ((model.at(middleOf(model, stage)).turns[1] ?? 0) * Math.PI) / 180
    return stopsOf(pack).map(([x, y]) => {
      const [along, aside] = [-x * Math.sin(turn) + (y - arbor) * Math.cos(turn), x * Math.cos(turn) + (y - arbor) * Math.sin(turn)]
      return Math.abs(aside) - radius - halfWidthAt(lever, along)
    })
  }
  for (const stage of [0, 3]) {
    const [touched = NaN, clear = NaN] = gaps(stage).toSorted((a, b) => a - b)
    assert.ok(Math.abs(touched) < 0.01, `${touched}`)
    assert.ok(clear > 1, `${clear}`)
  }
  assert.notEqual(gaps(0)[0]?.toFixed(1), gaps(3)[0]?.toFixed(1))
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

for (const [name, address] of MECHANISM_ONLY) for (const language of LANGUAGES) {
  test(`${name}, ${language}: the page says that nobody has made the parts, and lists what is missing`, () => {
    const text = at(address, language)
    assert.match(text, language === 'es' ? /Nadie ha hecho todavía estas piezas/ : /Nobody has made these parts yet/)
    for (const { slice, page: own, name } of Object.values(MECHANISMS) as unknown as { slice: number; page?: string; name: Record<string, string> }[]) {
      assert.equal(text.includes(`<li>${name[language]}</li>`), slice === 1 && own === undefined, name[language])
    }
  })
}

for (const [name, address, kit, drawings] of KITS) {
  test(`${name}: every drawing shows the parts at one moment of their motion, never the wheel of one with another part of another`, () => {
    const { model } = kit
    // The drawings are made at the start of the period or in the middle of a stage, or else at some moment between them.
    const moments = [...model.spans.map((_, i) => middleOf(model, i)), ...Array.from({ length: 20000 }, (_, i) => i / 20000)].map((phase) => model.at(phase).turns)
    const drawn = all(at(address, 'es'), /(<svg class="(?:flat|close-up|assembly)(?: stack| entire)*".*?<\/svg>)/gs)
    assert.equal(drawn.length, drawings)
    // The wheel looks the same after each tooth.
    const apart = (a: number, b: number): number => Math.abs(((((a - b) % model.pitch) + model.pitch * 1.5) % model.pitch) - model.pitch / 2)
    for (const drawing of drawn) {
      // A part with something under the others is drawn in two halves, and one of a stack in its levels. All must be in one place.
      const turns = partsOf(kit).map(([{ id }, { levels }]) => {
        const places = all(drawing, new RegExp(`<use class="${id}(?: over)?" href="#(?:[out]-${id}|l-${id}-\\d)" transform="([^"]+)"`, 'g'))
        if (kit.stacked === true && places.length === 0) return null
        assert.equal(places.length, levels === undefined ? 1 : kit.stacked === true ? levels.length : 2, id)
        assert.equal(new Set(places).size, 1, id)
        return Number(places[0]?.match(/rotate\((-?[\d.]+)\)/)?.[1])
      })
      assert.ok(turns.filter((turn) => turn !== null).length >= 2)
      assert.ok(moments.some((moment) => moment.every((turn, i) => {
        const shown = turns[i] ?? null
        return shown === null || (i === 0 ? apart(-turn, shown) : Math.abs(-turn - shown)) < 0.05
      })), turns.join(' '))
    }
  })
}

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
    const open = KINDS['pendulum-clock'].mechanisms
    assert.ok(text.includes(`, ${open.filter((one) => 'page' in MECHANISMS[one]).length} ${of} ${open.length} `))
    // The lead says what a yellow lid means, so there has to be one that is not the open box.
    assert.match(text, /class="carton made"/)
  })

  test(`${language}: the landing lists every mechanism once, and only what has a page is a link`, () => {
    const list = landing(language).split('<div class="groups">')[1]?.split('</section>')[0] ?? ''
    const mechanisms = Object.values<Mechanism>(MECHANISMS)
    assert.equal(all(list, /<(li)[ >]/g).length, mechanisms.length)
    for (const { name } of mechanisms) assert.ok(list.includes(`>${name[language]}<`), name.en)
    // Two mechanisms can share a page, and every page is of at least one.
    const linked = mechanisms.flatMap(({ page: own }) => (own === undefined ? [] : [MECHANISM_PAGES[own as keyof typeof MECHANISM_PAGES].address[language]]))
    assert.deepEqual(all(list, /<a href="([^"]+)"/g), linked)
    assert.deepEqual([...new Set(linked)], Object.values(MECHANISM_PAGES).map(({ address }) => address[language]))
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
  for (const text of PAGES.map(([, address]) => at(address, 'es'))) {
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
