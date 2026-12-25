import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { appendFileSync, cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { afterEach, beforeEach, describe, test } from 'node:test';

const repository = join(import.meta.dirname, '..', '..');
const script = join(repository, 'scripts', 'gen-llms-full.mjs');
const FILES = ['AGENTS.md', 'README.md', 'PRODUCT.md', 'DESIGN.md', 'docs/DEPLOYMENT.md'];

/** A copy of the documents and of the generated file, which each test changes. */
let folder;
beforeEach(() => {
  folder = mkdtempSync(join(tmpdir(), 'llms-'));
  for (const file of [...FILES, 'llms-full.txt']) {
    mkdirSync(join(folder, dirname(file)), { recursive: true });
    cpSync(join(repository, file), join(folder, file));
  }
});
afterEach(() => rmSync(folder, { recursive: true }));

const run = (...args) => {
  const { status, stdout } = spawnSync(process.execPath, [script, ...args, folder], { encoding: 'utf8' });
  return { status, said: stdout.trim() };
};

describe('llms-full.txt: the documents in one file', () => {
  test('is what the documents say now (if not: pnpm build:llms)', () => {
    const { status, said } = run('--check');
    assert.match(said, /^llms-full: files=5 bytes=[1-9]\d* OK$/);
    assert.equal(status, 0);
  });

  test('holds every document whole and in order', () => {
    const text = readFileSync(join(folder, 'llms-full.txt'), 'utf8');
    let from = 0;
    for (const file of FILES) {
      const at = text.indexOf(`<!-- file: ${file} -->\n\n${readFileSync(join(folder, file), 'utf8')}`, from);
      assert.ok(at >= from, `${file} is not whole in llms-full.txt, after the one before it`);
      from = at + 1;
    }
  });

  test('is stale once a document changes, and good once it is generated again', () => {
    appendFileSync(join(folder, 'DESIGN.md'), '\nOne more line.\n');
    const stale = run('--check');
    assert.equal(stale.status, 1);
    assert.match(stale.said, /STALE: run `pnpm build:llms`$/);
    assert.match(run().said, / written$/);
    assert.equal(run('--check').status, 0);
  });

  test('is stale when it is not there', () => {
    rmSync(join(folder, 'llms-full.txt'));
    assert.equal(run('--check').status, 1);
  });
});

test('llms.txt names only files and folders that are here', () => {
  const named = [...readFileSync(join(repository, 'llms.txt'), 'utf8').matchAll(/^- `?([\w./-]+)`?:/gm)].map((match) => match[1]);
  assert.ok(named.length > 5, 'llms.txt names no file');
  assert.deepEqual(named.filter((path) => !existsSync(join(repository, path))), []);
});
