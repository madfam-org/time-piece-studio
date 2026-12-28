import { goingTrain, GOING_TRAIN_PAIRS, type GoingTrainPair } from '@time-piece-studio/motion'
import { endOf, type FrameLayout, type Kit, mm, reachOf, tipOf } from './figures.ts'
import { GOING_TRAIN_DOUBT, GOING_TRAIN_HISTORY, GOING_TRAIN_WORDS, type GoingTrainWords } from './going-train-words.ts'
import type { Language } from './language.ts'
import type { MechanismPage } from './mechanism-page.ts'
import { goingTrainModel, type GoingTrainNumbers, type GoingTrainStage, type Point, TRAIN_PARTS, type TrainPart } from './models.ts'
import { type BuiltPart, numberOf, type Pack, partOf, withUnit } from './parts.ts'
import type { Address } from './shell.ts'

export const GOING_TRAIN_ADDRESS: Address = {
  es: '/es/mecanismos/rodaje/',
  en: '/en/mechanisms/going-train/',
}

const SLUGS: Readonly<Record<TrainPart, string>> = {
  barrel: 'mainspring-barrel-barrel', centre: 'going-train-centre_wheel', third: 'going-train-third_wheel', seconds: 'going-train-seconds_pinion',
  cannon: 'motion-work-cannon_pinion', minute: 'motion-work-minute_wheel', hour: 'motion-work-hour_wheel',
  'seconds-hand': 'watch-hands-seconds', 'minute-hand': 'watch-hands-minute', 'hour-hand': 'watch-hands-hour',
}

/** Where the arbors stand in the plate: the seconds this far above the centre, and the post of the minute wheel to its lower left. */
const [SECONDS_ABOVE, POST] = [48, 210]
/** The plate between the train and what stands in front of it, and the room on each side of it. */
const PLATE = 3

const built = (pack: Pack): Readonly<Record<TrainPart, BuiltPart>> => Object.fromEntries(TRAIN_PARTS.map((id) => [id, partOf(pack, SLUGS[id])])) as Record<TrainPart, BuiltPart>
/** The lower and the upper face of a part, and of its toothed rim, in its own drawing. */
const faces = ({ levels, size }: BuiltPart): readonly [number, number] => [levels?.[0]?.from ?? 0, levels?.at(-1)?.to ?? size[2]]
const rimTop = (part: BuiltPart): number => Math.max(...(part.levels ?? []).filter((level) => reachOf(level) > reachOf(part) - 0.01).map(({ to }) => to))

/** Parts of different cartridges must be cut for each other: each pair names one number under two names. */
function fits(parts: Readonly<Record<TrainPart, BuiltPart>>): void {
  const same = (one: TrainPart, id: string, other: TrainPart, otherId = id): void => {
    const [a, b] = [numberOf(parts[one], id), numberOf(parts[other], otherId)]
    if (a !== b) throw new Error(`the ${one}'s ${id} is ${a} and the ${other}'s ${otherId} is ${b}`)
  }
  same('barrel', 'barrel_teeth', 'centre')
  same('barrel', 'module', 'centre', 'barrel_module')
  same('barrel', 'leaves', 'centre', 'centre_leaves')
  same('barrel', 'height', 'centre', 'barrel_height')
  for (const id of ['module', 'thickness', 'air']) { same('centre', id, 'third'); same('third', id, 'seconds') }
  same('centre', 'third_leaves', 'third')
  same('third', 'seconds_leaves', 'seconds')
  for (const id of ['dial_hours', 'module', 'cannon_leaves', 'minute_leaves', 'thickness']) { same('cannon', id, 'minute'); same('minute', id, 'hour') }
  same('cannon', 'arbor_dia', 'centre')
  same('seconds-hand', 'seconds_bore', 'seconds')
  // A hand's hole is as wide as what it goes on.
  for (const [hand, id, seat] of [['hour-hand', 'hour_bore', 'hour'], ['minute-hand', 'minute_bore', 'cannon']] as const) {
    const pipe = 2 * Math.max(...(parts[seat].levels ?? []).slice(1, seat === 'hour' ? undefined : 2).map((level) => reachOf(level)))
    if (Math.abs(numberOf(parts[hand], id) - pipe) > 0.05) throw new Error(`the ${hand} does not fit the ${seat}`)
  }
}

