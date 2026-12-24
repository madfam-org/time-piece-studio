import { MECHANISMS, type Mechanism } from '@time-piece-studio/catalogue'
import { deadBeat, type DeadBeatParts } from '@time-piece-studio/motion'
import { DEAD_BEAT_DOUBT, DEAD_BEAT_HISTORY, DEAD_BEAT_WORDS, type MechanismWords } from './dead-beat-words.ts'
import { assembly, closeUp, frame, mechanism, outlines, pushes } from './figures.ts'
import { html, type Html } from './html.ts'
import { decimal, type Language } from './language.ts'
import { type BuiltPart, FILE_KINDS, numberOf, type Pack, partOf } from './parts.ts'
import { type Address, masthead, type PageAssets, shell } from './shell.ts'

export const DEAD_BEAT_ADDRESS: Address = {
  es: '/es/mecanismos/ancora-de-reposo/',
  en: '/en/mechanisms/dead-beat/',
}

const SLUGS = ['escape-wheel', 'escapement-pallets'] as const
type Slug = (typeof SLUGS)[number]

/** Pendulum of one second each way: the regulator's own. */
const SECONDS_EACH_WAY = 1

const kilobytes = (bytes: number): string => `${Math.max(1, Math.round(bytes / 1000))} KB`
const withUnit = (value: number, unit: string | null): string =>
  `${decimal(value)}${unit === 'mm' ? ' mm' : unit === 'deg' ? '°' : ''}`

/** The numbers of the pair, checked to be cut for each other. */
export function partsOfTheLaw(pack: Pack): DeadBeatParts {
  const [wheel, anchor] = [partOf(pack, 'escape-wheel'), partOf(pack, 'escapement-pallets')]
  for (const id of ['teeth', 'outer_dia', 'bore']) {
    if (numberOf(wheel, id) !== numberOf(anchor, id)) throw new Error(`the wheel and the anchor do not agree on ${id}`)
  }
  const of = (id: string): number => numberOf(anchor, id)
  return { teeth: of('teeth'), outer_dia: of('outer_dia'), span: of('span'), impulse: of('impulse'), lock: of('lock'), drop: of('drop') }
}

/** What the page says, with the numbers of the pack. */
export function deadBeatWords(language: Language, pack: Pack): MechanismWords {
  const law = deadBeat(partsOfTheLaw(pack))
  const [wheel, anchor] = [partOf(pack, 'escape-wheel'), partOf(pack, 'escapement-pallets')]
  return DEAD_BEAT_WORDS[language]({
    teeth: decimal(numberOf(wheel, 'teeth')),
    wheelThickness: withUnit(numberOf(wheel, 'thickness'), 'mm'),
    anchorThickness: withUnit(numberOf(anchor, 'thickness'), 'mm'),
    bore: withUnit(numberOf(wheel, 'bore'), 'mm'),
    centreDistance: withUnit(law.centreDistance, 'mm'),
    // Rounded up: a pendulum told to pass this figure must pass the real one.
    leastSwing: withUnit(Math.ceil(law.leastSwing * 10) / 10, 'deg'),
    secondsPerTurn: decimal(numberOf(wheel, 'teeth') * 2 * SECONDS_EACH_WAY),
  })
}

