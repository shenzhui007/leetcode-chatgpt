# leetcode-chatgpt

Use ChatGPT to solve coding problems provided by [LeetCode](https://leetcode.com/problemset/).
ChatGPT generates Python 3 solutions, which we test locally and verify on LeetCode.
The goal is to solve every publicly accessible Python problem.

## Progress

<!-- PROGRESS:START -->
**1,960 Python solutions** · Reviewed through problem **2532**

[Topics](docs/topics.md) · [Complexity](docs/complexity.md) · [Number ranges](docs/batches.md#by-number) · [Batch notes and tests](docs/batches.md#batches) · [LeetCode verdicts](docs/online-judge.md) · [Catalog](catalog.csv)

| Difficulty | Solutions | With local tests | Accepted on LeetCode |
| --- | ---: | ---: | ---: |
| Easy | 483 | 483 (100.0%) | 332 (68.7%) |
| Medium | 1,029 | 1,029 (100.0%) | 700 (68.0%) |
| Hard | 448 | 448 (100.0%) | 357 (79.7%) |
| Total | 1,960 | 1,960 (100.0%) | 1,389 (70.9%) |

Local coverage counts solutions with registered behavior tests. Online coverage counts
only Accepted verdicts whose source hash matches the current file.
First-attempt success is unknown because submission counts are missing.

### Timeline

| Period | Solutions added to Git | Accepted verdicts for current files |
| --- | ---: | ---: |
| 2026-12-12 | 495 | 497 |
| 2026-12-11 | 887 | 266 |
| 2026-12-10 | 0 | 626 |
| 2024-04 | 77 | 0 |
| 2023-04 | 216 | 0 |
| 2023-03 | 68 | 0 |
| 2023-02 | 1 | 0 |
| 2023-01 | 216 | 0 |
<!-- PROGRESS:END -->

The original project reported earlier solutions as accepted. The table counts
a solution only when we have verified a matching submission on LeetCode.
Some gaps are Premium problems or require a different language.

The [maintenance guide](docs/maintenance.md) covers adding solutions, checking
the submission queue and recovering interrupted verification.

## Run locally / 本地检查

No API key, LeetCode login, third-party Python package, or network connection is
needed to inspect and test the stored solutions. Commands work from the repository
root with Python 3.10+:

```sh
python3 scripts/solutions.py stats
python3 scripts/solutions.py list --start 790 --end 820
python3 scripts/solutions.py missing 1 820
python3 scripts/maintenance.py next
python3 scripts/maintenance.py backfill
python3 scripts/maintenance.py check
python3 scripts/submission_queue.py 1 10 --status
python3 -m unittest discover -s tests -v
```

- `stats` counts distinct problem IDs and groups them by hundreds.
- `list` finds the exact solution filenames.
- `missing` lists absent numeric IDs; it does not classify their accessibility.
- `solutions.py check` validates folder ranges, duplicate IDs and Python
  compilation without executing the solutions.
- `maintenance.py next` plans the next numeric batch; `backfill` lists
  earlier unclassified gaps.
- `maintenance.py check` verifies the catalog, per-problem tests, source hashes,
  generated indexes and dashboard against the tracked ledgers.
- `submission_queue.py START END --status` lists pending IDs without source code.
- Each solution has a local behavior test. Only the official judge can verify
  the full set of hidden cases.

The GitHub Actions workflow runs the same checks for future pushes and pull
requests. It does not submit code to LeetCode.

## How to use a solution

Each solution file keeps the original no-extension naming convention, e.g.
[`0001~0100/1. Two Sum`](0001~0100/1.%20Two%20Sum).
Find the corresponding problem on LeetCode, select Python 3, and copy the
solution source into the editor. LeetCode supplies judge-specific objects such
as `TreeNode` and `ListNode`; local tests provide minimal equivalents.

New problems belong in the appropriate hundred-number folder. Existing
root-level high-number files are left in their historical locations.

## How the AI solves a problem

The original prompts were generally:

> Write Python 3 code for the following problem [...]
> The code should start with [LeetCode's class and method signature].

Sometimes ChatGPT needs a clearer statement or an extra example. The original
project used problem 25 (Reverse Nodes in k-Group), with an example of
`[1,2,3,4,5]` and `k = 2` producing `[2,1,4,3,5]`, to help clarify what
needs to be reversed.

For each new problem:

1. Read the publicly accessible problem, examples, and constraints.
2. Generate a Python 3 solution using the required LeetCode signature.
3. Check the time and space complexity against the constraints.
4. Add representative local tests; use small-input independent oracles for
   more intricate algorithms where practical.
5. Run the catalog and test checks, then update the progress ledger and
   regenerate the README. Record an actual online acceptance only after
   submitting to LeetCode and seeing the judge result.

Premium-only problems remain out of scope, following the original project.
