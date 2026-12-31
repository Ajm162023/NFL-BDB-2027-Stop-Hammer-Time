# Stop! Hammer Time

**How a DB's plant at the Combine shows who finishes more plays on Sunday.**
By Alex Maggard. Open track submission for the 2027 NFL Big Data Bowl (theme: Combine to NFL Performance).

- **Writeup:** [Kaggle writeup](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/writeups/click-and-close), with a copy in [`writeup/writeup.md`](writeup/writeup.md)
- **Notebook:** [Kaggle notebook](https://www.kaggle.com/code/alexmaggard/notebookdbc8856b32/notebook). It rebuilds every number, test and figure from the competition files.

![Player cards](writeup/figures/figure6_player_cards.png)

## The idea in one paragraph
In part 2 of the Teryl Austin drill (TA2), every defensive back backpedals, breaks down, plants and turns 180°. Using Combine player tracking, we measure how completely each DB stops at that plant: **stop depth**, the lowest speed at the plant, read between the 10 Hz samples and ranked within draft class. DBs who come to a full stop made more NFL pass-play tackles per pass snap than their role average in 2023–25:
- all DBs: +.42 (n 64), pre-registered;
- safeties: +.76 with the 40 and draft slot held fixed.

A sealed forecast on current-season weeks 1–16 did not confirm the link (−.12, n 54). Full details are in the writeup.

## Repository layout
```
config.py, lib.py        shared paths, population and statistics (frozen)
combine/                 Combine side: TA2 reps, stop-depth readings, QC, noise and clock-shift checks
game/                    game side: tackle outcomes (competition data + nflverse), controls, opportunities
link/                    pre-registered link tests (run_2a-2d), bootstrap intervals, exploratory checks
  PREREG_*.md, FREEZE_*.txt   plans and SHA-256 freeze lists, written before each test ran
  results_*.json              recorded results (aggregate statistics only)
  final_ta2_ext/              the 2026-10-13 sealed TA2 forecast: plan, amendment, hash file, result
  exploratory/                pass-snap floor and cross-drill checks
cards/                   player cards and card explorer (descriptive)
figs/                    figure scripts for the writeup
notebook/build_notebook.py   generates the public Kaggle notebook from these files
writeup/                 the writeup and its six figures
assets/                  shareable meme
DEFINITIONS.md, ERRATA.md, FREEZE.txt   definitions, errata and the first freeze list
```

## Reproduce
The simplest route is the Kaggle notebook: open it, attach the competition data, and run all. It takes about 20 minutes and ends with a verification section ("ALL CHECKS PASS") and a check of every number quoted in the writeup ("EVERY QUOTED RESULT MATCHES").

To run the notebook locally:
1. Download the competition data from the [Kaggle competition page](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data). Agree to the rules first.
2. Install the packages: `pip install -r requirements.txt`.
3. Run the notebook with the data folder attached.

The scripts contain the original machine paths (`/home/claude/bdb/brake_check`). The notebook's runner points them at its own folders before each step, so run them through the notebook rather than one by one. nflverse tables are read from a snapshot embedded in the notebook (pulled 2026-10-13, with a 2026-12-30 pull for the current-season test). A live mode downloads fresh copies.

## Data
**No data is included.** The competition data belongs to the NFL and is shared on Kaggle under CC BY-NC 4.0. The competition rules do not allow it to be redistributed, so it is not in this repository, nor are any player- or play-level tables built from it. The nflverse data (nflfastR play-by-play; Pro Football Reference via nflverse) is public and is downloaded by the notebook.

**Signs.** The result files correlate tackling with *bottom speed*, where lower means a deeper stop. The writeup flips the sign so that positive means a deeper stop goes with more tackles; for example, `results_2b_final.json` stores r = +0.123, reported as −.12.

## Pre-registration and the old names
Each test's plan was written and SHA-256 hashed before it ran. The freeze lists (`FREEZE*.txt`, `link/final_ta2_ext/HASH.txt`) record those hashes, and the notebook checks every frozen file against them byte for byte. Those frozen files still carry the earlier working names **Brake Check** and **Click and Close**. Changing a single character would break the proof that they were written before the results, so they are kept as written.

## License
Code: MIT (see `LICENSE`). The writeup and figures are derived from NFL Big Data Bowl data (CC BY-NC 4.0) and are shared for non-commercial use.
