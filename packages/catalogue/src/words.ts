/** A name in both languages. Nothing in the catalogue exists in one language only. */
export interface Named {
  readonly es: string
  readonly en: string
}

/** The order of the work: 1 comes first. It says what is next, and promises no date. */
export type Slice = 1 | 2 | 3 | 4
