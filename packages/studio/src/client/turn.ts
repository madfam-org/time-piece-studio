import type { Span } from '../models.ts'

/** The middle of the stage before or after the one a count is in. Counts are whole periods. */
export function nextMoment(spans: readonly Span[], phase: number, direction: 1 | -1): number {
  const middles = [-1, 0, 1].flatMap((whole) => spans.map(({ from, to }) => Math.floor(phase) + whole + (from + to) / 2))
  const found = direction === 1 ? middles.find((middle) => middle > phase + 1e-6) : middles.findLast((middle) => middle < phase - 1e-6)
  if (found === undefined) throw new Error(`no moment beside ${phase}`)
  return found
}
