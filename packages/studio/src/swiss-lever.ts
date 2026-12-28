import { swissLever, type SwissLeverParts, type SwissLeverStage } from '@time-piece-studio/motion'
import { endOf, type FrameLayout, halfWidthAt, type Kit, mm, tipOf } from './figures.ts'
import type { Language } from './language.ts'
import type { MechanismPage } from './mechanism-page.ts'
import { type Point, swissLeverModel } from './models.ts'
import { agreed, type BuiltPart, numberOf, type Pack, partOf, withUnit } from './parts.ts'
import type { Address } from './shell.ts'
import { SWISS_LEVER_DOUBT, SWISS_LEVER_HISTORY, SWISS_LEVER_WORDS, type SwissLeverWords } from './swiss-lever-words.ts'

export const SWISS_LEVER_ADDRESS: Address = {
  es: '/es/mecanismos/ancora-suiza/',
  en: '/en/mechanisms/swiss-lever/',
}

const SLUGS = ['lever-escapement-wheel', 'lever-escapement-lever', 'lever-escapement-roller'] as const

/** A balance this large swings slowly. This is only the example the words count with. */
const SECONDS_EACH_WAY = 1

type Built = readonly [wheel: BuiltPart, lever: BuiltPart, roller: BuiltPart]
const built = (pack: Pack): Built => [partOf(pack, SLUGS[0]), partOf(pack, SLUGS[1]), partOf(pack, SLUGS[2])]

/** The numbers of the three, checked to be cut for each other. */
export function swissLeverNumbers(pack: Pack): SwissLeverParts {
  const [wheel, lever, roller] = built(pack)
  agreed([wheel, lever], ['teeth', 'outer_dia', 'tooth_width', 'tooth_lift', 'bore', 'thickness'])
  agreed([lever, roller], ['swing', 'balance_lift', 'fork_length', 'pin_dia', 'play', 'bore', 'thickness'])
  const of = (id: string): number => numberOf(lever, id)
  return {
    teeth: of('teeth'), outer_dia: of('outer_dia'), tooth_width: of('tooth_width'), swing: of('swing'), lock: of('lock'),
    tooth_lift: of('tooth_lift'), drop: of('drop'), draw: of('draw'), balance_lift: of('balance_lift'),
    fork_length: of('fork_length'), pin_dia: of('pin_dia'), play: of('play'),
  }
}

export const swissLeverKit = (pack: Pack): Kit<SwissLeverStage> => ({ model: swissLeverModel(swissLeverNumbers(pack)), built: built(pack) })

/** How far up the lever's bar its stops stand, from its arbor. */
const STOPS_ALONG = 30

/**
 * The two pins of the plate that the lever's bar comes to rest on, one at each end of its swing. They are as thick as
 * the arbors, so that one rod makes them all. Their places come from the bar's own outline.
 */
export function stopsOf(pack: Pack): readonly [left: Point, right: Point] {
  const law = swissLever(swissLeverNumbers(pack))
  const [, lever] = built(pack)
  const aside = halfWidthAt(lever, STOPS_ALONG) + numberOf(lever, 'bore') / 2
  const [cos, sin] = [Math.cos((law.stop * Math.PI) / 180), Math.sin((law.stop * Math.PI) / 180)]
  const [x, y] = [aside * cos + STOPS_ALONG * sin, STOPS_ALONG * cos - aside * sin + law.leverArbor]
  return [[-x, y], [x, y]]
}

/** What the page says, with the numbers of the pack. */
export function swissLeverWords(language: Language, pack: Pack): SwissLeverWords {
  const law = swissLever(swissLeverNumbers(pack))
  const [wheel, , roller] = built(pack)
  const [, [x, y]] = stopsOf(pack)
  return SWISS_LEVER_WORDS[language]({
    teeth: withUnit(numberOf(wheel, 'teeth'), null),
    thickness: withUnit(numberOf(wheel, 'thickness'), 'mm'),
    bore: withUnit(numberOf(wheel, 'bore'), 'mm'),
    wheelToLever: withUnit(law.leverArbor, 'mm'),
    leverToStaff: withUnit(law.staff - law.leverArbor, 'mm'),
    leverSwing: withUnit(2 * law.stop, 'deg'),
    stopsApart: withUnit(2 * x, 'mm'),
    stopsAbove: withUnit(y - law.leverArbor, 'mm'),
    under: withUnit(-(roller.levels?.[0]?.from ?? 0), 'mm'),
    leastSwing: withUnit(Math.ceil(law.leastSwing * 10) / 10, 'deg'),
    secondsPerTurn: withUnit(numberOf(wheel, 'teeth') * 2 * SECONDS_EACH_WAY, null),
  })
}

