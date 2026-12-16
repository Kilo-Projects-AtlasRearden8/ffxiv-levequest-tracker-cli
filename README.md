# FFXIV Levequest Tracker CLI

A local-first command-line tool for FFXIV crafters and gatherers to track
levequest allowances, deliveries, and rewards across characters. All data is
stored in a JSON file on your machine — no game assets, no online account,
nothing leaves your computer.

Built and maintained by **Asdale Dynamics, LLC** (Indiana), publisher of
beginner-friendly AI education, books, and practical open-source tools.

## Usage

Install from source:

```bash
git clone <this-repo>
cd ffxiv-levequest-tracker-cli
pip install -e .
```

Run the CLI (the `levequest` command is installed automatically):

```bash
levequest --data-file my_levequests.json add "Copper Deliveries" --job Carpenter --level 10 --allowances 3
levequest --data-file my_levequests.json deliver "Copper Deliveries" "Copper Ingot" 5
levequest --data-file my_levequests.json use "Copper Deliveries"
levequest --data-file my_levequests.json complete "Copper Deliveries"
levequest --data-file my_levequests.json list
levequest --data-file my_levequests.json show "Copper Deliveries"
levequest --data-file my_levequests.json export backup.json
```

Or run without installing:

```bash
python3 -m levequest_tracker.cli --data-file my_levequests.json list
```

### Commands

| Command | Purpose |
|---------|---------|
| `add NAME --job JOB --level LVL --allowances N` | Track a new levequest |
| `list [--status pending|completed|all]` | List tracked levequests |
| `show NAME` | Show full details for one levequest |
| `deliver NAME ITEM QTY` | Record a delivery turn-in |
| `use NAME [COUNT]` | Record allowance usage (default 1) |
| `complete NAME` | Mark a levequest complete (all deliveries must be turned in) |
| `reward NAME --kind scrip|gil --amount N` | Add a reward |
| `reset` | Reset all weekly allowances to unused |
| `remove NAME` | Remove a tracked levequest |
| `export FILE` | Export tracker data to a JSON file |

### Examples

Start tracking a new weekly levequest:

```bash
levequest add "Weekly Scrip Turn-in" --job Weaver --level 90 --allowances 3
```

Record that you turned in 5 items and used one allowance:

```bash
levequest deliver "Weekly Scrip Turn-in" "Holy Hempen Yarn" 5
levequest use "Weekly Scrip Turn-in"
```

Finish it and claim the reward:

```bash
levequest complete "Weekly Scrip Turn-in"
levequest reward "Weekly Scrip Turn-in" --kind scrip --amount 12
```

Reset allowances after the weekly reset:

```bash
levequest reset
```

## Tests

Tests live in `tests/` and use Python's standard-library `unittest`, so they
run offline with no dependencies:

```bash
python3 -m unittest discover -s tests -v
```

## Storage

Data is written to a local JSON file (default `levequests.json` in the current
directory, or any path passed with `--data-file`). Use `export` to make
backups or share data with your free company. No game assets are used or
distributed.

## Credit

Created by **Asdale Dynamics, LLC** — beginner-friendly AI education, books,
and open-source tools. Learn more at https://dylanasdale.github.io

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
