import type { DeadBeat, DeadBeatMoment } from '@time-piece-studio/motion'
import { html, type Html, type Part } from './html.ts'
import type { BuiltPart } from './parts.ts'

/** Drawings in millimetres, y down, from the outlines of the real parts. */

const mm = (value: number): string => value.toFixed(2)

export interface Pair {
  readonly wheel: BuiltPart
  readonly anchor: BuiltPart
}

/** The two outlines, once for the whole page. Every drawing points here. */
export const outlines = ({ wheel, anchor }: Pair): Html => html`<svg class="outlines" aria-hidden="true" focusable="false">
<defs><path id="o-wheel" fill-rule="evenodd" d="${wheel.outline}"/><path id="o-anchor" fill-rule="evenodd" d="${anchor.outline}"/></defs></svg>`

/** How far the page turns each outline at a moment. The script in the browser writes the same two values. */
export const turnOfWheel = ({ wheel }: Pick<DeadBeatMoment, 'wheel'>): string => `rotate(${mm(wheel - 90)})`
export const turnOfAnchor = ({ anchor }: Pick<DeadBeatMoment, 'anchor'>, law: DeadBeat): string =>
  `translate(0 ${mm(-law.centreDistance)}) rotate(${mm(-anchor)})`

function pairAt(law: DeadBeat, moment: DeadBeatMoment): Html {
  const [x, y] = moment.contact
  return html`<use class="wheel" href="#o-wheel" transform="${turnOfWheel(moment)}"/>
<use class="anchor" href="#o-anchor" transform="${turnOfAnchor(moment, law)}"/>
<circle class="contact" cx="${mm(x)}" cy="${mm(-y)}" r="1.6"/>`
}

/** The whole mechanism, standing still: what the page shows until 3D takes its place, and without it. */
export const mechanism = (law: DeadBeat, moment: DeadBeatMoment, words: string): Html =>
  html`<svg class="flat" viewBox="-46 -70 92 114" role="img" aria-label="${words}">${pairAt(law, moment)}</svg>`

/** One moment, close to where the tooth and the pallet meet, with the pallet named where it is first seen. */
export const closeUp = (law: DeadBeat, moment: DeadBeatMoment, words: string, pallet: readonly [string, string] | null): Html => {
  const [left, top] = [moment.contact[0] - 13, -moment.contact[1] - 13]
  // The clear corner is on the outer side of each pallet: at the left for the entry, at the right for the exit.
  const side = moment.contact[0] < 0 ? { x: 1.3, anchor: 'start', line: 'M4.6 14.4L11 8.6' } : { x: 24.7, anchor: 'end', line: 'M21.4 14.4L16.6 9.4' }
  return html`<svg class="close-up" viewBox="${mm(left)} ${mm(top)} 26 26" role="img" aria-label="${words}">${pairAt(law, moment)}${pallet && html`
<g class="callout" transform="translate(${mm(left)} ${mm(top)})"><path d="${side.line}"/>${pallet.map((word, i): Part => html`<text x="${side.x}" y="${16.4 + i * 2}" text-anchor="${side.anchor}">${word}</text>`)}</g>`}</svg>`
}

const points = (path: string): [number, number][] =>
  [...path.matchAll(/[ML](-?[\d.]+) (-?[\d.]+)/g)].map(([, x, y]) => [Number(x), Number(y)])

interface Tagged {
  readonly name: string
  readonly href: string
}

/** A part's number, the same shape wherever the part is shown. */
export const tag = (x: number, y: number, number: number): Html =>
  html`<g class="tag" transform="translate(${x} ${y})"><rect x="-6" y="-5" width="12" height="10" rx="2"/><text y="2.9" text-anchor="middle">${number} </text></g>`

