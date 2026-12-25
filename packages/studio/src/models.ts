import { deadBeat, type DeadBeatParts, type DeadBeatStage, swissLever, type SwissLeverParts, type SwissLeverStage } from '@time-piece-studio/motion'

/** A place in millimetres from the arbor of the wheel, y up. */
export type Point = readonly [x: number, y: number]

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
}

export type PartId = 'wheel' | 'anchor' | 'lever' | 'roller'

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
  readonly contacts: readonly Point[]
}

/** A mechanism as the drawings, the solid view and the controls know it: a law of motion, with its parts in their places. */
export interface Model<Stage extends string = string> {
  /** What the wheel turns in one whole period. */
  readonly pitch: number
  readonly parts: readonly Placed[]
  readonly spans: readonly Span<Stage>[]
  /** The part that acts in each stage. */
  readonly acts: Readonly<Record<Stage, PartId>>
  at(phase: number): Moment<Stage>
}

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
    acts: { 'entry-rest': 'anchor', 'entry-impulse': 'wheel', 'exit-rest': 'anchor', 'exit-impulse': 'wheel' },
    at(phase) {
      const { stage, wheel, anchor, contact } = law.at(phase)
      return { stage, turns: [90 - wheel, anchor], contacts: [contact] }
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
      'entry-rest': 'lever', 'entry-unlock': 'roller', 'entry-impulse': 'wheel',
      'exit-rest': 'lever', 'exit-unlock': 'roller', 'exit-impulse': 'wheel',
    },
    at(phase) {
      const { stage, wheel, lever, balance, contacts } = law.at(phase)
      return { stage, turns: [90 - wheel, lever, balance], contacts: contacts as readonly Point[] }
    },
  }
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
} as const
export type ModelId = keyof typeof MODELS
