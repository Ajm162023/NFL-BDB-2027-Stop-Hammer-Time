# Brake Check: frozen reading definitions

Frozen 2026-10-14, before any outcome test on these definitions. The SHA-256 hashes are in `FREEZE.txt`.

The definitions were chosen on Combine data only. The two steps that chose them (04 validity rules, 05 sensitivity) never opened a game or outcome file. Any later change to a definition must be logged as a deviation, with the reason.

## Moment
Teryl Austin drill part 2 (TA2), DBs: a short backpedal, a 90° open, a few yards to the coach, break down and plant at the coach, a ~180° turn, a drive back past the corner, a curl and a sprint.
- Confirmed against broadcast video (Hairston 2025, YouTube El44_iTcyTE, 3:36–3:42). The footage is for understanding only and is not part of the entry.

## Data and rep
- **Raw data:** `combine_tracking`, PLAYER rows, drill TERYL_AUSTIN_DRILL_2. That is 111 DBs and 113 reps.
- **Smoothing:** Savitzky–Golay (7, 2) on x and y at 10 Hz, giving vx and vy; speed = |(vx, vy)|.
- **Plant detection** (`01_reps.py`, unchanged from legacy):
  - Candidates are local speed minima (order 3) between onset + 0.3 s and the sprint boundary.
  - The heading change through the minimum must be at least 45°, and entry speed (the maximum in the 1 s before) at least 1.5 yd/s.
  - The plant is the lowest-speed candidate.
  - Moving the heading threshold to 30/60 or the entry floor to 1.0/2.0 changes the detected plant in 0 of 113 reps.
- **Validity rules** (`04_valid.py`): the plant rules P1–P6 and the restart rules R1–R3, applied the same way to every rep. All 113 reps pass.
- **Rep used:** the first valid rep, which is rep 1 for every player.
  - The two re-runs (55909 and 57738, both at the end of the rotation) are not used, so every player is measured on one first attempt.
  - 57738's rep 1 is valid under the rules and is kept. No rep is excluded by hand.

## Readings (sub-frame)
The velocity components are interpolated between frames with a cubic spline on a 0.005-frame grid, and every reading is taken on that curve.

Why: the turnaround instant falls anywhere within ±0.05 s of a 10 Hz frame. On frame-anchored readings that clock timing dominates the restart reading. The offset correlates .85 with frame-based restart, and that reading's reliability across shifted 10 Hz grids is .08. See `combine/05_sensitivity.md`.

| Reading | Column | Definition | Direction |
|---|---|---|---|
| **Stop depth** (primary) | `sf_v_min` | Minimum interpolated speed within ±1 frame of the plant frame, in yd/s | Lower = deeper stop |
| Stop depth (robustness) | `sf_rel_drop` | (sf_v_in − sf_v_min) / sf_v_in | Higher = deeper |
| Entry speed | `sf_v_in` | Maximum interpolated speed within ±1 frame of the entry frame, not past the plant | — |
| Restart time (raw) | `sf_t50` | Seconds from the sub-frame minimum until speed reaches sf_v_min + 50% of the drop | Higher = slower |
| **Restart** (primary) | `sf_t50_restart` | Within-year residual of z(sf_t50) on z(sf_v_in) + z(sf_v_min), using `02_readings.restart` | Higher = slower restart for his entry speed and stop depth |

- **Scoring:** rank-normal z within draft year (`_z`). There is no adjustment for approach geometry: stop depth is unrelated to down-leg length (.05), and the restart residual removes it (−.09).
- **Robustness readings, reported alongside every primary test and never swapped in for the primary:**
  - `sf_t40_restart` and `sf_t60_restart`
  - `sf_rise_restart` (rise time from 20% to 70% of the drop, residualised)
  - frame-based `fr_v_min` and `fr_t50_restart`, labelled phase-dominated
- **Measurement facts to report:**
  - Noise reliability: .99 for stop depth, .96 for restart.
  - Test-retest reliability can't be estimated, because 109 of 111 players have one rep.
  - Depth and restart are unrelated (Spearman −.04).

## Consequence for earlier results
Every earlier link used frame-based readings. Sub-frame and frame-based readings agree within year at .80 for stop depth and .42 for restart. So:
- the stop depth → pass tackles link has to be re-tested on `sf_v_min`;
- the restart → run-play full stops link (.49 before) does **not** carry over and has to be re-tested from scratch.

Both re-tests are pre-registered in Phase 2, before they are run.
