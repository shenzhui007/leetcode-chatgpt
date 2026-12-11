"""Export tested Python3 source for the authenticated LeetCode browser editor."""

import argparse
import hashlib
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__:
    from . import judge_events
    from .catalog import test_modules
    from .solutions import ROOT, discover
    from .maintenance import load_progress, batch_ids
    from .judgments import fnv1a, load_accepted, problem_slugs
else:
    import judge_events
    from catalog import test_modules
    from solutions import ROOT, discover
    from maintenance import load_progress, batch_ids
    from judgments import fnv1a, load_accepted, problem_slugs


def submission_queue(start, end, root=ROOT, *, ready_only=False):
    progress = load_progress(root)
    tested = set(batch_ids(progress))
    files = {p.number: p.path for p in discover(root)}
    if (root / ".judge/pending.json").exists():
        raise ValueError("Incomplete verdict update. Retry record_judgments.py first.")
    accepted = load_accepted(root)
    slugs = problem_slugs(root, progress)
    jobs = judge_events.read_state(root)["jobs"] if ready_only else {}
    entries = []
    for number in range(start, end + 1):
        if number not in tested:
            continue
        if number not in slugs:
            raise ValueError(f"No verified official link for problem {number}")
        raw = files[number].read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if accepted.get(str(number), {}).get("source_sha256") == digest:
            continue
        if not judge_events.can_claim(jobs.get(str(number)), digest):
            continue
        entries.append([number, slugs[number], len(raw), fnv1a(raw), raw.decode("utf-8")])
    return entries


def prepare(entries, root, workers):
    """Run only the required modules in independent Python interpreters."""
    modules = test_modules(load_progress(root))
    selected = sorted({modules[row[0]] for row in entries})

    def test_module(path):
        module = ".".join(Path(path).with_suffix("").parts)
        subprocess.run([sys.executable, "-B", "-m", "unittest", "-q", module], cwd=root, check=True)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(test_module, selected))
    paths = {p.number: p.path for p in discover(root)}
    for number, _, _, _, code in entries:
        if paths[number].read_bytes() != code.encode("utf-8"):
            raise ValueError(f"Source changed during testing for {number}. Prepare the queue again.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true", help="Retest eligible modules before export")
    mode.add_argument("--claim", action="store_true", help="Retest and reserve work for the browser")
    mode.add_argument("--status", action="store_true", help="Show outstanding jobs without their source")
    parser.add_argument("--limit", type=int, help="Maximum entries to export (default 1 when reserving)")
    parser.add_argument("--workers", type=int, default=4, help="Parallel local test processes")
    args = parser.parse_args()
    if args.start < 1 or args.end < args.start or args.workers < 1 or (args.limit is not None and args.limit < 1):
        parser.error("expected 1 <= start <= end and positive workers and limit")
    entries = submission_queue(args.start, args.end, ready_only=args.prepare or args.claim)
    if args.claim and args.limit is None:
        args.limit = 1
    if args.claim:
        # A competing worker may take the first candidate while tests run.
        # Test further candidates only if no reservation was obtained.
        for start in range(0, len(entries), args.limit):
            candidates = entries[start:start + args.limit]
            prepare(candidates, ROOT, args.workers)
            claimed = judge_events.reserve(ROOT, candidates, args.limit)
            if claimed:
                print(json.dumps(claimed, ensure_ascii=True))
                return
        print("[]")
        return
    entries = entries[:args.limit]
    if args.status:
        state = judge_events.read_state(ROOT)
        entries = [{"id": row[0], **state["jobs"].get(str(row[0]), {"status": "ready"})} for row in entries]
    if args.prepare:
        prepare(entries, ROOT, args.workers)
    print(json.dumps(entries, ensure_ascii=True))


if __name__ == "__main__":
    main()
