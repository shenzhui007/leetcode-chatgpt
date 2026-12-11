"""Export locally tested, not-yet-verified source for the official browser editor."""

import argparse
import hashlib
import json
import re

if __package__:
    from .solutions import ROOT, discover
    from .maintenance import load_progress, batch_ids
    from .record_judgments import fnv1a
else:
    from solutions import ROOT, discover
    from maintenance import load_progress, batch_ids
    from record_judgments import fnv1a


def submission_queue(start, end, root=ROOT):
    progress = load_progress(root)
    tested = set(batch_ids(progress))
    files = {p.number: p.path for p in discover(root)}
    latest = root / "judge-results.local.json"
    accepted = json.loads(latest.read_text(encoding="utf-8")) if latest.is_file() else {}
    slugs = {}
    for batch in progress["batches"]:
        notes = (root / batch["notes"]).read_text(encoding="utf-8")
        for id_, slug in re.findall(r"\[(\d+)\. [^\]]+\]\(https://leetcode\.com/problems/([a-z0-9-]+)/?\)", notes):
            slugs[int(id_)] = slug
    entries = []
    for number in range(start, end + 1):
        if number not in tested:
            continue
        if number not in slugs:
            raise ValueError(f"No verified official link for problem {number}")
        raw = files[number].read_bytes()
        previous = accepted.get(str(number), {})
        if previous.get("status") == "Accepted" and previous.get("source_sha256") == hashlib.sha256(raw).hexdigest():
            continue
        entries.append([number, slugs[number], len(raw), fnv1a(raw), raw.decode("utf-8")])
    return entries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    if args.start < 1 or args.end < args.start:
        parser.error("expected 1 <= start <= end")
    print(json.dumps(submission_queue(args.start, args.end), ensure_ascii=True))
