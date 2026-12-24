import { deadBeat, type DeadBeatParts } from '@time-piece-studio/motion'
import { flatView, type View } from './flat.ts'
import type { Angle, SolidView } from './solid.ts'
import { acting, nextMoment } from './turn.ts'

/** A drag this long, in pixels, is one whole swing of the pendulum. */
const PIXELS_PER_PERIOD = 420

const one = <E extends Element>(within: ParentNode, name: string): E => {
  const found = within.querySelector<E>(name)
  if (found === null) throw new Error(`the page has no ${name}`)
  return found
}

const stage = one<HTMLElement>(document, '.stage')
const place = one<HTMLElement>(stage, '.view')
const law = deadBeat(JSON.parse(stage.dataset['numbers'] ?? '') as DeadBeatParts)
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

let view: View = flatView(place, law)
/** Whole periods since the page opened. It opens in the middle of a rest. */
let phase = (law.spans[0].from + law.spans[0].to) / 2
let running = 0
let shown = ''
let apart = false

function show(): void {
  const moment = law.at(phase)
  view.show(moment)
  range.value = String(phase - Math.floor(phase))
  const now = apart ? 'apart' : moment.stage
  if (now === shown) return
  shown = now
  // Drawn apart, nothing touches and neither part acts on the other.
  const said = apart ? { name: text.dataset['loose'], text: text.dataset['looseText'] } : words.get(moment.stage)
  name.textContent = said?.name ?? ''
  text.textContent = said?.text ?? ''
  range.setAttribute('aria-valuetext', said?.name ?? '')
  const part = apart ? null : acting(moment.stage)
  for (const place of places) place.classList.toggle('acts', place.dataset['part'] === part)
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
    phase = nextMoment(law, phase, button.dataset['step'] === '1' ? 1 : -1)
    show()
  })
}

place.addEventListener('pointerdown', (down) => {
  if (down.button !== 0) return
  stop()
  place.setPointerCapture(down.pointerId)
  const from = { x: down.clientX, phase }
  const move = (event: PointerEvent): void => {
    if (event.pointerId !== down.pointerId) return
    phase = from.phase + (event.clientX - from.x) / PIXELS_PER_PERIOD
    show()
  }
  const end = new AbortController()
  place.addEventListener('pointermove', move, { signal: end.signal })
  for (const over of ['pointerup', 'pointercancel']) place.addEventListener(over, () => end.abort(), { signal: end.signal })
})

document.addEventListener('visibilitychange', () => {
  if (document.hidden) stop()
})

one<HTMLElement>(stage, '.bench').hidden = false
stage.classList.add('live')
show()

/** The solid pair takes the place of the drawing. Where it cannot, the drawing goes on working and nothing is lost. */
async function solidify(): Promise<void> {
  const { solidView } = await import('./solid.ts')
  const solid: SolidView = await solidView(place, law, () => calm.matches)
  const drawing = one<SVGSVGElement>(place, 'svg')
  solid.canvas.setAttribute('role', 'img')
  solid.canvas.setAttribute('aria-label', drawing.getAttribute('aria-label') ?? '')
  view = solid
  view.show(law.at(phase))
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
