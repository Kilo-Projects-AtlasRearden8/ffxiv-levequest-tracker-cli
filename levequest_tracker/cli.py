"""Command-line interface for the FFXIV levequest tracker."""

from __future__ import annotations

import argparse
import sys
from typing import Optional, Sequence

from .models import Levequest, Tracker
from .storage import Storage


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="levequest",
        description="Track FFXIV levequest allowances, deliveries, and rewards locally.",
    )
    parser.add_argument(
        "--data-file",
        default="levequests.json",
        help="Path to the local JSON storage file (default: levequests.json)",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a new levequest to track")
    add_p.add_argument("name", help="Levequest name")
    add_p.add_argument("--job", required=True, help="Class or job (e.g. Carpenter)")
    add_p.add_argument("--level", type=int, required=True, help="Levequest level")
    add_p.add_argument(
        "--allowances", type=int, default=1, help="Allowances available (default: 1)"
    )

    list_p = sub.add_parser("list", help="List tracked levequests")
    list_p.add_argument(
        "--status", choices=["pending", "completed", "all"], default="all"
    )

    show_p = sub.add_parser("show", help="Show details for one levequest")
    show_p.add_argument("name")

    deliver_p = sub.add_parser("deliver", help="Record a delivery turn-in")
    deliver_p.add_argument("name")
    deliver_p.add_argument("item")
    deliver_p.add_argument("quantity", type=int)

    use_p = sub.add_parser("use", help="Record allowance usage")
    use_p.add_argument("name")
    use_p.add_argument("count", type=int, nargs="?", default=1)

    complete_p = sub.add_parser("complete", help="Mark a levequest complete")
    complete_p.add_argument("name")

    reward_p = sub.add_parser("reward", help="Add a reward to a levequest")
    reward_p.add_argument("name")
    reward_p.add_argument("--kind", choices=["scrip", "gil"], required=True)
    reward_p.add_argument("--amount", type=int, required=True)

    reset_p = sub.add_parser("reset", help="Reset all weekly allowances to unused")

    remove_p = sub.add_parser("remove", help="Remove a levequest")
    remove_p.add_argument("name")

    export_p = sub.add_parser("export", help="Export tracker data to a JSON file")
    export_p.add_argument("destination", help="Output JSON file path")

    return parser


def cmd_add(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    if tracker.find(args.name) is not None:
        print(f"Levequest '{args.name}' already exists.")
        return 1
    lv = Levequest(
        name=args.name,
        job=args.job,
        level=args.level,
        allowances_total=args.allowances,
    )
    tracker.add(lv)
    storage.save(tracker)
    print(f"Added levequest '{args.name}' ({args.job} {args.level}) with {args.allowances} allowance(s).")
    return 0


def cmd_list(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    levequests = tracker.levequests
    if args.status == "pending":
        levequests = tracker.pending()
    elif args.status == "completed":
        levequests = tracker.completed()
    if not levequests:
        print("No levequests found.")
        return 0
    for lv in levequests:
        remaining = lv.allowances_remaining
        done = "done" if lv.completed else "pending"
        print(
            f"{lv.name} | {lv.job} {lv.level} | "
            f"allowances {lv.allowances_used}/{lv.allowances_total} ({remaining} left) | "
            f"deliveries {sum(1 for d in lv.deliveries if d.delivered)}/{len(lv.deliveries)} | {done}"
        )
    return 0


def cmd_show(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    lv = tracker.find(args.name)
    if lv is None:
        print(f"Levequest '{args.name}' not found.")
        return 1
    print(f"Name: {lv.name}")
    print(f"Job/Level: {lv.job} {lv.level}")
    print(
        f"Allowances: {lv.allowances_used}/{lv.allowances_total} "
        f"({lv.allowances_remaining} remaining)"
    )
    print(f"Completed: {lv.completed}")
    if lv.completed_at:
        print(f"Completed at: {lv.completed_at}")
    print("Deliveries:")
    if not lv.deliveries:
        print("  (none)")
    for d in lv.deliveries:
        mark = "x" if d.delivered else " "
        print(f"  [{mark}] {d.item} x{d.quantity}" + (f" (turned in {d.delivered_at})" if d.delivered_at else ""))
    print("Rewards:")
    if not lv.rewards:
        print("  (none)")
    for r in lv.rewards:
        mark = "x" if r.claimed else " "
        print(f"  [{mark}] {r.kind} {r.amount}" + (f" (claimed {r.claimed_at})" if r.claimed_at else ""))
    return 0


def cmd_deliver(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    lv = tracker.find(args.name)
    if lv is None:
        print(f"Levequest '{args.name}' not found.")
        return 1
    lv.add_delivery(args.item, args.quantity).mark_delivered()
    storage.save(tracker)
    print(f"Turned in {args.item} x{args.quantity} for '{args.name}'.")
    return 0


def cmd_use(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    lv = tracker.find(args.name)
    if lv is None:
        print(f"Levequest '{args.name}' not found.")
        return 1
    count = args.count if isinstance(args.count, int) else 1
    lv.use_allowance(count)
    storage.save(tracker)
    print(f"Used {count} allowance(s) for '{args.name}' ({lv.allowances_remaining} left).")
    return 0


def cmd_complete(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    lv = tracker.find(args.name)
    if lv is None:
        print(f"Levequest '{args.name}' not found.")
        return 1
    try:
        lv.mark_complete()
    except ValueError as exc:
        print(f"Cannot complete: {exc}")
        return 1
    storage.save(tracker)
    print(f"Marked '{args.name}' complete.")
    return 0


def cmd_reward(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    lv = tracker.find(args.name)
    if lv is None:
        print(f"Levequest '{args.name}' not found.")
        return 1
    from .models import Reward

    lv.rewards.append(Reward(kind=args.kind, amount=args.amount))
    storage.save(tracker)
    print(f"Added reward {args.kind} {args.amount} to '{args.name}'.")
    return 0


def cmd_reset(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    count = 0
    for lv in tracker.levequests:
        if lv.allowances_used > 0:
            lv.allowances_used = 0
            count += 1
    storage.save(tracker)
    print(f"Reset allowances for {count} levequest(s).")
    return 0


def cmd_remove(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    if tracker.remove(args.name):
        storage.save(tracker)
        print(f"Removed '{args.name}'.")
        return 0
    print(f"Levequest '{args.name}' not found.")
    return 1


def cmd_export(args: argparse.Namespace, tracker: Tracker, storage: Storage) -> int:
    storage.export_copy(tracker, args.destination)
    print(f"Exported tracker data to {args.destination}.")
    return 0


COMMANDS = {
    "add": cmd_add,
    "list": cmd_list,
    "show": cmd_show,
    "deliver": cmd_deliver,
    "use": cmd_use,
    "complete": cmd_complete,
    "reward": cmd_reward,
    "reset": cmd_reset,
    "remove": cmd_remove,
    "export": cmd_export,
}


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    storage = Storage(args.data_file)
    tracker = storage.load()
    handler = COMMANDS[args.command]
    return handler(args, tracker, storage)


if __name__ == "__main__":
    sys.exit(main())
