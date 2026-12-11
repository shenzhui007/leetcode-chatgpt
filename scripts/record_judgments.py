"""Record browser-observed LeetCode judgments, tied to exact local source."""

import argparse
import hashlib
import json
import re
from datetime import date as calendar_date
from pathlib import Path

if __package__:
    from . import judgments
    from .maintenance import batch_ids, load_progress
    from .solutions import ROOT, discover
else:
    import judgments
    from maintenance import batch_ids, load_progress
    from solutions import ROOT, discover

fnv1a = judgments.fnv1a


def validate_rows(rows, date, paths, slugs):
    calendar_date.fromisoformat(date)
    changes = {}
    for number, tests, slug, submission, fingerprint, length in rows:
        if number not in paths or not slug or slugs.get(number) != slug:
            raise ValueError(f"Unverified problem or slug for {number}")
        if not re.fullmatch(r"[1-9][0-9]*", str(submission)):
            raise ValueError(f"Invalid submission ID for {number}")
        raw = paths[number].read_bytes()
        if len(raw) != length or fnv1a(raw) != fingerprint:
            raise ValueError(f"Code fingerprint mismatch for {number}")
        passed, total = [int(x.strip()) for x in tests.split("/")]
        if not 0 < passed == total:
            raise ValueError(f"No complete Accepted testcase result for {number}")
        if str(number) in changes:
            raise ValueError(f"Duplicate receipt for {number}")
        changes[str(number)] = {
            "status": "Accepted",
            "date": date,
            "language": "Python3",
            "testcases_passed": passed,
            "testcases_total": total,
            "submission_url": f"https://leetcode.com/problems/{slug}/submissions/{submission}/",
            "source_sha256": hashlib.sha256(raw).hexdigest(),
        }
    return changes


def publish(root, changes, problems):
    public = judgments.load_accepted(root)
    receipts = root / "judge-results.local.json"
    private = json.loads(receipts.read_text(encoding="utf-8")) if receipts.exists() else {}
    for key, entry in changes.items():
        private[key] = entry
        public[key] = {
            "date": entry["date"],
            "testcases": entry["testcases_passed"],
            "source_sha256": entry["source_sha256"],
        }
    current = judgments.current_accepted(public, problems)
    judgments.atomic_write(receipts, json.dumps(private, indent=2, sort_keys=True) + "\n", private=True)
    ordered = dict(sorted(public.items(), key=lambda item: int(item[0])))
    judgments.atomic_write(root / "judgments.json", json.dumps(ordered, indent=2) + "\n")
    judgments.atomic_write(root / "docs/online-judge.md", judgments.render_report(current))
    return len(current)


def record(source, date, root=ROOT):
    rows = json.loads(Path(source).read_text(encoding="utf-8"))
    with judgments.judge_lock(root):
        problems = discover(root)
        progress = load_progress(root)
        tested = set(batch_ids(progress))
        paths = {p.number: p.path for p in problems if p.number in tested}
        pending = root / ".judge" / "pending.json"
        # A failed multi-file update is replayed under the same lock on retry.
        if pending.exists():
            publish(root, json.loads(pending.read_text(encoding="utf-8")), problems)
            pending.unlink()
        changes = validate_rows(rows, date, paths, judgments.problem_slugs(root, progress))
        judgments.load_accepted(root)
        judgments.atomic_write(pending, json.dumps(changes), private=True)
        count = publish(root, changes, problems)
        pending.unlink()
    print(f"Recorded {count} current-file Accepted judgments.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipts", help="JSON array of verified UI receipts")
    parser.add_argument("--date", required=True)
    args = parser.parse_args()
    record(args.receipts, args.date)
