import {
  deadBeat, type DeadBeatParts, type DeadBeatStage, GOING_TRAIN_PAIRS, goingTrain, type GoingTrainPair, type GoingTrainParts, swissLever, type SwissLeverParts, type SwissLeverStage,
} from '@time-piece-studio/motion'

/** A place in millimetres from the arbor of the wheel, y up. */
export type Point = readonly [x: number, y: number]
/** A place where parts touch, and how far it stands above the lower face of the first part. */
export type Touch = readonly [x: number, y: number, z: number]

/** One part of a mechanism, by the name its drawings, its colour and its label go by. */
export interface Placed {
  readonly id: PartId
  /** Its arbor. */
  readonly at: Point
  /** How far its lower face stands above the wheel's, and how far it is drawn forward when the parts are shown apart. */
  readonly height: number
  readonly forward: number
  /** Whether it goes round or swings wide. One that only rocks can be framed closely. */
  readonly round: boolean
  /** Where its number stands when the parts are shown apart, from its arbor. Only a mechanism of many parts needs it. */
  readonly tag?: Point
}

export type PartId = 'wheel' | 'anchor' | 'lever' | 'roller' | TrainPart

/** The parts of the going train, in the order of their numbers. */
export const TRAIN_PARTS = ['barrel', 'centre', 'third', 'seconds', 'cannon', 'minute', 'hour', 'seconds-hand', 'minute-hand', 'hour-hand'] as const
export type TrainPart = (typeof TRAIN_PARTS)[number]

export interface Span<Stage extends string = string> {
  readonly stage: Stage
  readonly from: number
  readonly to: number
}

export interface Moment<Stage extends string = string> {
  readonly stage: Stage
  /** How far each part is turned from its own drawing, anticlockwise, in the order of the parts. */
  readonly turns: readonly number[]
  /** Where parts touch. */
  readonly contacts: readonly Touch[]
}

/** What of a part is drawn clear: all of it, or only what stands above the height where it is cut. */
export type Clear = 'all' | 'top'

/** A mechanism as the drawings, the solid view and the controls know it: a law of motion, with its parts in their places. */
export interface Model<Stage extends string = string> {
  /** What the wheel turns in one whole period. */
  readonly pitch: number
  readonly parts: readonly Placed[]
  readonly spans: readonly Span<Stage>[]
  /** The parts that act in each stage. */
  readonly acts: Readonly<Record<Stage, readonly PartId[]>>
  /** What is clear in each stage. With none, the parts that have a height to be cut at are clear above it in every stage. */
  readonly clear?: Readonly<Record<Stage, Readonly<Partial<Record<PartId, Clear>>>>>
  /** What the view from near holds in each stage: a place, and how far round it. With none, it holds what stands above the wheel. */
  readonly near?: Readonly<Record<Stage, { readonly at: Touch; readonly round: number }>>
  /** Where the eye stands to see the parts apart, as a direction. Many parts in a row are seen more from the side. */
  readonly aside?: readonly [x: number, y: number, z: number]
  at(phase: number): Moment<Stage>
}

/** The parts of an escapement are flat, and they meet at one height. */
const FLAT = 3

export function deadBeatModel(numbers: DeadBeatParts): Model<DeadBeatStage> {
  const law = deadBeat(numbers)
  return {
    pitch: law.pitch,
    parts: [
      { id: 'wheel', at: [0, 0], height: 0, forward: 0, round: true },
      { id: 'anchor', at: [0, law.centreDistance], height: -0.5, forward: 62, round: false },
    ],
    spans: law.spans,
    // A pallet holds the wheel at rest, and a tooth pushes the anchor.
    acts: { 'entry-rest': ['anchor'], 'entry-impulse': ['wheel'], 'exit-rest': ['anchor'], 'exit-impulse': ['wheel'] },
    at(phase) {
      const { stage, wheel, anchor, contact } = law.at(phase)
      return { stage, turns: [90 - wheel, anchor], contacts: [[...contact, FLAT]] }
    },
  }
}

