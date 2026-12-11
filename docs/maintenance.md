# Continuing the experiment

Run the commands from the repository root with Python 3.10 or newer.
The Python checks run offline. If Node.js 18+ is available, the unit suite
also exercises the browser helper against synthetic pages.

## Adding solutions

1. Run `python3 scripts/maintenance.py next --count 20`. Check each public
   problem's number, Python3 signature, constraints and availability on LeetCode.
   Use `backfill --count 20` to inspect older gaps.
2. Save the solution as an extensionless file under its hundred-number folder.
   Add a row to [catalog.csv](../catalog.csv) with the ID, official URL slug,
   difficulty, topics separated by pipes and date first added to Git. Leave
   the date empty until publication. Use LF line endings to preserve hashes.
3. Write a `test_<ID>` method in a `unittest.TestCase` subclass that calls
   `load_solution(ID)`. Include edge cases and compare against an independent
   reference on small inputs when practical. Use the five columns in the
   [batch notes](batches.md) for each problem, including time and space estimates.
4. Register the ranges, notes and tests in [progress.json](../progress.json).
   Keep earlier tests in `legacy_tests`. Only advance `reviewed_through` past
   classified IDs. Document Premium and non-Python exclusions with sources.
   Leave uncertain cases open.
5. Refresh generated files, then run the checks below. GitHub Actions checks
   both Python versions configured in the workflow without submitting anything.

```sh
python3 scripts/maintenance.py sync-readme
python3 scripts/maintenance.py check
python3 -m unittest discover -s tests -q
```

## Online verification in an authorized browser

The queue runs on demand. The browser step needs an interactive browser tool
with a signed-in LeetCode tab. No scheduled task or API credentials are needed.

```sh
python3 scripts/submission_queue.py 1 20 --status
python3 scripts/submission_queue.py 1 20 --prepare --workers 4
python3 scripts/submission_queue.py 1 20 --claim --limit 1
```

- A plain range previews all source versions lacking a current Accepted verdict.
  `--status` omits the source. `--prepare` runs eligible test modules in parallel.
  `--claim` retests and reserves eligible work under a local lock. Each entry
  contains the ID, slug, UTF-8 size, FNV-1a checksum and source. The token is
  just a local reservation ID. Keep it with the entry.
- In a Codex browser tool session, use the functions in
  [browser_judge.js](../scripts/browser_judge.js) with the current tab. Call
  `await judgeInBrowser(tab, claim)` for one object from the returned array.
  Review the live controls first. The helper expects the English interface
  with Python3 selected. It replaces the editor contents with the tested
  source and uses the browser clipboard. It runs the examples, submits once
  and compares the rendered submission with the complete source.
- Pass the returned JSON object on standard input to
  `python3 scripts/record_judgments.py - --date YYYY-MM-DD` using the observed
  date. An Accepted result needs a matching source, problem, submission ID
  and full passed/total count. The recorder also accepts an array of verified
  receipt rows from older runs. Keep the raw input private.
- Work through the queue in order. If the browser stops before you record a
  result, check the problem's Submissions page first. For an existing entry,
  `await checkHistory(tab, claim.entry)` can read the latest verdict without
  clicking Submit. Check older rows manually when necessary.

### Recovery

Use `python3 scripts/judge_events.py ID TOKEN STATUS` for an observed state
change. `--status` recovers the reservation ID after an interruption.

| Observation | Next action |
| --- | --- |
| Unused claim | Set `released` only when the browser never attempted submission. |
| Submit clicked, still waiting | Mark `submitted`. A timeout becomes `unknown`. Inspect official history before retrying. |
| Empty history on the first check | Leave the job pending. After reconciling the history, use `history_empty` only if the submission is confirmed absent. |
| Displayed cooldown | Record `rate_limit --wait SECONDS` using the displayed duration. After it expires, reconcile the history. |
| Verification prompt or limit without a duration | Pause the queue with `captcha` or `rate_limit`. Record `resumed` after recovery, then check history. |
| Sample failure or official WA, TLE, RE, MLE or CE | Record `sample_failed` or the official failure code. Add the counterexample to the tests, revise the solution and claim again. Failed source versions stay blocked. |
| Interrupted verdict publication | Run `python3 scripts/record_judgments.py --replay` to complete the journaled update. |

## Reading the results

[The public ledger](../judgments.json) keeps the source SHA-256, test count and
date for verified solutions. Edited code reenters the queue and drops out of
the current coverage figures until reverified. The dashboard groups dates by
day for the latest month and by month for earlier periods. Attempt and fix
counts cover tracked official verdicts for accepted solutions. Sample runs
and unknown outcomes do not count. Runtime and memory summarize recorded
measurements only. The complexity index contains estimates from the notes.

The local directory `.judge/` stores the lock, reservations, events and any
unfinished update. Account-linked URLs stay in `judge-results.local.json`.
Both are ignored by Git. A fresh checkout can skip verified source versions,
but local pending jobs must be reconciled on the original machine.

## Catalog provenance

Problem slugs, difficulty and topics were initialized from
[kaysss/leetcode-problem-set](https://huggingface.co/datasets/kaysss/leetcode-problem-set/tree/81f5c9e681bbcc6d334a17fc7d8666c9a039d7a8)
under the [MIT license](catalog-license.txt). The snapshot provides metadata
only. The dates come from this project's Git history. Refresh individual
metadata fields when the public problem page changes.
