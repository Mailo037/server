ALTER TABLE profiles ADD COLUMN taste_match TEXT NOT NULL DEFAULT 'mutual'
  CHECK (taste_match IN ('everyone', 'mutual', 'nobody'));

CREATE TABLE user_blocks (
  blocker_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  blocked_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  PRIMARY KEY (blocker_id, blocked_id),
  CHECK (blocker_id <> blocked_id)
);
CREATE INDEX user_blocks_reverse ON user_blocks(blocked_id, blocker_id);

CREATE VIEW blocked_pairs AS
  SELECT blocker_id AS viewer, blocked_id AS other FROM user_blocks
  UNION ALL
  SELECT blocked_id, blocker_id FROM user_blocks;
