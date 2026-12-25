import { MECHANISMS, type Mechanism } from '@time-piece-studio/catalogue'
import {
  assembly, type Callout, closeUp, frame, type FrameLayout, type Kit, levelOf, mechanism, outlines, partsOf, pushes, type Sheet, type SideSheet, sideView, viewBoxOf,
} from './figures.ts'
import { html, type Html } from './html.ts'
import type { Language } from './language.ts'
import type { Angle, HistoryLine, MechanismWords } from './mechanism-words.ts'
import { middleOf, type ModelId, type PartId, type Placed } from './models.ts'
import { type BuiltPart, FILE_KINDS, numberOf, type Pack, sayingOf } from './parts.ts'
import { type Address, masthead, type PageAssets, shell } from './shell.ts'

/** What one mechanism gives to the page that every mechanism has. */
export interface MechanismPage<Stage extends string = string, Part extends PartId = PartId, Words extends MechanismWords<Stage, Part> = MechanismWords<Stage, Part>> {
  readonly id: ModelId
  readonly address: Address
  /** Its parts in the pack, in the order of the model's parts. */
  readonly slugs: readonly string[]
  /** The numbers of its law, which the script in the browser moves it by. */
  readonly numbers: object
  readonly kit: Kit<Stage>
  readonly words: (language: Language) => Words
  /** How long one whole period takes when it runs by itself. */
  readonly secondsPerPeriod: number
  /** How far a drag goes for one whole period, in pixels, and how much of a period the slider moves at a time. A long period needs more of one and less of the other. */
  readonly pixelsPerPeriod?: number
  readonly step?: number
  readonly views: readonly Angle[]
  /** The box round the whole mechanism, as an SVG view box. */
  readonly whole: string
  readonly frame: (kit: Kit<Stage>) => FrameLayout
  /** The frame of many parts again for a phone, in fewer columns. */
  readonly frameTall?: (kit: Kit<Stage>) => FrameLayout
  /** What is named in a moment's close-up, where it is first seen. */
  readonly callouts: (words: Words) => Partial<Record<Stage, Callout>>
  readonly sheet: (kit: Kit<Stage>, names: readonly string[], words: Words) => Sheet
  /** The drawing from the side, for parts that stand one behind another. */
  readonly side?: (kit: Kit<Stage>, words: Words) => SideSheet
  readonly history: readonly HistoryLine[]
  readonly doubt: Readonly<Record<Language, string>>
}

const kilobytes = (bytes: number): string => `${Math.max(1, Math.round(bytes / 1000))} KB`

/** The height where each part is cut, if it has one: what is above it can be drawn clear, because it reaches over other parts. */
export function clearAbove(kit: Kit): Partial<Record<PartId, number>> {
  const { clear } = kit.model
  if (clear !== undefined) {
    // Of a wheel in one piece with its pinion, the wheel: what comes after the lowest level.
    const cut = new Set(Object.values(clear).flatMap((parts) => Object.entries(parts).filter(([, what]) => what === 'top').map(([id]) => id)))
    return Object.fromEntries(partsOf(kit).flatMap(([{ id }, { levels = [] }]) => (cut.has(id) ? levels.slice(1, 2).map(({ from }) => [id, from]) : [])))
  }
  const thickness = numberOf(partsOf(kit)[0]?.[1] as BuiltPart, 'thickness')
  return Object.fromEntries(partsOf(kit).flatMap(([{ id }, { levels = [] }]) => levels.filter((level) => levelOf(level, thickness) === 'over').slice(0, 1).map(({ from }) => [id, from])))
}

