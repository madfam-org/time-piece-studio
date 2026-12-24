/**
 * The dead-beat escapement: the angle of the anchor in, the angle of the escape wheel out.
 *
 * While a tooth rests on a locking face the anchor turns and the wheel stands still, because the face is an arc about
 * the anchor's own arbor. While a tooth is on an impulse face, the wheel's angle is the one that keeps its tip on that
 * face. When the tooth leaves, the wheel falls free by the drop and the next tooth lands on the other pallet.
 *
 * The Commons proves this motion on the real outlines of the two parts (`tools/escapement/verify_deadbeat.py`), and
 * the tests here compare this file with that proof.
 *
 * Lengths are in millimetres and angles in degrees. The wheel turns clockwise as its angle grows.
 */

/** The numbers the wheel and its pallets are cut for, under the ids their manifests in the Commons give them. */
export interface DeadBeatParts {
  /** Teeth of the escape wheel. */
  readonly teeth: number
  /** Across the tips of the teeth. */
  readonly outer_dia: number
  /** The pallets embrace this many teeth and a half. */
  readonly span: number
  /** The angle the anchor turns while a tooth pushes it. */
  readonly impulse: number
  /** How far past the corner a tooth lands, as an angle of the anchor. */
  readonly lock: number
  /** The angle the wheel turns free between two pallets. */
  readonly drop: number
}

/** What is happening: a tooth rests on a pallet, or pushes it. The entry pallet is the one the wheel meets first. */
export type DeadBeatStage = 'entry-rest' | 'entry-impulse' | 'exit-rest' | 'exit-impulse'

export interface DeadBeatMoment {
  readonly anchor: number
  readonly wheel: number
  readonly stage: DeadBeatStage
  /** Where the tooth touches the pallet, in millimetres from the arbor of the wheel, y up. */
  readonly contact: readonly [x: number, y: number]
}

/** One of the four parts of a period, from one count of periods to another. The first begins before zero. */
export interface DeadBeatSpan {
  readonly stage: DeadBeatStage
  readonly from: number
  readonly to: number
}

export interface DeadBeat {
  /** The angle between two teeth: what the wheel turns in one whole period of the pendulum. */
  readonly pitch: number
  /** From the arbor of the wheel to the arbor of the anchor. */
  readonly centreDistance: number
  /** The pendulum must swing further than this to each side, or no tooth is let go and the clock stops. */
  readonly leastSwing: number
  /** The four stages of one period, in order, with no gap between them. */
  readonly spans: readonly [DeadBeatSpan, DeadBeatSpan, DeadBeatSpan, DeadBeatSpan]
  /** Both angles at a moment, counted in whole periods of the pendulum from an end of its swing. */
  at(phase: number): DeadBeatMoment
}

type Point = readonly [x: number, y: number]
type Face = readonly [from: Point, to: Point]

const radians = (degrees: number): number => (degrees * Math.PI) / 180
const degrees = (angle: number): number => (angle * 180) / Math.PI

