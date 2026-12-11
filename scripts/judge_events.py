"""Record local queue reservations and browser outcomes without credentials."""

import argparse
import hashlib
import json
import time
import uuid
from datetime import datetime, timezone

if __package__:
    from .judgments import atomic_write, judge_lock, load_accepted
    from .solutions import ROOT
else:
    from judgments import atomic_write, judge_lock, load_accepted
    from solutions import ROOT


FAILURES = {"WA", "TLE", "RE", "MLE", "CE"}
REJECTED = FAILURES | {"sample_failed"}
PAUSES = {"captcha", "rate_limit"}
HISTORY = FAILURES | {"history_empty", "unknown"} | PAUSES
TRANSITIONS = {
    "claimed": HISTORY | {"submitted", "sample_failed", "released"},
    "submitted": HISTORY,
    "unknown": HISTORY,
    "resumed": HISTORY,
    "captcha": {"resumed"},
    "rate_limit": {"resumed"},
}
EVENTS = set().union(*TRANSITIONS.values())


def read_state(root):
    path = root / ".judge/queue.json"
    if not path.exists():
        return {"jobs": {}, "events": []}
    state = json.loads(path.read_text(encoding="utf-8"))
    # Older queues kept only the platform deadline. A manual block takes
    # precedence if we cannot distinguish the two kinds of rate limit.
    if state.get("retry_at") and not state.get("blocked"):
        for job in state["jobs"].values():
            if job["status"] == "rate_limit":
                job.setdefault("retry_at", state["retry_at"])
    return state


def save_state(root, state):
    atomic_write(root / ".judge/queue.json", json.dumps(state, indent=2) + "\n", private=True)


def _active_state(root):
    if (root / ".judge/pending.json").exists():
        raise ValueError("Replay the interrupted verdict update with record_judgments.py --replay.")
    return read_state(root)


def can_claim(job, digest):
    """An interruption never proves that the previous submission was absent."""
    if not job:
        return True
    if digest in job.get("rejected", ()):
        return False
    if job["status"] in REJECTED | {"Accepted"}:
        return job["sha256"] != digest
    return job["status"] in {"history_empty", "released"}


def reserve(root, entries, limit):
    """Reserve tested source once, even when two workers previewed the same queue."""
    if type(limit) is not int or limit < 1:
        raise ValueError("Reservation limit must be a positive integer")
    with judge_lock(root):
        state = _active_state(root)
        if state.get("blocked"):
            raise ValueError("Resolve the browser prompt or confirm the platform has resumed.")
        if state.get("retry_at", 0) > time.time():
            until = datetime.fromtimestamp(state["retry_at"], timezone.utc)
            raise ValueError(f"Platform cooldown until {until.isoformat()}")
        accepted = load_accepted(root)
        result = []
        for entry in entries:
            key = str(entry[0])
            digest = hashlib.sha256(entry[4].encode("utf-8")).hexdigest()
            if accepted.get(key, {}).get("source_sha256") == digest:
                continue
            previous = state["jobs"].get(key)
            if not can_claim(previous, digest):
                continue
            job = {"status": "claimed", "sha256": digest, "token": uuid.uuid4().hex}
            # A release of revised code must not make an old failed version eligible.
            if previous and previous["status"] != "Accepted":
                rejected = list(previous.get("rejected", ()))
                if previous["status"] in REJECTED:
                    rejected.append(previous["sha256"])
                if rejected:
                    job["rejected"] = rejected
            state["jobs"][key] = job
            result.append({"entry": entry, "token": job["token"]})
            if len(result) == limit:
                break
        if result:
            save_state(root, state)
        return result


def transition(state, number, job, status, now=None, wait=None):
    """Apply a validated event to in-memory state while holding the writer lock."""
    if now is None:
        now = time.time()
    job["status"] = status
    job.pop("retry_at", None)
    event = {"id": number, "at": int(now), "status": status,
             "sha256": job["sha256"], "token": job["token"]}
    if wait is not None:
        job["retry_at"] = event["retry_at"] = now + wait
        state["retry_at"] = max(job["retry_at"], state.get("retry_at", 0))
    state["events"].append(event)
    # A timed cooldown expires by itself. Manual pauses are independent across
    # workers, and resolving one must not clear another worker's prompt.
    state["blocked"] = any(
        other["status"] in PAUSES and "retry_at" not in other
        for other in state["jobs"].values()
    )


def observe(root, number, token, status, wait=None):
    if status not in EVENTS or (wait is not None and
                                (status != "rate_limit" or type(wait) is not int or wait < 1)):
        raise ValueError("Invalid browser outcome or retry interval")
    with judge_lock(root):
        state = _active_state(root)
        job = state["jobs"].get(str(number))
        if not job or job["token"] != token:
            raise ValueError("Unknown or superseded reservation")
        previous = job["status"]
        if previous == status:
            return
        now = time.time()
        allowed = TRANSITIONS.get(previous, set())
        if previous == "rate_limit" and "retry_at" in job:
            if now < job["retry_at"]:
                raise ValueError("The platform retry interval has not elapsed")
            # A timed limit requires a history check, but no manual resume.
            allowed = allowed | HISTORY
        if status not in allowed:
            raise ValueError(f"Cannot move from {previous} to {status}")
        transition(state, number, job, status, now, wait)
        save_state(root, state)


def finish(root, changes):
    """Complete matching reservations under the verdict publisher's existing lock."""
    state = read_state(root)
    dirty = False
    for key, entry in changes.items():
        job = state["jobs"].get(key)
        if job and job["sha256"] == entry["source_sha256"] and job["status"] != "Accepted":
            transition(state, int(key), job, "Accepted", time.time())
            dirty = True
    if dirty:
        save_state(root, state)


def metrics(state, number, digest):
    """Count official failures and one confirmed, explicitly tracked submission."""
    job = state["jobs"].get(str(number))
    if (not job or job["sha256"] != digest
            or job["status"] not in PAUSES | {"submitted", "unknown", "resumed"}):
        return {}
    revisions = [digest]
    submitted = False
    for event in reversed(state["events"]):
        if event["id"] != number:
            continue
        if event["status"] == "Accepted":
            break
        if event["status"] == "submitted" and event["token"] == job["token"] and event["sha256"] == digest:
            submitted = True
        if event["status"] in FAILURES:
            revisions.append(event["sha256"])
    if not submitted:
        return {}
    return {
        "attempts": len(revisions),
        "fixes": sum(a != b for a, b in zip(revisions, revisions[1:])),
    }


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog=(
            "Record submitted when the browser submits. Use released only for unused claims. "
            "After unknown or an elapsed rate_limit --wait SECONDS, inspect submission history. "
            "For captcha or a rate_limit without a duration, confirm resumed first. "
            "Keep the original token and record history_empty only when no matching submission "
            "exists. If one exists, wait for a verdict and record the failure here or use "
            "record_judgments.py for Accepted."
        ),
    )
    parser.add_argument("number", type=int)
    parser.add_argument("token", help="Local reservation token from submission_queue.py --claim")
    parser.add_argument("status", choices=sorted(EVENTS))
    parser.add_argument("--wait", type=int, help="Retry interval explicitly given by LeetCode, in seconds")
    args = parser.parse_args(argv)
    try:
        observe(root, args.number, args.token, args.status, args.wait)
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
