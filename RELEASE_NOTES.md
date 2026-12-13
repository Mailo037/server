# Glyph server 0.16.3 - 2026-12-13

- Calculate Taste Match from positive genre, mood and decade shares plus top artists. Only the overall percentage goes to eligible viewers. Older clients can still send their top songs without a taste summary.
- Check Taste Match visibility for each viewer and return the updated permission immediately after a follow or unfollow.
- Enforce account blocks on profiles, images, search, follows and shared playlists. Remove both follows and pending direct invitations when blocking. Existing playlist memberships are suspended until unblocked.
- Apply D1 migration `0029_profile_privacy.sql` before updating the Worker. It adds the Taste Match audience and account blocks. Restored line breaks in `0021_profile_social.sql` so fresh databases create the social fields and follow table.
