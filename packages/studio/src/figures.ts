import { html, type Html, type Part } from './html.ts'
import { type Model, type Moment, mostContacts, type PartId, type Placed, type Point, type Touch } from './models.ts'
import type { BuiltPart } from './parts.ts'

/** Drawings in millimetres, y down, from the outlines of the real parts. */

export const mm = (value: number): string => value.toFixed(2)

/** A mechanism with its built parts, in the order of the model's. The wheel comes first. */
export interface Kit<Stage extends string = string> {
  readonly model: Model<Stage>
  readonly built: readonly BuiltPart[]
  /** The parts stand one behind another instead of side by side, so they are drawn level by level, from the back to the front. */
  readonly stacked?: boolean
}

export const partsOf = ({ model, built }: Kit): (readonly [Placed, BuiltPart])[] => model.parts.map((placed, i) => {
  const part = built[i]
  if (part === undefined) throw new Error(`no part was built for the ${placed.id}`)
  return [placed, part]
})

/** What one level of a part is to the level where the parts meet, which is as high as the wheel is thick. */
export const levelOf = ({ from, to }: { readonly from: number; readonly to: number }, thickness: number): 'under' | 'over' | null =>
  to <= 0 ? 'under' : from >= thickness ? 'over' : null

type Level = NonNullable<BuiltPart['levels']>[number]
const levelsOf = ({ levels, outline, size }: BuiltPart): readonly Level[] => levels ?? [{ from: 0, to: size[2], outline }]

/** One level of a part, in its place in the stack: how far its lower face stands above the first part's. */
interface Layer {
  readonly placed: Placed
  readonly part: number
  readonly level: number
  readonly low: number
}

const layersOf = (kit: Kit): readonly Layer[] => partsOf(kit).flatMap(([placed, built], part) =>
  levelsOf(built).map(({ from }, level) => ({ placed, part, level, low: placed.height + from })),
).toSorted((a, b) => a.low - b.low)

/**
 * Each part's outline, once for the whole page. Every drawing points here. A part that changes with its height gives one
 * outline for each level, from the lowest: what is under is faint, and what is over is clear, so that the meeting shows.
 * What is under has a name of its own as well, because it goes behind every other part and not only behind its own.
 */
export function outlines(kit: Kit): Html {
  if (kit.stacked === true) {
    return html`<svg class="outlines" aria-hidden="true" focusable="false">
<defs>${partsOf(kit).map(([{ id }, built]) => {
      const levels = levelsOf(built)
      return html`${levels.map(({ outline, to }, i) => html`<path id="l-${id}-${i}" data-of="${id}" data-to="${to}" fill-rule="evenodd" d="${outline}"/>`)}<g id="o-${id}">${levels.map((_, i) => html`<use href="#l-${id}-${i}"/>`)}</g>`
    })}</defs></svg>`
  }
  const thickness = kit.built[0]?.numbers.find(({ id }) => id === 'thickness')?.value ?? 0
  return html`<svg class="outlines" aria-hidden="true" focusable="false">
<defs>${partsOf(kit).map(([{ id }, { outline, levels }]) => levels === undefined
    ? html`<path id="o-${id}" fill-rule="evenodd" d="${outline}"/>`
    : html`${(['u', 't'] as const).map((half) => html`<g id="${half}-${id}">${levels.map((level) => {
      const which = levelOf(level, thickness)
      return (which === 'under') === (half === 'u') ? html`<path${which && html` class="${which}"`} data-of="${id}" data-to="${level.to}" fill-rule="evenodd" d="${level.outline}"/>` : null
    })}</g>`)}<g id="o-${id}"><use href="#u-${id}"/><use href="#t-${id}"/></g>`)}</defs></svg>`
}

/** How far the page moves and turns an outline at a moment. The script in the browser writes the same values. */
export const poseOf = ({ at: [x, y] }: Placed, turn: number): string =>
  `${x === 0 && y === 0 ? '' : `translate(${x === 0 ? '0' : mm(x)} ${mm(-y)}) `}rotate(${mm(-turn)})`

/** Of a stack, the parts to draw, and the height that the drawing is about: what is over it is clear. */
interface Section {
  readonly only: readonly PartId[]
  readonly at?: number
}

