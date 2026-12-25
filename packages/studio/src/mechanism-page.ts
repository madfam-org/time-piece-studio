import { MECHANISMS, type Mechanism } from '@time-piece-studio/catalogue'
import {
  assembly, type Callout, closeUp, frame, type FrameLayout, type Kit, levelOf, mechanism, outlines, partsOf, pushes, type Sheet, viewBoxOf,
} from './figures.ts'
import { html, type Html } from './html.ts'
import type { Language } from './language.ts'
import type { Angle, HistoryLine, MechanismWords } from './mechanism-words.ts'
import { middleOf, type ModelId, type PartId, type Placed } from './models.ts'
import { type BuiltPart, FILE_KINDS, numberOf, type Pack, withUnit } from './parts.ts'
import { type Address, masthead, type PageAssets, shell } from './shell.ts'

/** What one mechanism gives to the page that every mechanism has. */
export interface MechanismPage<Stage extends string = string, Part extends PartId = PartId> {
  readonly id: ModelId
  readonly address: Address
  /** Its parts in the pack, in the order of the model's parts. */
  readonly slugs: readonly string[]
  /** The numbers of its law, which the script in the browser moves it by. */
  readonly numbers: object
  readonly kit: Kit<Stage>
  readonly words: (language: Language) => MechanismWords<Stage, Part>
  /** How long one whole period takes when it runs by itself. */
  readonly secondsPerPeriod: number
  readonly views: readonly Angle[]
  /** The box round the whole mechanism, as an SVG view box. */
  readonly whole: string
  readonly frame: (kit: Kit<Stage>) => FrameLayout
  /** What is named in a moment's close-up, where it is first seen. */
  readonly callouts: (words: MechanismWords<Stage, Part>) => Partial<Record<Stage, Callout>>
  readonly sheet: (kit: Kit<Stage>, names: readonly string[], words: MechanismWords<Stage, Part>) => Sheet
  readonly history: readonly HistoryLine[]
  readonly doubt: Readonly<Record<Language, string>>
}

const kilobytes = (bytes: number): string => `${Math.max(1, Math.round(bytes / 1000))} KB`

/** The height above which each part is drawn clear, for the parts that reach over the others. */
export function clearAbove(kit: Kit): Partial<Record<PartId, number>> {
  const thickness = numberOf(partsOf(kit)[0]?.[1] as BuiltPart, 'thickness')
  return Object.fromEntries(partsOf(kit).flatMap(([{ id }, { levels = [] }]) => levels.filter((level) => levelOf(level, thickness) === 'over').slice(0, 1).map(({ from }) => [id, from])))
}

