/**
 * The going train and the motion work: the hours that have passed in, the angle of every wheel from the barrel to the
 * hour hand out.
 *
 * Five pairs of wheels stand one behind the other. In the first three the wheel pushes a pinion, so each arbor turns
 * faster than the one before it: the barrel takes six hours for a turn, the centre one hour, the third seven minutes and
 * a half, and the seconds one minute. In the last two, behind the dial, the pinion pushes the wheel, and each turns
 * slower: the hour wheel takes twelve hours.
 *
 * The teeth are epicycloids and the leaves have straight flanks, so once a pair has passed the line between its arbors
 * the two turn evenly, and the ratio of the teeth is the whole law. The Commons proves on the real outlines that they
 * never overlap and never part (`tools/train/verify_train.py`), and the tests here compare this file with that proof.
 *
 * Lengths are in millimetres and angles in degrees, seen from the front: a wheel turns clockwise as its angle falls.
 */

/** The numbers the train is cut for, under the ids the manifests of `going-train` and `motion-work` give them. */
export interface GoingTrainParts {
  readonly train: {
    readonly barrel_teeth: number
    readonly barrel_module: number
    readonly centre_leaves: number
    readonly module: number
    readonly third_leaves: number
    readonly seconds_leaves: number
  }
  readonly motion: {
    readonly dial_hours: number
    readonly module: number
    readonly cannon_leaves: number
    readonly minute_leaves: number
  }
  /** From the centre arbor straight up to the arbor of the seconds. The third arbor stands to the right of the two. */
  readonly above: number
  /** The way from the centre arbor to the post of the minute wheel: anticlockwise from the right. */
  readonly post: number
}

type Point = readonly [x: number, y: number]

/** What turns, in the order the force goes through it. The cannon pinion holds the centre arbor and turns with it. */
export const GOING_TRAIN_ARBORS = ['barrel', 'centre', 'third', 'seconds', 'cannon', 'minute', 'hour'] as const
export type GoingTrainArbor = (typeof GOING_TRAIN_ARBORS)[number]

/** The five pairs that mesh, in the same order. */
export const GOING_TRAIN_PAIRS = ['barrel-centre', 'centre-third', 'third-seconds', 'cannon-minute', 'minute-hour'] as const
export type GoingTrainPair = (typeof GOING_TRAIN_PAIRS)[number]

export interface GoingTrainMoment {
  /** How far each part has turned from its own drawing, anticlockwise. */
  readonly turns: Readonly<Record<GoingTrainArbor, number>>
  /** Where the two parts of each pair touch, from the centre arbor, y up. */
  readonly contacts: Readonly<Record<GoingTrainPair, Point>>
}

export interface GoingTrain {
  /** Where each arbor stands, from the centre arbor, y up. */
  readonly at: Readonly<Record<GoingTrainArbor, Point>>
  /** The teeth of the wheel and the leaves of the pinion of each pair. */
  readonly counts: Readonly<Record<GoingTrainPair, { readonly teeth: number; readonly leaves: number }>>
  /** Where the two parts of each pair would roll on each other: the middle of the place where they meet. */
  readonly meets: Readonly<Record<GoingTrainPair, Point>>
  /** The hours that each part takes for one turn. */
  readonly hoursPerTurn: Readonly<Record<GoingTrainArbor, number>>
  /**
   * @param hours any count, of either sign
   * @param set how far the cannon pinion has been turned on the centre arbor, which it holds by friction: that is how a clock is set
   */
  moment(hours: number, set?: number): GoingTrainMoment
}

const radians = (degrees: number): number => (degrees * Math.PI) / 180
const degrees = (angle: number): number => (angle * 180) / Math.PI
const polar = (radius: number, angle: number): Point => [radius * Math.cos(radians(angle)), radius * Math.sin(radians(angle))]
const remainder = (value: number, whole: number): number => value - whole * Math.floor(value / whole)