/** The numbers of the law and the place of each part, from the parts themselves. */
export function goingTrainNumbers(pack: Pack): GoingTrainNumbers {
  const parts = built(pack)
  fits(parts)
  const train = (id: string): number => numberOf(parts[id === 'seconds_leaves' ? 'third' : 'centre'], id)
  const motion = (id: string): number => numberOf(parts.minute, id)
  const air = train('air')
  const front = faces(parts.seconds)[1] + 2 * air + PLATE
  const hourHand = front + faces(parts.hour)[1] - faces(parts['hour-hand'])[1]
  const heights: Record<TrainPart, number> = {
    barrel: 0, centre: 0, third: 0, seconds: 0, cannon: front, minute: front, hour: front,
    // Each hand sits at the end of what carries it. The seconds hand passes behind the other two.
    'hour-hand': hourHand, 'minute-hand': front + (parts.cannon.levels?.at(-1)?.from ?? 0), 'seconds-hand': hourHand - air - faces(parts['seconds-hand'])[1],
  }
  const wheels: Readonly<Record<GoingTrainPair, TrainPart>> = {
    'barrel-centre': 'barrel', 'centre-third': 'centre', 'third-seconds': 'third', 'cannon-minute': 'minute', 'minute-hour': 'hour',
  }
  return {
    train: {
      barrel_teeth: train('barrel_teeth'), barrel_module: train('barrel_module'), centre_leaves: train('centre_leaves'),
      module: train('module'), third_leaves: train('third_leaves'), seconds_leaves: train('seconds_leaves'),
    },
    motion: { dial_hours: motion('dial_hours'), module: motion('module'), cannon_leaves: motion('cannon_leaves'), minute_leaves: motion('minute_leaves') },
    above: SECONDS_ABOVE,
    post: POST,
    heights,
    meets: Object.fromEntries(GOING_TRAIN_PAIRS.map((pair) => [pair, heights[wheels[pair]] + rimTop(parts[wheels[pair]])])) as Record<GoingTrainPair, number>,
    reach: Object.fromEntries(TRAIN_PARTS.map((id) => [id, Math.round(reachOf(parts[id]) * 100) / 100])) as Record<TrainPart, number>,
  }
}

export const goingTrainKit = (pack: Pack): Kit<GoingTrainStage> => ({
  model: goingTrainModel(goingTrainNumbers(pack)),
  built: TRAIN_PARTS.map((id) => built(pack)[id]),
  stacked: true,
})

/** What the page says, with the numbers of the pack. */
export function goingTrainWords(language: Language, pack: Pack): GoingTrainWords {
  const parts = built(pack)
  const numbers = goingTrainNumbers(pack)
  const { at, counts, hoursPerTurn } = goingTrain(numbers)
  const apart = (one: keyof typeof at, other: keyof typeof at): string => withUnit(Math.round(10 * Math.hypot(at[one][0] - at[other][0], at[one][1] - at[other][1])) / 10, 'mm')
  const of = (part: TrainPart, id: string): string => withUnit(numberOf(parts[part], id), 'mm')
  return GOING_TRAIN_WORDS[language]({
    counts,
    barrelHours: hoursPerTurn.barrel,
    minuteHours: hoursPerTurn.minute,
    hourHours: hoursPerTurn.hour,
    thickness: of('centre', 'thickness'),
    thin: of('minute', 'thickness'),
    air: of('centre', 'air'),
    between: withUnit(faces(parts.seconds)[1] + 2 * numberOf(parts.centre, 'air'), 'mm'),
    plate: withUnit(PLATE, 'mm'),
    barrelCentre: apart('barrel', 'centre'),
    centreSeconds: apart('centre', 'seconds'),
    centreThird: apart('centre', 'third'),
    thirdSeconds: apart('third', 'seconds'),
    centrePost: apart('centre', 'minute'),
    barrelArbor: of('barrel', 'journal_dia'),
    centreArbor: of('centre', 'arbor_dia'),
    thirdArbor: of('third', 'third_bore'),
    secondsArbor: of('seconds', 'seconds_bore'),
    postDia: of('minute', 'post_dia'),
  })
}

const cellOf = (id: TrainPart, box: readonly [number, number, number, number], at: readonly [number, number], name: readonly [number, number], more: { readonly centred?: boolean; readonly turn?: number } = {}) =>
  ({ id, box, at, name, ...more })

