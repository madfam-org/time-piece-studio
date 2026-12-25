/**
 * The Swiss lever escapement: the angle of the balance in, the angles of the lever and the escape wheel out.
 *
 * While the balance swings free, the lever rests against its stop and holds a tooth on a locking face. The impulse pin
 * comes back, meets the far wall of the fork's slot and turns the lever until the tooth slips off that face; the lean
 * of the face turns the wheel back a little on the way. Then the tooth pushes the pallet, the fork pushes the pin with
 * its other wall, and when the tooth leaves, the wheel falls free and the next tooth lands on the other pallet.
 *
 * The Commons proves this motion on the real outlines of the three parts (`tools/escapement/verify_lever.py`), and the
 * tests here compare this file with that proof.
 *
 * Lengths are in millimetres and angles in degrees. The wheel turns clockwise as its angle grows. The lever and the
 * balance turn the other way, and are at zero in the middle of their swings.
 */

/** The numbers the three parts are cut for, under the ids their manifest in the Commons gives them. */
export interface SwissLeverParts {
  /** Teeth of the escape wheel. */
  readonly teeth: number
  /** Across the locking corners of the teeth. */
  readonly outer_dia: number
  /** The end of a tooth, as an angle of the wheel. */
  readonly tooth_width: number
  /** The whole angle the lever turns, from one stop to the other. */
  readonly swing: number
  /** How far past the corner a tooth lands, as an angle of the lever. */
  readonly lock: number
  /** The part of the push that the slope of a tooth's end gives, as an angle of the lever. */
  readonly tooth_lift: number
  /** The angle the wheel turns free between two pallets. */
  readonly drop: number
  /** The lean of the locking faces. */
  readonly draw: number
  /** The whole angle the balance turns while its pin is in the fork. */
  readonly balance_lift: number
  /** From the lever's arbor to the pin as it enters the fork. */
  readonly fork_length: number
  readonly pin_dia: number
  /** Between the pin and each wall of the slot. */
  readonly play: number
}

/** What is happening: a tooth rests on a pallet, the pin unlocks it, or the tooth pushes. The wheel meets the entry pallet first. */
export type SwissLeverStage = 'entry-rest' | 'entry-unlock' | 'entry-impulse' | 'exit-rest' | 'exit-unlock' | 'exit-impulse'

type Point = readonly [x: number, y: number]

export interface SwissLeverMoment {
  readonly balance: number
  readonly lever: number
  readonly wheel: number
  readonly stage: SwissLeverStage
  /** Where the tooth touches the pallet, and then where the pin touches the fork, if it does. From the wheel's arbor, y up. */
  readonly contacts: readonly [pallet: Point, pin?: Point]
}

/** One of the six parts of a period, from one count of periods to another. The first begins before zero. */
export interface SwissLeverSpan {
  readonly stage: SwissLeverStage
  readonly from: number
  readonly to: number
}

export interface SwissLever {
  /** The angle between two teeth: what the wheel turns in one whole period of the balance. */
  readonly pitch: number
  /** From the arbor of the wheel to the arbor of the lever. */
  readonly leverArbor: number
  /** From the arbor of the wheel to the balance staff. The three stand in one line. */
  readonly staff: number
  /** The lever's angle against either stop. */
  readonly stop: number
  /** The balance must swing further than this to each side, or its pin never leaves the fork. */
  readonly leastSwing: number
  /** The six stages of one period, in order, with no gap between them. */
  readonly spans: readonly SwissLeverSpan[]
  /** The three angles at a moment, counted in whole periods of the balance from an end of its swing. */
  at(phase: number): SwissLeverMoment
}

/** The pallets embrace two teeth and a half. */
const TEETH_BETWEEN = 2

const radians = (degrees: number): number => (degrees * Math.PI) / 180
const degrees = (angle: number): number => (angle * 180) / Math.PI
const turn = ([x, y]: Point, angle: number): Point => {
  const [cos, sin] = [Math.cos(radians(angle)), Math.sin(radians(angle))]
  return [x * cos - y * sin, x * sin + y * cos]
}
const polar = (radius: number, angle: number): Point => turn([radius, 0], angle)
/** The wheel's own angle for a point: clockwise from straight up. */
const clockwise = ([x, y]: Point): number => degrees(Math.atan2(x, y))
const along = ([x, y]: Point, [dx, dy]: Point, steps: number): Point => [x + steps * dx, y + steps * dy]

