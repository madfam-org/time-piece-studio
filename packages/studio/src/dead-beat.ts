import { deadBeat, type DeadBeatParts, type DeadBeatStage } from '@time-piece-studio/motion'
import { DEAD_BEAT_DOUBT, DEAD_BEAT_HISTORY, DEAD_BEAT_WORDS, type DeadBeatWords } from './dead-beat-words.ts'
import { endOf, type FrameLayout, type Kit, mm, tipOf } from './figures.ts'
import type { Language } from './language.ts'
import type { MechanismPage } from './mechanism-page.ts'
import { deadBeatModel } from './models.ts'
import { agreed, type BuiltPart, numberOf, type Pack, partOf, withUnit } from './parts.ts'
import type { Address } from './shell.ts'

export const DEAD_BEAT_ADDRESS: Address = {
  es: '/es/mecanismos/ancora-de-reposo/',
  en: '/en/mechanisms/dead-beat/',
}

const SLUGS = ['escape-wheel', 'escapement-pallets'] as const

/** Pendulum of one second each way: the regulator's own. */
const SECONDS_EACH_WAY = 1

const built = (pack: Pack): readonly [BuiltPart, BuiltPart] => [partOf(pack, SLUGS[0]), partOf(pack, SLUGS[1])]

/** The numbers of the pair, checked to be cut for each other. */
export function deadBeatNumbers(pack: Pack): DeadBeatParts {
  const [, anchor] = built(pack)
  agreed(built(pack), ['teeth', 'outer_dia', 'bore'])
  const of = (id: string): number => numberOf(anchor, id)
  return { teeth: of('teeth'), outer_dia: of('outer_dia'), span: of('span'), impulse: of('impulse'), lock: of('lock'), drop: of('drop') }
}

export const deadBeatKit = (pack: Pack): Kit<DeadBeatStage> => ({ model: deadBeatModel(deadBeatNumbers(pack)), built: built(pack) })

/** What the page says, with the numbers of the pack. */
export function deadBeatWords(language: Language, pack: Pack): DeadBeatWords {
  const law = deadBeat(deadBeatNumbers(pack))
  const [wheel, anchor] = built(pack)
  return DEAD_BEAT_WORDS[language]({
    teeth: withUnit(numberOf(wheel, 'teeth'), null),
    wheelThickness: withUnit(numberOf(wheel, 'thickness'), 'mm'),
    anchorThickness: withUnit(numberOf(anchor, 'thickness'), 'mm'),
    bore: withUnit(numberOf(wheel, 'bore'), 'mm'),
    centreDistance: withUnit(law.centreDistance, 'mm'),
    // Rounded up: a pendulum told to pass this figure must pass the real one.
    leastSwing: withUnit(Math.ceil(law.leastSwing * 10) / 10, 'deg'),
    secondsPerTurn: withUnit(numberOf(wheel, 'teeth') * 2 * SECONDS_EACH_WAY, null),
  })
}

/** Where the pair stands as it was moulded. The landing shows it too. */
export function deadBeatFrame({ built: [wheel, anchor] }: Kit): FrameLayout {
  if (wheel === undefined || anchor === undefined) throw new Error('the pair is not whole')
  const [wx, wy] = [51, 52]
  const [ax, ay] = [141, 20]
  // A gate runs from the frame to a tooth's tip, or to the lowest point of each pallet. The wheel's lowest gate stands clear of its name.
  const near = (angle: number): readonly [number, number] => {
    const [x, y] = tipOf(wheel, angle)
    return [x * 0.985 + wx, y * 0.985 + wy]
  }
  const [top, bottom, left, right] = [near(-90), near(50), near(180), near(0)]
  const [entry, exit] = [endOf(anchor, -1, 'low'), endOf(anchor, 1, 'low')]
  return {
    width: 184,
    runner: 'M99 2V110M99 66H182',
    ruler: [116, 84],
    cells: [
      { id: 'wheel', box: [4, 4, 93, 104], at: [wx, wy], name: [8, 104] },
      { id: 'anchor', box: [101, 4, 79, 60], at: [ax, ay], name: [ax, 54], centred: true },
    ],
    gates: [
      `M${mm(top[0])} 2V${mm(top[1])}`, `M${mm(bottom[0])} 110V${mm(bottom[1])}`,
      `M2 ${mm(left[1])}H${mm(left[0])}`, `M99 ${mm(right[1])}H${mm(right[0])}`, `M${ax} 2V${ay - 8.6}`,
      ...[entry, exit].map(([x, y]) => `M${mm(x + ax)} 66V${mm(y + ay - 0.4)}`),
    ],
  }
}

export const deadBeatPage = (pack: Pack): MechanismPage<DeadBeatStage, 'wheel' | 'anchor', DeadBeatWords> => ({
  id: 'dead-beat',
  address: DEAD_BEAT_ADDRESS,
  slugs: SLUGS,
  numbers: deadBeatNumbers(pack),
  kit: deadBeatKit(pack),
  words: (language) => deadBeatWords(language, pack),
  secondsPerPeriod: 2 * SECONDS_EACH_WAY,
  views: ['angle', 'front', 'apart'],
  whole: '-46 -70 92 114',
  frame: deadBeatFrame,
  // The clear corner is on the outer side of each pallet: at the left for the entry, at the right for the exit.
  callouts: ({ pallets }) => ({
    'entry-rest': { line: 'M4.6 14.4L11 8.6', at: [1.3, 16.4], anchor: 'start', words: pallets.entry },
    'exit-rest': { line: 'M21.4 14.4L16.6 9.4', at: [24.7, 16.4], anchor: 'end', words: pallets.exit },
  }),
  sheet({ model }, [wheel, anchor], { drawing }) {
    const d = model.parts[1]?.at[1] ?? 0
    return {
      viewBox: '-46 -76 143 135',
      label: drawing.label,
      distances: [{ from: 0, to: d, words: withUnit(d, 'mm') }],
      notes: [{ at: [56, 7], words: drawing.holes }],
      names: [
        { line: 'M-35 47L-25 26', at: [-38, 52], name: wheel ?? '' },
        { line: 'M-38 -63L-24 -44', at: [-38, -68], name: anchor ?? '' },
      ],
    }
  },
  history: DEAD_BEAT_HISTORY,
  doubt: DEAD_BEAT_DOUBT,
})