/** A wheel's teeth reach this far past the circle it rolls on: 95 in 100 of the arch that a circle half as large as the pinion draws. */
function addendum(teeth: number, module: number, leaves: number): number {
  const [radius, small] = [(module * teeth) / 2, (module * leaves) / 4]
  const reach = (roll: number): Point => [
    (radius + small) * Math.cos(roll) - small * Math.cos(((radius + small) / small) * roll),
    (radius + small) * Math.sin(roll) - small * Math.sin(((radius + small) / small) * roll),
  ]
  const middle = Math.PI / 2 / teeth
  let [low, high] = [0, (Math.PI * small) / (radius + small)]
  for (let i = 0; i < 80; i += 1) {
    const roll = (low + high) / 2
    const [x, y] = reach(roll)
    if (Math.atan2(y, x) < middle) low = roll
    else high = roll
  }
  return 0.95 * (Math.hypot(...reach(low)) - radius)
}

/**
 * One pair. `toward` is the way from the wheel's arbor to the pinion's. `push` is 1 where the flank of the wheel that
 * touches looks anticlockwise, and -1 where it looks clockwise. At zero a tooth and a leaf stand to the right.
 */
function mesh(teeth: number, leaves: number, module: number, toward: number, push: 1 | -1) {
  const [wheelRadius, pinionRadius] = [(module * teeth) / 2, (module * leaves) / 2]
  const distance = wheelRadius + pinionRadius
  const tip = wheelRadius + addendum(teeth, module, leaves)
  const halfTooth = 90 / teeth
  const halfLeaf = degrees((leaves <= 10 ? 1.05 : 1.25) / leaves)
  return {
    teeth, leaves, wheelRadius, distance,
    /** The pinion's angle, resting against the wheel's flank. */
    pinion: (wheel: number): number => toward + 180 - push * (halfLeaf + ((push * (wheel - toward) + halfTooth) * teeth) / leaves),
    /** The same the other way: the wheel's angle, from the pinion's. */
    wheel: (pinion: number): number => toward + push * (((push * (toward + 180 - pinion) - halfLeaf) * leaves) / teeth - halfTooth),
    /**
     * Where they touch, from the wheel's arbor. Past the line between the arbors a leaf's straight flank slides on the
     * tooth, and the point runs along the circle that drew the tooth. Before it, the leaf's round tip meets the straight
     * foot of the next tooth: only pinions of ten leaves or fewer need that, and for less than a third of the time.
     */
    contact(wheel: number): Point {
      const past = remainder(push * (wheel - toward) + halfTooth, 360 / teeth)
      const small = pinionRadius / 2
      const rolled = radians((2 * past * teeth) / leaves)
      let [x, y] = [wheelRadius + small - small * Math.cos(rolled), small * Math.sin(rolled)]
      if (Math.hypot(x, y) > tip) {
        const flank = radians(past - 360 / teeth)
        const leaf = radians(halfLeaf) + (flank * teeth) / leaves
        const [middle, end] = [pinionRadius * Math.cos(radians(halfLeaf)), pinionRadius * Math.sin(radians(halfLeaf))]
        x = distance - middle * Math.cos(leaf) + end * Math.sin(flank)
        y = middle * Math.sin(leaf) - end * Math.cos(flank)
      }
      return polar(Math.hypot(x, y), toward + push * degrees(Math.atan2(y, x)))
    },
  }
}

