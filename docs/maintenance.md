# Continuing the experiment

This project can be maintained in small, repeatable AI-assisted batches without
API credentials or automatic online submission.

## Each run

1. Run `python3 scripts/maintenance.py check` and
   `python3 -m unittest discover -s tests -q` from the repository root.
2. Read `progress.json`, run `python3 scripts/maintenance.py next --count 20`,
   and confirm each candidate against the official public LeetCode problem
   page, including the signature, constraints and availability.
3. For every accessible Python problem, add original Python 3 source to the
   matching hundred-number folder, with the exact number and title. Never
   overwrite a historical solution merely to complete a batch.
4. Add a batch test module with a method named `test_<ID>` per new ID;
   include edge cases, stress or independent differential tests where useful.
   Write concise notes with official links, approach and complexity.
5. Run full local checks. On success, append the batch's ID ranges, notes
   path and test path to `progress.json`, record evidence-backed exclusions,
   and advance `reviewed_through` only through numerically classified IDs.
6. Run `python3 scripts/maintenance.py sync-readme`, then
   `python3 scripts/maintenance.py check` and the full unit test suite again.
   Keep changes local unless the owner separately authorizes publication.

## What the ledger means

- `reviewed_through`: forward numeric review frontier, **not** largest ID in
  the repository. Legacy high-number files are discovered automatically.
- `excluded`: evidence-backed premium-only or non-Python items. An inaccessible
  or uncertain page is not evidence of premium; leave it unresolved and retry.
- `batches`: locally verified source IDs, notes and test files. Passing local
  tests does not mean an official LeetCode Accepted result.
- `backfill`: earlier absent numeric IDs that still need review. Do not assume
  they are all premium.

When the official public frontier is reached, use
`python3 scripts/maintenance.py backfill --count 20` to audit earlier gaps
and add accessible Python solutions instead of creating nonexistent IDs.
Stop when all IDs through the confirmed frontier are present or have an
evidence-backed exclusion; report any unresolved items rather than marking
them complete. If a latest frontier cannot be confirmed from public information,
report that limitation and do not invent problems.

## Official online judge verification

When the owner explicitly asks for online verification, use the official
LeetCode editor in the owner's authenticated browser session. Submit the exact
locally tested Python3 code and wait for the actual verdict before moving on.
Do not submit as part of a recurring schedule, bypass site controls, or infer an
Accepted result from public problem statistics. After a verified verdict,
record the submitted source fingerprint and official test counts using
`scripts/record_judgments.py`. The generated
[online report](online-judge.md) is shareable without account-linked receipt
URLs; the ignored `judge-results.local.json` preserves those links locally.