/** The parts at one moment, with a dot where they touch. A dot that has no place yet waits, hidden, for the script. */
function posed(kit: Kit, moment: Moment, dots = moment.contacts.length, section?: Section): Html {
  const use = (half: 'o' | 'u' | 't', placed: Placed, i: number): Html => html`<use class="${placed.id}" href="#${half}-${placed.id}" transform="${poseOf(placed, moment.turns[i] ?? 0)}"/>
`
  const layers = layersOf(kit).filter(({ placed }) => section?.only.includes(placed.id) ?? true).map(({ placed, part, level, low }) => {
    return html`<use class="${placed.id}${section?.at !== undefined && low >= section.at ? ' over' : ''}" href="#l-${placed.id}-${level}" transform="${poseOf(placed, moment.turns[part] ?? 0)}"/>
`
  })
  const parts = partsOf(kit)
  return html`${kit.stacked === true ? layers : null}${kit.stacked === true ? null : parts.map(([placed, { levels }], i) => (levels === undefined ? null : use('u', placed, i)))}${kit.stacked === true ? null : parts.map(([placed, { levels }], i) => use(levels === undefined ? 'o' : 't', placed, i))}${Array.from({ length: dots }, (_, i) => {
    const [x, y] = moment.contacts[i] ?? [0, 0]
    return html`<circle class="contact" cx="${mm(x)}" cy="${mm(-y)}" r="1.6"${moment.contacts[i] === undefined ? html` visibility="hidden"` : null}/>`
  })}`
}

/** The whole mechanism, standing still: what the page shows until 3D takes its place, and without it. */
export function mechanism(kit: Kit, moment: Moment, viewBox: string, words: string): Html {
  return html`<svg class="flat${kit.stacked === true ? ' stack' : ''}" viewBox="${viewBox}" role="img" aria-label="${words}">${posed(kit, moment, mostContacts(kit.model))}</svg>`
}

/** A box round the middle of another one, as wide as it is high. */
const squared = (viewBox: string): string => {
  const [left = 0, top = 0, width = 0, height = 0] = viewBox.split(' ').map(Number)
  const side = Math.max(width, height)
  return `${mm(left - (side - width) / 2)} ${mm(top - (side - height) / 2)} ${mm(side)} ${mm(side)}`
}

/** A name in a close-up: a line in the drawing's own 26 by 26 millimetres, and its words on the side they start from. */
export interface Callout {
  readonly line: string
  readonly at: Point
  readonly anchor: 'start' | 'end'
  readonly words: readonly string[]
}

/**
 * One moment, close to where two parts meet, with what is first seen there named. Of a stack it shows only the two that
 * meet. Where no two do, it shows the whole mechanism.
 */
export function closeUp(kit: Kit, moment: Moment, words: string, callout: Callout | null, whole: string, about: Point | Touch | undefined = moment.contacts[0]): Html {
  const pair = (kit.model.acts[moment.stage] ?? []).slice(0, 2)
  if (kit.stacked === true && pair.length === 0) {
    return html`<svg class="close-up entire" viewBox="${squared(whole)}" role="img" aria-label="${words}">${posed(kit, moment)}</svg>`
  }
  const [left, top] = [(about?.[0] ?? 0) - 13, -(about?.[1] ?? 0) - 13]
  const section = kit.stacked === true ? { only: pair, at: about?.[2] ?? 0 } : undefined
  return html`<svg class="close-up${kit.stacked === true ? ' stack' : ''}" viewBox="${mm(left)} ${mm(top)} 26 26" role="img" aria-label="${words}">${posed(kit, moment, undefined, section)}${callout && html`
<g class="callout" transform="translate(${mm(left)} ${mm(top)})"><path d="${callout.line}"/>${callout.words.map((word, i): Part => html`<text x="${callout.at[0]}" y="${callout.at[1] + i * 2}" text-anchor="${callout.anchor}">${word}</text>`)}</g>`}</svg>`
}

const points = (path: string): [number, number][] =>
  [...path.matchAll(/[ML](-?[\d.]+) (-?[\d.]+)/g)].map(([, x, y]) => [Number(x), Number(y)])

/** How far an outline goes from its arbor. */
export const reachOf = ({ outline }: { readonly outline: string }): number => Math.max(...points(outline).map(([x, y]) => Math.hypot(x, y)))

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
  /** How far the part is turned in its cell, clockwise. A long part may lie down. */
  readonly turn?: number
}

export interface FrameLayout {
  readonly width: number
  /** 112 where the parts hang in one row. */
  readonly height?: number
  readonly runner: string
  readonly cells: readonly Cell[]
  /** What holds each part, from the frame to a point of its outline. */
  readonly gates: readonly string[]
  /** Where the ruler begins, and where its unit is written. */
  readonly ruler: Point
  readonly unit?: Point
}

