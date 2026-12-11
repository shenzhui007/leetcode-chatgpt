"""Record browser-observed LeetCode judgments, tied to exact local source."""

import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from .solutions import ROOT, discover
else:
    from solutions import ROOT, discover


def fnv1a(data):
    value = 2166136261
    for byte in data:
        value = ((value ^ byte) * 16777619) & 0xffffffff
    return f"{value:08x}"


def record(source, date):
    receipts = ROOT / "judge-results.local.json"
    data = json.loads(receipts.read_text(encoding="utf-8")) if receipts.is_file() else {}
    paths = {p.number:p.path for p in discover()}
    rows = json.loads(Path(source).read_text(encoding="utf-8"))
    for number, tests, slug, submission, fingerprint, length in rows:
        raw = paths[number].read_bytes()
        if len(raw) != length or fnv1a(raw) != fingerprint:
            raise ValueError(f"Code fingerprint mismatch for {number}")
        passed, total = [int(x.strip()) for x in tests.split("/")]
        if not 0 < passed == total:
            raise ValueError(f"No complete Accepted testcase result for {number}")
        data[str(number)] = {
            "status": "Accepted",
            "date": date,
            "language": "Python3",
            "testcases_passed": passed,
            "testcases_total": total,
            "submission_url": f"https://leetcode.com/problems/{slug}/submissions/{submission}/",
            "source_sha256": hashlib.sha256(raw).hexdigest(),
        }
    receipts.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    current = {int(k):v for k,v in data.items() if int(k) in paths and v["status"] == "Accepted" and v["source_sha256"] == hashlib.sha256(paths[int(k)].read_bytes()).hexdigest()}
    report = [
        "# LeetCode online verification",
        "",
        "The following Python3 solutions were actually submitted and returned Accepted",
        "in the official LeetCode interface. The source versions were verified against",
        "the local files. Account-linked submission URLs are stored separately in the",
        "ignored local file `judge-results.local.json` (not for public release).",
        "",
        f"**{len(current)} current solution files have a recorded Accepted verdict.**",
        "",
        "| Problem ID | Verdict | Testcases | Date | Source SHA-256 |",
        "| ---: | --- | ---: | --- | --- |",
    ]
    for number, entry in sorted(current.items()):
        report.append(f"| {number} | Accepted | {entry['testcases_passed']}/{entry['testcases_total']} | {entry['date']} | `{entry['source_sha256']}` |")
    report += ["", "Other locally tested solutions do not yet have an online verdict recorded here."]
    (ROOT / "docs/online-judge.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Recorded {len(current)} current-file Accepted judgments.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipts", help="JSON array of verified UI receipts")
    parser.add_argument("--date", required=True)
    args = parser.parse_args()
    record(args.receipts, args.date)
