# Releasing Glyph CLI / Server

The Rust server and npm package share a version. No npm, GitHub or Cloudflare
credentials belong in the source tree or npm payload.

## Solo signing setup

The owner of the personal account `glyphmusic` authorizes publication by manually
dispatching **Release**. This removes independent review. A compromised owner
account or a malicious change accepted on `main` can authorize a bad release.
CI checks the commit but cannot replace a second person. If independent review
is required, keep the reviewer rule and wait for approval.

Only after reviewing and merging the workflow change, before creating a tag:

1. Secure the owner account with two-factor authentication. Limit write and
   workflow access to the owner. Protect `main` against deletion and force pushes,
   require passing CI for changes, and protect `v*` tags against updates and
   deletion. Use active rules without bypasses. Review workflow changes before
   merging. The owner check assumes a personal repository, not an organization.
2. In **Settings > Environments > release**, allow only the branch `main` under
   **Selected branches and tags**. Keep administrator bypass disabled. For solo
   mode leave **Required reviewers** unset. If a separate reviewer is already
   required, retain that rule until the owner explicitly approves the change.
3. Check for pending runs and confirm the existing signing key is available
   from secure storage and matches `release-key.pub`. Stop if it is unavailable.
   Remove the old repository secret `GLYPH_RELEASE_KEY`. Store the same key
   through GitHub as `GLYPH_SOLO_RELEASE_KEY` **only** in `release`. Neither
   name may exist at repository or organization scope. The new name keeps
   earlier workflow versions from referencing the new environment secret.
   The authorization job runs outside the environment and rejects either
   key name if it has a value there. The build receives no signing secrets.
   The separate signing job in `release.yml` selects `release` directly and
   exposes the key only to the signing step. A missing key stops publication.
4. Keep npm trusted publishing bound to `glyphmusic/server` and `npm.yml`.
   No npm token is needed. Stop if these restrictions cannot be enforced.

## Release a tested version

1. Update `Cargo.toml`, `npm/package.json`, `npm/package-lock.json`, `CHANGELOG.md`
   and `RELEASE_NOTES.md`. If shared wire types changed, run
   `node scripts/snapshot-protocol.mjs` with the desktop checkout alongside this
   repository. The snapshot is already included for ordinary source builds.
   Always run `node scripts/snapshot-changelogs.mjs` (desktop, companion and r-dlp
   checkouts alongside) so glyph.my/changelog lists the release, and decide whether
   the change needs a page in the docs repository (docs.glyph.my); write one for
   any new user-facing feature or setting.
2. Run Rust tests, the Worker WASM build/integration tests, and `npm test` inside
   `npm/`. For the real native installer test, set `GLYPH_TEST_BINARY` to a binary
   built from this version before running npm tests.
3. Review the current tip of protected `main` and wait for its **CI** push run
   to succeed. Use the full 40-character commit SHA. Check existing tags, runs,
   drafts and npm versions first. Create the matching lightweight `vX.Y.Z` tag
   once on that SHA if absent. Stop on a mismatch. Do not move a tag.
4. From **Actions > Release > Run workflow**, select `main`, enter the exact
   tag and SHA and run once. A tag push alone does not publish. The workflow
   checks both refs, versions, environment and CI before building and again
   before signing. Keep `main` at that SHA through npm publication.
5. Five native archives and the npm package build without signing credentials.
   A fresh runner signs the verified checksums from this run, verifies the
   uploaded inventory and rechecks the refs before making the draft public.
   **Publish npm CLI** then verifies the signature, repository, tag and tarball
   checksum before publishing with provenance.

After an interruption, inspect the draft and registry before a fresh dispatch.
Reruns are disabled by the job conditions. If only npm failed, dispatch **Publish
npm CLI** on `main` with the same tag and SHA. If `main` moved, stop and review
the release state. Do not retag or replace published assets.

Verify `npm view glyph-server version`, then install into a clean prefix and run
`glyph --version`, `glyph help`, `glyph setup cloudflare --help`. A local pack or
publish dry-run is not proof of a public npm release. Actual Cloudflare deploys,
remote updates and Docker recreation require their own environment validation.

After every release, redeploy the Worker (`wrangler deploy` in
`crates/glyph-server-worker`) and check that glyph.my/changelog shows the new
version: the tag does not deploy the site.
