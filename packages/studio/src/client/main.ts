import type { Angle } from '../mechanism-words.ts'
import { middleOf, type ModelId, MODELS, type PartId } from '../models.ts'
import { flatView, type View } from './flat.ts'
import { byHand, one } from './hand.ts'
import type { SolidView } from './solid.ts'
import { nextMoment } from './turn.ts'

const stage = one<HTMLElement>(document, '.stage')
const place = one<HTMLElement>(stage, '.view')
const read = (name: string): unknown => JSON.parse(stage.dataset[name] ?? '')
const model = MODELS[stage.dataset['mechanism'] as ModelId](read('numbers'))
const seconds = Number(stage.dataset['seconds'])
const range = one<HTMLInputElement>(stage, 'input[type="range"]')
const run = one<HTMLButtonElement>(stage, '.run')
const views = one<HTMLFieldSetElement>(stage, '.views')
const [name, text] = [one(stage, '.moment b'), one<HTMLElement>(stage, '.moment p')]
/** The part in its frame and its name beside the mechanism: both light up when it acts. */
const places = [...document.querySelectorAll<HTMLElement | SVGElement>('.kit [data-part]')]
const calm = matchMedia('(prefers-reduced-motion: reduce)')

const words = new Map(
  [...document.querySelectorAll<HTMLElement>('.stages [data-stage]')].map((item) => [
    item.dataset['stage'], { name: one(item, 'h3').textContent, text: one(item, 'p').textContent },
  ]),
)

let view: View = flatView(place, model)
/** Whole periods since the page opened. It opens in the middle of a rest. */
let phase = middleOf(model, 0)
let running = 0
let shown = ''
let apart = false

function show(): void {
  const moment = model.at(phase)
  view.show(moment)
  range.value = String(phase - Math.floor(phase))
  const now = apart ? 'apart' : moment.stage
  if (now === shown) return
  shown = now
  // Drawn apart, nothing touches and no part acts on another.
  const said = apart ? { name: text.dataset['loose'], text: text.dataset['looseText'] } : words.get(moment.stage)
  name.textContent = said?.name ?? ''
  text.textContent = said?.text ?? ''
  range.setAttribute('aria-valuetext', said?.name ?? '')
  const acting = apart ? [] : model.acts[moment.stage] ?? []
  for (const place of places) place.classList.toggle('acts', acting.some((id) => id === place.dataset['part']))
}

function stop(): void {
  cancelAnimationFrame(running)
  running = 0
  run.textContent = run.dataset['run'] ?? ''
}

function start(): void {
  let before = performance.now()
  const tick = (now: number): void => {
    // A page that slept does not catch up with the time it missed.
    phase += Math.min(100, Math.max(0, now - before)) / 1000 / seconds
    before = now
    show()
    running = requestAnimationFrame(tick)
  }
  running = requestAnimationFrame(tick)
  run.textContent = run.dataset['stop'] ?? ''
}

run.addEventListener('click', () => (running === 0 ? start() : stop()))

range.addEventListener('input', () => {
  stop()
  phase = Math.floor(phase) + Math.min(Number(range.value), 0.9999)
  show()
})

for (const button of stage.querySelectorAll<HTMLButtonElement>('.step')) {
  button.addEventListener('click', () => {
    stop()
    phase = nextMoment(model.spans, phase, button.dataset['step'] === '1' ? 1 : -1)
    show()
  })
}

byHand(place, Number(stage.dataset['drag']), () => {
  stop()
  return phase
}, (to) => {
  phase = to
  show()
})

document.addEventListener('visibilitychange', () => {
  if (document.hidden) stop()
})

one<HTMLElement>(stage, '.bench').hidden = false
stage.classList.add('live')
show()

/** The solid parts take the place of the drawing. Where it cannot, the drawing goes on working and nothing is lost. */
async function solidify(): Promise<void> {
  const { solidView } = await import('./solid.ts')
  const names = new Map([...stage.querySelectorAll<HTMLElement>('.many [data-part]')].map((name) => [name.dataset['part'], name]))
  const solid: SolidView = await solidView(place, model, read('parts') as string[], read('clear') as Partial<Record<PartId, number>>, () => calm.matches, (id, across, down) => {
    const at = names.get(id)?.style
    at?.setProperty('left', `${across}%`)
    at?.setProperty('top', `${down}%`)
  })
  const drawing = one<SVGSVGElement>(place, 'svg')
  solid.canvas.setAttribute('role', 'img')
  solid.canvas.setAttribute('aria-label', drawing.getAttribute('aria-label') ?? '')
  view = solid
  view.show(model.at(phase))
  drawing.replaceWith(solid.canvas)
  views.hidden = false
  views.addEventListener('change', (event) => {
    const angle = (event.target as HTMLInputElement).value as Angle
    apart = angle === 'apart'
    stage.classList.toggle('apart', apart)
    solid.look(angle)
    show()
  })
  stage.dataset['view'] = 'solid'
}

solidify().catch((reason: unknown) => {
  stage.dataset['view'] = 'flat'
  console.info('The mechanism is shown as a drawing:', reason)
})
