import { expect, test } from '@playwright/test'
import { LANGUAGES } from '../src/language.ts'
import { DEAD_BEAT_ADDRESS } from '../src/mechanism-page.ts'
import { LANDING_ADDRESS } from '../src/shell.ts'

/** Pictures of the pages for whoever reviews a change. CI keeps them for a week. */
for (const language of LANGUAGES) {
  test(`${language}: the first screen and the whole page`, async ({ page }, { project }) => {
    const picture = (name: string, fullPage = false) => page.screenshot({ path: `dist/looks/${project.name}-${language}-${name}.png`, fullPage })
    await page.goto(DEAD_BEAT_ADDRESS[language])
    await expect(page.locator('.stage')).toHaveAttribute('data-view', 'solid')
    await page.evaluate(() => document.fonts.ready)
    await page.waitForTimeout(500)
    await picture('first')
    await picture('whole', true)
    await page.locator('.views label').last().click()
    await page.waitForTimeout(1500)
    await page.locator('.stage').screenshot({ path: `dist/looks/${project.name}-${language}-apart.png` })
  })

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
