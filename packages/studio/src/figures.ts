import { html, type Html, type Part } from './html.ts'
import { type Model, type Moment, mostContacts, type PartId, type Placed, type Point } from './models.ts'
import type { BuiltPart } from './parts.ts'

/** Drawings in millimetres, y down, from the outlines of the real parts. */

export const mm = (value: number): string => value.toFixed(2)

/** A mechanism with its built parts, in the order of the model's. The wheel comes first. */
export interface Kit<Stage extends string = string> {
  readonly model: Model<Stage>
  readonly built: readonly BuiltPart[]
}

export const partsOf = ({ model, built }: Kit): (readonly [Placed, BuiltPart])[] => model.parts.map((placed, i) => {
  const part = built[i]
  if (part === undefined) throw new Error(`no part was built for the ${placed.id}`)
  return [placed, part]
})

/** What one level of a part is to the level where the parts meet, which is as high as the wheel is thick. */
export const levelOf = ({ from, to }: { readonly from: number; readonly to: number }, thickness: number): 'under' | 'over' | null =>
  to <= 0 ? 'under' : from >= thickness ? 'over' : null

/**
 * Each part's outline, once for the whole page. Every drawing points here. A part that changes with its height gives one
 * outline for each level, from the lowest: what is under is faint, and what is over is clear, so that the meeting shows.
 * What is under has a name of its own as well, because it goes behind every other part and not only behind its own.
 */
export function outlines(kit: Kit): Html {
  const thickness = kit.built[0]?.numbers.find(({ id }) => id === 'thickness')?.value ?? 0
  return html`<svg class="outlines" aria-hidden="true" focusable="false">
<defs>${partsOf(kit).map(([{ id }, { outline, levels }]) => levels === undefined
    ? html`<path id="o-${id}" fill-rule="evenodd" d="${outline}"/>`
    : html`${(['u', 't'] as const).map((half) => html`<g id="${half}-${id}">${levels.map((level) => {
      const which = levelOf(level, thickness)
      return (which === 'under') === (half === 'u') ? html`<path${which && html` class="${which}"`} fill-rule="evenodd" d="${level.outline}"/>` : null
    })}</g>`)}<g id="o-${id}"><use href="#u-${id}"/><use href="#t-${id}"/></g>`)}</defs></svg>`
}

/** How far the page moves and turns an outline at a moment. The script in the browser writes the same values. */
export const poseOf = ({ at: [x, y] }: Placed, turn: number): string =>
  `${x === 0 && y === 0 ? '' : `translate(${x === 0 ? '0' : mm(x)} ${mm(-y)}) `}rotate(${mm(-turn)})`

/** The parts at one moment, with a dot where they touch. A dot that has no place yet waits, hidden, for the script. */
function posed(kit: Kit, moment: Moment, dots = moment.contacts.length): Html {
  const use = (half: 'o' | 'u' | 't', placed: Placed, i: number): Html => html`<use class="${placed.id}" href="#${half}-${placed.id}" transform="${poseOf(placed, moment.turns[i] ?? 0)}"/>
`
  const parts = partsOf(kit)
  return html`${parts.map(([placed, { levels }], i) => (levels === undefined ? null : use('u', placed, i)))}${parts.map(([placed, { levels }], i) => use(levels === undefined ? 'o' : 't', placed, i))}${Array.from({ length: dots }, (_, i) => {
    const [x, y] = moment.contacts[i] ?? [0, 0]
    return html`<circle class="contact" cx="${mm(x)}" cy="${mm(-y)}" r="1.6"${moment.contacts[i] === undefined ? html` visibility="hidden"` : null}/>`
  })}`
}

/** The whole mechanism, standing still: what the page shows until 3D takes its place, and without it. */
export function mechanism(kit: Kit, moment: Moment, viewBox: string, words: string): Html {
  return html`<svg class="flat" viewBox="${viewBox}" role="img" aria-label="${words}">${posed(kit, moment, mostContacts(kit.model))}</svg>`
}

/** A name in a close-up: a line in the drawing's own 26 by 26 millimetres, and its words on the side they start from. */
export interface Callout {
  readonly line: string
  readonly at: Point
  readonly anchor: 'start' | 'end'
  readonly words: readonly string[]
}

