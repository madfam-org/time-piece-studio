import type { DeadBeat, DeadBeatStage } from '@time-piece-studio/motion'

/** The middle of the stage before or after the one a count is in. Counts are whole periods of the pendulum. */
export function nextMoment(law: DeadBeat, phase: number, direction: 1 | -1): number {
  const middles = [-1, 0, 1].flatMap((whole) => law.spans.map(({ from, to }) => Math.floor(phase) + whole + (from + to) / 2))
  const found = direction === 1 ? middles.find((middle) => middle > phase + 1e-6) : middles.findLast((middle) => middle < phase - 1e-6)
  if (found === undefined) throw new Error(`no moment beside ${phase}`)
  return found
}

/** The part that acts: a pallet holds the wheel at rest, and a tooth pushes the anchor. */
export const acting = (stage: DeadBeatStage): 'wheel' | 'anchor' => (stage.endsWith('rest') ? 'anchor' : 'wheel')
