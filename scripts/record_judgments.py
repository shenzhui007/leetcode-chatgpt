"""Record browser-observed LeetCode judgments, tied to exact local source."""

import argparse
import hashlib
import json
import re
import sys
from datetime import date as calendar_date
from pathlib import Path

if __package__:
    from . import judge_events, judgments
    from .maintenance import batch_ids, generated_files, load_progress, refresh_reports
    from .solutions import ROOT, discover
else:
    import judge_events
    import judgments
    from maintenance import batch_ids, generated_files, load_progress, refresh_reports
    from solutions import ROOT, discover

fnv1a = judgments.fnv1a


def validate_rows(rows, date, paths, slugs, state):
    if calendar_date.fromisoformat(date).isoformat() != date:
        raise ValueError("Expected a date in YYYY-MM-DD form")
    changes = {}
    for row in rows:
        number, tests, slug, submission, fingerprint, length, *extra = row
        if type(number) is not int or len(extra) > 1:
            raise ValueError("Invalid receipt format")
        metrics = extra[0] if extra else {}
        if not isinstance(metrics, dict) or set(metrics) - {"runtime_ms", "memory_mb"}:
            raise ValueError(f"Unexpected performance fields for {number}")
        judgments.validate_metrics(metrics, number)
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
        digest = hashlib.sha256(raw).hexdigest()
        changes[str(number)] = {
            **judge_events.metrics(state, number, digest),
            **metrics,
            "status": "Accepted",
            "date": date,
            "language": "Python3",
            "testcases_passed": passed,
            "testcases_total": total,
            "submission_url": f"https://leetcode.com/problems/{slug}/submissions/{submission}/",
            "source_sha256": digest,
        }
    return changes


def publish(root, changes, problems):
    public = judgments.load_accepted(root)
    receipts = root / "judge-results.local.json"
    private = json.loads(receipts.read_text(encoding="utf-8")) if receipts.exists() else {}
    for key, entry in changes.items():
        if private.get(key, {}).get("submission_url") == entry["submission_url"]:
            if private[key]["source_sha256"] != entry["source_sha256"]:
                raise ValueError(f"Conflicting source for the same submission to {key}")
            entry = {**entry, **private[key]}
        previous = public.get(key, {})
        same_version = previous.get("source_sha256") == entry["source_sha256"]
        if same_version:
            for field in ("attempts", "fixes", "runtime_ms", "memory_mb"):
                if field in previous and field not in entry:
                    entry[field] = previous[field]
        private[key] = entry
        public[key] = {
            "date": entry["date"],
            "testcases": entry["testcases_passed"],
            "source_sha256": entry["source_sha256"],
        }
        for field in ("runtime_ms", "memory_mb", "attempts", "fixes"):
            if field in entry:
                public[key][field] = entry[field]
    current = judgments.current_accepted(public, problems)
    reports = generated_files(root, load_progress(root), problems, current)
    judgments.atomic_write(receipts, json.dumps(private, indent=2, sort_keys=True) + "\n", private=True)
    ordered = dict(sorted(public.items(), key=lambda item: int(item[0])))
    judgments.atomic_write(root / "judgments.json", json.dumps(ordered, indent=2) + "\n")
    refresh_reports(reports)
    judge_events.finish(root, changes)
    return len(current)


def record(source, date, root=ROOT):
    rows = json.loads(sys.stdin.read() if source == "-" else Path(source).read_text(encoding="utf-8")) if source else []
    if isinstance(rows, dict):
        return record_browser(rows, date, root)
    return record_rows(rows, date, root)


def record_browser(outcome, date, root=ROOT):
    """Ingest one browser result. An interrupted import can be safely retried."""
    number, token, status = outcome["id"], outcome["token"], outcome["status"]
    if type(number) is not int or type(outcome.get("submitted")) is not bool:
        raise ValueError("Invalid browser outcome")
    job = judge_events.read_state(root)["jobs"].get(str(number))
    if not job or token != job["token"]:
        raise ValueError("No matching reservation")
    if status not in judge_events.FAILURES | judge_events.PAUSES | {"unknown", "sample_failed", "Accepted"}:
        raise ValueError("Unexpected browser status")
    if status == "Accepted":
        row = outcome["receipt"]
        if row[0] != number:
            raise ValueError("Receipt does not match reservation")
        return record_rows([row], date, root, outcome=outcome)
    if outcome["submitted"] and job["status"] == "claimed" and status != "sample_failed":
        judge_events.observe(root, number, token, "submitted")
    judge_events.observe(root, number, token, status, outcome.get("wait"))
    print(f"Recorded browser status for {number}: {status}.")


def record_rows(rows, date, root=ROOT, *, outcome=None):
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
        if not rows:
            return
        state = judge_events.read_state(root)
        if outcome:
            number = outcome["id"]
            job = state["jobs"].get(str(number))
            if (not job or job["token"] != outcome["token"] or number not in paths
                    or job["sha256"] != hashlib.sha256(paths[number].read_bytes()).hexdigest()):
                raise ValueError("Reservation or source has changed")
            if outcome["submitted"] and job["status"] == "claimed":
                # Derive counts only after binding this result to its reserved version.
                # Save the event once all receipt fields have been validated.
                judge_events.transition(state, number, job, "submitted")
        changes = validate_rows(rows, date, paths, judgments.problem_slugs(root, progress), state)
        judgments.load_accepted(root)
        if outcome:
            judge_events.save_state(root, state)
        judgments.atomic_write(pending, json.dumps(changes), private=True)
        count = publish(root, changes, problems)
        pending.unlink()
    print(f"Recorded {count} current-file Accepted judgments.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipts", nargs="?", help="JSON UI result or array of receipts. Use - for stdin")
    parser.add_argument("--date")
    parser.add_argument("--replay", action="store_true", help="Finish an interrupted update")
    args = parser.parse_args()
    if args.replay and (args.receipts or args.date):
        parser.error("--replay takes no other arguments")
    if not args.replay and not (args.receipts and args.date):
        parser.error("provide receipts and --date or use --replay")
    record(args.receipts, args.date)
