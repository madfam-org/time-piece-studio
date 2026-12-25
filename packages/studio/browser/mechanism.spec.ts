import AxeBuilder from '@axe-core/playwright'
import { expect, test, type Page } from '@playwright/test'
import { deadBeatPage } from '../src/dead-beat.ts'
import { goingTrainPage } from '../src/going-train.ts'
import { LANGUAGES } from '../src/language.ts'
import type { MechanismPage } from '../src/mechanism-page.ts'
import { readPack } from '../src/parts.ts'
import { swissLeverPage } from '../src/swiss-lever.ts'

const pack = readPack()
const MECHANISMS = [deadBeatPage(pack), swissLeverPage(pack), goingTrainPage(pack)] as unknown as readonly MechanismPage[]
const RULES = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice']
const moment = (page: Page) => page.locator('.moment b')
const count = (page: Page) => page.locator('.turn input').evaluate((range) => Number((range as HTMLInputElement).value))
const solid = (page: Page) => expect(page.locator('.stage')).toHaveAttribute('data-view', 'solid')

for (const { id, address, slugs, kit: { model, built }, views, words: wordsIn, pixelsPerPeriod = 420 } of MECHANISMS) test.describe(id, () => {
  const ES = address.es
  const words = wordsIn('es')
  /** The moments after the one the page opens at, up to that one again. */
  const round = [...model.spans.slice(1), ...model.spans.slice(0, 1)].map(({ stage }) => [stage, model.acts[stage] ?? []] as const)
  const nameOf = (stage = ''): string => words.stages[stage]?.name ?? ''

  for (const language of LANGUAGES) {
    test(`${language}: it is accessible, asks nothing of another host, and its console is clean`, async ({ page, baseURL }) => {
      const said: string[] = []
      const asked: string[] = []
      page.on('console', (message) => { if (['error', 'warning'].includes(message.type()) && !/GPU stall|GL Driver Message/.test(message.text())) said.push(message.text()) })
      page.on('pageerror', (error) => said.push(String(error)))
      page.on('request', (request) => asked.push(request.url()))
      await page.goto(address[language])
      await solid(page)
      const { violations, passes } = await new AxeBuilder({ page }).withTags(RULES).analyze()
      expect(violations.map(({ id, nodes }) => `${id}: ${nodes.map(({ html }) => html).join(' ')}`)).toEqual([])
      expect(passes.length).toBeGreaterThan(15)
      expect(said).toEqual([])
      expect(asked.length).toBeGreaterThan(5)
      expect(asked.filter((url) => !url.startsWith(baseURL ?? ''))).toEqual([])
      expect(await page.context().cookies()).toEqual([])
    })
  }

  test('the frame leads to each part by its number and its name', async ({ page }) => {
    await page.goto(ES)
    for (const [i, slug] of slugs.entries()) {
      await expect(page.getByRole('link', { name: `${i + 1} ${built[i]?.name.es}`, exact: true })).toHaveAttribute('href', `#${slug}`)
    }
    await page.getByRole('link', { name: `1 ${built[0]?.name.es}`, exact: true }).click()
    await expect(page).toHaveURL(new RegExp(`#${slugs[0]}$`))
  })

  test('the keyboard reaches every control of the stage, and its ring can be seen', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    await page.getByRole('link', { name: 'English' }).focus()
    const rings: string[] = []
    for (let i = 0; i < 6; i++) {
      await page.keyboard.press('Tab')
      rings.push(await page.evaluate(() => {
        const at = document.activeElement
        const drawn = at?.matches('.views input') ? at.nextElementSibling : at
        if (!at || !drawn || !at.closest('.stage')) return `outside: ${at?.outerHTML.slice(0, 60)}`
        const { outlineColor, outlineStyle, outlineWidth } = getComputedStyle(drawn)
        return `${outlineWidth} ${outlineStyle} ${outlineColor}`
      }))
    }
    expect(rings).toEqual(Array.from({ length: 6 }, () => '3px solid rgb(255, 255, 255)'))
  })

  test('every word inside a drawing is large enough to read', async ({ page }) => {
    await page.goto(ES)
    // A page can carry one frame for a wide screen and one for a narrow one, and shows only one of them.
    const small = await page.locator('svg text').evaluateAll((all) => all
      .filter((text) => text.checkVisibility())
      .map((text) => ({ text: text.textContent?.trim(), px: Number.parseFloat(getComputedStyle(text).fontSize) * ((text as SVGTextElement).getScreenCTM()?.a ?? 0) }))
      .filter(({ px }) => px < 12))
    expect(small).toEqual([])
  })

  test('nothing is wider than the screen, and every control is big enough for a finger', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    for (const width of [320, 390, 768, 1024, 1440]) {
      await page.setViewportSize({ width, height: 800 })
      expect(await page.evaluate(() => document.documentElement.scrollWidth), `at ${width}`).toBeLessThanOrEqual(width)
    }
    await page.setViewportSize({ width: 360, height: 740 })
    for (const control of await page.locator('button:visible, .take, .views label, .turn input, .files a').all()) {
      const box = await control.boundingBox()
      expect(Math.min(box?.width ?? 0, box?.height ?? 0), await control.evaluate((it) => it.outerHTML.slice(0, 90))).toBeGreaterThanOrEqual(43.9)
    }
  })

  test('the mechanism and what turns it are on the first screen', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    const view = await page.locator('.turn').boundingBox()
    const { height } = page.viewportSize() ?? { height: 0 }
    expect((view?.y ?? 1e9) + (view?.height ?? 0)).toBeLessThanOrEqual(height)
  })

  test('it stands still until it is turned; the steps name each moment and light what acts', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    await expect(moment(page)).toHaveText(nameOf(model.spans[0]?.stage))
    const before = await count(page)
    await page.waitForTimeout(600)
    expect(await count(page)).toBe(before)
    const next = page.getByRole('button', { name: words.controls.forward })
    const lit = (place: string) => page.locator(`${place} .acts:visible`).evaluateAll((all) => all.map((one) => one.getAttribute('data-part') ?? '').sort())
    for (const [stage, parts] of round) {
      await next.click()
      await expect(moment(page)).toHaveText(nameOf(stage))
      for (const place of ['.frame', '.callouts']) await expect.poll(() => lit(place), `${stage}, ${place}`).toEqual([...parts].sort())
    }
    await page.getByRole('button', { name: words.controls.back }).click()
    await expect(moment(page)).toHaveText(nameOf(model.spans.at(-1)?.stage))
  })

  test('the controls stay where they are while the words change', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    const place = async () => (await page.locator('.turn').boundingBox())?.y
    const first = await place()
    for (const [stage] of round) {
      await page.getByRole('button', { name: words.controls.forward }).click()
      await expect(moment(page)).toHaveText(nameOf(stage))
      expect(await place(), nameOf(stage)).toBe(first)
    }
  })

  test('it turns by dragging, by the keyboard, and by itself until it is stopped', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    const box = await page.locator('.view').boundingBox()
    if (box === null) throw new Error('no view')
    const [x, y] = [box.x + box.width / 2, box.y + box.height / 2]
    const start = await count(page)
    await page.mouse.move(x, y)
    await page.mouse.down()
    await page.mouse.move(x + 105, y, { steps: 5 })
    await page.mouse.up()
    // It follows the hand: so many pixels are one period, and it may stop short of them by a step of the slider.
    expect(Math.abs((((await count(page)) - start + 1) % 1) - 105 / pixelsPerPeriod)).toBeLessThan(21 / pixelsPerPeriod)

    const range = page.getByRole('slider', { name: words.controls.turn })
    await range.focus()
    const held = await count(page)
    await page.keyboard.press('ArrowRight')
    expect(await count(page)).toBeGreaterThan(held)
    await expect(range).toHaveAttribute('aria-valuetext', /\S/)

    const run = page.locator('.run')
    await run.click()
    await expect(run).toHaveText(words.controls.stop)
    const going = await count(page)
    await expect.poll(() => count(page)).not.toBe(going)
    await run.click()
    await expect(run).toHaveText(words.controls.run)
    const stopped = await count(page)
    await page.waitForTimeout(400)
    expect(await count(page)).toBe(stopped)
  })

  test('the picture changes when the mechanism is turned and when the view is changed', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    const canvas = page.locator('.view canvas')
    const first = await canvas.screenshot()
    await page.getByRole('button', { name: words.controls.forward }).click()
    await page.waitForTimeout(300)
    const turned = await canvas.screenshot()
    expect(turned.equals(first)).toBe(false)
    await page.getByText(words.controls.apart ?? '', { exact: true }).click()
    await page.waitForTimeout(1500)
    expect((await canvas.screenshot()).equals(turned)).toBe(false)
    // Apart, nothing touches: the page must not go on saying that a tooth rests or pushes.
    await expect(moment(page)).toHaveText(words.loose.name)
    await expect(page.locator('.kit .acts')).toHaveCount(0)
  })

  test('where 3D cannot start, the drawing stays and still turns', async ({ page }) => {
    await page.addInitScript(() => { HTMLCanvasElement.prototype.getContext = () => null })
    await page.goto(ES)
    await expect(page.locator('.stage')).toHaveAttribute('data-view', 'flat')
    const wheel = page.locator(`.flat .${model.parts[0]?.id}`).first()
    const before = await wheel.getAttribute('transform')
    await page.getByRole('button', { name: words.controls.forward }).click()
    await page.getByRole('button', { name: words.controls.forward }).click()
    expect(await wheel.getAttribute('transform')).not.toBe(before)
    await expect(page.locator('.views')).toBeHidden()
  })

  test('the files come down as they are', async ({ page }) => {
    await page.goto(ES)
    for (const kind of ['STEP', '3MF', 'STL']) {
      const [file] = await Promise.all([page.waitForEvent('download'), page.locator(`#${slugs[0]} .files a`, { hasText: kind }).click()])
      expect(file.suggestedFilename()).toBe(`${slugs[0]}.${kind.toLowerCase()}`)
      expect(await file.failure()).toBeNull()
    }
  })

  test.describe('with no script', () => {
    test.use({ javaScriptEnabled: false })
    test('the drawing, the moments, the steps and the files are all there, and no dead control', async ({ page }) => {
      await page.goto(ES)
      await expect(page.locator('.flat')).toBeVisible()
      await expect(page.locator('.stages li')).toHaveCount(model.spans.length)
      await expect(page.locator('.files a')).toHaveCount(slugs.length * 3)
      await expect(page.locator('.bench')).toBeHidden()
    })
  })

  test.describe('with less motion asked for', () => {
    test.use({ contextOptions: { reducedMotion: 'reduce' } })
    test('the views change at once', async ({ page }) => {
      await page.goto(ES)
      await solid(page)
      const canvas = page.locator('.view canvas')
      await page.getByText(words.controls[views[1] ?? 'apart'] ?? '', { exact: true }).click()
      await page.waitForTimeout(300)
      const first = await canvas.screenshot()
      await page.waitForTimeout(500)
      expect((await canvas.screenshot()).equals(first)).toBe(true)
    })
  })

  test('the whole mechanism is in the picture, in every view but the one that comes near', async ({ page }) => {
    await page.goto(ES)
    await solid(page)
    // The canvas is clear but for the mechanism, and nothing of it may touch the edge. It is read in the frame that a
    // step has just drawn, because a canvas is empty again after that.
    for (const view of views.filter((one) => one !== 'near')) {
      await page.locator(`.views input[value="${view}"]`).check({ force: true })
      await page.waitForTimeout(1500)
      const edges = await page.locator('.view canvas').evaluate(async (canvas) => {
        const source = canvas as HTMLCanvasElement
        const copy = Object.assign(document.createElement('canvas'), { width: source.width, height: source.height })
        const pen = copy.getContext('2d')
        if (pen === null) throw new Error('no pen')
        return new Promise<{ edge: number; all: number }>((done) => {
          document.querySelector('.step')?.dispatchEvent(new MouseEvent('click'))
          requestAnimationFrame(() => {
            pen.drawImage(source, 0, 0)
            const { data } = pen.getImageData(0, 0, copy.width, copy.height)
            let [edge, all] = [0, 0]
            for (let i = 3; i < data.length; i += 4) {
              if ((data[i] ?? 0) < 40) continue
              all++
              const at = (i - 3) / 4
              const [x, y] = [at % copy.width, Math.floor(at / copy.width)]
              if (x === 0 || y === 0 || x === copy.width - 1 || y === copy.height - 1) edge++
            }
            done({ edge, all })
          })
        })
      })
      expect(edges.all, view).toBeGreaterThan(5000)
      expect(edges.edge, view).toBe(0)
    }
  })
})
