import type { FileKind } from './parts.ts'
import type { PartId } from './models.ts'

export interface Named {
  readonly name: string
  readonly text: string
}

/** The views in 3D that a page can offer. */
export type Angle = 'angle' | 'front' | 'near' | 'apart'

/** Everything a mechanism's page says, in one language. */
export interface MechanismWords<Stage extends string = string, Part extends PartId = PartId> {
  readonly title: string
  readonly description: string
  readonly lead: string
  readonly still: string
  readonly frame: string
  readonly contact: string
  readonly loose: Named
  readonly controls: Readonly<Record<'turn' | 'hint' | 'back' | 'forward' | 'run' | 'stop' | 'view', string>> & Readonly<Partial<Record<Angle, string>>>
  readonly take: string
  readonly beatHeading: string
  readonly beatIntro: string
  /** What is drawn otherwise than it is, and why. */
  readonly beatNote?: string
  readonly stages: Readonly<Record<Stage, Named>>
  readonly buildHeading: string
  readonly buildSteps: readonly Named[]
  readonly buildMissing: string
  readonly drawing: { readonly label: string }
  readonly partsHeading: string
  readonly unbuilt: string
  readonly jobs: Readonly<Record<Part, string>>
  readonly files: Readonly<Record<FileKind, string>>
  readonly filesHeading: string
  readonly numbersHeading: string
  readonly change: string
  readonly historyHeading: string
  readonly nextHeading: string
  readonly nextIntro: (covered: number, all: number) => string
}

/** What an escapement's page says besides: the names of its two pallets, and the notes of its line drawing. */
export interface EscapementWords<Stage extends string, Part extends PartId> extends MechanismWords<Stage, Part> {
  readonly pallets: { readonly entry: readonly [string, string]; readonly exit: readonly [string, string] }
  readonly drawing: { readonly label: string; readonly holes: string; readonly stops?: string }
}

/** One line of history: who made what, and when, with the page it was read on. */
export interface HistoryLine {
  readonly es: string
  readonly en: string
  readonly source: string
  readonly name: string
}
