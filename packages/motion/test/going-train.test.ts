import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { GOING_TRAIN_ARBORS, GOING_TRAIN_PAIRS, goingTrain, type GoingTrainParts } from '../src/index.ts'

interface Reference {
  readonly commit: string
  readonly cases: readonly {
    readonly name: string
    readonly parts: GoingTrainParts
    readonly at: readonly (readonly [number, number])[]
    /** The hours, the seven angles, and then the two coordinates of each of the five contacts. */
    readonly motion: readonly (readonly number[])[]
  }[]
}

const reference = JSON.parse(readFileSync(new URL('./reference/train.json', import.meta.url), 'utf8')) as Reference
const PARTS = reference.cases[0]?.parts as GoingTrainParts

/** The furthest this law is from the motion that the Commons proved: in degrees of any part, and in millimetres of any contact. */
function furthest(parts: GoingTrainParts, motion: Reference['cases'][number]['motion']): readonly [angle: number, contact: number] {
  const law = goingTrain(parts)
  let [angle, contact] = [0, 0]
  for (const [hours = NaN, ...row] of motion) {
    const { turns, contacts } = law.moment(hours)
    for (const [i, arbor] of GOING_TRAIN_ARBORS.entries()) angle = Math.max(angle, Math.abs(turns[arbor] - (row[i] ?? NaN)))
    for (const [i, value] of GOING_TRAIN_PAIRS.flatMap((pair) => contacts[pair]).entries()) contact = Math.max(contact, Math.abs(value - (row[7 + i] ?? NaN)))
  }
  return [angle, contact]
}

test('the reference was read', () => {
  assert.match(reference.commit, /^[0-9a-f]{40}$/)
  assert.ok(reference.cases.length >= 8)
  for (const { motion } of reference.cases) assert.ok(motion.length === 41 && motion.every((row) => row.length === 18))
  assert.ok(new Set(reference.cases.map(({ parts }) => parts.motion.dial_hours)).size === 2)
})

for (const { name, parts, at, motion } of reference.cases) {
  test(`${name}: the motion is the one the Commons proved`, () => {
    const [angle, contact] = furthest(parts, motion)
    assert.ok(angle < 1e-6, `${angle}`)
    assert.ok(contact < 1e-6, `${contact}`)
    const law = goingTrain(parts)
    for (const [i, arbor] of GOING_TRAIN_ARBORS.entries()) assert.ok(Math.hypot(law.at[arbor][0] - (at[i]?.[0] ?? NaN), law.at[arbor][1] - (at[i]?.[1] ?? NaN)) < 1e-6, arbor)
  })

  test(`${name}: other numbers give another motion`, () => {
    const { train, motion: work } = parts
    for (const other of [
      { ...parts, train: { ...train, barrel_teeth: train.barrel_teeth + 1 } }, { ...parts, train: { ...train, third_leaves: train.third_leaves + 1 } },
      { ...parts, motion: { ...work, minute_leaves: work.minute_leaves + 1 } }, { ...parts, above: parts.above + 0.05 }, { ...parts, post: parts.post + 0.1 },
    ]) assert.ok(furthest(other, motion)[0] > 1e-3, JSON.stringify(other))
  })

  test(`${name}: one hour is one turn of the centre and sixty of the seconds, and each part takes the time the law says`, () => {
    const law = goingTrain(parts)
    const [before, after] = [law.moment(-1.37).turns, law.moment(-0.37).turns]
    for (const arbor of GOING_TRAIN_ARBORS) assert.ok(Math.abs(Math.abs(after[arbor] - before[arbor]) - 360 / law.hoursPerTurn[arbor]) < 1e-9, arbor)
    // Seen from the front, the hands go clockwise. The barrel, the third wheel and the minute wheel go the other way.
    assert.deepEqual(GOING_TRAIN_ARBORS.filter((arbor) => after[arbor] < before[arbor]), ['centre', 'seconds', 'cannon', 'hour'])
    assert.equal(law.hoursPerTurn.hour, parts.motion.dial_hours)
  })

  test(`${name}: each pair touches near the line between its arbors, on its own wheel's teeth`, () => {
    const law = goingTrain(parts)
    for (let i = 0; i < 300; i += 1) {
      const { contacts } = law.moment(i / 97)
      for (const pair of GOING_TRAIN_PAIRS) {
        const [[x, y], [mx, my]] = [contacts[pair], law.meets[pair]]
        assert.ok(Math.hypot(x - mx, y - my) < 4 * Math.max(parts.train.module, parts.train.barrel_module, parts.motion.module), pair)
      }
    }
  })
}

test('the studio’s train: the turns that its page speaks of', () => {
  const law = goingTrain(PARTS)
  assert.deepEqual(law.hoursPerTurn, { barrel: 6, centre: 1, third: 1 / 8, seconds: 1 / 60, cannon: 1, minute: 3, hour: 12 })
  assert.deepEqual(Object.values(law.counts).map(({ teeth, leaves }) => [teeth, leaves]), [[72, 12], [64, 8], [60, 8], [36, 12], [40, 10]])
})

test('setting the clock turns the cannon pinion and what follows it, and nothing before it', () => {
  const law = goingTrain(PARTS)
  for (const hours of [0, 0.3, 7.77]) {
    const [before, after] = [law.moment(hours).turns, law.moment(hours, -90).turns]
    const turned = GOING_TRAIN_ARBORS.map((arbor) => Number((after[arbor] - before[arbor]).toFixed(9)))
    assert.deepEqual(turned, [0, 0, 0, 0, -90, 30, -7.5])
  }
})

test('an arbor that the third wheel cannot reach is refused', () => {
  assert.throws(() => goingTrain({ ...PARTS, above: 200 }), RangeError)
  assert.throws(() => goingTrain({ ...PARTS, above: 1 }), RangeError)
  assert.throws(() => goingTrain({ ...PARTS, above: Number.NaN }), RangeError)
})
