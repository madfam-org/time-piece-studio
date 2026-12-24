import assert from 'node:assert/strict'
import { test } from 'node:test'
import { deadBeat } from '@time-piece-studio/motion'
import { acting, nextMoment } from '../src/client/turn.ts'
import { partsOfTheLaw } from '../src/mechanism-page.ts'
import { readPack } from '../src/parts.ts'

const law = deadBeat(partsOfTheLaw(readPack()))

test('stepping goes through the four moments in order, both ways, and on past a whole period', () => {
  const order = law.spans.map(({ stage }) => stage)
  const start = (law.spans[0].from + law.spans[0].to) / 2
  for (const direction of [1, -1] as const) {
    let phase = start
    for (let i = 1; i <= 9; i++) {
      const next = nextMoment(law, phase, direction)
      assert.ok((next - phase) * direction > 0)
      phase = next
      assert.equal(law.at(phase).stage, order.at((i * direction) % 4))
    }
    assert.ok(Math.abs(Math.abs(phase - start) - 2.25) < 0.25)
  }
})

test('from between two moments, a step lands on the nearest one that way', () => {
  for (const phase of [0.001, 0.3, 0.49, 0.77, 0.999, 12.4, -3.2]) {
    const [back, on] = [nextMoment(law, phase, -1), nextMoment(law, phase, 1)]
    assert.ok(back < phase && phase < on && on - back <= 0.5 + 1e-9, `${phase}`)
  }
})

test('a pallet acts at rest, a tooth acts on an impulse', () => {
  assert.deepEqual(law.spans.map(({ stage }) => acting(stage)), ['anchor', 'wheel', 'anchor', 'wheel'])
})
