"""
config.py - Brake Check shared paths and population. Every Brake Check script imports from here; nothing else is shared.
=====================================================================================================================

Scope: Teryl Austin drill part 2 (TERYL_AUSTIN_DRILL_2, "TA2") for DBs, and DB game outcomes only. No other drill,
position or metric is read anywhere in brake_check/. Legacy work lives in bdb/archive_2026-10-14/ (read-only reference).

Population: every nfl_id with TA2 PLAYER rows in combine_tracking = 111 DBs, 113 reps (2023: 33/34, 2024: 46/47,
2025: 32/32). 108 of them appear in host player_play (3 never on the field 2023-25).

Inputs (raw, never written to):
  HOST  data_parquet/  - competition files (combine_tracking, combine_results, players, player_play, games,
                         game_tracking_2023..2025)
  EXT   data_external/nflverse/ - nflverse release files pulled 2026-10-13 (pbp, PFR advstats_week_def, snap_counts,
                         ftn_charting, players.csv crosswalk, draft_picks, roster_weekly_2026, depth_charts_2026).
                         Final 2026 scoring uses a re-pull on or after 2026-12-30 into data_external/nflverse_final/.
"""
from pathlib import Path

ROOT = Path("/home/claude/bdb")
HOST = ROOT / "data_parquet"
EXT = ROOT / "data_external" / "nflverse"
BC = ROOT / "brake_check"
LEGACY = ROOT / "archive_2026-10-14" / "features"
DRILL = "TERYL_AUSTIN_DRILL_2"
SEED = 20271014
