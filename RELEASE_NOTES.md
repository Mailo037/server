# Glyph server 0.16.2 - 2026-12-12

This release includes the security changes from 0.16.1, which did not reach GitHub Releases or npm.

- Apply account and device restrictions consistently across sessions and cached searches.
- Enforce single use for approved logins, supporter codes and signed Companion commands.
- Persist and revoke owner sessions reliably. Existing owner sessions need a fresh sign-in.
- Publish signed downloads from a separate signing job after the repository owner selects a tested commit on `main`.

No new database migrations. The Worker needs its existing D1 binding.

See the [server changelog](https://github.com/glyphmusic/server/blob/v0.16.2/CHANGELOG.md) for details.
