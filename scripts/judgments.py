"""Shared, account-independent index of observed Python3 Accepted verdicts."""

import hashlib
import json
import math
import os
import re
import tempfile
from contextlib import contextmanager
from datetime import date
from pathlib import Path

if __package__:
    from .catalog import load_catalog, test_groups
    from .solutions import ROOT
else:
    from catalog import load_catalog, test_groups
    from solutions import ROOT


def fnv1a(data):
    value = 2166136261
    for byte in data:
        value = ((value ^ byte) * 16777619) & 0xffffffff
    return f"{value:08x}"


def atomic_write(path, content, *, private=False):
    """A reader always sees a complete version, even if a write fails."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".judge-tmp-", delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(content.encode("utf-8"))
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        if not private:
            temporary.chmod(0o644)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def judge_lock(root):
    """Serialize the read, merge and publication of a batch across processes."""
    folder = root / ".judge"
    folder.mkdir(exist_ok=True, mode=0o700)
    with (folder / "writer.lock").open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def _distinct_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate verdict key: {key}")
        result[key] = value
    return result


def load_accepted(root=ROOT):
    path = root / "judgments.json"
    if not path.is_file():
        raise ValueError("Missing judgments.json. Restore the tracked verdicts before continuing.")
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_distinct_keys)
    if not isinstance(data, dict):
        raise ValueError("Expected a verdict index keyed by problem ID")
    for number, entry in data.items():
        if not re.fullmatch(r"[1-9][0-9]*", number) or not isinstance(entry, dict):
            raise ValueError(f"Invalid verdict for {number}")
        required = {"date", "testcases", "source_sha256"}
        optional = {"attempts", "fixes", "runtime_ms", "memory_mb"}
        if not required <= set(entry) <= required | optional:
            raise ValueError(f"Unexpected public verdict fields for {number}")
        if type(entry["testcases"]) is not int or entry["testcases"] <= 0:
            raise ValueError(f"Invalid test count for {number}")
        if not isinstance(entry["source_sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", entry["source_sha256"]):
            raise ValueError(f"Invalid source digest for {number}")
        if not isinstance(entry["date"], str) or date.fromisoformat(entry["date"]).isoformat() != entry["date"]:
            raise ValueError(f"Invalid verdict date for {number}")
        validate_metrics(entry, number)
    return data


def validate_metrics(entry, number):
    if "attempts" in entry or "fixes" in entry:
        attempts, fixes = entry.get("attempts"), entry.get("fixes")
        if type(attempts) is not int or type(fixes) is not int or not 0 <= fixes < attempts:
            raise ValueError(f"Invalid attempt counts for {number}")
    for key in ("runtime_ms", "memory_mb"):
        if key in entry:
            value = entry[key]
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                raise ValueError(f"Invalid {key} for {number}")


def current_accepted(data, problems):
    current = {}
    for problem in problems:
        entry = data.get(str(problem.number))
        if entry and entry["source_sha256"] == hashlib.sha256(problem.path.read_bytes()).hexdigest():
            current[problem.number] = entry
    return current


def render_report(current):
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
        total = entry["testcases"]
        report.append(f"| {number} | Accepted | {total}/{total} | {entry['date']} | `{entry['source_sha256']}` |")
    report += ["", "Other locally tested solutions do not yet have an online verdict recorded here."]
    fields = ("attempts", "fixes", "runtime_ms", "memory_mb")
    measured = [(n, row) for n, row in sorted(current.items()) if set(fields) & row.keys()]
    if measured:
        report += [
            "", "## Observed submissions and performance", "",
            "Counts cover tracked judge verdicts only. A dash indicates an unavailable measurement.", "",
            "| Problem ID | Attempts | Fixes | Runtime (ms) | Memory (MB) |",
            "| ---: | ---: | ---: | ---: | ---: |",
        ]
        for number, row in measured:
            values = " | ".join(str(row.get(field, "—")) for field in fields)
            report.append(f"| {number} | {values} |")
    return "\n".join(report) + "\n"


def problem_slugs(root, progress):
    slugs = {}
    if (root / "catalog.csv").is_file():
        slugs = {number: entry["slug"] for number, entry in load_catalog(root).items()}
    for batch in test_groups(progress):
        if not batch.get("notes"):
            continue
        notes = (root / batch["notes"]).read_text(encoding="utf-8")
        for number, slug in re.findall(r"\[(\d+)\. [^\]]+\]\(https://leetcode\.com/problems/([a-z0-9-]+)/?\)", notes):
            number = int(number)
            if number in slugs and slugs[number] != slug:
                raise ValueError(f"Conflicting problem links for {number}")
            slugs[number] = slug
    return slugs
