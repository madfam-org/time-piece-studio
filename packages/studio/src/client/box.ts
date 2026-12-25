import type { DeadBeatParts } from '@time-piece-studio/motion'
import { deadBeatModel, middleOf } from '../models.ts'
import { flatView } from './flat.ts'
import { byHand, one } from './hand.ts'

/** The open box of the landing: the drawing of the first mechanism, turned by dragging it or with its slider. */
const box = one<HTMLElement>(document, '.open')
const place = one<HTMLElement>(box, '.view')
const range = one<HTMLInputElement>(box, 'input[type="range"]')
const model = deadBeatModel(JSON.parse(box.dataset['numbers'] ?? '') as DeadBeatParts)
const moments = JSON.parse(box.dataset['moments'] ?? '') as Record<string, string>
const view = flatView(place, model)

/** Whole periods since the page opened. It opens in the middle of a rest. */
let phase = 0
function turn(to: number): void {
  phase = to
  const moment = model.at(phase)
  view.show(moment)
  range.value = String(phase - Math.floor(phase))
  range.setAttribute('aria-valuetext', moments[moment.stage] ?? '')
}

range.addEventListener('input', () => turn(Math.floor(phase) + Math.min(Number(range.value), 0.9999)))
byHand(place, 420, () => phase, turn)
one<HTMLElement>(box, '.hand').hidden = false
box.classList.add('live')
turn(middleOf(model, 0))
