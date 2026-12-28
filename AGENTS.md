# time-piece-studio: agent operating guide

> Last Updated: 2026-12-25

<!-- MADFAM-AGENTS-CANONICAL v1 -->

> **Boundary checkpoint (2026-12-24):** this repository is public. Everything here must be fit to publish. Operational
> detail, decisions about the company and anything about a client live elsewhere and are never copied in. That is
> MADFAM's repo-boundary contract.

This is the canonical instruction file for Claude, Codex and any other LLM agent working in this repository.
`CLAUDE.md` is only a compatibility redirect. Read this file before touching the repo.

**Commit trailer rule.** Every agent commit ends with a `Co-Authored-By:` trailer naming the model that wrote it.
Conventional commits, on a feature branch, never on `main`.

## What this is

A public studio that shows every kind of watch and clock and how each one works, in 3D, in Spanish and English.
Status: **early, at `tps.madfam.io`, and not to be indexed yet. Two mechanisms have their page, the dead-beat anchor and the Swiss lever.** What it is for, and for whom, is
[`PRODUCT.md`](PRODUCT.md): read it before you write a word or a pixel.

## Layout

| Path | What it holds |
|---|---|
| `packages/motion` | The laws the mechanisms move by: pure functions of a part's own dimensions. No shapes and no drawing |
| `packages/catalogue` | The kinds of watch and clock and their mechanisms, in both languages, and which are covered |
| `packages/studio` | The pages: static HTML in both languages, one style sheet, the script that turns the mechanisms, and the parts' files |
| `infra`, `enclii.yaml`, `Dockerfile` | How it is put in place: [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) |
| `scripts` | The tools that take the reference motion and the parts' files from the Commons, and the one that writes `llms-full.txt` |
| `docs/platform-inventory.json` | What the studio can do, each capability with its evidence, for the estate's registry |
| `llms.txt`, `llms-full.txt` | What an agent reads first, and the documents in one file. The second is generated |

Packages export their TypeScript sources; nothing is published. Node runs them as they are, with no build.

## Commands

```bash
pnpm install --frozen-lockfile --ignore-scripts
pnpm typecheck
pnpm test
pnpm build:llms                                        # writes llms-full.txt again, after a document changed
pnpm --filter @time-piece-studio/studio build          # writes packages/studio/dist/site
pnpm --filter @time-piece-studio/studio serve          # that site, on this machine only, with the server it has in place
pnpm --filter @time-piece-studio/studio test:browser   # the built site in Chromium, at two sizes
```

CI runs all but `serve`, builds the image and tries it, and scans the whole history for secrets.

## Working rules

- **Shapes are made in the Commons, never here.** A part that is missing or wrong is added or fixed in
  [`solid-hyperobjects`](https://github.com/madfam-org/solid-hyperobjects) first, then taken from one pinned commit.
- **A law of motion is checked against the Commons.** `packages/motion/test/reference` holds the motion that the
  Commons' own proof uses, with the commit it came from. Change a law only together with that proof.
- **The parts' files are built, never edited.** `scripts/build-parts.py` writes `packages/studio/assets/parts` from one
  clean checkout of the Commons, with its commit and the digest of every file. The build refuses a file that differs.
- **How a page looks is decided** in [`DESIGN.md`](DESIGN.md), and why in `packages/studio/.impeccable/surfaces`: read both before
  you change a pixel. `DESIGN.md` also says how to make the next mechanism's page.
- **A page works with no script and no 3D.** The drawing is on the page; the solid takes its place where it can.
- **Archetypes only.** Never model, draw or present a particular commercial watch, a logo, a wordmark or a dial
  signature. A maker's name appears only in history, with its source. No manufacturer's photograph or manual.
- **Every text exists in Spanish and in English**, in the same change.
- **Covered means covered.** A mechanism is marked as covered in the change that adds its page, and not before.
- **The capability inventory says only what is here.** `docs/platform-inventory.json` names a capability once its code is
  merged, with a link to it at the commit in `source_revision`. It names no host: an entry is a path. It counts the pages,
  so update it after each new one.
- **`llms-full.txt` is generated.** After a change to `AGENTS.md`, `README.md`, `PRODUCT.md`, `DESIGN.md` or
  `docs/DEPLOYMENT.md`, run `pnpm build:llms` in the same change. Never edit the file by hand.
- **Never invent proof.** No part here has been built by anyone yet. No page says or suggests otherwise.
- **No accounts, cookies, tracking or outside connection.**
- **No masks.** No `|| true`, no skipped test, no check that passes when it has read nothing.
- **A merge can publish.** The platform follows `main`: a line under `domains` in `enclii.yaml` makes an address. Each
  address, and each build of an image, waits for the owner's word.
- **Naming, visibility, licence, hosts and prices are the owner's decisions.** Prepare them; never take them.

## Never in this repository

A secret or credential; a person's name or a client's identity; a price or a money figure; a private address or any
private topology; the description of a weakness in any system; a link into a private repository.

## Licences

Code is AGPL-3.0-only and documents are MIT ([NOTICE](NOTICE)). Shapes taken from the Commons keep their own licence,
CERN-OHL-W-2.0. A new dependency must carry a licence compatible with AGPL-3.0-only.