/** The frame at a desk: the three large wheels in one row, and under them the pinions, the small wheels and the hands. */
function deskFrame(parts: Readonly<Record<TrainPart, BuiltPart>>): FrameLayout {
  const at = {
    barrel: [54, 51.5], centre: [156.5, 51.5], third: [257.5, 51.5], seconds: [43, 133], cannon: [43, 179], minute: [105, 146], hour: [172, 146],
    'seconds-hand': [236, 129], 'minute-hand': [236, 158.5], 'hour-hand': [236, 189.5],
  } as const satisfies Record<TrainPart, readonly [number, number]>
  return {
    width: 310, height: 212,
    runner: 'M105.5 2V112M207.5 2V112M2 112H308M69 112V210M136 112V184M203 112V210M2 160H69M69 184H203M203 144.5H308M203 175H308',
    ruler: [111, 188], unit: [97, 196],
    cells: [
      cellOf('barrel', [4, 4, 99.5, 106], at.barrel, [9, 107]),
      cellOf('centre', [107.5, 4, 98, 106], at.centre, [112, 107]),
      cellOf('third', [209.5, 4, 96.5, 106], at.third, [214, 107]),
      cellOf('seconds', [4, 114, 63, 44], at.seconds, [35.5, 154], { centred: true }),
      cellOf('cannon', [4, 162, 63, 46], at.cannon, [35.5, 204], { centred: true }),
      cellOf('minute', [71, 114, 63, 68], at.minute, [102.5, 180], { centred: true }),
      cellOf('hour', [138, 114, 63, 68], at.hour, [169.5, 180], { centred: true }),
      cellOf('seconds-hand', [205, 114, 101, 28.5], at['seconds-hand'], [210, 140], { turn: 90 }),
      cellOf('minute-hand', [205, 146.5, 101, 26.5], at['minute-hand'], [210, 171], { turn: 90 }),
      cellOf('hour-hand', [205, 177, 101, 31], at['hour-hand'], [210, 205], { turn: 90 }),
    ],
    gates: gatesOf(parts, at, { barrel: [2, 105.5], centre: [105.5, 207.5], third: [207.5, 308], seconds: [2, 69], cannon: [2, 69], minute: [69, 136], hour: [136, 203] }, 308, { top: 2, small: 112 }),
  }
}

/** The same frame on a phone, two cells wide, so that its words can be large. */
function phoneFrame(parts: Readonly<Record<TrainPart, BuiltPart>>): FrameLayout {
  const at = {
    barrel: [54, 53], centre: [155.5, 53], third: [54, 167], seconds: [167, 139], cannon: [167, 197], minute: [60, 267], hour: [161, 267],
    'seconds-hand': [44, 326], 'minute-hand': [44, 362], 'hour-hand': [44, 398],
  } as const satisfies Record<TrainPart, readonly [number, number]>
  return {
    width: 210, height: 420,
    runner: 'M105.5 2V308M2 116H208M2 230H208M105.5 173H208M2 308H208M138 308V344M2 344H208M2 380H208',
    ruler: [149, 322], unit: [142, 319],
    cells: [
      cellOf('barrel', [4, 4, 99.5, 110], at.barrel, [9, 111]),
      cellOf('centre', [107.5, 4, 98.5, 110], at.centre, [112, 111]),
      cellOf('third', [4, 118, 99.5, 110], at.third, [9, 225]),
      cellOf('seconds', [107.5, 118, 98.5, 53], at.seconds, [156.5, 167], { centred: true }),
      cellOf('cannon', [107.5, 175, 98.5, 53], at.cannon, [156.5, 224], { centred: true }),
      cellOf('minute', [4, 232, 99.5, 74], at.minute, [54, 302], { centred: true }),
      cellOf('hour', [107.5, 232, 98.5, 74], at.hour, [156.5, 302], { centred: true }),
      cellOf('seconds-hand', [4, 310, 134, 32], at['seconds-hand'], [9, 340], { turn: 90 }),
      cellOf('minute-hand', [4, 346, 202, 32], at['minute-hand'], [9, 376], { turn: 90 }),
      cellOf('hour-hand', [4, 382, 202, 34], at['hour-hand'], [9, 414], { turn: 90 }),
    ],
    gates: gatesOf(parts, at, { barrel: [2, 105.5], centre: [105.5, 208], third: [2, 105.5], seconds: [105.5, 208], cannon: [105.5, 208], minute: [2, 105.5], hour: [105.5, 208] }, 208, { top: 2, small: 230, third: 116, secondsHand: 138 }),
  }
}

