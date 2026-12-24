import type { DeadBeat, DeadBeatMoment } from '@time-piece-studio/motion'
import { turnOfAnchor, turnOfWheel } from '../figures.ts'

/** What shows the mechanism. The flat drawing works everywhere; the solid one takes its place where it can. */
export interface View {
  show(moment: DeadBeatMoment): void
}

export function flatView(drawing: Element, law: DeadBeat): View {
  const [wheel, anchor, contact] = ['.wheel', '.anchor', '.contact'].map((name) => drawing.querySelector(name))
  return {
    show(moment) {
      wheel?.setAttribute('transform', turnOfWheel(moment))
      anchor?.setAttribute('transform', turnOfAnchor(moment, law))
      contact?.setAttribute('cx', String(moment.contact[0]))
      contact?.setAttribute('cy', String(-moment.contact[1]))
    },
  }
}
