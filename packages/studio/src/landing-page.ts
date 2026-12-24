import { GROUPS, KINDS, MECHANISMS, type Group, type Kind, type Mechanism, type MechanismId } from '@time-piece-studio/catalogue'
import { deadBeat } from '@time-piece-studio/motion'
import { frame, mechanism, outlines, pushes } from './figures.ts'
import { html, type Html } from './html.ts'
import { LANDING_WORDS } from './landing-words.ts'
import type { Language } from './language.ts'
import { DEAD_BEAT_ADDRESS, deadBeatWords, partsOfTheLaw } from './mechanism-page.ts'
import { partOf, type Pack } from './parts.ts'
import { type Address, LANDING_ADDRESS, masthead, type PageAssets, shell } from './shell.ts'

const MECHANISM_ADDRESS: Readonly<Record<string, Address>> = { 'dead-beat': DEAD_BEAT_ADDRESS }

/** The box that is pulled out and open: the clock whose first mechanism can be turned. */
const OPEN = 'pendulum-clock'
const INSIDE_OPEN = 'dead-beat' satisfies MechanismId

const kinds = Object.entries<Kind>(KINDS)
const mechanismOf = (id: MechanismId): Mechanism => MECHANISMS[id]
const made = (ids: readonly MechanismId[]): number => ids.filter((id) => mechanismOf(id).page !== undefined).length

/** Where a mechanism's page is. A catalogue that names a page the studio does not have stops the build. */
function addressOf({ page, name }: Mechanism, language: Language): string | null {
  if (page === undefined) return null
  const address = MECHANISM_ADDRESS[page]
  if (address === undefined) throw new Error(`${name.en} has no page at ${page}`)
  return address[language]
}

/**
 * How many of a shelf's columns each box takes: more for more letters, and enough to fill every row to its end.
 * The first row can be shorter, where the open box stands on it. The last row keeps what is left over.
 */
export function widths(letters: readonly number[], columns: number, first = columns): number[] {
  const boxes = letters.map((length) => ({ length, width: length <= 14 ? 3 : length <= 24 ? 4 : 5 }))
  let row: typeof boxes = []
  let room = first
  const fill = (): void => {
    const longest = row.toSorted((a, b) => b.length - a.length)
    for (; room > 0; room -= longest.length) for (const box of longest.slice(0, room)) box.width += 1
  }
  for (const box of boxes) {
    if (box.width > room) {
      fill()
      row = []
      room = columns
    }
    row.push(box)
    room -= box.width
  }
  if (room <= row.length) fill()
  return boxes.map(({ width }) => width)
}

/** How much a box has to show, in letters of its name. Five cells, or the words for none, need more than a short name does. */
export const lettersOf = ({ name, mechanisms }: Kind, language: Language): number =>
  Math.max(name[language].length, mechanisms.length === 0 || mechanisms.length > 4 ? 15 : 0)

/** How many cells of an open box stand side by side: all of them up to five, and two even rows above that. */
export const across = (cells: number): number => (cells <= 5 ? cells : Math.ceil(cells / 2))