export interface Tagged {
  readonly name: string
  readonly href: string
}

/** The moulded frame: every part at one scale, held by its gates, and a ruler to measure them with. */
export function frame({ width, height = 112, runner, cells, gates, ruler: [left, top], unit = [left, top - 4] }: FrameLayout, tagged: readonly Tagged[], words: string, only = ''): Html {
  const marks = Array.from({ length: 51 }, (_, i) => `M${left + i} ${top}v${i % 10 === 0 ? 8 : i % 5 === 0 ? 5.5 : 3.5}`).join('')
  // The gates come last, so that a cell that lights up does not hide them.
  return html`<svg class="frame${only === '' ? '' : ` ${only}`}" data-parts="${cells.length}" viewBox="0 0 ${width} ${height}" role="group" aria-label="${words}">
<path class="runner" d="${runner}"/><rect class="runner" x="2" y="2" width="${width - 4}" height="${height - 4}" rx="7"/>
${cells.map(({ id, box: [x, y, wide, high], at, name, centred, turn }, i) => html`<a href="${tagged[i]?.href ?? ''}" data-part="${id}"><rect class="cell" x="${x}" y="${y}" width="${wide}" height="${high}" rx="5"/><use class="${id}" href="#o-${id}"${turn === undefined ? html` x="${at[0]}" y="${at[1]}"` : html` transform="translate(${at[0]} ${at[1]}) rotate(${turn})"`}/>${tag(x + 10, y + 9, i + 1)}<text class="name" x="${name[0]}" y="${name[1]}"${centred ? html` text-anchor="middle"` : null}>${tagged[i]?.name ?? ''}</text></a>
`)}<path class="gate" d="${gates.join('')}"/>
<g class="ruler" aria-hidden="true"><path d="${marks}"/>${[0, 10, 20, 30, 40, 50].map((at): Part => html`<text x="${left + at}" y="${top + 15}" text-anchor="middle">${at}</text>`)}<text x="${unit[0]}" y="${unit[1]}">mm</text></g></svg>`
}

/** What the sheet's drawing says beside the parts. */
export interface Sheet {
  readonly viewBox: string
  readonly label: string
  /** From one height to another, both in millimetres above the wheel's arbor. */
  readonly distances: readonly { readonly from: number; readonly to: number; readonly words: string }[]
  readonly notes: readonly { readonly at: Point; readonly words: string }[]
  /** From one arbor to another where the two do not stand one above the other. The words stand at a place of their own. */
  readonly between?: readonly { readonly from: Point; readonly to: Point; readonly at: Point; readonly words: string }[]
  /** One for each part, in order: the line that leads to it, and where its number and its name stand. Many parts go by their numbers. */
  readonly names: readonly { readonly line: string; readonly at: Point; readonly name?: string }[]
  /** The parts that are drawn, where what is left out would hide them. The names are of these. */
  readonly only?: readonly PartId[]
  /** Pins of the plate that a part comes to rest on. */
  readonly stops?: readonly { readonly at: Point; readonly radius: number }[]
}

