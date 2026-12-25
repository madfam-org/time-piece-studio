# Deployment

> Last Updated: 2026-12-24

The studio is a folder of files and one small server that sends them from memory. It has no database, no sign-in, no
secret and no outside connection, and it writes nothing. Its address is `tps.madfam.io`. [Enclii](https://github.com/madfam-org/enclii) runs it.

**A merge builds nothing, but the platform follows `main`.** Once it knows this repository, it puts in place what
`infra/k8s/production` says, and it makes an address as soon as `enclii.yaml` names one under `domains`. Each of these
is the owner's decision, taken before the merge and not after it.

## What is where

| File | What it says |
|---|---|
| `Dockerfile` | Builds the site and leaves only node, the server and the files |
| `packages/studio/server` | The server: addresses, headers, caching. The same one that `pnpm … serve` and the browser checks use |
| `enclii.yaml` | What the platform runs, what may reach it, and its addresses |
| `infra/k8s/production` | How it runs. The digest of the image is written there by the build |
| `packages/studio/test/deployment.test.ts` | Holds them together: one trigger, only the addresses that were decided, and the same numbers in both places |

## A new version

1. Merge the change. CI builds the image for every pull request and tries it with a disk that it cannot write.
2. With the owner's word, ask for the build. It takes only `main`, and only a commit whose CI passed:

   ```bash
   gh workflow run build-deploy.yml -R madfam-org/time-piece-studio --ref main
   ```

   It signs the image and commits its digest to `main`, and the platform puts it in place. That commit starts no CI, so a
   second build waits for the next merge.
3. Look at it from outside: `/health` says the commit that was built, and the pages answer.

To go back, revert the commit that wrote the digest.

Every file lives in memory, as it is and packed, so the server needs more of it with each new part. With the fifteen of
three mechanisms it takes about 130 MB of the 256 it may have. CI asks the image for all of them, many at a time, under that
same limit. When a page adds parts, look at the figure that step prints, and raise the limit in `enclii.yaml`, in
`infra/k8s/production/web.yaml` and in that step together.

## What it answers

| Address | Answer |
|---|---|
| `/` | `302` to `/es/` or `/en/`, by the language that the browser asks for. Spanish with neither |
| A page or a file | `200`, compressed where that helps. A name that carries the digest of its bytes is kept for a year, and anything else is asked for each time, with an `ETag` |
| A folder without its last `/` | `308` to the page |
| `/health` | `{"status":"ok","revision":…}` |
| Anything else | `404` and one line in both languages |

Every answer carries `X-Robots-Tag: noindex` and a policy that lets a page load only what is ours. `no-transform` asks
whoever is on the way to leave the pages as they are.