export function landingPage(language: Language, pack: Pack, assets: PageAssets): Html {
  const words = LANDING_WORDS[language]
  const first = deadBeatWords(language, pack)
  const law = deadBeat(partsOfTheLaw(pack))
  const [wheel, anchor] = [partOf(pack, 'escape-wheel'), partOf(pack, 'escapement-pallets')]
  const firstAddress = DEAD_BEAT_ADDRESS[language]
  const all = Object.values<Mechanism>(MECHANISMS)

  const count = (ids: readonly MechanismId[]): Html => {
    const [number, what] = words.made(made(ids), ids.length)
    return html`${number}<span class="said"> ${what}</span>`
  }
  const cell = (id: MechanismId): Html => {
    const address = addressOf(mechanismOf(id), language)
    const name = mechanismOf(id).name[language]
    return address === null ? html`<li>${name}</li>` : html`<li class="made"><a href="${address}">${name}</a></li>`
  }

  const box = ([id, { name, mechanisms }]: readonly [string, Kind], [desk, table]: readonly [number, number]): Html => id === OPEN
    ? html`<li><a class="slot" data-desk="${desk}" data-table="${table}" href="#${id}"><b>${name[language]}</b> <span>${words.pulled}</span></a></li>`
    : html`<li><a class="carton${made(mechanisms) > 0 ? ' made' : ''}" data-desk="${desk}" data-table="${table}" id="box-${id}" href="#${id}"><b class="lid">${name[language]}</b> <span class="base">${mechanisms.length === 0 ? words.none
      : html`<span>${count(mechanisms)}</span><span class="cells" aria-hidden="true">${mechanisms.map((one) => (mechanismOf(one).page === undefined ? html`<i></i>` : html`<i class="made"></i>`))}</span>`}</span></a>
<div class="inside" id="${id}"><h3>${name[language]}</h3><p>${mechanisms.length === 0 ? words.noneText : words.contents(made(mechanisms), mechanisms.length)}</p><a class="close" href="#box-${id}">${words.close}</a>${mechanisms.length === 0 ? null : html`<ul data-across="${across(mechanisms.length)}">${mechanisms.map(cell)}</ul>`}</div></li>`

  const shelf = (worn: boolean, firstRow: number): Html => {
    const group = kinds.filter(([, kind]) => kind.worn === worn)
    const letters = group.map(([, kind]) => lettersOf(kind, language))
    const [desk, table] = [widths(letters, 24, firstRow), widths(letters, 12)]
    return html`<ul class="boxes" role="list">${group.map((kind, i) => box(kind, [desk[i] ?? 4, table[i] ?? 4]))}</ul>`
  }

  const open = KINDS[OPEN]
  return shell({ language, address: LANDING_ADDRESS, assets, pack, title: `Time Piece Studio | ${words.title}`, description: words.description }, html`${outlines({ wheel, anchor })}
<main>
<section class="wall">
${masthead({ language, address: LANDING_ADDRESS })}
<div class="shelf">
<div class="title"><h1>${words.title}</h1><p>${words.lead}</p></div>
<div class="open" id="${OPEN}" data-numbers="${JSON.stringify(partsOfTheLaw(pack))}" data-moments="${JSON.stringify(Object.fromEntries(law.spans.map(({ stage }) => [stage, first.stages[stage].name])))}">
<div class="view">${mechanism(law, law.at(0), first.still)}</div>
<div class="hand" hidden><p>${words.inside}</p><div class="track"><svg viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true">${pushes(law)}</svg><input type="range" min="0" max="1" step="0.005" value="0" aria-label="${words.turn}"></div></div>
<ul class="rest">${open.mechanisms.filter((id) => id !== INSIDE_OPEN).map(cell)}</ul>
<div class="label"><h2>${open.name[language]}</h2><p>${mechanismOf(INSIDE_OPEN).name[language]}, ${words.made(made(open.mechanisms), open.mechanisms.length).join(' ')}</p></div>
<a class="take" href="${firstAddress}">${words.openShort}</a><a class="how" href="#use">${words.how}</a>
</div>
<h2 class="edge">${words.worn}</h2>
${shelf(true, 14)}
</div>
<div class="shelf"><h2 class="edge">${words.standing}</h2>
${shelf(false, 24)}</div>
</section>

<section class="sheet list" aria-labelledby="list"><h2 id="list">${words.listHeading}</h2><p class="intro">${words.listIntro(all.filter(({ page }) => page !== undefined).length, all.length)}</p>
<p class="legend">${(['made', 'next', 'later'] as const).map((state) => html`<span class="${state}">${words.legend[state]}</span> `)}</p>
<div class="groups">${(Object.keys(GROUPS) as Group[]).map((group) => html`<div><h3>${GROUPS[group][language]}</h3><ul>${all.filter((one) => one.group === group).map((one) => {
    const address = addressOf(one, language)
    return address !== null ? html`<li class="made"><a href="${address}">${one.name[language]}</a></li>`
      : one.slice === 1 ? html`<li class="next">${one.name[language]}<span class="said"> (${words.legend.next})</span></li>` : html`<li>${one.name[language]}</li>`
  })}</ul></div>`)}</div></section>

<section class="use" aria-labelledby="use"><div><h2 id="use">${words.useHeading}</h2>
<ol class="steps">${words.useSteps.map(({ name, text }) => html`<li><b>${name}</b> ${text}</li>`)}</ol><p class="unbuilt">${first.unbuilt}</p></div>
<div class="sprue">${frame({ wheel, anchor }, [{ name: wheel.name[language], href: `${firstAddress}#escape-wheel` }, { name: anchor.name[language], href: `${firstAddress}#escapement-pallets` }], words.frame)}<a class="take" href="${firstAddress}">${words.open}</a></div></section>
</main>`)
}
