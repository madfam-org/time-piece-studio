import { poseOf } from '../figures.ts'
import type { Model, Moment } from '../models.ts'

/** What shows the mechanism. The flat drawing works everywhere; the solid one takes its place where it can. */
export interface View {
  show(moment: Moment): void
}

export function flatView(drawing: Element, { parts, clear }: Model): View {
  const uses = parts.map(({ id }) => [...drawing.querySelectorAll(`.${id}`)])
  const dots = [...drawing.querySelectorAll('.contact')]
  return {
    show({ stage, turns, contacts }) {
      for (const [i, placed] of parts.entries()) {
        const what = clear?.[stage]?.[placed.id]
        for (const [level, use] of (uses[i] ?? []).entries()) {
          use.setAttribute('transform', poseOf(placed, turns[i] ?? 0))
          // A wheel in one piece with its pinion stands on it: all but the lowest level is the wheel.
          use.classList.toggle('clear', what === 'all' || (what === 'top' && level > 0))
        }
      }
      for (const [i, dot] of dots.entries()) {
        const at = contacts[i]
        dot.setAttribute('visibility', at === undefined ? 'hidden' : 'visible')
        if (at === undefined) continue
        dot.setAttribute('cx', String(at[0]))
        dot.setAttribute('cy', String(-at[1]))
      }
    },
  }
}
