# The studio: the built site and the small server that sends it. No password goes in, when it is made or later, and it
# writes nothing on its disk. CI builds it for every pull request and tries it as it will run (.github/workflows/ci.yml).
# To change the base: read the digest of the new node:22-alpine, and change both lines.
FROM node:22-alpine@sha256:83d923b3c7447fd998cbada9d918d67f64efc7375a104f4ce681f0e8cd496400 AS site
ENV CI=true COREPACK_ENABLE_DOWNLOAD_PROMPT=0
WORKDIR /repo
COPY package.json pnpm-lock.yaml pnpm-workspace.yaml tsconfig.base.json ./
COPY packages packages
RUN corepack enable \
 && pnpm install --frozen-lockfile --ignore-scripts \
 && pnpm --filter @time-piece-studio/studio build

FROM node:22-alpine@sha256:83d923b3c7447fd998cbada9d918d67f64efc7375a104f4ce681f0e8cd496400
LABEL org.opencontainers.image.source="https://github.com/madfam-org/time-piece-studio" \
      org.opencontainers.image.licenses="AGPL-3.0-only" \
      org.opencontainers.image.title="time-piece-studio"
# It only needs node.
RUN rm -rf /usr/local/lib/node_modules /usr/local/bin/npm /usr/local/bin/npx /usr/local/bin/corepack \
           /usr/local/bin/yarn /usr/local/bin/yarnpkg /opt/yarn-* \
 && addgroup -S -g 1001 app && adduser -S -u 1001 -G app -h /tmp -s /sbin/nologin app
WORKDIR /srv
# Its `"type": "module"` is what node reads there.
COPY packages/studio/package.json ./
COPY packages/studio/server server
COPY --from=site /repo/packages/studio/dist/site site
ENV NODE_ENV=production SITE=/srv/site LISTEN=0.0.0.0 PORT=8080
# Which commit this is. /health says it.
ARG REVISION=""
ENV REVISION=${REVISION}
USER 1001:1001
EXPOSE 8080
CMD ["node", "server/main.ts"]
