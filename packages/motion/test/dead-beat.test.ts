import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { deadBeat, type DeadBeatParts, type DeadBeatStage } from '../src/index.ts'

interface Reference {
  readonly commit: string
  readonly swing: number
  readonly cases: readonly {
    readonly name: string
    readonly parts: DeadBeatParts
    readonly centre_distance: number
    readonly motion: readonly (readonly [phase: number, anchor: number, wheel: number])[]
  }[]
}

const reference = JSON.parse(
  readFileSync(new URL('./reference/deadbeat.json', import.meta.url), 'utf8'),
) as Reference

const PARTS: DeadBeatParts = { teeth: 30, outer_dia: 80, span: 7, impulse: 2, lock: 0.75, drop: 1.5 }

/** The furthest this law is from the motion that the Commons proved, in degrees of the wheel. */
function furthest(parts: DeadBeatParts, motion: Reference['cases'][number]['motion']): number {
  const law = deadBeat(parts, reference.swing)
  return Math.max(...motion.map(([phase, , wheel]) => Math.abs(law.at(phase).wheel - wheel)))
}

test('the reference was read', () => {
  assert.match(reference.commit, /^[0-9a-f]{40}$/)
  assert.ok(reference.cases.length >= 5)
  for (const { motion } of reference.cases) assert.equal(motion.length, 46)
})

for (const { name, parts, centre_distance, motion } of reference.cases) {
  test(`${name}: the motion is the one the Commons proved`, () => {
    assert.ok(furthest(parts, motion) < 1e-6)
    assert.ok(Math.abs(deadBeat(parts).centreDistance - centre_distance) < 1e-6)
  })

  test(`${name}: other dimensions give another motion`, () => {
    assert.ok(furthest({ ...parts, drop: parts.drop + 0.05 }, motion) > 1e-3)
  })

  test(`${name}: the wheel never turns back, and one period lets one tooth past`, () => {
    const law = deadBeat(parts)
    let before = law.at(-1).wheel
    for (let i = -1999; i <= 4000; i += 1) {
      const { wheel } = law.at(i / 2000)
      assert.ok(wheel >= before - 1e-9, `at ${i / 2000}`)
      before = wheel
    }
    assert.ok(Math.abs(law.at(2.3).wheel - law.at(1.3).wheel - 360 / parts.teeth) < 1e-9)
  })
}

test('the wheel stands still while a tooth rests, and turns while it pushes', () => {
  const law = deadBeat(PARTS)
  const seen = new Map<DeadBeatStage, Set<string>>()
  const order: DeadBeatStage[] = []
  for (let i = 0; i < 1000; i += 1) {
    const { stage, wheel } = law.at(i / 1000)
    if (order.at(-1) !== stage) order.push(stage)
    seen.set(stage, (seen.get(stage) ?? new Set()).add((wheel % law.pitch).toFixed(6)))
  }
  assert.deepEqual(order, ['entry-rest', 'entry-impulse', 'exit-rest', 'exit-impulse', 'entry-rest'])
  assert.equal(seen.get('entry-rest')?.size, 1)
  assert.equal(seen.get('exit-rest')?.size, 1)
  assert.ok((seen.get('entry-impulse')?.size ?? 0) > 50)
  assert.ok((seen.get('exit-impulse')?.size ?? 0) > 50)
})

test('each tooth that leaves falls by the drop', () => {
  const law = deadBeat(PARTS)
  let largest = 0
  for (let i = 1; i <= 200_000; i += 1) {
    largest = Math.max(largest, law.at(i / 200_000).wheel - law.at((i - 1) / 200_000).wheel)
  }
  assert.ok(Math.abs(largest - PARTS.drop) < 0.02, `fell ${largest}`)
})

test('a pendulum that swings too little stops the clock', () => {
  assert.equal(deadBeat(PARTS).leastSwing, 1.375)
  assert.doesNotThrow(() => deadBeat(PARTS, 1.4))
  assert.throws(() => deadBeat(PARTS, 1.375), RangeError)
  assert.throws(() => deadBeat(PARTS, Number.NaN), RangeError)
})

test('the four spans fill a period, and name the stage inside them', () => {
  const law = deadBeat(PARTS)
  for (const [i, { stage, from, to }] of law.spans.entries()) {
    assert.equal(to - (law.spans[i + 1]?.from ?? to), 0)
    for (const part of [0.01, 0.5, 0.99]) assert.equal(law.at(from + (to - from) * part).stage, stage)
  }
  assert.ok(Math.abs(law.spans[3].to - law.spans[0].from - 1) < 1e-12)
})

test('a resting tooth stays where it is, and the pallet slides under it at one distance from its arbor', () => {
  const law = deadBeat(PARTS)
  for (const [entry, side] of [[law.spans[0], -1], [law.spans[2], 1]] as const) {
    const [x, y] = law.at(entry.from + 0.01).contact
    assert.equal(Math.sign(x), side)
    assert.ok(Math.abs(Math.hypot(x, y) - PARTS.outer_dia / 2) < 1e-9)
    assert.deepEqual(law.at(entry.to - 0.01).contact, [x, y])
    // The two locking faces are arcs a pallet's width apart, on either side of the tangent from the anchor's arbor.
    const reach = Math.hypot(x, y - law.centreDistance)
    assert.ok(Math.abs(reach - 40 - side * -1 * (40 * ((4.5 * Math.PI) / 180)) / 2) < 1e-9)
  }
  const [x, y] = law.at((law.spans[1].from + law.spans[1].to) / 2).contact
  assert.ok(x < 0 && y > 0)
})
