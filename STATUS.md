# STATUS

## What was built

A local-first Python CLI for FFXIV players to track levequests, weekly
allowances, deliveries, and rewards. Data is stored in a local JSON file
(default `levequests.json`, or any path with `--data-file`); nothing is sent
online and no game assets are used. The design is beginner-friendly, warm, and
step-by-step, matching the Asdale Dynamics, LLC style.

Files:
- `levequest_tracker/__init__.py` — package exports
- `levequest_tracker/__main__.py` — enables `python3 -m levequest_tracker`
- `levequest_tracker/cli.py` — argparse CLI: `add`, `list`, `show`, `deliver`,
  `use`, `complete`, `reward`, `reset`, `remove`, `export`
- `levequest_tracker/models.py` — `Delivery`, `Reward`, `Levequest`, `Tracker`
  data models with allowance math, delivery/reward tracking, completion rules,
  and JSON round-trips
- `levequest_tracker/storage.py` — `Storage` load/save/export over a local JSON
  file
- `tests/test_tracker.py` — 14 unit tests covering entry logic (allowances,
  deliveries, completion rules, round-trips, tracker queries)
- `pyproject.toml` — project metadata and `levequest` console script entry point
- `README.md` — usage with copy-paste commands, command table, examples, tests,
  storage, credit, license (rewritten in plain, warm, beginner-friendly English)
- `LICENSE` — MIT, copyright `Copyright (c) 2026 Asdale Dynamics, LLC`
- `idea.md` — quality-gate step 0 verdict (VERDICT: BUILD)
- `STATUS.md` — this file

## How to run it

```bash
python3 -m unittest discover -s tests -v        # run the test suite
pip install -e .                                # install the `levequest` command
levequest add "Weekly Scrip" --job Carpenter --level 10 --allowances 3
levequest deliver "Weekly Scrip" "Copper Ingot" 5
levequest use "Weekly Scrip"
levequest complete "Weekly Scrip"
levequest list
levequest export backup.json
```

Or without installing: `python3 -m levequest_tracker <command>`

## Verification results

- `python3 -m unittest discover -s tests -v`: 14 tests, OK, ~0.001s.
- End-to-end smoke test of `add`, `deliver`, `use`, `complete`, `list`, `show`,
  `export`, `reset`, `remove`: all commands behave as expected; completion
  correctly rejects levequests with undelivered items.
- `python3 -m levequest_tracker` (via `__main__.py`) works.
- No test dependencies (stdlib `unittest` only); runs offline.
- README contains a Usage section with copy-paste commands.
- LICENSE copyright line is exactly `Copyright (c) 2026 Asdale Dynamics, LLC`.
- README credits Asdale Dynamics, LLC.

## Known gaps

- No package publication to PyPI (intentionally; never publish per scope).
- No graphical UI, no in-game overlay, no Lodestone/API integration (local-first
  by design; no game assets used).
- Weekly reset is manual via `levequest reset` rather than schedule-based.
- Rewards are informational; claiming them is a manual flag, no gil/scrip
  economy simulation.
