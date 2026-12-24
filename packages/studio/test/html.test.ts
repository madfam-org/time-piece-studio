import assert from 'node:assert/strict'
import { test } from 'node:test'
import { html } from '../src/html.ts'

test('text is escaped, markup is not, and null writes nothing', () => {
  const name = `<b title="a">Tom & 'Jerry'</b>`
  assert.equal(html`<p title="${name}">${html`<i>${1}</i>`}${null}${['a', html`<br>`]}</p>`.markup,
    '<p title="&lt;b title=&quot;a&quot;&gt;Tom &amp; &#39;Jerry&#39;&lt;/b&gt;"><i>1</i>a<br></p>')
})
