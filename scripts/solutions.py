"""Inspect the original extensionless Python solution files (stdlib only)."""

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOLUTION = re.compile(r"([1-9]\d*)\. (.+)")
RANGE = re.compile(r"(\d{4,})~(\d{4,})")


@dataclass(frozen=True)
class Problem:
    number: int
    title: str
    path: Path


def discover(root=ROOT):
    """Include legacy root-level solutions and numbered range directories."""
    root = Path(root)
    paths = list(root.iterdir())
    candidates = [path for path in paths if path.is_file()]
    for path in paths:
        if path.is_dir() and RANGE.fullmatch(path.name):
            candidates.extend(p for p in path.iterdir() if p.is_file())

    problems = []
    for path in candidates:
        match = SOLUTION.fullmatch(path.name)
        if match:
            problems.append(Problem(int(match[1]), match[2], path))
    return sorted(problems, key=lambda p: (p.number, str(p.path)))


def check(problems):
    """Check duplicate IDs, directory ranges and Python compilation."""
    errors = []
    for number, count in sorted(Counter(p.number for p in problems).items()):
        if count > 1:
            errors.append(f"Duplicate problem number: {number}")
    for problem in problems:
        folder = RANGE.fullmatch(problem.path.parent.name)
        if folder and not int(folder[1]) <= problem.number <= int(folder[2]):
            errors.append(f"{problem.path}: number outside folder range")
        try:
            compile(problem.path.read_bytes(), str(problem.path), "exec")
        except (OSError, SyntaxError, ValueError) as exc:
            errors.append(f"{problem.path}: {exc}")
    if not problems:
        errors.append("No solution files found")
    return errors


def group_name(number):
    start = (number - 1) // 100 * 100 + 1
    return f"{start:04d}~{start + 99:04d}"


def missing(problems, start, end):
    present = {problem.number for problem in problems}
    return [number for number in range(start, end + 1) if number not in present]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("stats", help="count distinct IDs by hundred")
    commands.add_parser("check", help="compile every solution without executing it")
    listing = commands.add_parser("list", help="list solution paths by ID")
    listing.add_argument("--start", type=int, default=1)
    listing.add_argument("--end", type=int)
    gaps = commands.add_parser("missing", help="list absent IDs, not just free problems")
    gaps.add_argument("start", type=int)
    gaps.add_argument("end", type=int)

    args = parser.parse_args(argv)
    problems = discover()

    if args.command == "check":
        errors = check(problems)
        for error in errors:
            print(error, file=sys.stderr)
        if errors:
            return 1
        print(f"OK: {len(problems)} distinct solution files compile.")
        return 0

    if args.command == "stats":
        numbers = {problem.number for problem in problems}
        print(f"Distinct problem IDs: {len(numbers)}")
        print(f"Solution files: {len(problems)}")
        for group, count in sorted(Counter(map(group_name, numbers)).items()):
            print(f"{group}: {count}")
        return 0

    if args.start < 1 or (args.end is not None and args.end < args.start):
        parser.error("expected 1 <= start <= end")

    if args.command == "list":
        for problem in problems:
            if problem.number >= args.start and (args.end is None or problem.number <= args.end):
                print(f"{problem.path.relative_to(ROOT)}")
    else:
        absent = missing(problems, args.start, args.end)
        print(f"Missing IDs in {args.start}-{args.end}: {len(absent)}")
        print(" ".join(map(str, absent)) or "(none)")
        print("Note: gaps can be premium, non-Python, or unfinished problems.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
