import assert from 'node:assert/strict'
import { test } from 'node:test'
import { nextMoment } from '../src/client/turn.ts'
import { deadBeatNumbers } from '../src/dead-beat.ts'
import { goingTrainNumbers } from '../src/going-train.ts'
import { middleOf, type Model, MODELS } from '../src/models.ts'
import { readPack } from '../src/parts.ts'
import { swissLeverNumbers } from '../src/swiss-lever.ts'

const pack = readPack()
/** As the script in the browser makes them, from the numbers that each page carries. */
const models: Readonly<Record<keyof typeof MODELS, Model>> = {
  'dead-beat': MODELS['dead-beat'](JSON.parse(JSON.stringify(deadBeatNumbers(pack)))),
  'swiss-lever': MODELS['swiss-lever'](JSON.parse(JSON.stringify(swissLeverNumbers(pack)))),
  'going-train': MODELS['going-train'](JSON.parse(JSON.stringify(goingTrainNumbers(pack)))),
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
    const touching: Readonly<Record<keyof typeof MODELS, (stage: string) => number>> = {
      'dead-beat': () => 1, 'swiss-lever': (stage) => (stage.endsWith('rest') ? 1 : 2), 'going-train': (stage) => (stage === 'whole' ? 5 : 1),
    }
    for (const [i, { stage }] of spans.entries()) {
      const acts = model.acts[stage] ?? []
      assert.equal(acts.length > 0, stage !== 'whole', stage)
      for (const part of acts) assert.ok(model.parts.some(({ id }) => id === part), `${stage}: ${part}`)
      assert.equal(model.at(middleOf(model, i)).contacts.length, touching[name as keyof typeof MODELS](stage), stage)
    }
  })
}

const actsOf = ({ spans, acts }: Model): string[] => spans.map(({ stage }) => (acts[stage] ?? []).join(' '))

test('a pallet acts at rest, the pin when it unlocks, and a tooth on an impulse', () => {
  assert.deepEqual(actsOf(models['dead-beat']), ['anchor', 'wheel', 'anchor', 'wheel'])
  assert.deepEqual(actsOf(models['swiss-lever']), ['lever', 'roller', 'wheel', 'lever', 'roller', 'wheel'])
})

test('the force goes through the train one pair at a time, each pair begins where one before it ended, and only what it has not reached is clear', () => {
  const train = models['going-train']
  assert.deepEqual(actsOf(train), ['', 'barrel centre', 'centre third', 'third seconds seconds-hand', 'cannon minute minute-hand', 'minute hour hour-hand'])
  const reached = new Set<string>(['barrel', 'cannon'])
  for (const { stage } of train.spans.slice(1)) {
    const [pushes = '', ...pushed] = train.acts[stage] ?? []
    assert.ok(reached.has(pushes), stage)
    for (const id of [pushes, ...pushed]) reached.add(id)
    const clear = Object.entries(train.clear?.[stage] ?? {}).filter(([, how]) => how === 'all').map(([id]) => id)
    // The cannon pinion is on the centre's arbor, but it is spoken of only when the force leaves by it.
    assert.deepEqual(clear.filter((id) => id !== 'cannon'), train.parts.map(({ id }) => id).filter((id) => !reached.has(id)), stage)
  }
  assert.equal(reached.size, train.parts.length)
})

test('the three hands show one time, and it goes on by an hour in a period', () => {
  const train = models['going-train']
  const turned = (phase: number, id: string): number => -(train.at(phase).turns[train.parts.findIndex((part) => part.id === id)] ?? NaN) / 360
  const near = (a: number, b: number, what: string): void => assert.ok(Math.abs(((a - b + 1000.5) % 1) - 0.5) < 1e-6, `${what}: ${a} and ${b}`)
  for (const phase of [0, 0.0123, 1 / 3, 0.75, 0.9999, 7.2, -3.4]) {
    const hours = turned(phase, 'hour-hand') * 12
    assert.ok(Math.abs(hours - (10.06 + phase)) < 1e-9)
    near(turned(phase, 'minute-hand'), hours, 'minutes')
    near(turned(phase, 'seconds-hand'), hours * 60, 'seconds')
  }
})
