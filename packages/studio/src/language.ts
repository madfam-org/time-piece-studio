import type { Named } from '@time-piece-studio/catalogue'

export type Language = keyof Named
export const LANGUAGES = ['es', 'en'] as const satisfies readonly Language[]

/** A number as each language writes it: a point for the decimals in both, as in Mexico. */
export const decimal = (value: number, places = 2): string => String(Number(value.toFixed(places)))
