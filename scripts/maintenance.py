"""Plan the next batch and regenerate the README from the local progress ledger."""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

if __package__:
    from . import judgments
    from .solutions import ROOT, check as check_solutions, discover, group_name
else:
    import judgments
    from solutions import ROOT, check as check_solutions, discover, group_name

BEGIN = "<!-- PROGRESS:START -->"
END = "<!-- PROGRESS:END -->"


def load_progress(root=ROOT):
    return json.loads((root / "progress.json").read_text(encoding="utf-8"))


def batch_ids(progress):
    return [
        number
        for batch in progress["batches"]
        for first, last in batch["ranges"]
        for number in range(first, last + 1)
    ]


def uncovered_ids(numbers, excluded, start, end):
    return [number for number in range(start, end + 1) if number not in numbers and number not in excluded]


def render_progress(progress, problems):
    numbers = {p.number for p in problems}
    locally_tested = set(batch_ids(progress))
    counts = Counter(group_name(n) for n in numbers)
    lines = [
        f"**{len(numbers)} distinct Python solutions** stored in this repository.",
        f"The forward review has reached problem **{progress['reviewed_through']}**.",
        f"New local-test batches contain **{len(locally_tested)} solutions**.",
        "",
        "| Problem IDs | Solutions |",
        "| --- | ---: |",
    ]
    for group, count in sorted(counts.items(), key=lambda pair: int(pair[0].split("~")[0])):
        # Some legacy high-number files are in the root; report their IDs,
        # even when no corresponding directory has been created.
        lines.append(f"| {group.replace('~', '–')} | {count} |")
    lines += [f"| **Total** | **{len(numbers)}** |", "", "Batch notes:"]
    for batch in progress["batches"]:
        label = ", ".join(str(a) if a == b else f"{a}–{b}" for a, b in batch["ranges"])
        lines.append(f"- [{label}]({batch['notes']})")
    return "\n".join(lines)


def validate_progress(progress, problems, root=ROOT):
    errors = []
    numbers = {p.number for p in problems}
    tested = batch_ids(progress)
    excluded = {int(n) for n in progress["excluded"]}
    if len(tested) != len(set(tested)):
        errors.append("Duplicate locally tested IDs in the batch ledger.")
    absent = sorted(set(tested) - numbers)
    if absent:
        errors.append(f"Locally tested IDs without solution files: {absent}")
    if excluded & numbers:
        errors.append(f"Excluded IDs already have solution files: {sorted(excluded & numbers)}")
    for number, entry in progress["excluded"].items():
        if entry["reason"] not in {"premium", "non-python"} or not entry.get("source"):
            errors.append(f"Exclusion {number} needs a supported reason and source.")
    start, end = progress["forward_start"], progress["reviewed_through"]
    if start < 1 or end < start - 1:
        errors.append("Invalid forward review bounds.")
    else:
        gaps = uncovered_ids(numbers, excluded, start, end)
        if gaps:
            errors.append(f"Unclassified IDs before the review frontier: {gaps}")
    for batch in progress["batches"]:
        notes = root / batch["notes"]
        tests = root / batch["tests"]
        if not notes.is_file():
            errors.append(f"Missing batch notes: {notes}")
        if not tests.is_file():
            errors.append(f"Missing batch test file: {tests}")
            continue
        methods = {int(n) for n in re.findall(r"^\s*def test_(\d+)\(", tests.read_text(encoding="utf-8"), re.M)}
        expected = {n for first, last in batch["ranges"] for n in range(first, last + 1)}
        if expected - methods:
            errors.append(f"{tests.name}: missing named test methods for {sorted(expected - methods)}")
    return errors


def updated_readme(readme, progress, problems):
    if readme.count(BEGIN) != 1 or readme.count(END) != 1:
        raise ValueError("README must contain exactly one progress marker pair.")
    before, remainder = readme.split(BEGIN, 1)
    _, after = remainder.split(END, 1)
    return before + BEGIN + "\n" + render_progress(progress, problems) + "\n" + END + after


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    forward = commands.add_parser("next", help="plan the next numeric batch; verify accessibility separately")
    forward.add_argument("--count", type=int, default=20)
    forward.add_argument("--through", type=int, help="optional latest officially confirmed ID")
    backfill = commands.add_parser("backfill", help="list earlier unclassified absent IDs")
    backfill.add_argument("--count", type=int, default=20)
    commands.add_parser("sync-readme", help="regenerate the README progress section")
    commands.add_parser("check", help="validate solution files, ledger and README consistency")
    args = parser.parse_args(argv)
    progress = load_progress()
    problems = discover()
    numbers = {p.number for p in problems}
    excluded = {int(n) for n in progress["excluded"]}

    if args.command in {"next", "backfill"}:
        if args.count < 1:
            parser.error("--count must be positive")
        if args.command == "next":
            start = progress["reviewed_through"] + 1
            end = start + args.count - 1
            if args.through is not None:
                end = min(end, args.through)
            if end < start:
                print("No forward IDs within the supplied limit. Review earlier gaps using backfill.")
                return 0
            print(f"Review range: {start}-{end}")
            candidates = uncovered_ids(numbers, excluded, start, end)
        else:
            candidates = uncovered_ids(numbers, excluded, 1, progress["reviewed_through"])[:args.count]
            print("Earlier absent IDs requiring classification:")
        print(" ".join(map(str, candidates)) or "(none)")
        print("Confirm official availability; only record evidence-backed exclusions.")
        return 0

    errors = check_solutions(problems) + validate_progress(progress, problems)
    try:
        data = judgments.load_accepted()
        unknown = set(map(int, data)) - set(batch_ids(progress))
        if unknown:
            errors.append(f"Verdicts outside the tested catalog: {sorted(unknown)}")
        current = judgments.current_accepted(data, problems)
        report = judgments.render_report(current)
        report_path = ROOT / "docs/online-judge.md"
        if args.command == "check" and (not report_path.exists() or report_path.read_text(encoding="utf-8") != report):
            errors.append("Online report is stale. Run maintenance.py sync-readme to refresh source hashes.")
        if (ROOT / ".judge/pending.json").exists():
            errors.append("Incomplete verdict update. Retry record_judgments.py first.")
    except (ValueError, OSError, TypeError) as exc:
        errors.append(str(exc))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    path = ROOT / "README.md"
    previous = path.read_text(encoding="utf-8")
    new = updated_readme(previous, progress, problems)

    if args.command == "sync-readme":
        with judgments.judge_lock(ROOT):
            current = judgments.current_accepted(judgments.load_accepted(), problems)
            judgments.atomic_write(report_path, judgments.render_report(current))
            if previous != new:
                judgments.atomic_write(path, new)
        print(f"README synchronized: {len(numbers)} solution IDs.")
    elif previous != new:
        print("README progress is stale. Run maintenance.py sync-readme.", file=sys.stderr)
        return 1
    else:
        print(f"OK: {len(numbers)} solution IDs, {len(batch_ids(progress))} locally tested batch IDs, review through {progress['reviewed_through']}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