/** @param swing how far the pendulum goes to each side of the middle */
export function deadBeat(parts: DeadBeatParts, swing = 3): DeadBeat {
  const { teeth, outer_dia, span, impulse, lock, drop } = parts
  const pitch = 360 / teeth
  const leastSwing = (impulse + lock) / 2
  if (!(swing > leastSwing)) {
    throw new RangeError(`a swing of ${swing} degrees lets no tooth go: it must be more than ${leastSwing}`)
  }

  const radius = outer_dia / 2
  const half = radians(((span + 0.5) * pitch) / 2)
  const centreDistance = radius / Math.cos(half)
  const middle = radius * Math.tan(half)
  const width = radius * radians(pitch / 2 - drop)
  const far = middle + width / 2
  const near = middle - width / 2
  /** The anchor's angle at which a tooth reaches the corner between a locking face and its impulse face. */
  const corner = (impulse - lock) / 2

  /** The wheel's angle at which a tooth's tip is this far from the arbor of the anchor. */
  const reach = (distance: number): number =>
    degrees(Math.acos((radius ** 2 + centreDistance ** 2 - distance ** 2) / (2 * radius * centreDistance)))

  const turn = ([x, y]: Point, angle: number): Point => {
    const t = radians(angle)
    const above = y - centreDistance
    return [x * Math.cos(t) - above * Math.sin(t), x * Math.sin(t) + above * Math.cos(t) + centreDistance]
  }

  const tip = (distance: number, side: -1 | 1): Point => {
    const angle = radians(reach(distance))
    return [side * radius * Math.sin(angle), radius * Math.cos(angle)]
  }

  // The impulse faces, in the anchor's own frame.
  const entry: Face = [turn(tip(far, -1), -corner), turn(tip(near, -1), impulse - corner)]
  const exit: Face = [turn(tip(near, 1), corner), turn(tip(far, 1), corner - impulse)]

  /** The wheel's angle that keeps a tooth's tip on an impulse face. */
  const onFace = (face: Face, anchor: number): number => {
    const [x, y] = turn(face[0], anchor)
    const [toX, toY] = turn(face[1], anchor)
    const dx = toX - x
    const dy = toY - y
    const a = dx * dx + dy * dy
    const b = 2 * (x * dx + y * dy)
    const c = x * x + y * y - radius * radius
    const root = Math.sqrt(b * b - 4 * a * c)
    const along = [(-b + root) / (2 * a), (-b - root) / (2 * a)].find((u) => u >= -1e-6 && u <= 1 + 1e-6)
    if (along === undefined) throw new RangeError(`no tooth reaches the pallet at ${anchor} degrees`)
    return degrees(Math.atan2(x + along * dx, y + along * dy))
  }

  const entryRest = -reach(far)
  const teethBetween = Math.floor((reach(near) + reach(near)) / pitch)
  const exitRest = reach(near) - teethBetween * pitch

  const within = (phase: number): Omit<DeadBeatMoment, 'contact'> => {
    const anchor = swing * Math.cos(2 * Math.PI * phase)
    if (phase <= 0.5) {
      if (anchor > corner) return { anchor, wheel: entryRest, stage: 'entry-rest' }
      if (anchor > corner - impulse) return { anchor, wheel: onFace(entry, anchor), stage: 'entry-impulse' }
      return { anchor, wheel: exitRest, stage: 'exit-rest' }
    }
    if (anchor < -corner) return { anchor, wheel: exitRest, stage: 'exit-rest' }
    if (anchor < impulse - corner) {
      return { anchor, wheel: onFace(exit, anchor) - teethBetween * pitch, stage: 'exit-impulse' }
    }
    return { anchor, wheel: entryRest + pitch, stage: 'entry-rest' }
  }

  /** The count at which the anchor passes an angle, on its way down in the first half and on its way back in the second. */
  const passes = (angle: number): number => Math.acos(angle / swing) / (2 * Math.PI)
  const [entryLeaves, exitLands] = [passes(corner), passes(corner - impulse)]
  const [exitLeaves, entryLands] = [1 - passes(-corner), 1 - passes(impulse - corner)]

  return {
    pitch,
    centreDistance,
    leastSwing,
    spans: [
      { stage: 'entry-rest', from: entryLands - 1, to: entryLeaves },
      { stage: 'entry-impulse', from: entryLeaves, to: exitLands },
      { stage: 'exit-rest', from: exitLands, to: exitLeaves },
      { stage: 'exit-impulse', from: exitLeaves, to: entryLands },
    ],
    at(phase) {
      const whole = Math.floor(phase)
      const moment = within(phase - whole)
      // A tooth's tip points where the wheel's angle says, but for the whole teeth between one pallet and the other.
      const entry = moment.stage === 'entry-rest' ? entryRest : moment.wheel
      const tooth = radians(moment.stage.startsWith('entry') ? entry : moment.wheel + teethBetween * pitch)
      const contact = [radius * Math.sin(tooth), radius * Math.cos(tooth)] as const
      return { ...moment, contact, wheel: moment.wheel + whole * pitch }
    },
  }
}