export function mechanismPage<Stage extends string, Part extends PartId, Words extends MechanismWords<Stage, Part>>(page: MechanismPage<Stage, Part, Words>, language: Language, pack: Pack, assets: PageAssets): Html {
  const { address, kit } = page
  const { model } = kit
  const words = page.words(language)
  const callouts = page.callouts(words)
  const parts = partsOf(kit)
  const names = parts.map(([, built]) => built.name[language])
  const tagged = names.map((name, i) => ({ name, href: `#${page.slugs[i]}` }))
  const c = words.controls
  const mechanisms = Object.values<Mechanism>(MECHANISMS)
  const covered = mechanisms.filter((one) => one.page !== undefined).length

  const drawing = assembly(kit, model.at(middleOf(model, 0)), page.sheet(kit, names, words))

  // Of two or three parts the last stands highest, and so does its name. Of many, the ones that act are listed in the order of the force.
  const namesBeside = parts.map(([{ id }, built], i) => html`<li data-part="${id}"><b>${i + 1}</b><span>${built.name[language]}</span></li>`)
  const many = parts.length > 3

  const part = ([{ id }, built]: readonly [Placed, BuiltPart], i: number): Html => {
    const slug = page.slugs[i] ?? ''
    return html`<article class="part" id="${slug}">
<div class="mould" data-shape="${id}"><svg${kit.stacked === true ? html` class="stack"` : null} viewBox="${viewBoxOf(built)}" aria-hidden="true"><use class="${id}" href="#o-${id}"/></svg><span class="number">${i + 1}</span></div>
<div class="about"><h3>${built.name[language]}</h3><p>${words.jobs[id as Part]}</p>
<h4>${words.filesHeading}</h4><ul class="files">${FILE_KINDS.map((kind) => html`<li><a href="/parts/${slug}/${slug}.${kind}" download><b>${kind.toUpperCase()}</b> <span>${words.files[kind]}, ${kilobytes(built.files[kind].bytes)}</span></a></li>`)}</ul>
${many ? null : html`<p class="change">${words.change}</p>`}</div>
<div class="numbers"><h4>${words.numbersHeading}</h4><dl>${built.numbers.map((number) => [number.label[language], sayingOf(number, language)] as const).map(([label, saying]) => (saying === null ? null : html`<div><dt>${label}</dt><dd>${saying}</dd></div>`))}</dl></div>
</article>`
  }

  return shell({ language, address, assets, pack, title: `${words.title} | Time Piece Studio`, description: words.description }, html`${outlines(kit)}
<main>
<section class="kit">
${masthead({ language, address })}
<div class="title"><h1>${words.title}</h1><p>${words.lead}</p></div>
<div class="stage" data-mechanism="${page.id}" data-numbers="${JSON.stringify(page.numbers)}" data-parts="${JSON.stringify(page.slugs)}" data-clear="${JSON.stringify(clearAbove(kit))}" data-seconds="${page.secondsPerPeriod}" data-drag="${page.pixelsPerPeriod ?? 420}">
<div class="scene"><div class="view">${mechanism(kit, model.at(0), page.whole, words.still)}</div>
<ul class="callouts${many ? ' many' : ''}" aria-hidden="true">${many ? namesBeside : namesBeside.reverse()}<li class="touch">${words.contact}</li><li class="hint">${c.hint}</li></ul></div>
<div class="bench" hidden>
<div class="turn"><button type="button" class="step" data-step="-1" aria-label="${c.back}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
<div class="track"><svg viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true">${pushes(model)}</svg><input type="range" min="0" max="1" step="${page.step ?? 0.005}" value="0" aria-label="${c.turn}"></div>
<button type="button" class="step" data-step="1" aria-label="${c.forward}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>
<div class="moment"><b></b><button type="button" class="run" data-run="${c.run}" data-stop="${c.stop}">${c.run}</button><p data-loose="${words.loose.name}" data-loose-text="${words.loose.text}"></p></div>
<fieldset class="views" hidden><legend>${c.view}</legend>${page.views.map((view, i) => html`<label><input type="radio" name="view" value="${view}"${i === 0 ? html` checked` : null}><span>${c[view] ?? ''}</span></label>`)}</fieldset>
</div>
<a class="take" href="#parts">${words.take}</a>
</div>
<div class="sprue">${page.frameTall === undefined ? frame(page.frame(kit), tagged, words.frame) : html`${frame(page.frame(kit), tagged, words.frame, 'wide')}${frame(page.frameTall(kit), tagged, words.frame, 'tall')}`}</div>
</section>

<section class="sheet" aria-labelledby="beat"><h2 id="beat">${words.beatHeading}</h2><p class="intro">${words.beatIntro}</p>${words.beatNote === undefined ? null : html`<p class="intro">${words.beatNote}</p>`}
<ol class="stages" data-count="${model.spans.length}">${model.spans.map(({ stage }, i) => {
    const moment = model.at(middleOf(model, i))
    // Close to where parts touch: the pallet, or the pin while it turns the lever to unlock the wheel.
    const about = stage.endsWith('unlock') ? moment.contacts.at(-1) : moment.contacts[0]
    return html`<li data-stage="${stage}">${closeUp(kit, moment, words.stages[stage].name, callouts[stage] ?? null, page.whole, about)}<h3>${words.stages[stage].name}</h3><p>${words.stages[stage].text}</p></li>`
  })}</ol></section>

<section class="sheet build" aria-labelledby="build"><div><h2 id="build">${words.buildHeading}</h2>
<ol class="steps">${words.buildSteps.map(({ name, text }) => html`<li><b>${name}</b> ${text}</li>`)}</ol><p class="missing">${words.buildMissing}</p></div>
${page.side === undefined ? drawing : html`<div class="drawings">${drawing}${sideView(kit, page.side(kit, words))}</div>`}</section>

<section class="sheet" id="parts" aria-labelledby="parts-heading"><h2 id="parts-heading">${words.partsHeading}</h2><p class="unbuilt">${words.unbuilt}</p>${many ? html`<p class="change">${words.change}</p>` : null}
${parts.map(part)}</section>

<section class="sheet history" aria-labelledby="history"><h2 id="history">${words.historyHeading}</h2>
${page.history.map((line) => html`<p>${line[language]} <a href="${line.source}" lang="en">${line.name}</a></p>`)}<p>${page.doubt[language]}</p></section>

<section class="box" aria-labelledby="next"><h2 id="next">${words.nextHeading}</h2><p class="intro">${words.nextIntro(covered, mechanisms.length)}</p>
<ul>${mechanisms.filter((one) => one.slice === 1 && one.page === undefined).map(({ name }) => html`<li>${name[language]}</li>`)}</ul></section>
</main>`)
}
