import AxeBuilder from '@axe-core/playwright'
import { expect, test, type Page } from '@playwright/test'
import { KINDS, type Mechanism, MECHANISMS } from '@time-piece-studio/catalogue'
import { LANDING_WORDS } from '../src/landing-words.ts'
import { LANGUAGES } from '../src/language.ts'
import { DEAD_BEAT_ADDRESS } from '../src/dead-beat.ts'
import { LANDING_ADDRESS } from '../src/shell.ts'
import { SWISS_LEVER_ADDRESS } from '../src/swiss-lever.ts'

const ES = LANDING_ADDRESS.es
const words = LANDING_WORDS.es
const RULES = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice']
const live = (page: Page) => expect(page.locator('.open')).toHaveClass(/live/)
const slider = (page: Page) => page.getByRole('slider', { name: words.turn })
const count = (page: Page) => slider(page).evaluate((range) => Number((range as HTMLInputElement).value))

for (const language of LANGUAGES) {
  for (const box of ['', '#hand-wound-watch']) {
    test(`${language}${box}: it is accessible, asks nothing of another host, and its console is clean`, async ({ page, baseURL }) => {
      const said: string[] = []
      const asked: string[] = []
      page.on('console', (message) => { if (['error', 'warning'].includes(message.type())) said.push(message.text()) })
      page.on('pageerror', (error) => said.push(String(error)))
      page.on('request', (request) => asked.push(request.url()))
      await page.goto(LANDING_ADDRESS[language] + box)
      await live(page)
      const { violations, passes } = await new AxeBuilder({ page }).withTags(RULES).analyze()
      expect(violations.map(({ id, nodes }) => `${id}: ${nodes.map(({ html }) => html).join(' ')}`)).toEqual([])
      expect(passes.length).toBeGreaterThan(15)
      expect(said).toEqual([])
      expect(asked.length).toBeGreaterThan(3)
      expect(asked.filter((url) => !url.startsWith(baseURL ?? ''))).toEqual([])
      expect(await page.context().cookies()).toEqual([])
    })
  }
}

test('the title, the mechanism and what turns it are on the first screen', async ({ page }) => {
  await page.goto(ES)
  await live(page)
  const { height } = page.viewportSize() ?? { height: 0 }
  for (const it of [page.locator('h1'), page.locator('.open .view'), slider(page)]) {
    const box = await it.boundingBox()
    expect((box?.y ?? 1e9) + (box?.height ?? 0)).toBeLessThanOrEqual(height)
  }
})

test('the open box stands on the first board, and every box stands on one', async ({ page }) => {
  await page.goto(ES)
  await page.evaluate(() => document.fonts.ready)
  const feet = await page.locator('.carton, .slot').evaluateAll((all) => all.map((box) => Math.round(box.getBoundingClientRect().bottom)))
  const rows = [...new Set(feet)]
  expect(rows.length).toBeLessThan(feet.length / 1.5)
  const open = await page.locator('.open').evaluate((box) => Math.round(box.getBoundingClientRect().bottom))
  if ((page.viewportSize()?.width ?? 0) > 1240) expect(Math.abs(open - (rows[0] ?? 0))).toBeLessThanOrEqual(1)
  else expect(open).toBeLessThan(rows[0] ?? 0)
})

test('no two boxes of a row overlap, and none leaves the shelf', async ({ page }) => {
  await page.goto(ES)
  await page.evaluate(() => document.fonts.ready)
  for (const width of [320, 390, 737, 961, 1241, 1366, 1440]) {
    await page.setViewportSize({ width, height: 800 })
    const over = await page.locator('.carton, .slot').evaluateAll((all) => {
      const at = all.map((box) => [box, ...box.children].map((it) => it.getBoundingClientRect())).map((boxes) => ({
        left: Math.min(...boxes.map(({ left }) => left)), right: Math.max(...boxes.map(({ right }) => right)), foot: Math.round(boxes[0]?.bottom ?? 0),
      }))
      return at.filter(({ left, right, foot }, i) => left < 0 || right > innerWidth || (at[i + 1]?.foot === foot && right > (at[i + 1]?.left ?? 0))).length
    })
    expect(over, `at ${width}`).toBe(0)
  }
})

test('it turns by dragging and by the keyboard, and stands still until then', async ({ page }) => {
  await page.goto(ES)
  await live(page)
  const wheel = page.locator('.open .wheel')
  const still = await wheel.getAttribute('transform')
  await page.waitForTimeout(500)
  expect(await wheel.getAttribute('transform')).toBe(still)
  const box = await page.locator('.open .view').boundingBox()
  if (box === null) throw new Error('no view')
  const [x, y] = [box.x + box.width / 2, box.y + box.height / 2]
  const start = await count(page)
  await page.mouse.move(x, y)
  await page.mouse.down()
  await page.mouse.move(x + 105, y, { steps: 5 })
  await page.mouse.up()
  expect(((await count(page)) - start + 1) % 1).toBeCloseTo(0.25, 1)
  await slider(page).focus()
  const held = await count(page)
  await page.keyboard.press('ArrowRight')
  expect(await count(page)).toBeGreaterThan(held)
  await expect(slider(page)).toHaveAttribute('aria-valuetext', /\S/)
  await page.keyboard.press('End')
  expect(await wheel.getAttribute('transform')).not.toBe(still)
})