/** One moment, close to where two parts meet, with what is first seen there named. */
export function closeUp(kit: Kit, moment: Moment, words: string, callout: Callout | null, about: Point | undefined = moment.contacts[0]): Html {
  const [left, top] = [(about?.[0] ?? 0) - 13, -(about?.[1] ?? 0) - 13]
  return html`<svg class="close-up" viewBox="${mm(left)} ${mm(top)} 26 26" role="img" aria-label="${words}">${posed(kit, moment)}${callout && html`
<g class="callout" transform="translate(${mm(left)} ${mm(top)})"><path d="${callout.line}"/>${callout.words.map((word, i): Part => html`<text x="${callout.at[0]}" y="${callout.at[1] + i * 2}" text-anchor="${callout.anchor}">${word}</text>`)}</g>`}</svg>`
}

const points = (path: string): [number, number][] =>
  [...path.matchAll(/[ML](-?[\d.]+) (-?[\d.]+)/g)].map(([, x, y]) => [Number(x), Number(y)])

/** The box round an outline, with some air. */
export function viewBoxOf({ outline }: BuiltPart, air = 4): string {
  const at = points(outline)
  const [xs, ys] = [at.map(([x]) => x), at.map(([, y]) => y)]
  const [left, top] = [Math.min(...xs), Math.min(...ys)]
  return `${left - air} ${top - air} ${Math.max(...xs) - left + 2 * air} ${Math.max(...ys) - top + 2 * air}`
}

/** The tip of a tooth that points most nearly one way. The angle is clockwise from the right, as y goes down. */
export function tipOf({ outline, size }: BuiltPart, angle: number): Point {
  const tips = points(outline).filter(([x, y]) => Math.hypot(x, y) > size[0] / 2 - 0.1)
  const [ux, uy] = [Math.cos((angle * Math.PI) / 180), Math.sin((angle * Math.PI) / 180)]
  return tips.reduce((best, tip) => (tip[0] * ux + tip[1] * uy > best[0] * ux + best[1] * uy ? tip : best))
}

/** The lowest or the highest point of an outline on one side of its middle, y down. */
export const endOf = ({ outline }: BuiltPart, side: -1 | 1, end: 'low' | 'high'): Point =>
  points(outline).filter(([x]) => x * side > 0).reduce((best, at) => ((end === 'low' ? at[1] > best[1] : at[1] < best[1]) ? at : best))

/** Half the width of a part at a height above its arbor, at the level where the parts meet. */
export function halfWidthAt({ outline, levels }: BuiltPart, height: number): number {
  const paths = (levels?.find(({ from }) => from === 0)?.outline ?? outline).split('Z').map(points).filter(({ length }) => length > 2)
  const found = paths.flatMap((path) => path.flatMap(([x, y], i) => {
    const [toX, toY] = path[(i + 1) % path.length] ?? [x, y]
    const along = (-height - y) / (toY - y)
    return along >= 0 && along < 1 ? [x + along * (toX - x)] : []
  })).filter((x) => x > 0)
  if (found.length === 0) throw new Error(`the part does not reach ${height} mm`)
  return Math.min(...found)
}

/** A part's number, the same shape wherever the part is shown. */
export const tag = (x: number, y: number, number: number): Html =>
  html`<g class="tag" transform="translate(${x} ${y})"><rect x="-6" y="-5" width="12" height="10" rx="2"/><text y="2.9" text-anchor="middle">${number} </text></g>`

export interface Cell {
  readonly id: PartId
  /** Left, top, width and height. */
  readonly box: readonly [number, number, number, number]
  /** Where the part's arbor hangs, and where its name is written. */
  readonly at: Point
  readonly name: Point
  readonly centred?: boolean
}

export interface FrameLayout {
  readonly width: number
  readonly runner: string
  readonly cells: readonly Cell[]
  /** What holds each part, from the frame to a point of its outline. */
  readonly gates: readonly string[]
  readonly ruler: number
}

export interface Tagged {
  readonly name: string
  readonly href: string
}