export function deadBeatPage(language: Language, pack: Pack, assets: PageAssets): Html {
  const law = deadBeat(partsOfTheLaw(pack))
  const [wheel, anchor] = [partOf(pack, 'escape-wheel'), partOf(pack, 'escapement-pallets')]
  const words = deadBeatWords(language, pack)
  const address = DEAD_BEAT_ADDRESS
  const parts: readonly (readonly [Slug, BuiltPart])[] = [['escape-wheel', wheel], ['escapement-pallets', anchor]]
  const anchorOf = (slug: Slug): string => `#${slug}`
  const c = words.controls
  const mechanisms = Object.values<Mechanism>(MECHANISMS)
  const covered = mechanisms.filter(({ page }) => page !== undefined).length

  const part = ([slug, built]: readonly [Slug, BuiltPart], i: number): Html => html`<article class="part" id="${slug}">
<div class="mould" data-shape="${slug}"><svg viewBox="${viewBoxOf(built)}" aria-hidden="true"><use href="#o-${slug === 'escape-wheel' ? 'wheel' : 'anchor'}"/></svg><span class="number">${i + 1}</span></div>
<div class="about"><h3>${built.name[language]}</h3><p>${words.jobs[slug]}</p>
<h4>${words.filesHeading}</h4><ul class="files">${FILE_KINDS.map((kind) => html`<li><a href="/parts/${slug}/${slug}.${kind}" download><b>${kind.toUpperCase()}</b> <span>${words.files[kind]}, ${kilobytes(built.files[kind].bytes)}</span></a></li>`)}</ul>
<p class="change">${words.change}</p></div>
<div class="numbers"><h4>${words.numbersHeading}</h4><dl>${built.numbers.map(({ label, value, unit }) => html`<div><dt>${label[language]}</dt><dd>${withUnit(value, unit)}</dd></div>`)}</dl></div>
</article>`

  return shell({ language, address, assets, pack, title: `${words.title} | Time Piece Studio`, description: words.description }, html`${outlines({ wheel, anchor })}
<main>
<section class="kit">
${masthead({ language, address })}
<div class="title"><h1>${words.title}</h1><p>${words.lead}</p></div>
<div class="stage" data-numbers="${JSON.stringify(partsOfTheLaw(pack))}" data-seconds="${2 * SECONDS_EACH_WAY}">
<div class="scene"><div class="view">${mechanism(law, law.at(0), words.still)}</div>
<ul class="callouts" aria-hidden="true">${([['anchor', 2, anchor], ['wheel', 1, wheel]] as const).map(([id, number, built]) => html`<li data-part="${id}"><b>${number}</b>${built.name[language]}</li>`)}<li class="touch">${words.contact}</li><li class="hint">${c.hint}</li></ul></div>
<div class="bench" hidden>
<div class="turn"><button type="button" class="step" data-step="-1" aria-label="${c.back}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
<div class="track"><svg viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true">${pushes(law)}</svg><input type="range" min="0" max="1" step="0.005" value="0" aria-label="${c.turn}"></div>
<button type="button" class="step" data-step="1" aria-label="${c.forward}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>
<div class="moment"><b></b><button type="button" class="run" data-run="${c.run}" data-stop="${c.stop}">${c.run}</button><p data-loose="${words.loose.name}" data-loose-text="${words.loose.text}"></p></div>
<fieldset class="views" hidden><legend>${c.view}</legend>${(['angle', 'front', 'apart'] as const).map((view) => html`<label><input type="radio" name="view" value="${view}"${view === 'angle' ? html` checked` : null}><span>${c[view]}</span></label>`)}</fieldset>
</div>
<a class="take" href="#parts">${words.take}</a>
</div>
<div class="sprue">${frame({ wheel, anchor }, [{ name: wheel.name[language], href: anchorOf('escape-wheel') }, { name: anchor.name[language], href: anchorOf('escapement-pallets') }], words.frame)}</div>
</section>

<section class="sheet" aria-labelledby="beat"><h2 id="beat">${words.beatHeading}</h2><p class="intro">${words.beatIntro}</p>
<ol class="stages">${law.spans.map(({ stage, from, to }) => html`<li data-stage="${stage}">${closeUp(law, law.at((from + to) / 2), words.stages[stage].name, stage === 'entry-rest' ? words.pallets.entry : stage === 'exit-rest' ? words.pallets.exit : null)}<h3>${words.stages[stage].name}</h3><p>${words.stages[stage].text}</p></li>`)}</ol></section>

<section class="sheet build" aria-labelledby="build"><div><h2 id="build">${words.buildHeading}</h2>
<ol class="steps">${words.buildSteps.map(({ name, text }) => html`<li><b>${name}</b> ${text}</li>`)}</ol><p class="missing">${words.buildMissing}</p></div>
${assembly(law, [wheel.name[language], anchor.name[language]], words.drawing)}</section>

<section class="sheet" id="parts" aria-labelledby="parts-heading"><h2 id="parts-heading">${words.partsHeading}</h2><p class="unbuilt">${words.unbuilt}</p>
${parts.map(part)}</section>

<section class="sheet history" aria-labelledby="history"><h2 id="history">${words.historyHeading}</h2>
${DEAD_BEAT_HISTORY.map((line) => html`<p>${line[language]} <a href="${line.source}" lang="en">${line.name}</a></p>`)}<p>${DEAD_BEAT_DOUBT[language]}</p></section>

<section class="box" aria-labelledby="next"><h2 id="next">${words.nextHeading}</h2><p class="intro">${words.nextIntro(covered, mechanisms.length)}</p>
<ul>${mechanisms.filter(({ slice, page }) => slice === 1 && page === undefined).map(({ name }) => html`<li>${name[language]}</li>`)}</ul></section>
</main>`)
}

function viewBoxOf({ outline }: BuiltPart): string {
  const at = [...outline.matchAll(/[ML](-?[\d.]+) (-?[\d.]+)/g)]
  const [xs, ys] = [at.map(([, x]) => Number(x)), at.map(([, , y]) => Number(y))]
  const [left, top] = [Math.min(...xs), Math.min(...ys)]
  return `${left - 4} ${top - 4} ${Math.max(...xs) - left + 8} ${Math.max(...ys) - top + 8}`
}