export function swissLeverModel(numbers: SwissLeverParts): Model<SwissLeverStage> {
  const law = swissLever(numbers)
  return {
    pitch: law.pitch,
    parts: [
      { id: 'wheel', at: [0, 0], height: 0, forward: 0, round: true },
      { id: 'lever', at: [0, law.leverArbor], height: 0, forward: 38, round: false },
      { id: 'roller', at: [0, law.staff], height: 0, forward: 76, round: true },
    ],
    spans: law.spans,
    // A pallet holds the wheel at rest, the pin on the roller unlocks it, and a tooth pushes the lever.
    acts: {
      'entry-rest': ['lever'], 'entry-unlock': ['roller'], 'entry-impulse': ['wheel'],
      'exit-rest': ['lever'], 'exit-unlock': ['roller'], 'exit-impulse': ['wheel'],
    },
    at(phase) {
      const { stage, wheel, lever, balance, contacts } = law.at(phase)
      return { stage, turns: [90 - wheel, lever, balance], contacts: contacts.flatMap((at) => (at === undefined ? [] : [[...at, FLAT] as const])) }
    },
  }
}

/** All that turns, and then each of the pairs that mesh, one after the other. */
export type GoingTrainStage = 'whole' | GoingTrainPair

/** What the script in the browser needs to turn the train: the numbers of its law, and where each part stands. */
export interface GoingTrainNumbers extends GoingTrainParts {
  /** How far the lower face of each part's own drawing stands above the lower face of the barrel. */
  readonly heights: Readonly<Record<TrainPart, number>>
  /** The height where the two parts of each pair meet. */
  readonly meets: Readonly<Record<GoingTrainPair, number>>
  /** How far each part reaches from its arbor. */
  readonly reach: Readonly<Record<TrainPart, number>>
}

/** The time that the hands show at the start of the hour, in hours: ten, three minutes and thirty-six seconds. */
const STARTS = 10 + 3 / 60 + 36 / 3600

/** What acts in each stage: the two that mesh, and the hand that turns with the second. */
const TRAIN_ACTS: Readonly<Record<GoingTrainStage, readonly TrainPart[]>> = {
  whole: [],
  'barrel-centre': ['barrel', 'centre'],
  'centre-third': ['centre', 'third'],
  'third-seconds': ['third', 'seconds', 'seconds-hand'],
  'cannon-minute': ['cannon', 'minute', 'minute-hand'],
  'minute-hour': ['minute', 'hour', 'hour-hand'],
}
const TRAIN_STAGES = ['whole', ...GOING_TRAIN_PAIRS] as const satisfies readonly GoingTrainStage[]

/**
 * What the force has not come to yet is clear, so that the pair it has come to can be seen behind it. A wheel in one
 * piece with the pinion that is being pushed is clear too: it stands in front of its own pinion.
 */
const clearBefore = (stage: number): Partial<Record<TrainPart, Clear>> => {
  if (stage === 0) return {}
  const reached = TRAIN_STAGES.slice(0, stage + 1).flatMap((one) => TRAIN_ACTS[one])
  const pushed = TRAIN_ACTS[TRAIN_STAGES[stage] ?? 'whole'][1]
  const what = (id: TrainPart): Clear | null => (!reached.includes(id) ? 'all' : id === pushed && (id === 'centre' || id === 'third') ? 'top' : null)
  return Object.fromEntries(TRAIN_PARTS.flatMap((id) => (what(id) === null ? [] : [[id, what(id)]])))
}