/** The moulded frame: every part at one scale, held by its gates, and a ruler to measure them with. */
export function frame({ width, runner, cells, gates, ruler }: FrameLayout, tagged: readonly Tagged[], words: string): Html {
  const marks = Array.from({ length: 51 }, (_, i) => `M${ruler + i} 84v${i % 10 === 0 ? 8 : i % 5 === 0 ? 5.5 : 3.5}`).join('')
  // The gates come last, so that a cell that lights up does not hide them.
  return html`<svg class="frame" data-parts="${cells.length}" viewBox="0 0 ${width} 112" role="group" aria-label="${words}">
<path class="runner" d="${runner}"/><rect class="runner" x="2" y="2" width="${width - 4}" height="108" rx="7"/>
${cells.map(({ id, box: [x, y, wide, high], at, name, centred }, i) => html`<a href="${tagged[i]?.href ?? ''}" data-part="${id}"><rect class="cell" x="${x}" y="${y}" width="${wide}" height="${high}" rx="5"/><use href="#o-${id}" x="${at[0]}" y="${at[1]}"/>${tag(x + 10, y + 9, i + 1)}<text class="name" x="${name[0]}" y="${name[1]}"${centred ? html` text-anchor="middle"` : null}>${tagged[i]?.name ?? ''}</text></a>
`)}<path class="gate" d="${gates.join('')}"/>
<g class="ruler" aria-hidden="true"><path d="${marks}"/>${[0, 10, 20, 30, 40, 50].map((at): Part => html`<text x="${ruler + at}" y="99" text-anchor="middle">${at}</text>`)}<text x="${ruler}" y="80">mm</text></g></svg>`
}

/** What the sheet's drawing says beside the parts. */
export interface Sheet {
  readonly viewBox: string
  readonly label: string
  /** From one height to another, both in millimetres above the wheel's arbor. */
  readonly distances: readonly { readonly from: number; readonly to: number; readonly words: string }[]
  readonly notes: readonly { readonly at: Point; readonly words: string }[]
  /** One for each part, in order: the line that leads to it, and where its number and its name stand. */
  readonly names: readonly { readonly line: string; readonly at: Point; readonly name: string }[]
  /** Pins of the plate that a part comes to rest on. */
  readonly stops?: readonly { readonly at: Point; readonly radius: number }[]
}

/** The sheet's drawing: where to drill, and what turns in each hole. The parts stand as they do at one real moment. */
export function assembly(kit: Kit, moment: Moment, { viewBox, label, distances, notes, names, stops = [] }: Sheet): Html {
  const cross = ({ at: [, y] }: Placed): Html => html`<path class="axis" d="M-9 ${mm(-y)}H9M0 ${mm(-y - 9)}V${mm(-y + 9)}"/>`
  const heights = [...new Set(distances.flatMap(({ from, to }) => [from, to]))]
  return html`<svg class="assembly" viewBox="${viewBox}" role="img" aria-label="${label}">${stops.map(({ at: [x, y], radius }) => html`<circle class="stop" cx="${mm(x)}" cy="${mm(-y)}" r="${radius}"/>`)}${posed(kit, moment)}
${kit.model.parts.map(cross)}
<path class="extension" d="${heights.map((y) => `M10 ${mm(-y)}H56`).join('')}"/>${distances.map(({ from, to, words }) => html`<path class="dimension" d="M52 ${mm(-from)}V${mm(-to)}M52 ${mm(-from)}l-1.6 -5h3.2zM52 ${mm(-to)}l-1.6 5h3.2z"/>
<text x="56" y="${mm(-(from + to) / 2 + 1.5)}">${words}</text>`)}${notes.map(({ at: [x, y], words }) => html`<text class="note" x="${x}" y="${y}">${words}</text>`)}
<path class="leader" d="${names.map(({ line }) => line).join('')}"/>${names.map(({ at: [x, y], name }, i) => html`${tag(x, y, i + 1)}<text x="${x + 9}" y="${mm(y + 2.2)}">${name}</text>`)}</svg>`
}

/** The slider's track, with the short stretches in which a tooth pushes. */
export const pushes = (model: Model): Html[] => model.spans.filter(({ stage }) => stage.endsWith('impulse'))
  .map(({ from, to }) => html`<rect x="${from.toFixed(4)}" width="${(to - from).toFixed(4)}" height="1"/>`)
