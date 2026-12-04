from argparse import ArgumentParser
from importlib.metadata import version
from importlib.resources import files
import json


def total(group):
    entries = json.loads(files(__name__).joinpath("entries.json").read_text())
    return sum(entries[group])


def main():
    parser = ArgumentParser(prog="rill-summary")
    parser.add_argument("--version", action="version", version=version("rill-receipts"))
    parser.add_argument("group", choices=("north", "south"))
    args = parser.parse_args()
    print(total(args.group))
