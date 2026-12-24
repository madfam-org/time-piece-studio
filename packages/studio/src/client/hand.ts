/** A drag this long, in pixels, is one whole swing of the pendulum. */
const PIXELS_PER_PERIOD = 420

export const one = <E extends Element>(within: ParentNode, name: string): E => {
  const found = within.querySelector<E>(name)
  if (found === null) throw new Error(`the page has no ${name}`)
  return found
}

/** Turns what is in a place by dragging it sideways. `begin` answers with the count that the drag starts from. */
export function byHand(place: HTMLElement, begin: () => number, turn: (phase: number) => void): void {
  place.addEventListener('pointerdown', (down) => {
    if (down.button !== 0) return
    place.setPointerCapture(down.pointerId)
    const from = begin()
    const end = new AbortController()
    place.addEventListener('pointermove', (event) => {
      if (event.pointerId === down.pointerId) turn(from + (event.clientX - down.clientX) / PIXELS_PER_PERIOD)
    }, { signal: end.signal })
    for (const over of ['pointerup', 'pointercancel']) place.addEventListener(over, () => end.abort(), { signal: end.signal })
  })
}