export function mechanismPage<Stage extends string, Part extends PartId>(page: MechanismPage<Stage, Part>, language: Language, pack: Pack, assets: PageAssets): Html {
  const { address, kit } = page
  const { model } = kit
  const words = page.words(language)
  const callouts = page.callouts(words)
  const parts = partsOf(kit)
  const names = parts.map(([, built]) => built.name[language])
  const c = words.controls
  const mechanisms = Object.values<Mechanism>(MECHANISMS)
  const covered = mechanisms.filter((one) => one.page !== undefined).length

  const part = ([{ id }, built]: readonly [Placed, BuiltPart], i: number): Html => {
    const slug = page.slugs[i] ?? ''
    return html`<article class="part" id="${slug}">
<div class="mould" data-shape="${id}"><svg viewBox="${viewBoxOf(built)}" aria-hidden="true"><use href="#o-${id}"/></svg><span class="number">${i + 1}</span></div>
<div class="about"><h3>${built.name[language]}</h3><p>${words.jobs[id as Part]}</p>
<h4>${words.filesHeading}</h4><ul class="files">${FILE_KINDS.map((kind) => html`<li><a href="/parts/${slug}/${slug}.${kind}" download><b>${kind.toUpperCase()}</b> <span>${words.files[kind]}, ${kilobytes(built.files[kind].bytes)}</span></a></li>`)}</ul>
<p class="change">${words.change}</p></div>
<div class="numbers"><h4>${words.numbersHeading}</h4><dl>${built.numbers.map(({ label, value, unit }) => html`<div><dt>${label[language]}</dt><dd>${withUnit(value, unit)}</dd></div>`)}</dl></div>
</article>`
  }

  return shell({ language, address, assets, pack, title: `${words.title} | Time Piece Studio`, description: words.description }, html`${outlines(kit)}
<main>
<section class="kit">
${masthead({ language, address })}
<div class="title"><h1>${words.title}</h1><p>${words.lead}</p></div>
<div class="stage" data-mechanism="${page.id}" data-numbers="${JSON.stringify(page.numbers)}" data-parts="${JSON.stringify(page.slugs)}" data-clear="${JSON.stringify(clearAbove(kit))}" data-seconds="${page.secondsPerPeriod}">
<div class="scene"><div class="view">${mechanism(kit, model.at(0), page.whole, words.still)}</div>
<ul class="callouts" aria-hidden="true">${parts.map(([{ id }, built], i) => html`<li data-part="${id}"><b>${i + 1}</b>${built.name[language]}</li>`).reverse()}<li class="touch">${words.contact}</li><li class="hint">${c.hint}</li></ul></div>
<div class="bench" hidden>
<div class="turn"><button type="button" class="step" data-step="-1" aria-label="${c.back}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
<div class="track"><svg viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true">${pushes(model)}</svg><input type="range" min="0" max="1" step="0.005" value="0" aria-label="${c.turn}"></div>
<button type="button" class="step" data-step="1" aria-label="${c.forward}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>
<div class="moment"><b></b><button type="button" class="run" data-run="${c.run}" data-stop="${c.stop}">${c.run}</button><p data-loose="${words.loose.name}" data-loose-text="${words.loose.text}"></p></div>
<fieldset class="views" hidden><legend>${c.view}</legend>${page.views.map((view, i) => html`<label><input type="radio" name="view" value="${view}"${i === 0 ? html` checked` : null}><span>${c[view] ?? ''}</span></label>`)}</fieldset>
</div>
<a class="take" href="#parts">${words.take}</a>
</div>
<div class="sprue">${frame(page.frame(kit), names.map((name, i) => ({ name, href: `#${page.slugs[i]}` })), words.frame)}</div>
</section>

<section class="sheet" aria-labelledby="beat"><h2 id="beat">${words.beatHeading}</h2><p class="intro">${words.beatIntro}</p>${words.beatNote === undefined ? null : html`<p class="intro">${words.beatNote}</p>`}
<ol class="stages" data-count="${model.spans.length}">${model.spans.map(({ stage }, i) => {
    const moment = model.at(middleOf(model, i))
    // Close to the last place where parts touch: the pallet, or the pin while it turns the lever to unlock the wheel.
    const about = stage.endsWith('unlock') ? moment.contacts.at(-1) : moment.contacts[0]
    return html`<li data-stage="${stage}">${closeUp(kit, moment, words.stages[stage].name, callouts[stage] ?? null, about)}<h3>${words.stages[stage].name}</h3><p>${words.stages[stage].text}</p></li>`
  })}</ol></section>

<section class="sheet build" aria-labelledby="build"><div><h2 id="build">${words.buildHeading}</h2>
<ol class="steps">${words.buildSteps.map(({ name, text }) => html`<li><b>${name}</b> ${text}</li>`)}</ol><p class="missing">${words.buildMissing}</p></div>
${assembly(kit, model.at(middleOf(model, 0)), page.sheet(kit, names, words))}</section>

<section class="sheet" id="parts" aria-labelledby="parts-heading"><h2 id="parts-heading">${words.partsHeading}</h2><p class="unbuilt">${words.unbuilt}</p>
${parts.map(part)}</section>

<section class="sheet history" aria-labelledby="history"><h2 id="history">${words.historyHeading}</h2>
${page.history.map((line) => html`<p>${line[language]} <a href="${line.source}" lang="en">${line.name}</a></p>`)}<p>${page.doubt[language]}</p></section>

<section class="box" aria-labelledby="next"><h2 id="next">${words.nextHeading}</h2><p class="intro">${words.nextIntro(covered, mechanisms.length)}</p>
<ul>${mechanisms.filter((one) => one.slice === 1 && one.page === undefined).map(({ name }) => html`<li>${name[language]}</li>`)}</ul></section>
</main>`)
}
