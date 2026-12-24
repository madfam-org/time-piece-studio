import type { Kind } from './kinds.ts'
import { MECHANISMS, type Mechanism, type MechanismId } from './mechanisms.ts'

/** A kind is covered when it has mechanisms and every one of them has its page. */
export function isCovered(kind: Kind, mechanisms: Readonly<Record<MechanismId, Mechanism>> = MECHANISMS): boolean {
  return kind.mechanisms.length > 0 && kind.mechanisms.every((id) => mechanisms[id].page !== undefined)
}