/** The sheet's drawing: where to drill, and what turns in each hole. The parts stand as they do at one real moment. */
export function assembly(kit: Kit, moment: Moment, { viewBox, label, distances, between = [], notes, names, stops = [], only }: Sheet): Html {
  const [arrow, open] = [5, 1.6]
  const along = ({ from: [x, y], to: [toX, toY] }: { readonly from: Point; readonly to: Point }): string => {
    const [dx, dy] = [toX - x, y - toY].map((d) => d / Math.hypot(toX - x, toY - y)) as [number, number]
    const head = (at: Point, way: 1 | -1): string => {
      const [backX, backY] = [at[0] + way * arrow * dx, -at[1] + way * arrow * dy]
      return `M${mm(at[0])} ${mm(-at[1])}L${mm(backX - open * dy)} ${mm(backY + open * dx)}L${mm(backX + open * dy)} ${mm(backY - open * dx)}z`
    }
    return `M${mm(x)} ${mm(-y)}L${mm(toX)} ${mm(-toY)}${head([x, y], 1)}${head([toX, toY], -1)}`
  }
  const cross = ({ at: [x, y] }: Placed): Html => html`<path class="axis" d="M${mm(x - 9)} ${mm(-y)}H${mm(x + 9)}M${mm(x)} ${mm(-y - 9)}V${mm(-y + 9)}"/>`
  const shown = kit.model.parts.filter(({ id }) => only?.includes(id) ?? true)
  const heights = [...new Set(distances.flatMap(({ from, to }) => [from, to]))]
  return html`<svg class="assembly${kit.stacked === true ? ' stack' : ''}" viewBox="${viewBox}" role="img" aria-label="${label}">${stops.map(({ at: [x, y], radius }) => html`<circle class="stop" cx="${mm(x)}" cy="${mm(-y)}" r="${radius}"/>`)}${posed(kit, moment, only === undefined ? undefined : 0, only && { only })}
${shown.filter(({ at }, i) => shown.findIndex((other) => other.at[0] === at[0] && other.at[1] === at[1]) === i).map(cross)}
<path class="extension" d="${heights.map((y) => `M10 ${mm(-y)}H56`).join('')}"/>${distances.map(({ from, to, words }) => html`<path class="dimension" d="M52 ${mm(-from)}V${mm(-to)}M52 ${mm(-from)}l-1.6 -5h3.2zM52 ${mm(-to)}l-1.6 5h3.2z"/>
<text x="56" y="${mm(-(from + to) / 2 + 1.5)}">${words}</text>`)}${between.map(({ words, at: [x, y], ...line }) => html`<path class="dimension" d="${along(line)}"/><text x="${mm(x)}" y="${mm(-y)}">${words}</text>`)}${notes.map(({ at: [x, y], words }) => html`<text class="note" x="${x}" y="${y}">${words}</text>`)}
<path class="leader" d="${names.map(({ line }) => line).join('')}"/>${names.map(({ at: [x, y], name }, i) => html`${tag(x, y, i + 1)}${name === undefined ? null : html`<text x="${x + 9}" y="${mm(y + 2.2)}">${name}</text>`}`)}</svg>`
}

/** What the drawing from the side says beside the parts. Its places are in millimetres: along the clock from its middle to its top, and up from the lowest face to the front. */
export interface SideSheet {
  readonly viewBox: string
  readonly label: string
  readonly plate: { readonly from: number; readonly to: number }
  readonly notes: readonly { readonly at: Point; readonly words: string }[]
  /** One for each part, in order: from the part to its number. */
  readonly names: readonly { readonly from: Point; readonly at: Point }[]
}

/**
 * The parts from the right side of the clock, with its front at the top of the drawing. Each level of a part is as wide as
 * its outline goes, whichever way it is turned, so a hand is shown at its full length upwards. What stands nearer to the
 * eye hides what is behind it, and a tube hides what goes through it.
 */
export function sideView(kit: Kit, { viewBox, label, plate, notes, names }: SideSheet): Html {
  const [left = 0, , wide = 0] = viewBox.split(' ').map(Number)
  const across = ({ id, at: [, y] }: Placed, level: Level): readonly [number, number] => {
    const downs = id.endsWith('-hand') ? points(level.outline).map(([, down]) => down) : [-reachOf(level), reachOf(level)]
    return [y - Math.max(...downs), y - Math.min(...downs)]
  }
  const seen = partsOf(kit).toSorted(([a], [b]) => a.at[0] - b.at[0] || a.height - b.height)
  return html`<svg class="assembly side" viewBox="${viewBox}" role="img" aria-label="${label}"><rect class="plate" x="${left}" y="${mm(-plate.to)}" width="${wide}" height="${mm(plate.to - plate.from)}"/>
${seen.map(([placed, part]) => levelsOf(part).map((level) => {
    const [low, high] = across(placed, level)
    return html`<rect class="${placed.id}" x="${mm(low)}" y="${mm(-(placed.height + level.to))}" width="${mm(high - low)}" height="${mm(level.to - level.from)}"/>`
  }))}
<path class="leader" d="${names.map(({ from, at }) => `M${from[0]} ${-from[1]}L${at[0]} ${-at[1]}`).join('')}"/>${names.map(({ at: [x, y] }, i) => tag(x, -y, i + 1))}${notes.map(({ at: [x, y], words }) => html`<text class="note" x="${x}" y="${-y}">${words}</text>`)}</svg>`
}

/** The slider's track, with the short stretches in which a tooth pushes. */
export const pushes = (model: Model): Html[] => model.spans.filter(({ stage }) => stage.endsWith('impulse'))
  .map(({ from, to }) => html`<rect x="${from.toFixed(4)}" width="${(to - from).toFixed(4)}" height="1"/>`)
