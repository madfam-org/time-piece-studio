import { expect, test } from '@playwright/test'
import { LANGUAGES } from '../src/language.ts'
import { MECHANISM_PAGES } from '../src/pages.ts'
import { LANDING_ADDRESS } from '../src/shell.ts'

/** Pictures of the pages for whoever reviews a change. CI keeps them for a week. */
for (const language of LANGUAGES) {
  for (const [id, { address }] of Object.entries(MECHANISM_PAGES)) {
    test(`${language}: ${id}, its first screen, the whole page, and each view`, async ({ page }, { project }) => {
      const named = (name: string): string => `dist/looks/${id}-${project.name}-${language}-${name}.png`
      await page.goto(address[language])
      await expect(page.locator('.stage')).toHaveAttribute('data-view', 'solid')
      await page.evaluate(() => document.fonts.ready)
      await page.waitForTimeout(500)
      await page.screenshot({ path: named('first') })
      await page.screenshot({ path: named('whole'), fullPage: true })
      // Each view at a moment of its own, so that the pictures show the parts at work as well.
      const next = page.locator('.step').last()
      for (const view of await page.locator('.views label').all()) {
        await view.click()
        await next.click()
        await page.waitForTimeout(1500)
        const angle = await view.locator('input').getAttribute('value')
        await page.locator('.stage').screenshot({ path: named(angle ?? '') })
      }
    })
  }

  test(`${language}: the landing, its first screen, the whole of it, and a box that is open`, async ({ page }, { project }) => {
    const picture = (name: string, fullPage = false) => page.screenshot({ path: `dist/looks/landing-${project.name}-${language}-${name}.png`, fullPage })
    await page.goto(LANDING_ADDRESS[language])
    await expect(page.locator('.open')).toHaveClass(/live/)
    await page.evaluate(() => document.fonts.ready)
    await picture('first')
    await picture('whole', true)
    await page.locator('#box-hand-wound-watch').click()
    await page.waitForTimeout(1200)
    await picture('box')
    if (project.name !== 'desktop') return
    for (const width of [1024, 1366]) {
      await page.setViewportSize({ width, height: 768 })
      await page.goto(LANDING_ADDRESS[language])
      await page.evaluate(() => document.fonts.ready)
      await picture(`first-${width}`)
    }
  })
}
