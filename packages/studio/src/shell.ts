import { html, type Html } from './html.ts'
import type { Language } from './language.ts'
import type { Pack } from './parts.ts'

/** The files that every page loads, by the addresses they were built with. */
export interface PageAssets {
  readonly style: string
  readonly script: string
  readonly font: string
}

/** Where a page is, in each language. */
export type Address = Readonly<Record<Language, string>>

export const LANDING_ADDRESS: Address = { es: '/es/', en: '/en/' }

const OTHER = { es: { language: 'en', name: 'English' }, en: { language: 'es', name: 'Español' } } as const
const HOME = { es: 'inicio', en: 'home' } as const
const LICENCE = {
  es: 'Las piezas llevan la licencia CERN-OHL-W-2.0: puedes hacerlas, cambiarlas y compartirlas.',
  en: 'The parts carry the CERN-OHL-W-2.0 licence: you can make them, change them and share them.',
} as const
const SOURCE = { es: 'Las piezas, en los comunes', en: 'The parts, in the commons' } as const

export interface Page {
  readonly language: Language
  readonly address: Address
  readonly title: string
  readonly description: string
  readonly assets: PageAssets
  readonly pack: Pack
}

/** The studio's name, which leads home from every page but the first, and the same page in the other language. */
export function masthead({ language, address }: Pick<Page, 'language' | 'address'>): Html {
  const other = OTHER[language]
  const name = html`<span lang="en">Time Piece Studio</span>`
  return html`<header>${address === LANDING_ADDRESS ? html`<span class="studio">${name}</span>` : html`<a class="studio" href="${LANDING_ADDRESS[language]}">${name}<span class="said"> (${HOME[language]})</span></a>`}<a href="${address[other.language]}" hreflang="${other.language}" lang="${other.language}">${other.name}</a></header>`
}

/** A whole page round its main part. */
export function shell({ language, address, title, description, assets, pack }: Page, main: Html): Html {
  const other = OTHER[language].language
  return html`<!doctype html>
<html lang="${language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#1f5ae0">
<title>${title}</title>
<meta name="description" content="${description}">
<link rel="alternate" hreflang="${other}" href="${address[other]}">
<link rel="preload" href="${assets.font}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="${assets.style}">
<script type="module" src="${assets.script}"></script>
</head>
<body>
${main}
<footer><p>${LICENCE[language]}</p><p><a href="${pack.from}/tree/${pack.commit}">${SOURCE[language]}</a></p></footer>
</body>
</html>
`
}
