"""Render the README summary and navigation pages from the local ledgers."""

import re
from collections import Counter, defaultdict
from pathlib import PurePosixPath
from posixpath import relpath
from statistics import median
from urllib.parse import quote

if __package__:
    from .catalog import test_groups, test_modules
    from .solutions import RANGE, group_name
else:
    from catalog import test_groups, test_modules
    from solutions import RANGE, group_name


DIFFICULTIES = ("Easy", "Medium", "Hard")


def _coverage(count, total):
    return f"{count:,} ({count / total:.1%})" if total else "—"


def _observations(entries):
    """Only use measured fields, each with its own sample size."""
    attempts = [row["attempts"] for row in entries if "attempts" in row]
    fixes = [row["fixes"] for row in entries if "fixes" in row]
    lines = []
    if attempts:
        first = attempts.count(1)
        lines.append(
            f"Among accepted solutions with attempt counts, {first:,} of {len(attempts):,} "
            f"({first / len(attempts):.1%}) passed on the first tracked submission."
        )
    else:
        lines.append("First-attempt success is unknown because submission counts are missing.")
    if fixes:
        lines.append(f"Recorded fixes after failures total {sum(fixes):,} (n = {len(fixes):,}).")
    for field, label, unit in (("runtime_ms", "runtime", "ms"), ("memory_mb", "memory use", "MB")):
        values = [row[field] for row in entries if field in row]
        if values:
            lines.append(f"Median {label} was {median(values):g} {unit} (n = {len(values):,}).")
    return lines


def _timeline(added, accepted):
    """Show daily counts in the latest month and monthly totals before that."""
    recorded = [day for day in added + accepted if day]
    if not recorded:
        return []
    latest_month = max(recorded)[:7]

    def periods(dates):
        return Counter(day if day.startswith(latest_month) else day[:7] for day in dates if day)

    commits, verdicts = periods(added), periods(accepted)
    lines = [
        "### Timeline",
        "",
        "| Period | Solutions added to Git | Accepted verdicts for current files |",
        "| --- | ---: | ---: |",
    ]
    for date in sorted(commits.keys() | verdicts.keys(), reverse=True):
        lines.append(f"| {date} | {commits[date]:,} | {verdicts[date]:,} |")
    undated = added.count("")
    if undated:
        lines.append(f"| No Git date yet | {undated:,} | — |")
    return lines


def render_dashboard(progress, problems, metadata, current):
    """Markdown between the README progress markers, without the markers."""
    numbers = {p.number for p in problems}
    tested = numbers.intersection(test_modules(progress))
    accepted = numbers.intersection(current)
    lines = [
        f"**{len(numbers):,} Python solutions** · Reviewed through problem **{progress['reviewed_through']}**",
        "",
        "[Topics](docs/topics.md) · [Complexity](docs/complexity.md) · [Number ranges](docs/batches.md#by-number) · "
        "[Batch notes and tests](docs/batches.md#batches) · "
        "[LeetCode verdicts](docs/online-judge.md) · [Catalog](catalog.csv)",
        "",
        "| Difficulty | Solutions | With local tests | Accepted on LeetCode |",
        "| --- | ---: | ---: | ---: |",
    ]
    for level in DIFFICULTIES + ("Total",):
        ids = numbers if level == "Total" else {n for n in numbers if metadata[n]["difficulty"] == level}
        total = len(ids)
        lines.append(
            f"| {level} | {total:,} | {_coverage(len(ids & tested), total)} "
            f"| {_coverage(len(ids & accepted), total)} |"
        )
    observations = [current[n] for n in accepted]
    lines += [
        "",
        "Local coverage counts solutions with registered behavior tests. Online coverage counts",
        "only Accepted verdicts whose source hash matches the current file.",
        *_observations(observations),
    ]
    timeline = _timeline([metadata[n]["added"] for n in numbers], [row["date"] for row in observations])
    if timeline:
        lines.extend(["", *timeline])
    return "\n".join(lines)


def _source_link(problem):
    # discover() also returns historical files stored directly at repository root.
    path = problem.path
    relative = path.name
    if RANGE.fullmatch(path.parent.name):
        relative = f"{path.parent.name}/{relative}"
    return f"[{problem.number}](../{quote(relative)})"


def render_topics(problems, metadata):
    """Use inline links so large indexes stay within GFM's reference expansion limit."""
    by_topic = defaultdict(lambda: defaultdict(list))
    ordered = sorted(problems, key=lambda p: p.number)
    for problem in ordered:
        item = metadata[problem.number]
        link = _source_link(problem)
        for topic in set(item["topics"].split("|")):
            by_topic[topic][item["difficulty"]].append(link)

    lines = [
        "# Solutions by topic",
        "",
        "[Progress](../README.md#progress) · [Number ranges](batches.md#by-number) · [Catalog](../catalog.csv)",
        "",
        "Select a problem number to open its Python source. A solution can appear under several topics.",
        "",
    ]
    topics = sorted(by_topic)
    links = []
    for topic in topics:
        anchor = re.sub(r"[^a-z0-9 -]", "", topic.lower()).replace(" ", "-")
        count = sum(map(len, by_topic[topic].values()))
        links.append(f"[{topic} ({count:,})](#{anchor})")
    lines.append(" ·\n".join(" · ".join(links[i:i + 5]) for i in range(0, len(links), 5)))
    for topic in topics:
        lines.extend(["", f"## {topic}"])
        for level in DIFFICULTIES:
            sources = by_topic[topic].get(level)
            if not sources:
                continue
            lines.extend(["", f"**{level} ({len(sources):,})**"])
            for i in range(0, len(sources), 5):
                lines.append(" ".join(sources[i:i + 5]))
    return "\n".join(lines).rstrip() + "\n"