/** How far along a line from a point, in steps, it is this far from the wheel's arbor. The nearest place comes first. */
function crossings([x, y]: Point, [dx, dy]: Point, radius: number): number[] {
  const a = dx * dx + dy * dy
  const b = 2 * (x * dx + y * dy)
  const under = b * b - 4 * a * (x * x + y * y - radius * radius)
  if (under < 0) return []
  const root = Math.sqrt(under)
  return [(-b - root) / (2 * a), (-b + root) / (2 * a)].sort((one, other) => Math.abs(one) - Math.abs(other))
}

/** Where a rising function passes zero. */
function rootOf(rising: (x: number) => number, low: number, high: number): number {
  if (!(rising(low) < 0 && rising(high) > 0)) throw new RangeError('the motion does not reach one of its moments')
  for (let i = 0; i < 80; i += 1) {
    const middle = (low + high) / 2
    if (rising(middle) < 0) low = middle
    else high = middle
  }
  return (low + high) / 2
}

/** @param balanceSwing how far the balance goes to each side of the middle */
export function swissLever(parts: SwissLeverParts, balanceSwing = 50): SwissLever {
  const { teeth, outer_dia, tooth_width, lock, tooth_lift, drop, draw, balance_lift, fork_length, pin_dia, play } = parts
  const pitch = 360 / teeth
  const leastSwing = balance_lift / 2
  if (!(balanceSwing > leastSwing)) {
    throw new RangeError(`a swing of ${balanceSwing} degrees leaves the pin in the fork: it must be more than ${leastSwing}`)
  }

  const radius = outer_dia / 2
  const stop = parts.swing / 2
  const half = (2.5 * 180) / teeth
  const leverArbor = radius / Math.cos(radians(half))
  const heel = radius + radius * Math.tan(radians(half)) * radians(tooth_lift)
  const stone = 180 / teeth - tooth_width - drop
  /** The sloping end of a tooth, in the wheel's frame: from the locking corner to the heel. */
  const [corner, slope]: [Point, Point] = [[radius, 0], along(polar(heel, tooth_width), [radius, 0], -1)]

  const onLever = (distance: number, angle: number, lift: number): Point => {
    const [x, y] = polar(distance, 90 + angle)
    return turn([x, y - leverArbor], lift)
  }
  /** A pallet in the lever's own frame: its locking corner, its other corner, and the way its locking face runs. */
  const pallet = (side: 1 | -1): readonly [Point, Point, Point] => {
    const locking = onLever(radius, side * half, side * (lock - stop))
    const leaving = onLever(heel, side * half - stone, side * stop)
    return [locking, leaving, polar(1, degrees(Math.atan2(locking[1], locking[0])) - side * 90 - draw)]
  }
  const pallets = { entry: pallet(1), exit: pallet(-1) }
  type Side = keyof typeof pallets
  const placed = (side: Side, lever: number): readonly [Point, Point, Point] => {
    const [locking, leaving, face] = pallets[side]
    return [along(turn(locking, lever), [0, leverArbor], 1), along(turn(leaving, lever), [0, leverArbor], 1), turn(face, lever)]
  }

  const reach = (fork_length * Math.sin(radians(stop))) / Math.sin(radians(balance_lift / 2))
  const apart = fork_length * Math.cos(radians(stop)) + reach * Math.cos(radians(balance_lift / 2))
  const pin = pin_dia / 2
  /** The pin is flat this far from its middle, on the side away from the staff. */
  const flat = 0.15 * pin_dia
  const chord = Math.sqrt(pin ** 2 - flat ** 2)

  /** The lever's angle while the pin touches one wall of the slot, and where they touch. */
  const held = (balance: number, wall: 1 | -1): readonly [lever: number, at: Point] => {
    const out = turn([0, -1], balance)
    const middle: Point = [reach * out[0], apart + reach * out[1]]
    const [far, toward] = [Math.hypot(...middle), clockwise(middle)]
    let lever = -toward
    let touch: Point = [0, 0]
    for (let i = 0; i < 12; i += 1) {
      const normal = turn([wall, 0], lever)
      if ((normal[0] * out[0] + normal[1] * out[1]) * pin <= flat) touch = [pin * normal[0], pin * normal[1]]
      else {
        const side = Math.sign(normal[1] * out[0] - normal[0] * out[1])
        touch = [flat * out[0] - side * chord * out[1], flat * out[1] + side * chord * out[0]]
      }
      const free = pin + play - (touch[0] * normal[0] + touch[1] * normal[1])
      lever = wall * degrees(Math.asin(free / far)) - toward
    }
    return [lever, [middle[0] + touch[0], middle[1] + touch[1] + leverArbor]]
  }

  /** The wheel's angle with a tooth's corner on a locking face, and where it rests. */
  const rests = (side: Side, lever: number): readonly [wheel: number, at: Point] => {
    const [locking, , face] = placed(side, lever)
    const [u] = crossings(locking, face, radius)
    if (u === undefined || u < -1e-6) throw new RangeError(`no tooth rests on the ${side} pallet at ${lever} degrees`)
    const at = along(locking, face, u)
    return [clockwise(at), at]
  }

  /**
   * The wheel's angle with the end of a tooth against the end of a pallet, and where they touch. Two straight edges
   * first meet at an end of one of them, and the wheel, which is always pushed on, stops at the first.
   */
  const pushes = (side: Side, lever: number): readonly [wheel: number, at: Point] => {
    const [locking, leaving] = placed(side, lever)
    const face = along(leaving, locking, -1)
    const meets: [number, Point][] = []
    for (const [distance, behind] of [[radius, 0], [heel, tooth_width]] as const) {
      for (const u of crossings(locking, face, distance)) {
        const at = along(locking, face, u)
        if (u >= -1e-6 && u <= 1 + 1e-6) meets.push([clockwise(at) + behind, at])
      }
    }
    for (const at of [locking, leaving]) {
      for (const v of crossings(corner, slope, Math.hypot(...at))) {
        const [x, y] = along(corner, slope, v)
        if (v >= -1e-6 && v <= 1 + 1e-6) meets.push([clockwise(at) + degrees(Math.atan2(y, x)), at])
      }
    }
    const first = meets.sort(([one], [other]) => one - other)[0]
    if (first === undefined) throw new RangeError(`no tooth reaches the ${side} pallet at ${lever} degrees`)
    return first
  }

  // The balance's angle at which each stage of the first half begins. The second half is its mirror image.
  const meets = rootOf((balance) => stop - held(balance, 1)[0], -leastSwing, leastSwing)
  const lets = rootOf((balance) => stop - lock - held(balance, 1)[0], -leastSwing, leastSwing)
  const lands = rootOf((balance) => -stop - held(balance, -1)[0], -leastSwing, leastSwing)

  const half1 = (balance: number): SwissLeverMoment => {
    if (balance < meets) return resting('entry', balance, 0)
    if (balance < lets) return driven('entry-unlock', balance, held(balance, 1), rests, 'entry', 0)
    if (balance < lands) return driven('entry-impulse', balance, held(balance, -1), pushes, 'entry', 0)
    return resting('exit', balance, -TEETH_BETWEEN * pitch)
  }
  const half2 = (balance: number): SwissLeverMoment => {
    if (balance > -meets) return resting('exit', balance, -TEETH_BETWEEN * pitch)
    if (balance > -lets) return driven('exit-unlock', balance, held(balance, -1), rests, 'exit', -TEETH_BETWEEN * pitch)
    if (balance > -lands) return driven('exit-impulse', balance, held(balance, 1), pushes, 'exit', -TEETH_BETWEEN * pitch)
    return resting('entry', balance, pitch)
  }
  function resting(side: Side, balance: number, teethAway: number): SwissLeverMoment {
    const lever = side === 'entry' ? stop : -stop
    const [wheel, at] = rests(side, lever)
    return { stage: `${side}-rest`, balance, lever, wheel: wheel + teethAway, contacts: [at] }
  }
  function driven(
    stage: SwissLeverStage, balance: number, [lever, pinAt]: readonly [number, Point],
    touching: typeof rests, side: Side, teethAway: number,
  ): SwissLeverMoment {
    const [wheel, at] = touching(side, lever)
    return { stage, balance, lever, wheel: wheel + teethAway, contacts: [at, pinAt] }
  }

  /** The count at which the balance passes an angle on its way up. */
  const passes = (balance: number): number => Math.acos(-balance / balanceSwing) / (2 * Math.PI)
  const [unlocks, slips, falls] = [passes(meets), passes(lets), passes(lands)]

  return {
    pitch,
    leverArbor,
    staff: leverArbor + apart,
    stop,
    leastSwing,
    spans: [
      { stage: 'entry-rest', from: falls - 0.5, to: unlocks },
      { stage: 'entry-unlock', from: unlocks, to: slips },
      { stage: 'entry-impulse', from: slips, to: falls },
      { stage: 'exit-rest', from: falls, to: unlocks + 0.5 },
      { stage: 'exit-unlock', from: unlocks + 0.5, to: slips + 0.5 },
      { stage: 'exit-impulse', from: slips + 0.5, to: falls + 0.5 },
    ],
    at(phase) {
      const whole = Math.floor(phase)
      const part = phase - whole
      const balance = -balanceSwing * Math.cos(2 * Math.PI * part)
      const moment = (part <= 0.5 ? half1 : half2)(balance)
      return { ...moment, wheel: moment.wheel + whole * pitch }
    },
  }
}
