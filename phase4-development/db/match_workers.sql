-- SpaceMatch AI · Phase 4 · LBS 工班媒合 (PostGIS)
-- Role: 💻 Backend Engineer
-- 目標：找出使用者座標 10km 內、已驗證的工班，依評分排序。

-- 1) Schema ---------------------------------------------------------------
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE IF NOT EXISTS workers (
    id          BIGSERIAL PRIMARY KEY,
    name        TEXT        NOT NULL,
    verified    BOOLEAN     NOT NULL DEFAULT FALSE,
    rating      NUMERIC(2,1) NOT NULL DEFAULT 0.0,
    skills      TEXT[]      NOT NULL DEFAULT '{}',
    geom        GEOGRAPHY(Point, 4326) NOT NULL,   -- WGS84 經緯度
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Code review 修正：地理欄位必須有 GiST 索引，否則 ST_DWithin 全表掃描。
CREATE INDEX IF NOT EXISTS idx_workers_geom ON workers USING GIST (geom);
CREATE INDEX IF NOT EXISTS idx_workers_verified ON workers (verified) WHERE verified;

-- 2) Match query ----------------------------------------------------------
-- :lng, :lat 為使用者座標；:radius_m 預設 10000 (10km)
SELECT
    id,
    name,
    rating,
    skills,
    ROUND(ST_Distance(geom, ST_MakePoint(:lng, :lat)::geography)::numeric, 0) AS distance_m
FROM workers
WHERE verified = TRUE
  AND ST_DWithin(geom, ST_MakePoint(:lng, :lat)::geography, :radius_m)
ORDER BY rating DESC, distance_m ASC
LIMIT 20;

-- 3) Seed data (for local demo) ------------------------------------------
INSERT INTO workers (name, verified, rating, skills, geom) VALUES
  ('阿明工班',   TRUE, 4.8, ARRAY['水電','泥作'], ST_MakePoint(121.5645, 25.0330)),
  ('信實統包',   TRUE, 4.6, ARRAY['木工','系統櫃'], ST_MakePoint(121.5700, 25.0400)),
  ('未驗證工班', FALSE, 4.9, ARRAY['油漆'],        ST_MakePoint(121.5650, 25.0335))
ON CONFLICT DO NOTHING;
