import { defineConfig, devices } from '@playwright/test'

/** The checks in a browser, on the built site with the headers it will be sent with. */
export default defineConfig({
  testDir: 'browser',
  testMatch: '*.spec.ts',
  workers: 1,
  retries: 0,
  forbidOnly: true,
  // Most take a second or two. A machine that pauses its heavy jobs to cool down must not fail them.
  timeout: 120_000,
  expect: { timeout: 30_000 },
  reporter: [['list']],
  outputDir: 'dist/browser',
  use: { baseURL: 'http://127.0.0.1:4186' },
  webServer: { command: 'node build/serve.ts dist/site 4186', url: 'http://127.0.0.1:4186/es/mecanismos/ancora-de-reposo/', reuseExistingServer: false },
  projects: [
    { name: 'desktop', use: { ...devices['Desktop Chrome'], viewport: { width: 1440, height: 900 } } },
    { name: 'phone', use: { ...devices['Pixel 7'] } },
  ],
})
