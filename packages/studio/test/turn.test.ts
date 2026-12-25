import assert from 'node:assert/strict'
import { test } from 'node:test'
import { nextMoment } from '../src/client/turn.ts'
import { deadBeatNumbers } from '../src/dead-beat.ts'
import { middleOf, type Model, MODELS } from '../src/models.ts'
import { readPack } from '../src/parts.ts'
import { swissLeverNumbers } from '../src/swiss-lever.ts'

const pack = readPack()
/** As the script in the browser makes them, from the numbers that each page carries. */
const models: Readonly<Record<keyof typeof MODELS, Model>> = {
  'dead-beat': MODELS['dead-beat'](JSON.parse(JSON.stringify(deadBeatNumbers(pack)))),
  'swiss-lever': MODELS['swiss-lever'](JSON.parse(JSON.stringify(swissLeverNumbers(pack)))),
}

for (const [name, model] of Object.entries(models)) {
  const { spans } = model
  test(`${name}: stepping goes through every moment in order, both ways, and on past a whole period`, () => {
    const order = spans.map(({ stage }) => stage)
    const start = middleOf(model, 0)
    for (const direction of [1, -1] as const) {
      let phase = start
      for (let i = 1; i <= 2 * order.length + 1; i++) {
        const next = nextMoment(spans, phase, direction)
        assert.ok((next - phase) * direction > 0)
        phase = next
        assert.equal(model.at(phase).stage, order.at((i * direction) % order.length))
      }
      assert.ok(Math.abs(Math.abs(phase - start) - 2.25) < 0.25)
    }
  })

  test(`${name}: from between two moments, a step lands on the nearest one that way`, () => {
    for (const phase of [0.001, 0.3, 0.49, 0.77, 0.999, 12.4, -3.2]) {
      const [back, on] = [nextMoment(spans, phase, -1), nextMoment(spans, phase, 1)]
      assert.ok(back < phase && phase < on && on - back <= 0.5 + 1e-9, `${phase}`)
    }
  })

  test(`${name}: every part that acts is one of its parts, and touches or is touched then`, () => {
    for (const [i, { stage }] of spans.entries()) {
      assert.ok(model.parts.some(({ id }) => id === model.acts[stage]), stage)
      assert.equal(model.at(middleOf(model, i)).contacts.length, stage.endsWith('rest') || name === 'dead-beat' ? 1 : 2, stage)
    }
  })
}

test('a pallet acts at rest, the pin when it unlocks, and a tooth on an impulse', () => {
  const acts = ({ spans, acts }: Model): (string | undefined)[] => spans.map(({ stage }) => acts[stage])
  assert.deepEqual(acts(models['dead-beat']), ['anchor', 'wheel', 'anchor', 'wheel'])
  assert.deepEqual(acts(models['swiss-lever']), ['lever', 'roller', 'wheel', 'lever', 'roller', 'wheel'])
})
