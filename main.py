#!/usr/bin/env python3
"""Grandma Knows Who Hungry - write the entry text file."""
import argparse
import os
import sys

ENTRY = (
    "Grandma, I teach computers to guess what people want, "
    "like you knowing who is hungry before they sit down."
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length must be 1-200 characters")
    if text != text.strip():
        raise ValueError("entry must be trimmed")


def resolve_output(output_arg):
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        if env_dir.endswith(".txt"):
            return env_dir
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write grandma entry")
    parser.add_argument("--input", dest="input", default=None)
    parser.add_argument("--output", dest="output", default=None)
    args = parser.parse_args(argv)

    validate(ENTRY)
    path = resolve_output(args.output)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("written entry does not match")
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
