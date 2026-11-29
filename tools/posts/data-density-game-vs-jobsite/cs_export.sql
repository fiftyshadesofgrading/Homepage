-- cs_export.sql: Grand Final decider (match 50, de_inferno, C9 22-19 FaZe) for the data density post.
-- Read-only. Writes CSVs next to wherever you run psql from.
\pset pager off
\echo 'rounds...'
\copy (SELECT * FROM v_round_context WHERE match_id = 50 ORDER BY round_num) TO 'gf_rounds.csv' CSV HEADER
\echo 'players...'
\copy (SELECT match_id, steam_id, name, team_name, start_side, kills, deaths, assists, mvps, total_damage FROM players WHERE match_id = 50) TO 'gf_players.csv' CSV HEADER
\echo 'kills...'
\copy (SELECT match_id, round_num, tick, seconds_into_round, killer_name, killer_side, killer_team, killer_x, killer_y, killer_place, victim_name, victim_side, victim_team, victim_x, victim_y, victim_place, assister_name, weapon, headshot, penetrated, through_smoke, no_scope, distance, inferred FROM kills WHERE match_id = 50 ORDER BY tick) TO 'gf_kills.csv' CSV HEADER
\echo 'bomb events...'
\copy (SELECT match_id, round_num, tick, event_type, name, site, x, y FROM bomb_events WHERE match_id = 50 ORDER BY tick) TO 'gf_bomb.csv' CSV HEADER
\echo 'clutches...'
\copy (SELECT * FROM v_clutches WHERE match_id = 50 ORDER BY round_num) TO 'gf_clutches.csv' CSV HEADER
\echo 'map overview...'
\copy (SELECT * FROM map_overviews) TO 'map_overviews.csv' CSV HEADER
\echo 'player frames (the big one, ~450k rows)...'
\copy (SELECT round_num, tick, steam_id, name, side, round(x::numeric,1) x, round(y::numeric,1) y, round(z::numeric,1) z, hp, is_alive, active_weapon, place FROM player_frames WHERE match_id = 50 ORDER BY round_num, steam_id, tick) TO 'gf_frames.csv' CSV HEADER
\echo 'Done.'
