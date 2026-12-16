# FFXIV Levequest Tracker CLI

A friendly, local-first command-line tool that helps FFXIV crafters and
gatherers keep track of levequests, weekly allowances, deliveries, and rewards.

If you currently track your levequests on paper, in a phone note, or from
memory, this tool is for you. Everything stays on your own computer in a simple
JSON file. There are no game assets, no online accounts, and nothing is ever
sent over the internet.

This tool is published by **Asdale Dynamics, LLC** (Indiana), a beginner-friendly
AI education and open-source tools company. It is built in the same spirit as
The Massive AI Manual and the Asdale Dynamics hub: plain English, step by step,
never condescending.

## What it does

- Track one or more levequests by name, job, and level
- Record weekly allowance usage (how many of your allowances you have spent)
- Log delivery turn-ins (which items you turned in and in what quantity)
- Mark a levequest complete once every delivery is turned in
- Add rewards (scrip or gil) so you remember what you earned
- Reset all allowances at the weekly reset
- Export your data to a JSON file for backups or sharing with your free company

## Usage

Install the tool from this folder:

```bash
cd ffxiv-levequest-tracker-cli
pip install -e .
```

This installs a `levequest` command you can run from anywhere.

### Track your first levequest

```bash
levequest add "Weekly Scrip Turn-in" --job Carpenter --level 10 --allowances 3
```

This creates a new levequest called "Weekly Scrip Turn-in" for a level 10
Carpenter with 3 allowances available.

### Record a delivery turn-in

```bash
levequest deliver "Weekly Scrip Turn-in" "Copper Ingot" 5
```

This says you turned in 5 Copper Ingots.

### Record allowance usage

```bash
levequest use "Weekly Scrip Turn-in"
```

This spends one allowance. You can spend more than one at a time:

```bash
levequest use "Weekly Scrip Turn-in" 2
```

### Add a reward

```bash
levequest reward "Weekly Scrip Turn-in" --kind scrip --amount 12
```

Use `--kind gil` instead if the reward is gil.

### Mark the levequest complete

```bash
levequest complete "Weekly Scrip Turn-in"
```

A levequest can only be marked complete once every delivery has been turned in.

### See everything you are tracking

```bash
levequest list
```

To see only unfinished or only finished levequests:

```bash
levequest list --status pending
levequest list --status completed
```

### Show full details for one levequest

```bash
levequest show "Weekly Scrip Turn-in"
```

### Reset allowances after the weekly reset

```bash
levequest reset
```

This clears allowance usage for every tracked levequest so you start fresh.

### Remove a levequest you no longer track

```bash
levequest remove "Weekly Scrip Turn-in"
```

### Export your data

```bash
levequest export backup.json
```

This writes a copy of all your tracked levequests to `backup.json`. Use it for
backups or to share with friends.

### Run without installing

If you do not want to install the tool, you can run it directly:

```bash
python3 -m levequest_tracker list
python3 -m levequest_tracker add "Example" --job Botanist --level 5 --allowances 1
```

## Commands at a glance

| Command | What it does |
|---------|--------------|
| `add NAME --job JOB --level LVL --allowances N` | Track a new levequest |
| `list [--status pending|completed|all]` | List your tracked levequests |
| `show NAME` | Show full details for one levequest |
| `deliver NAME ITEM QTY` | Record a delivery turn-in |
| `use NAME [COUNT]` | Spend allowance(s) (default: 1) |
| `complete NAME` | Mark a levequest complete |
| `reward NAME --kind scrip|gil --amount N` | Add a reward |
| `reset` | Clear all weekly allowance usage |
| `remove NAME` | Remove a tracked levequest |
| `export FILE` | Export data to a JSON file |

## Storage

Your data lives in a local JSON file. By default it is `levequests.json` in the
folder where you run the command. Use `--data-file` to pick a different location:

```bash
levequest --data-file my_ffxiv_data.json list
```

No game assets are used or distributed. Nothing leaves your computer.

## Tests

The tests use Python's built-in `unittest`, so they run offline with nothing to
install:

```bash
python3 -m unittest discover -s tests -v
```

They cover allowance math, delivery tracking, completion rules, and data
round-trips.

## Credit

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and
open-source tools. Learn more at https://dylanasdale.github.io

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