/** One period is one hour, and each of the six stages takes ten minutes of it. All the pairs push all the time: a stage only says which one is spoken of. */
export function goingTrainModel(numbers: GoingTrainNumbers): Model<GoingTrainStage> {
  const { heights, meets, reach } = numbers
  const law = goingTrain(numbers)
  // The cannon pinion holds the centre arbor by friction, so whoever sets the clock turns it to where the hand should be.
  const set = -360 * (STARTS % 1)
  const hand = (turns: number): number => -360 * turns
  const spanOf = (i: number): Span<GoingTrainStage> => ({ stage: TRAIN_STAGES[i] ?? 'whole', from: i / TRAIN_STAGES.length, to: (i + 1) / TRAIN_STAGES.length })
  const each = <T>(of: (stage: GoingTrainStage, i: number) => T): Record<GoingTrainStage, T> =>
    Object.fromEntries(TRAIN_STAGES.map((stage, i) => [stage, of(stage, i)])) as Record<GoingTrainStage, T>
  const arbor: Readonly<Record<TrainPart, Point>> = {
    ...law.at, 'seconds-hand': law.at.seconds, 'minute-hand': law.at.centre, 'hour-hand': law.at.centre,
  }
  const touch = (pair: GoingTrainPair, [x, y]: Point): Touch => [x, y, meets[pair]]
  return {
    pitch: 360 / law.hoursPerTurn.barrel,
    parts: TRAIN_PARTS.map((id) => ({
      id, at: arbor[id], height: heights[id], forward: FORWARD[id], round: true, tag: [0, TAGGED_BELOW.includes(id) ? -Math.min(reach[id], 8) - 11 : reach[id] + 11],
    })),
    spans: TRAIN_STAGES.map((_, i) => spanOf(i)),
    acts: TRAIN_ACTS,
    clear: each((_, i) => clearBefore(i)),
    aside: [-1.6, -0.9, 1],
    near: each((stage) => (stage === 'whole' ? { at: [0, 0, heights.cannon], round: 34 } : { at: touch(stage, law.meets[stage]), round: 15 })),
    at(phase) {
      const { stage } = spanOf(Math.floor((phase - Math.floor(phase)) * TRAIN_STAGES.length))
      const { turns, contacts } = law.moment(phase, set)
      const time = STARTS + phase
      const all: Readonly<Record<TrainPart, number>> = { ...turns, 'seconds-hand': hand(time * 60), 'minute-hand': turns.cannon, 'hour-hand': hand(time / law.hoursPerTurn.hour) }
      return {
        stage,
        turns: TRAIN_PARTS.map((id) => all[id]),
        contacts: (stage === 'whole' ? GOING_TRAIN_PAIRS : [stage]).map((pair) => touch(pair, contacts[pair])),
      }
    },
  }
}

/** Where a number above the part would stand on the one before it, it stands below. */
const TAGGED_BELOW: readonly TrainPart[] = ['cannon', 'hour-hand', 'minute-hand']

/** How far each part comes forward when they are shown apart, so that none hides the next. */
const FORWARD: Readonly<Record<TrainPart, number>> = {
  barrel: 0, centre: 34, third: 68, seconds: 118, cannon: 96, minute: 138, hour: 162, 'seconds-hand': 180, 'hour-hand': 200, 'minute-hand': 230,
}

/** The middle of one of a mechanism's stages. */
export function middleOf({ spans }: Model, stage: number): number {
  const span = spans[stage]
  if (span === undefined) throw new Error(`the mechanism has no stage ${stage}`)
  return (span.from + span.to) / 2
}

/** The most places where parts touch at once. */
export const mostContacts = (model: Model): number => Math.max(...model.spans.map((_, i) => model.at(middleOf(model, i)).contacts.length))

/** The model of each mechanism that has a page, from the numbers its page carries. */
export const MODELS = {
  'dead-beat': (numbers: unknown): Model => deadBeatModel(numbers as DeadBeatParts),
  'swiss-lever': (numbers: unknown): Model => swissLeverModel(numbers as SwissLeverParts),
  'going-train': (numbers: unknown): Model => goingTrainModel(numbers as GoingTrainNumbers),
} as const
export type ModelId = keyof typeof MODELS
