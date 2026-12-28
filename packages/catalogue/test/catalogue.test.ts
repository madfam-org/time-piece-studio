import assert from 'node:assert/strict'
import { test } from 'node:test'
import { GROUPS, isCovered, KINDS, MECHANISMS, type Kind, type Mechanism, type MechanismId, type Named } from '../src/index.ts'

const mechanisms = Object.entries(MECHANISMS) as [MechanismId, Mechanism][]
const kinds = Object.entries(KINDS) as [string, Kind][]

test('the catalogue was read', () => {
  assert.ok(mechanisms.length >= 60)
  assert.ok(kinds.length >= 35)
})

test('every name is in both languages, and no two entries share one', () => {
  const lists: Named[][] = [Object.values(GROUPS), mechanisms.map(([, one]) => one.name), kinds.map(([, one]) => one.name)]
  for (const names of lists) {
    for (const language of ['es', 'en'] as const) {
      const words = names.map((name) => name[language])
      for (const word of words) assert.match(word, /^\p{Lu}\S*( \S+)*$/u)
      assert.deepEqual(words.filter((word, i) => words.indexOf(word) !== i), [])
    }
  }
})

test('every id can stand in an address', () => {
  for (const [id] of [...mechanisms, ...kinds]) assert.match(id, /^[a-z]+(-[a-z]+)*$/)
})

test('every group has a mechanism, and every mechanism of the first two slices is used by a kind', () => {
  const groups = new Set(mechanisms.map(([, one]) => one.group))
  assert.deepEqual(Object.keys(GROUPS).filter((group) => !groups.has(group as keyof typeof GROUPS)), [])
  const used = new Set(kinds.flatMap(([, kind]) => kind.mechanisms))
  assert.deepEqual(mechanisms.filter(([id, one]) => one.slice <= 2 && !used.has(id)).map(([id]) => id), [])
})

test('no kind names a mechanism twice', () => {
  for (const [id, kind] of kinds) assert.equal(new Set(kind.mechanisms).size, kind.mechanisms.length, id)
})

test('the mechanisms with a page are the ones the studio has, and one kind has all of its own', () => {
  assert.deepEqual(mechanisms.flatMap(([id, one]) => (one.page === undefined ? [] : [[id, one.page]])), [
    ['dead-beat', 'dead-beat'], ['swiss-lever', 'swiss-lever'], ['going-train', 'going-train'], ['motion-work', 'going-train'],
  ])
  assert.deepEqual(kinds.filter(([, kind]) => isCovered(kind)).map(([id]) => id), ['skeleton-watch'])
})

test('a kind is covered only when all its mechanisms are', () => {
  const withPages = (...ids: string[]) =>
    Object.fromEntries(mechanisms.map(([id, one]) => [id, ids.includes(id) ? { ...one, page: id } : one])) as unknown as Record<MechanismId, Mechanism>
  const digital: Kind = KINDS['digital-watch']
  assert.equal(isCovered(digital, withPages('quartz-crystal', 'divider', 'segments-lcd')), false)
  assert.equal(isCovered(digital, withPages(...digital.mechanisms)), true)
  assert.equal(isCovered(KINDS.sundial, withPages(...mechanisms.map(([id]) => id))), false)
})
