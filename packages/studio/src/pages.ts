import { DEAD_BEAT_ADDRESS, deadBeatPage } from './dead-beat.ts'
import type { Html } from './html.ts'
import type { Language } from './language.ts'
import { type MechanismPage, mechanismPage } from './mechanism-page.ts'
import type { ModelId, PartId } from './models.ts'
import type { Pack } from './parts.ts'
import type { Address, PageAssets } from './shell.ts'
import { SWISS_LEVER_ADDRESS, swissLeverPage } from './swiss-lever.ts'

interface Made {
  readonly address: Address
  readonly write: (language: Language, pack: Pack, assets: PageAssets) => Html
}

const made = <Stage extends string, Part extends PartId>(address: Address, page: (pack: Pack) => MechanismPage<Stage, Part>): Made => ({
  address,
  write: (language, pack, assets) => mechanismPage(page(pack), language, pack, assets),
})

/** Every mechanism that has a page, by the name the catalogue gives to the page. */
export const MECHANISM_PAGES: Readonly<Record<ModelId, Made>> = {
  'dead-beat': made(DEAD_BEAT_ADDRESS, deadBeatPage),
  'swiss-lever': made(SWISS_LEVER_ADDRESS, swissLeverPage),
}