export function goingTrain({ train, motion, above, post }: GoingTrainParts): GoingTrain {
  // Eight turns of the third arbor for one of the centre, and seven and a half of the seconds for one of the third.
  const [centreTeeth, thirdTeeth] = [8 * train.third_leaves, Math.floor((15 * train.seconds_leaves) / 2)]
  const [near, far] = [(train.module * (centreTeeth + train.third_leaves)) / 2, (train.module * (thirdTeeth + train.seconds_leaves)) / 2]
  if (!(above > Math.abs(near - far) && above < near + far)) {
    throw new RangeError(`the seconds cannot stand ${above} mm above the centre: the third arbor reaches from ${Math.abs(near - far)} to ${near + far}`)
  }
  const y = (near * near - far * far + above * above) / (2 * above)
  const x = Math.sqrt(near * near - y * y)

  // Three times slower and then four, for a dial of twelve hours; four and six, for one of twenty-four.
  const [first, second] = motion.dial_hours < 18 ? [3, 4] : [4, 6]
  const [minuteTeeth, hourTeeth] = [first * motion.cannon_leaves, second * motion.minute_leaves]
  const apart = (motion.module * (motion.cannon_leaves + minuteTeeth)) / 2
  const inner = (2 * apart) / (motion.minute_leaves + hourTeeth)

  const pairs = {
    'barrel-centre': mesh(train.barrel_teeth, train.centre_leaves, train.barrel_module, 90, 1),
    'centre-third': mesh(centreTeeth, train.third_leaves, train.module, degrees(Math.atan2(y, x)), -1),
    'third-seconds': mesh(thirdTeeth, train.seconds_leaves, train.module, degrees(Math.atan2(above - y, -x)), 1),
    // Here the pinion pushes, so the wheel is touched on the flank that looks back.
    'cannon-minute': mesh(minuteTeeth, motion.cannon_leaves, motion.module, post - 180, -1),
    'minute-hour': mesh(hourTeeth, motion.minute_leaves, inner, post, 1),
  } as const satisfies Record<GoingTrainPair, ReturnType<typeof mesh>>

  const at: Readonly<Record<GoingTrainArbor, Point>> = {
    barrel: [0, -pairs['barrel-centre'].distance], centre: [0, 0], third: [x, y], seconds: [0, above],
    cannon: [0, 0], minute: polar(apart, post), hour: [0, 0],
  }
  /** The wheel of each pair, and the arbor of the pinion that it meets. */
  const wheels = {
    'barrel-centre': ['barrel', 'centre'], 'centre-third': ['centre', 'third'], 'third-seconds': ['third', 'seconds'],
    'cannon-minute': ['minute', 'cannon'], 'minute-hour': ['hour', 'minute'],
  } as const satisfies Record<GoingTrainPair, readonly [GoingTrainArbor, GoingTrainArbor]>
  const each = <T>(of: (pair: GoingTrainPair) => T): Readonly<Record<GoingTrainPair, T>> =>
    Object.fromEntries(GOING_TRAIN_PAIRS.map((pair) => [pair, of(pair)])) as Record<GoingTrainPair, T>
  const from = (arbor: GoingTrainArbor, [right, up]: Point): Point => [at[arbor][0] + right, at[arbor][1] + up]

  const perCentre = train.barrel_teeth / train.centre_leaves
  return {
    at,
    counts: each((pair) => ({ teeth: pairs[pair].teeth, leaves: pairs[pair].leaves })),
    meets: each((pair) => {
      const [wheel, pinion] = wheels[pair]
      const part = pairs[pair].wheelRadius / pairs[pair].distance
      return [at[wheel][0] + part * (at[pinion][0] - at[wheel][0]), at[wheel][1] + part * (at[pinion][1] - at[wheel][1])]
    }),
    hoursPerTurn: { barrel: perCentre, centre: 1, third: 1 / 8, seconds: 1 / 60, cannon: 1, minute: first, hour: first * second },
    moment(hours, set = 0) {
      const centre = -360 * hours
      const cannon = centre + set
      const third = pairs['centre-third'].pinion(centre)
      const minute = pairs['cannon-minute'].wheel(cannon)
      const turns: Record<GoingTrainArbor, number> = {
        barrel: pairs['barrel-centre'].wheel(centre), centre, third, seconds: pairs['third-seconds'].pinion(third),
        cannon, minute, hour: pairs['minute-hour'].wheel(minute),
      }
      return { turns, contacts: each((pair) => from(wheels[pair][0], pairs[pair].contact(turns[wheels[pair][0]]))) }
    },
  }
}