function swissLeverFrame({ built: [wheel, lever, roller] }: Kit): FrameLayout {
  if (wheel === undefined || lever === undefined || roller === undefined) throw new Error('the three are not whole')
  const [wx, wy, lx, ly, rx, ry] = [51, 52, 130, 75, 204, 30]
  const near = (angle: number): readonly [number, number] => {
    const [x, y] = tipOf(wheel, angle)
    return [x * 0.985 + wx, y * 0.985 + wy]
  }
  const [top, bottom, left, right] = [near(-90), near(38), near(180), near(0)]
  const half = roller.size[0] / 2 - 0.4
  return {
    width: 235,
    runner: 'M99 2V110M167 2V110M167 66H233',
    ruler: [175, 84],
    cells: [
      { id: 'wheel', box: [4, 4, 93, 104], at: [wx, wy], name: [8, 104] },
      { id: 'lever', box: [101, 4, 64, 104], at: [lx, ly], name: [lx + 4, 104], centred: true },
      { id: 'roller', box: [169, 4, 62, 60], at: [rx, ry], name: [200, 58], centred: true },
    ],
    gates: [
      `M${mm(top[0])} 2V${mm(top[1])}`, `M${mm(bottom[0])} 110V${mm(bottom[1])}`,
      `M2 ${mm(left[1])}H${mm(left[0])}`, `M99 ${mm(right[1])}H${mm(right[0])}`,
      // The lever hangs from its two horns and stands on its two pallets.
      ...([-1, 1] as const).map((side) => endOf(lever, side, 'high')).map(([x, y]) => `M${mm(x + lx)} 2V${mm(y + ly + 0.4)}`),
      ...([-1, 1] as const).map((side) => endOf(lever, side, 'low')).map(([x, y]) => `M${mm(x + lx)} 110V${mm(y + ly - 0.4)}`),
      `M${rx} 2V${mm(ry - half)}`, `M167 ${ry}H${mm(rx - half)}`, `M233 ${ry}H${mm(rx + half)}`,
    ],
  }
}

export const swissLeverPage = (pack: Pack): MechanismPage<SwissLeverStage, 'wheel' | 'lever' | 'roller', SwissLeverWords> => ({
  id: 'swiss-lever',
  address: SWISS_LEVER_ADDRESS,
  slugs: SLUGS,
  numbers: swissLeverNumbers(pack),
  kit: swissLeverKit(pack),
  words: (language) => swissLeverWords(language, pack),
  secondsPerPeriod: 4,
  views: ['angle', 'near', 'apart'],
  whole: '-46 -131 92 177',
  frame: swissLeverFrame,
  callouts: ({ pallets }) => ({
    'entry-rest': { line: 'M4.6 14.4L11 8.6', at: [1.3, 16.4], anchor: 'start', words: pallets.entry },
    // Lower than the other: the exit pallet reaches further down, and its point is as white as the words.
    'exit-rest': { line: 'M22 16.6L18.4 13', at: [25.3, 18.6], anchor: 'end', words: pallets.exit },
  }),
  sheet({ model }, [wheel, lever, roller], { drawing }) {
    const [d = 0, staff = 0] = [model.parts[1]?.at[1], model.parts[2]?.at[1]]
    const stops = stopsOf(pack)
    return {
      viewBox: '-46 -146 143 205',
      label: drawing.label,
      distances: [{ from: 0, to: d, words: withUnit(d, 'mm') }, { from: d, to: staff, words: withUnit(staff - d, 'mm') }],
      notes: [{ at: [56, 7], words: drawing.holes }, { at: [stops[1][0] + 4, -stops[1][1] + 1.8], words: drawing.stops ?? '' }],
      names: [
        { line: 'M-35 47L-19.5 19', at: [-38, 52], name: wheel ?? '' },
        { line: 'M-38 -59L-17 -48.5', at: [-38, -64], name: lever ?? '' },
        { line: 'M-38 -133L-12 -118', at: [-38, -138], name: roller ?? '' },
      ],
      stops: stops.map((at) => ({ at, radius: numberOf(partOf(pack, SLUGS[1]), 'bore') / 2 })),
    }
  },
  history: SWISS_LEVER_HISTORY,
  doubt: SWISS_LEVER_DOUBT,
})
