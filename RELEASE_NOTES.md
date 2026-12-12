# Glyph server 0.16.1 - 2026-12-12

- Apply account and device restrictions consistently across sessions and cached searches.
- Enforce single use for approved logins, supporter codes and signed Companion commands.
- Persist and revoke owner sessions reliably. Existing owner sessions need a fresh sign-in.
- Separate builds from signing. The repository owner starts publication manually after the tagged commit passes checks on `main`.

No new database migrations. The Worker needs its existing D1 binding.

See the [server changelog](https://github.com/glyphmusic/server/blob/v0.16.1/CHANGELOG.md) for details.
