import { readFileSync } from 'node:fs'
import type { Named } from '@time-piece-studio/catalogue'
import { decimal, type Language } from './language.ts'

export const FILE_KINDS = ['step', '3mf', 'stl'] as const
export type FileKind = (typeof FILE_KINDS)[number]

export interface PartNumber {
  readonly id: string
  readonly value: number
  readonly unit: string | null
  readonly label: Named
  readonly what: Named
}

/** A part of the Commons, built at one commit by `scripts/build-parts.py`. */
export interface BuiltPart {
  readonly name: Named
  readonly numbers: readonly PartNumber[]
  /** Width, height and thickness, in millimetres. */
  readonly size: readonly [number, number, number]
  readonly volume: number
  /** The plan outline as an SVG path, in millimetres, y down, from the part's own origin. */
  readonly outline: string
  /** The outline at each height, from the lowest, of a part that is not the same all the way up. */
  readonly levels?: readonly { readonly from: number; readonly to: number; readonly outline: string }[]
  readonly files: Readonly<Record<FileKind, { readonly bytes: number; readonly sha256: string }>>
}

export interface Pack {
  readonly from: string
  readonly commit: string
  readonly licence: string
  readonly parts: Readonly<Record<string, BuiltPart>>
}

export const PACK_FOLDER = new URL('../assets/parts/', import.meta.url)

export const readPack = (): Pack => JSON.parse(readFileSync(new URL('parts.json', PACK_FOLDER), 'utf8')) as Pack

export function partOf(pack: Pack, slug: string): BuiltPart {
  const part = pack.parts[slug]
  if (part === undefined) throw new Error(`the pack has no ${slug}`)
  return part
}

export function numberOf(part: BuiltPart, id: string): number {
  const found = part.numbers.find((number) => number.id === id)
  if (found === undefined) throw new Error(`the part has no ${id}`)
  return found.value
}

/** Parts that work together must be cut for the same numbers. */
export function agreed(parts: readonly BuiltPart[], ids: readonly string[]): void {
  for (const id of ids) {
    const values = parts.flatMap(({ numbers }) => numbers.filter((number) => number.id === id).map(({ value }) => value))
    if (values.length < 2 || new Set(values).size !== 1) throw new Error(`the parts do not agree on ${id}`)
  }
}

/**
 * What a number says on the page. One that only picks from a list is worth its name there: with "1 baton, 2 dauphine" a 2
 * is "dauphine". One that turns something on, and is off, says nothing.
 */
export function sayingOf({ value, unit, what }: PartNumber, language: Language): string | null {
  if (unit !== null || !/^1 \p{L}/u.test(what[language])) return withUnit(value, unit)
  return what[language].split(/[,;] /).find((one) => one.startsWith(`${value} `))?.slice(`${value} `.length) ?? null
}

export const withUnit = (value: number, unit: string | null): string =>
  `${decimal(value)}${unit === 'mm' ? ' mm' : unit === 'deg' ? '°' : ''}`