test('the button and the two parts lead to the page of the first mechanism', async ({ page }) => {
  await page.goto(ES)
  await page.locator('.open').getByRole('link', { name: words.openShort }).click()
  await expect(page).toHaveURL(new RegExp(`${DEAD_BEAT_ADDRESS.es}$`))
  await page.getByRole('link', { name: /^Time Piece Studio\s+\(inicio\)$/ }).click()
  await expect(page).toHaveURL(new RegExp(`${ES}$`))
  await page.locator('.use').getByRole('link', { name: '1 Rueda de escape' }).click()
  await expect(page).toHaveURL(new RegExp(`${DEAD_BEAT_ADDRESS.es}#escape-wheel$`))
})

test('every word inside a drawing is large enough to read', async ({ page }) => {
  await page.goto(ES)
  const small = await page.locator('svg text').evaluateAll((all) => all
    .map((text) => ({ text: text.textContent?.trim(), px: Number.parseFloat(getComputedStyle(text).fontSize) * ((text as SVGTextElement).getScreenCTM()?.a ?? 0) }))
    .filter(({ px }) => px < 12))
  expect(small).toEqual([])
})

test('at every width nothing is wider than the screen, no box loses a word, and controls fit a finger', async ({ page }) => {
  for (const language of LANGUAGES) {
    await page.goto(`${LANDING_ADDRESS[language]}#hand-wound-watch`)
    await live(page)
    await page.evaluate(() => document.fonts.ready)
    for (const width of [320, 390, 737, 768, 961, 1100, 1241, 1366, 1425, 1440, 1920]) {
      await page.setViewportSize({ width, height: 800 })
      expect(await page.evaluate(() => document.documentElement.scrollWidth), `${language} at ${width}`).toBeLessThanOrEqual(width)
      const lost = await page.locator('.lid, .base, .slot > *, .open .take, .open li, .open h2, .inside li').evaluateAll((all) => all.filter((it) => it.scrollWidth > it.clientWidth + 1).map((it) => it.textContent))
      expect(lost, `${language} at ${width}`).toEqual([])
    }
  }
  await page.setViewportSize({ width: 360, height: 740 })
  for (const control of await page.locator('.carton, .slot, .close:visible, .take, .how, .open input, .groups a, .open .made a').all()) {
    const box = await control.boundingBox()
    expect(Math.min(box?.width ?? 0, box?.height ?? 0), await control.evaluate((it) => it.outerHTML.slice(0, 90))).toBeGreaterThanOrEqual(43.9)
  }
})

test('the keyboard goes through the open box and the shelf in the order they are seen, with a white ring', async ({ page }, { project }) => {
  await page.goto(ES)
  await live(page)
  await page.getByRole('link', { name: 'English' }).focus()
  const seen: string[] = []
  for (let i = 0; i < 4; i++) {
    await page.keyboard.press('Tab')
    seen.push(await page.evaluate(() => {
      const at = document.activeElement as HTMLElement
      const { outlineColor, outlineStyle, outlineWidth } = getComputedStyle(at)
      return `${at.matches('input') ? 'slider' : at.className} ${outlineWidth} ${outlineStyle} ${outlineColor}`
    }))
  }
  expect(seen).toEqual((project.name === 'phone' ? ['slider', 'take', 'how', 'carton'] : ['slider', 'take', 'carton', 'carton']).map((name) => `${name} 3px solid rgb(255, 255, 255)`))
})

test('a box with a yellow lid leads to a mechanism that can be turned', async ({ page }) => {
  await page.goto(ES)
  await page.getByRole('link', { name: KINDS['hand-wound-watch'].name.es }).click()
  await page.locator('#hand-wound-watch').getByRole('link', { name: MECHANISMS['swiss-lever'].name.es }).click()
  await expect(page).toHaveURL(new RegExp(`${SWISS_LEVER_ADDRESS.es}$`))
})

/** Opening a box needs no script, so it is checked with none. */
for (const javaScriptEnabled of [true, false]) {
  test.describe(javaScriptEnabled ? 'with the script' : 'with no script', () => {
    test.use({ javaScriptEnabled })
    test('a box opens under its own row with its mechanisms, and closes again', async ({ page }) => {
      await page.goto(ES)
      const kind = KINDS['hand-wound-watch']
      const inside = page.locator('#hand-wound-watch')
      await expect(page.locator('.inside:visible')).toHaveCount(0)
      const box = page.getByRole('link', { name: kind.name.es })
      await box.click()
      await expect(inside).toBeVisible()
      await expect(inside.getByRole('listitem')).toHaveCount(kind.mechanisms.length)
      await expect(inside).toContainText(words.contents(kind.mechanisms.filter((id) => (MECHANISMS[id] as Mechanism).page !== undefined).length, kind.mechanisms.length))
      const [row, panel] = [await box.boundingBox(), await inside.boundingBox()]
      expect(panel?.y ?? 0).toBeGreaterThanOrEqual((row?.y ?? 1e9) + (row?.height ?? 0))
      expect((panel?.y ?? 1e9) - (row?.y ?? 0) - (row?.height ?? 0)).toBeLessThan(60)
      await expect(inside).toBeInViewport()
      await expect(box).toBeInViewport()
      await page.getByRole('link', { name: 'Reloj de arena' }).click()
      await expect(inside).toBeHidden()
      await expect(page.locator('#sand-glass')).toContainText(words.noneText)
      await page.locator('#sand-glass').getByRole('link', { name: words.close }).click()
      await expect(page.locator('.inside:visible')).toHaveCount(0)
    })
  })
}

test.describe('with no script', () => {
  test.use({ javaScriptEnabled: false })
  test('the drawing and its button are there, and no dead control', async ({ page }) => {
    await page.goto(ES)
    await expect(page.locator('.open .flat')).toBeVisible()
    await expect(page.locator('.open .take')).toBeVisible()
    await expect(page.locator('.open .hand')).toBeHidden()
  })
})
