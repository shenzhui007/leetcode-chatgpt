"""Plan the next batch and regenerate the README from the local progress ledger."""

import argparse
import json
import sys

if __package__:
    from . import judgments, catalog, dashboard
    from .solutions import ROOT, check as check_solutions, discover
else:
    import judgments, catalog, dashboard
    from solutions import ROOT, check as check_solutions, discover

BEGIN = "<!-- PROGRESS:START -->"
END = "<!-- PROGRESS:END -->"


def load_progress(root=ROOT):
    return json.loads((root / "progress.json").read_text(encoding="utf-8"))


def batch_ids(progress):
    return [
        number
        for batch in catalog.test_groups(progress)
        for first, last in batch["ranges"]
        for number in range(first, last + 1)
    ]


def uncovered_ids(numbers, excluded, start, end):
    return [number for number in range(start, end + 1) if number not in numbers and number not in excluded]


def render_progress(progress, problems, *, root=ROOT, metadata=None, current=None):
    if metadata is None:
        metadata = catalog.load_catalog(root)
    if current is None:
        current = judgments.current_accepted(judgments.load_accepted(root), problems)
    return dashboard.render_dashboard(progress, problems, metadata, current)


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
    for batch in catalog.test_groups(progress):
        if "notes" in batch and not (root / batch["notes"]).is_file():
            errors.append(f"Missing batch notes: {batch['notes']}")
        if any(first < 1 or last < first for first, last in batch["ranges"]):
            errors.append(f"Invalid ID range in {batch['tests']}")
        expected = {n for first, last in batch["ranges"] for n in range(first, last + 1)}
        errors.extend(catalog.check_tests(root / batch["tests"], expected))
    if numbers - set(tested):
        errors.append(f"Solutions without registered tests: {sorted(numbers - set(tested))}")
    try:
        metadata = catalog.load_catalog(root)
        if numbers != set(metadata):
            errors.append(f"Catalog and source IDs differ: {sorted(numbers ^ set(metadata))}")
        if not errors:
            judgments.problem_slugs(root, progress)
    except (OSError, ValueError) as exc:
        errors.append(str(exc))
    return errors


def updated_readme(readme, progress, problems, **kwargs):
    if readme.count(BEGIN) != 1 or readme.count(END) != 1:
        raise ValueError("README must contain exactly one progress marker pair.")
    before, remainder = readme.split(BEGIN, 1)
    _, after = remainder.split(END, 1)
    return before + BEGIN + "\n" + render_progress(progress, problems, **kwargs) + "\n" + END + after


def generated_files(root, progress, problems, current):
    files = {root / "docs/online-judge.md": judgments.render_report(current)}
    readme = root / "README.md"
    if readme.is_file():
        metadata = catalog.load_catalog(root)
        files[readme] = updated_readme(
            readme.read_text(encoding="utf-8"), progress, problems,
            root=root, metadata=metadata, current=current,
        )
        files[root / "docs/topics.md"] = dashboard.render_topics(problems, metadata)
        files[root / "docs/batches.md"] = dashboard.render_batches(progress)
        files[root / "docs/complexity.md"] = dashboard.render_complexities(root, progress)
    return files


def refresh_reports(files, *, check=False):
    """Call under judge_lock when publishing. Skip unchanged files."""
    stale = []
    for path, expected in files.items():
        if not path.is_file() or path.read_text(encoding="utf-8") != expected:
            if check:
                stale.append(f"{path.name} is stale. Run maintenance.py sync-readme.")
            else:
                judgments.atomic_write(path, expected)
    return stale


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    forward = commands.add_parser("next", help="plan the next numeric batch; verify accessibility separately")
    forward.add_argument("--count", type=int, default=20)
    forward.add_argument("--through", type=int, help="optional latest officially confirmed ID")
    backfill = commands.add_parser("backfill", help="list earlier unclassified absent IDs")
    backfill.add_argument("--count", type=int, default=20)
    commands.add_parser("sync-readme", help="regenerate the README, indexes and verdict report")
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
    if not (ROOT / "README.md").is_file():
        errors.append("Missing README.md")
    if not errors:
        try:
            with judgments.judge_lock(ROOT):
                if (ROOT / ".judge/pending.json").exists():
                    raise ValueError("Incomplete verdict update. Run record_judgments.py --replay.")
                data = judgments.load_accepted()
                unknown = set(map(int, data)) - set(batch_ids(progress))
                if unknown:
                    raise ValueError(f"Verdicts outside the tested catalog: {sorted(unknown)}")
                current = judgments.current_accepted(data, problems)
                files = generated_files(ROOT, progress, problems, current)
                errors.extend(refresh_reports(files, check=args.command == "check"))
        except (ValueError, OSError, TypeError, KeyError) as exc:
            errors.append(str(exc))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    action = "Synchronized" if args.command == "sync-readme" else "OK"
    print(f"{action}: {len(numbers)} solution IDs, {len(batch_ids(progress))} locally tested, "
          f"{len(current)} current Accepted verdicts, review through {progress['reviewed_through']}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
