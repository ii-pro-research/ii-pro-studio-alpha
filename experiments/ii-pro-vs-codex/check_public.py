"""Public M.8 smoke suite. Import trusted Python source only."""

import argparse
import hashlib
import inspect
import json
from pathlib import Path
import runpy
import unittest

HERE = Path(__file__).parent
TASKS = {item["slug"]: item for item in json.loads((HERE / "TASKS.json").read_bytes())}


def load(path, spec):
    module = runpy.run_path(str(path))
    if type(module.get("SCHEMA_VERSION")) is not int or module["SCHEMA_VERSION"] != 1:
        raise AssertionError("SCHEMA_VERSION must be integer 1")
    target = module[spec["func"]]
    if str(inspect.signature(target)) != "(" + spec["args"] + ")":
        raise AssertionError("public signature changed")
    return target


def public_case(slug, fn):
    test = unittest.TestCase()
    if slug == "finance-csv":
        header = "id,date,currency,amount\n"
        existing = {"old"}
        text = header + "old,2020-06-05,RUB,3.54\nnew,2020-06-06,RUB,-2.16\n"
        test.assertEqual(fn(text, existing), [
            {"id": "new", "date": "2020-06-06", "currency": "RUB", "cents": -216},
        ])
        test.assertEqual(existing, {"old"})
        test.assertEqual(fn(header, existing), [])
        with test.assertRaises(ValueError):
            fn(header + "old,2020-06-05,EUR,3.54\n", existing)
    elif slug == "finance-match":
        expected = [{"id": "payout_1", "date": "2020-06-05", "cents": 1427, "currency": "EUR"}]
        actual = [{"id": "payout_1", "date": "2020-06-09", "cents": 1424, "currency": "EUR"}]
        test.assertEqual(fn(expected, actual), [
            {"id": "payout_1", "status": "late", "delta_cents": -3},
        ])
        test.assertEqual(actual[0]["cents"], 1424)
        with test.assertRaises(ValueError):
            fn(expected * 2, actual)
    else:
        row = {"date": "2020-06-05", "dept": "courier_test", "currency": "RUB",
               "kind": "income", "cents": 333}
        test.assertEqual(fn([row], "2020-06"), {
            "income": 333, "expenses": 0, "net": 333,
            "by_dept": [{"dept": "courier_test", "income": 333, "expenses": 0, "net": 333}],
        })
        test.assertEqual(fn([row], "2020-07"), {
            "income": 0, "expenses": 0, "net": 0, "by_dept": [],
        })
        with test.assertRaises(ValueError):
            fn([{**row, "cents": True}], "2020-07")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", nargs=2, metavar=("SLUG", "FILE"))
    args = parser.parse_args()
    if args.candidate:
        slug, path = args.candidate
        if slug not in TASKS:
            parser.error("unknown synthetic task")
        public_case(slug, load(Path(path), TASKS[slug]))
        print(f"{slug}: public smoke passed")
        return
    for slug, spec in TASKS.items():
        path = HERE / "baselines" / slug / "finance.py"
        source = path.read_bytes()
        if len(source) != spec["source_bytes"] or hashlib.sha256(source).hexdigest() != spec["file_sha256"]:
            raise AssertionError(f"{slug}: starter differs from the frozen source")
        fn = load(path, spec)
        with unittest.TestCase().assertRaises(NotImplementedError):
            public_case(slug, fn)
        print(f"{slug}: starter verified and rejected by the public smoke case")


if __name__ == "__main__":
    main()
