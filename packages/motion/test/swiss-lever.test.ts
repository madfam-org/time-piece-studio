import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { swissLever, type SwissLeverParts, type SwissLeverStage } from '../src/index.ts'

type Row = readonly [phase: number, balance: number, lever: number, wheel: number, contacts: number]
interface Reference {
  readonly commit: string
  readonly swing: number
  readonly cases: readonly {
    readonly name: string
    readonly parts: SwissLeverParts
    readonly lever_arbor: number
    readonly staff: number
    readonly motion: readonly Row[]
  }[]
}

const reference = JSON.parse(readFileSync(new URL('./reference/lever.json', import.meta.url), 'utf8')) as Reference
const PARTS = reference.cases[0]?.parts as SwissLeverParts
const STAGES: readonly SwissLeverStage[] = ['entry-rest', 'entry-unlock', 'entry-impulse', 'exit-rest', 'exit-unlock', 'exit-impulse']

/** The furthest this law is from the motion that the Commons proved, in degrees of any of the three parts. */
function furthest(parts: SwissLeverParts, motion: readonly Row[]): number {
  const law = swissLever(parts, reference.swing)
  return Math.max(...motion.flatMap(([phase, balance, lever, wheel]) => {
    const moment = law.at(phase)
    return [moment.balance - balance, moment.lever - lever, moment.wheel - wheel].map(Math.abs)
  }))
}

test('the reference was read', () => {
  assert.match(reference.commit, /^[0-9a-f]{40}$/)
  assert.ok(reference.cases.length >= 5)
  for (const { motion } of reference.cases) assert.equal(motion.length, 61)
})

for (const { name, parts, lever_arbor, staff, motion } of reference.cases) {
  test(`${name}: the motion is the one the Commons proved`, () => {
    assert.ok(furthest(parts, motion) < 1e-6)
    const law = swissLever(parts, reference.swing)
    assert.ok(Math.abs(law.leverArbor - lever_arbor) < 1e-6)
    assert.ok(Math.abs(law.staff - staff) < 1e-6)
    for (const [phase, , , , contacts] of motion) assert.equal(law.at(phase).contacts.length, contacts)
  })

  test(`${name}: other dimensions give another motion`, () => {
    for (const other of [{ drop: parts.drop + 0.05 }, { draw: parts.draw + 0.5 }, { play: parts.play + 0.02 }]) {
      assert.ok(furthest({ ...parts, ...other }, motion) > 1e-3, JSON.stringify(other))
    }
  })

  test(`${name}: the wheel turns back only while the pin unlocks it, and one period lets one tooth past`, () => {
    const law = swissLever(parts)
    let [before, back] = [law.at(-1).wheel, 0]
    for (let i = -1999; i <= 4000; i += 1) {
      const { wheel, stage } = law.at(i / 2000)
      if (wheel < before - 1e-9) {
        assert.ok(stage.endsWith('unlock'), `at ${i / 2000}`)
        back += before - wheel
      }
      before = wheel
    }
    // Six unlockings in three periods, each of a small part of the drop.
    assert.ok(back > 0 && back / 6 < parts.drop / 4, `${back / 6}`)
    assert.ok(Math.abs(law.at(2.3).wheel - law.at(1.3).wheel - 360 / parts.teeth) < 1e-9)
  })
}

test('the six spans fill a period, in order, and name the stage inside them', () => {
  const law = swissLever(PARTS)
  assert.deepEqual(law.spans.map(({ stage }) => stage), STAGES)
  for (const [i, { stage, from, to }] of law.spans.entries()) {
    assert.ok(to > from)
    assert.equal(to - (law.spans[i + 1]?.from ?? to), 0)
    for (const part of [0.01, 0.5, 0.99]) assert.equal(law.at(from + (to - from) * part).stage, stage)
  }
  assert.ok(Math.abs((law.spans[5]?.to ?? 0) - (law.spans[0]?.from ?? 0) - 1) < 1e-12)
})

test('at rest the lever stands against its stop, the wheel stands still and nothing touches the balance', () => {
  const law = swissLever(PARTS)
  for (const [span, lever] of [[law.spans[0], law.stop], [law.spans[3], -law.stop]] as const) {
    if (span === undefined) throw new Error('no span')
    const seen = [0.05, 0.3, 0.6, 0.9].map((part) => law.at(span.from + (span.to - span.from) * part))
    assert.equal(new Set(seen.map(({ wheel }) => wheel.toFixed(9))).size, 1)
    assert.ok(new Set(seen.map(({ balance }) => balance.toFixed(3))).size > 2)
    for (const moment of seen) assert.deepEqual([moment.lever, moment.contacts.length], [lever, 1])
  }
  assert.equal(law.stop, PARTS.swing / 2)
})

test('the tooth touches the pallet within the ring of the teeth, and the pin touches the fork near the staff', () => {
  const law = swissLever(PARTS)
  for (let i = 0; i < 400; i += 1) {
    const { contacts: [pallet, pin], stage } = law.at(i / 400)
    const from = Math.hypot(...pallet)
    assert.ok(from > PARTS.outer_dia / 2 - 1e-6 && from < PARTS.outer_dia / 2 + 1.5, `${from}`)
    assert.equal(Math.sign(pallet[0]), stage.startsWith('entry') ? -1 : 1)
    if (pin === undefined) continue
    const reach = law.staff - law.leverArbor - PARTS.fork_length
    assert.ok(Math.abs(Math.hypot(pin[0], pin[1] - law.staff) - reach) < PARTS.pin_dia, stage)
  }
})

test('each half of the period is the mirror of the other in the balance and the lever', () => {
  const law = swissLever(PARTS)
  for (let i = 0; i < 100; i += 1) {
    const [one, other] = [law.at(i / 200), law.at(i / 200 + 0.5)]
    assert.ok(Math.abs(one.balance + other.balance) < 1e-9 && Math.abs(one.lever + other.lever) < 1e-9)
  }
})

test('a balance that swings too little never leaves the fork', () => {
  assert.equal(swissLever(PARTS).leastSwing, 26)
  assert.doesNotThrow(() => swissLever(PARTS, 26.5))
  assert.throws(() => swissLever(PARTS, 26), RangeError)
  assert.throws(() => swissLever(PARTS, Number.NaN), RangeError)
})
