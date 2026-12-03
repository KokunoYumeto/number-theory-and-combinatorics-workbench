"""Reproduce the pilot searches and transition to the checked certificates. CC0."""
import argparse
import csv
import os
from pathlib import Path
import subprocess
import sys
import traceback

HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parent


def read_rows(filename):
    with (HERE / filename).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def parameter_trials():
    sys.path.insert(0, str(PACKAGE))
    from giuga_bounds import verify

    print("kind\tcap\treference\texponent\toutcome\tchanges\tomissions", flush=True)
    for row in read_rows("parameter_trials.tsv"):
        cap, ref, a, b, exp, c, d = (
            int(row[key]) for key in ("cap", "reference", "change_numerator",
                                      "change_denominator", "exponent",
                                      "omission_numerator", "omission_denominator")
        )
        kind = row["kind"]
        try:
            branches = verify(kind, cap, ref, a, b, exp, (c, d) if c else None)
        except AssertionError as error:
            last = traceback.extract_tb(error.__traceback__)[-1]
            if last.name != "verify" or last.line != "assert passed":
                raise
            result = ("rectangle inconclusive", "-", "-")
        else:
            terminal = branches[-1]
            result = ("excluded", terminal["distance"], terminal["omitted_max"])
        print(kind, cap, ref, exp, *result, sep="\t", flush=True)


def historic_group(name):
    rows = [row for row in read_rows("search_inputs.tsv") if row["group"] == name]
    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(PACKAGE), env.get("PYTHONPATH")]))
    for row in rows:
        program = HERE / "searches" / row["program"]
        subprocess.run([sys.executable, str(program), *row["arguments"].split()],
                       env=env, check=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    groups = list(dict.fromkeys(row["group"] for row in read_rows("search_inputs.tsv")))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", nargs="?", default="selected",
                        choices=["selected", "all", *groups])
    selection = parser.parse_args().group
    if selection == "selected":
        parameter_trials()
    elif selection == "all":
        for group in groups:
            print(group, flush=True)
            historic_group(group)
        parameter_trials()
    else:
        historic_group(selection)