/** What holds each part: a wheel by the tips of its teeth, from the runners at its sides and over it, and a hand by its tip and its hub. */
function gatesOf(
  parts: Readonly<Record<TrainPart, BuiltPart>>, at: Readonly<Record<TrainPart, readonly [number, number]>>,
  sides: Readonly<Record<Exclude<TrainPart, `${string}-hand`>, Point>>, end: number, rows: { readonly top: number; readonly small: number; readonly third?: number; readonly secondsHand?: number },
): string[] {
  const wheels = Object.entries(sides) as [Exclude<TrainPart, `${string}-hand`>, readonly [number, number]][]
  return [
    ...wheels.flatMap(([id, [left, right]]) => {
      const [x, y] = at[id]
      const tip = (angle: number): readonly [number, number] => {
        const [dx, dy] = tipOf(parts[id], angle)
        return [x + dx * 0.985, y + dy * 0.985]
      }
      const [west, east, north] = [tip(180), tip(0), tip(-90)]
      const over = id === 'barrel' || id === 'centre' ? rows.top : id === 'third' ? (rows.third ?? rows.top) : id === 'minute' || id === 'hour' ? rows.small : null
      return [`M${left} ${mm(west[1])}H${mm(west[0])}`, `M${right} ${mm(east[1])}H${mm(east[0])}`, ...(over === null ? [] : [`M${mm(north[0])} ${over}V${mm(north[1])}`])]
    }),
    ...(['seconds-hand', 'minute-hand', 'hour-hand'] as const).map((id) => {
      const [x, y] = at[id]
      return `M${id === 'seconds-hand' ? (rows.secondsHand ?? end) : end} ${y}H${mm(x - endOf(parts[id], 1, 'high')[1] - 0.6)}`
    }),
  ]
}

export const goingTrainPage = (pack: Pack): MechanismPage<GoingTrainStage, TrainPart, GoingTrainWords> => {
  const parts = built(pack)
  const numbers = goingTrainNumbers(pack)
  const { at } = goingTrain(numbers)
  const plate = numbers.heights.cannon - numberOf(parts.centre, 'air')
  return {
    id: 'going-train',
    address: GOING_TRAIN_ADDRESS,
    slugs: TRAIN_PARTS.map((id) => SLUGS[id]),
    numbers,
    kit: goingTrainKit(pack),
    words: (language) => goingTrainWords(language, pack),
    // One hour in one minute: the seconds hand goes round once a second.
    secondsPerPeriod: 60,
    // Twelve drags for an hour, and one second of it for each step of the slider.
    pixelsPerPeriod: 5040,
    step: 1 / 3600,
    views: ['angle', 'near', 'apart'],
    whole: '-54 -78 139 179',
    frame: () => deskFrame(parts),
    frameTall: () => phoneFrame(parts),
    callouts: () => ({}),
    sheet(_, __, { drawing, shorts }) {
      const { third, seconds, barrel, minute } = at
      const between = (from: Point, to: Point, place: Point, words: string) => ({ from, to, at: place, words })
      return {
        viewBox: '-70 -80 166 184',
        label: drawing.label,
        distances: [],
        between: [
          between([0, 0], barrel, [3, -36], shorts.barrelCentre), between([0, 0], seconds, [-24, 30], shorts.centreSeconds),
          between([0, 0], third, [27, 8], shorts.centreThird), between(third, seconds, [22, 42], shorts.thirdSeconds), between([0, 0], minute, [-35, 2], shorts.centrePost),
        ],
        notes: [],
        names: [
          { line: 'M31 83L54 90', at: [60, 92] }, { line: 'M-31 -30L-50 -45', at: [-55, -49] }, { line: 'M64 -58L76 -70', at: [80, -73] }, { line: 'M-5 -50L-24 -66', at: [-29, -70] },
          { line: 'M3 2L58 40', at: [63, 43] }, { line: 'M-44 28L-57 42', at: [-61, 46] }, { line: 'M22 10L58 22', at: [64, 24] },
        ],
        only: ['barrel', 'centre', 'third', 'seconds', 'cannon', 'minute', 'hour'],
      }
    },
    side: (_, { side }) => ({
      viewBox: '-100 -72 192 92',
      label: side.label,
      plate: { from: plate - PLATE, to: plate },
      notes: [{ at: [-98, 60], words: side.front }, { at: [-98, plate + 2.5], words: side.plate }, { at: [-98, 17.5], words: side.back }],
      // Up is the front of the clock and right is its top: the barrel is at the left and the seconds at the right.
      names: [
        { from: [-70, 0], at: [-70, -13] }, { from: [30, 15], at: [30, -13] }, { from: [60, 19], at: [60, -13] }, { from: [54, 24.5], at: [80, 21] },
        { from: [0, 48], at: [0, 64] }, { from: [-34, 33.5], at: [-52, 50] }, { from: [-20, 36.6], at: [-30, 56] },
        { from: [68, 40.6], at: [82, 40.6] }, { from: [50, 47], at: [62, 61] }, { from: [30, 42.6], at: [33, 36.3] },
      ],
    }),
    history: GOING_TRAIN_HISTORY,
    doubt: GOING_TRAIN_DOUBT,
  }
}