/** The moulded frame: both parts at one scale, held by their gates, and a ruler to measure them with. */
export function frame({ wheel, anchor }: Pair, [first, second]: readonly [Tagged, Tagged], ruler: string): Html {
  const [wx, wy] = [51, 52]
  const [ax, ay] = [141, 20]
  // A gate runs from the frame to a tooth's tip, or to the lowest point of each pallet. The wheel's lowest gate stands clear of its name.
  const tips = points(wheel.outline).filter(([x, y]) => Math.hypot(x, y) > wheel.size[0] / 2 - 0.1)
  const near = (angle: number): [number, number] => {
    const [ux, uy] = [Math.cos((angle * Math.PI) / 180), Math.sin((angle * Math.PI) / 180)]
    const [x, y] = tips.reduce((best, tip) => (tip[0] * ux + tip[1] * uy > best[0] * ux + best[1] * uy ? tip : best))
    return [x * 0.985 + wx, y * 0.985 + wy]
  }
  const lowest = (side: -1 | 1): [number, number] => {
    const [x, y] = points(anchor.outline).filter(([px]) => px * side > 0).reduce((best, at) => (at[1] > best[1] ? at : best))
    return [x + ax, y + ay - 0.4]
  }
  const [top, bottom, left, right] = [near(-90), near(50), near(180), near(0)]
  const [entry, exit] = [lowest(-1), lowest(1)]
  const gates = [
    `M${mm(top[0])} 2V${mm(top[1])}`, `M${mm(bottom[0])} 110V${mm(bottom[1])}`,
    `M2 ${mm(left[1])}H${mm(left[0])}`, `M99 ${mm(right[1])}H${mm(right[0])}`,
    `M${ax} 2V${ay - 8.6}`, `M${mm(entry[0])} 66V${mm(entry[1])}`, `M${mm(exit[0])} 66V${mm(exit[1])}`,
  ].join('')
  const marks = Array.from({ length: 51 }, (_, i) => `M${116 + i} 84v${i % 10 === 0 ? 8 : i % 5 === 0 ? 5.5 : 3.5}`).join('')
  // The gates come last, so that a cell that lights up does not hide them.
  return html`<svg class="frame" viewBox="0 0 184 112" role="group" aria-label="${ruler}">
<path class="runner" d="M99 2V110M99 66H182"/><rect class="runner" x="2" y="2" width="180" height="108" rx="7"/>
<a href="${first.href}" data-part="wheel"><rect class="cell" x="4" y="4" width="93" height="104" rx="5"/><use href="#o-wheel" x="${wx}" y="${wy}"/>${tag(14, 13, 1)}<text class="name" x="8" y="104">${first.name}</text></a>
<a href="${second.href}" data-part="anchor"><rect class="cell" x="101" y="4" width="79" height="60" rx="5"/><use href="#o-anchor" x="${ax}" y="${ay}"/>${tag(111, 13, 2)}<text class="name" x="${ax}" y="54" text-anchor="middle">${second.name}</text></a>
<path class="gate" d="${gates}"/>
<g class="ruler" aria-hidden="true"><path d="${marks}"/>${[0, 10, 20, 30, 40, 50].map((at): Part => html`<text x="${116 + at}" y="99" text-anchor="middle">${at}</text>`)}<text x="116" y="80">mm</text></g></svg>`
}

/** The sheet's drawing: where to drill, and what turns in each hole. The pair stands as it does at one real moment. */
export function assembly(law: DeadBeat, names: readonly [string, string], words: { readonly label: string; readonly distance: string; readonly holes: string }): Html {
  const moment = law.at((law.spans[0].from + law.spans[0].to) / 2)
  const d = law.centreDistance
  const cross = (y: number): Html => html`<path class="axis" d="M-9 ${mm(y)}H9M0 ${mm(y - 9)}V${mm(y + 9)}"/>`
  return html`<svg class="assembly" viewBox="-46 -76 143 135" role="img" aria-label="${words.label}">${pairAt(law, moment)}
${cross(0)}${cross(-d)}
<path class="extension" d="M10 0H56M10 ${mm(-d)}H56"/><path class="dimension" d="M52 0V${mm(-d)}M52 0l-1.6 -5h3.2zM52 ${mm(-d)}l-1.6 5h3.2z"/>
<text x="56" y="${mm(-d / 2 + 1.5)}">${words.distance}</text><text class="note" x="56" y="7">${words.holes}</text>
<path class="leader" d="M-38 -63L-24 -44M-35 47L-25 26"/>${tag(-38, -68, 2)}<text x="-29" y="-65.8">${names[1]}</text>${tag(-38, 52, 1)}<text x="-29" y="54.2">${names[0]}</text></svg>`
}

/** The slider's track, with the two short stretches in which a tooth pushes. */
export const pushes = (law: DeadBeat): Html[] => law.spans.filter(({ stage }) => stage.endsWith('impulse'))
  .map(({ from, to }) => html`<rect x="${from.toFixed(4)}" width="${(to - from).toFixed(4)}" height="1"/>`)
