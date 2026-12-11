"""Read the offline problem metadata and connect it to the behavioral tests."""

import ast
import csv
import re
from datetime import date


def load_catalog(root):
    result = {}
    with (root / "catalog.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            number = int(row["id"])
            if number in result or number <= 0:
                raise ValueError(f"Duplicate or invalid catalog ID {number}")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", row["slug"]):
                raise ValueError(f"Invalid problem slug for {number}")
            if row["difficulty"] not in {"Easy", "Medium", "Hard"} or not row["topics"]:
                raise ValueError(f"Missing difficulty or topics for {number}")
            if row["added"] and date.fromisoformat(row["added"]).isoformat() != row["added"]:
                raise ValueError(f"Invalid Git date for {number}")
            result[number] = row
    return result


def test_groups(progress):
    yield from progress["batches"]
    yield from progress.get("legacy_tests", [])


def test_modules(progress):
    return {
        number: batch["tests"]
        for batch in test_groups(progress)
        for first, last in batch["ranges"]
        for number in range(first, last + 1)
    }


def check_tests(path, expected):
    errors = []
    if not path.is_file():
        return [f"Missing batch test file: {path}"]
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found = set()
    for cls in tree.body:
        if not isinstance(cls, ast.ClassDef):
            continue
        if not any(ast.unparse(base).split(".")[-1] == "TestCase" for base in cls.bases):
            continue
        for method in cls.body:
            if not isinstance(method, ast.FunctionDef):
                continue
            match = re.fullmatch(r"test_(\d+)", method.name)
            if not match:
                continue
            number = int(match[1])
            if number in found:
                errors.append(f"{path.name}: duplicate test for {number}")
            if not any(
                isinstance(call, ast.Call) and isinstance(call.func, ast.Name)
                and call.func.id == "load_solution" and call.args
                and isinstance(call.args[0], ast.Constant) and call.args[0].value == number
                for call in ast.walk(method)
            ):
                errors.append(f"{path.name}: test_{number} must load its own solution")
            found.add(number)
    if expected - found:
        errors.append(f"{path.name}: missing named test methods for {sorted(expected - found)}")
    if found - expected:
        errors.append(f"{path.name}: unregistered tests for {sorted(found - expected)}")
    return errors