def render_batches(progress):
    """Index actual tested IDs, including legacy files outside numbered folders."""
    modules = test_modules(progress)
    counts = Counter(group_name(n) for n in modules)
    historical = defaultdict(set)
    notes_by_test = {}
    for batch in progress.get("legacy_tests", []):
        if batch.get("notes"):
            notes_by_test[batch["tests"]] = quote(relpath(batch["notes"], "docs"))
        for first, last in batch["ranges"]:
            for number in range(first, last + 1):
                historical[group_name(number)].add(batch["tests"])

    lines = [
        "# Batch notes and tests",
        "",
        "[Progress](../README.md#progress) · [Topics](topics.md) · [Batches](#batches)",
        "",
        "## By number",
        "",
        "Counts include every distinct problem with a registered test, including files at repository root.",
        "",
        "| Problem IDs | Tested solutions | Historical tests |",
        "| --- | ---: | --- |",
    ]
    for group in sorted(counts, key=lambda name: int(name.split("~")[0])):
        links = []
        for path in sorted(historical[group]):
            link = f"[{PurePosixPath(path).stem}](../{quote(path)})"
            if path in notes_by_test:
                link += f" ([Notes]({notes_by_test[path]}))"
            links.append(link)
        lines.append(f"| {group.replace('~', '–')} | {counts[group]} | {' · '.join(links) or '—'} |")
    lines.extend([
        f"| **Total** | **{len(modules):,}** | |",
        "",
        "## Batches",
        "",
        "Most recent ledger entries first. Select a set of IDs to read the batch notes.",
        "",
        "| Problem IDs | Solutions | Regression tests |",
        "| --- | ---: | --- |",
    ])
    for batch in reversed(progress["batches"]):
        ranges = batch["ranges"]
        label = ", ".join(str(a) if a == b else f"{a}–{b}" for a, b in ranges)
        count = sum(b - a + 1 for a, b in ranges)
        notes = quote(relpath(batch["notes"], "docs"))
        lines.append(f"| [{label}]({notes}) | {count} | [Tests](../{quote(batch['tests'])}) |")
    return "\n".join(lines) + "\n"


def _complexity_rows(root, progress):
    """Read the five-column tables in continuation and backfill notes."""
    rows = {}
    for batch in test_groups(progress):
        if not batch.get("notes"):
            continue
        path = root / batch["notes"]
        notes = quote(relpath(batch["notes"], "docs"))
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r"\s*\|\s*\[(\d+)\. ", line)
            if not match:
                continue
            number = int(match[1])
            if number in rows or not any(a <= number <= b for a, b in batch["ranges"]):
                raise ValueError(f"Duplicate or misplaced problem {number} in {path.name}")
            # Delimiters have spaces on both sides. Lengths such as |s1|
            # can also contain pipes, escaped or unescaped in older notes.
            cells = re.split(r"\s+\|\s+", line.strip().strip("|").strip())
            if len(cells) != 5:
                raise ValueError(f"Expected five columns for problem {number} in {path.name}")
            problem, _, _, time, space = cells
            if any(cell in {"", "-", "—", "N/A"} for cell in (time, space)):
                continue
            time, space = (re.sub(r"(?<!\\)\|", r"\\|", cell) for cell in (time, space))
            rows[number] = f"| {problem} | `{time}` | `{space}` | [Notes]({notes}) |"
    return rows


def render_complexities(root, progress):
    """Group the complexity estimates reported in batch notes by problem ID."""
    rows = _complexity_rows(root, progress)
    total = len(test_modules(progress))
    groups = defaultdict(list)
    for number in sorted(rows):
        group = group_name(number).replace("~", "-")
        groups[group].append(rows[number])
    lines = [
        "# Time and space complexity",
        "",
        "[Progress](../README.md#progress) · [Topics](topics.md) · [Batch notes and tests](batches.md)",
        "",
        f"The batch notes include estimates for **{len(rows):,} of {total:,}** solutions.",
        *([f"Time or space estimates are missing for **{total - len(rows):,}**."] if total > len(rows) else []),
        "These estimates include qualitative descriptions. Follow the notes for each algorithm and its notation.",
        "",
        " · ".join(f"[{group}](#{group})" for group in groups),
    ]
    for group, entries in groups.items():
        lines.extend([
            "",
            f"## {group}",
            "",
            "| Problem | Time | Space | Batch |",
            "| --- | --- | --- | --- |",
            *entries,
        ])
    return "\n".join(lines).rstrip() + "\n"
