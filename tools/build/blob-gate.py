#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Refuse any binary that arrives without a way to build it or check it.

The sync workflow runs this after merging upstream and before anything lands
on main. Every file the merge adds or changes is opened and sniffed. If it is
executable code, or an archive or filesystem image that could hold some, it
has to be listed in tools/build/blob-sources.tsv with the exact SHA-256 it now
has. A new blob, or a known blob whose bytes changed, fails the gate until I
have written a recipe for it or a check against its maker.

With --libre, every path the list marks `dropped` is also removed from the
merged tree, so a libre main never carries one at its tip.

Exit codes: 0 pass, 1 a blob needs my attention, 2 usage or git error.
"""

import argparse
import gzip
import hashlib
import lzma
import subprocess
import sys

SOURCES = "tools/build/blob-sources.tsv"

# What executable code, or a container for it, looks like in its first bytes.
MAGIC = (
    (b"\x7fELF", "ELF"),
    (b"MZ", "PE"),
    (b"\xcf\xfa\xed\xfe", "Mach-O"),
    (b"!<arch>\n", "ar archive"),
    (b"hsqs", "squashfs"),
    (b"070701", "cpio"),
    (b"070702", "cpio"),
)


def git(*args, binary=False):
    out = subprocess.run(["git", *args], capture_output=True, check=True)
    return out.stdout if binary else out.stdout.decode()


def unwrap(data):
    """Undo one layer of gzip or xz, which is how most blobs here are stored."""
    try:
        if data[:2] == b"\x1f\x8b":
            return gzip.decompress(data)
        if data[:6] == b"\xfd7zXZ\x00":
            return lzma.decompress(data)
    except (OSError, lzma.LZMAError, EOFError):
        pass
    return data


def kind(data):
    inner = unwrap(data)
    for magic, name in MAGIC:
        if inner.startswith(magic):
            return name
    if len(inner) > 0x206 and inner[0x202:0x206] == b"HdrS":
        return "bzImage"
    if len(inner) > 0x55C and inner[0x55C:0x560] in (b"\x19\x01\x54\x19", b"\x54\x19\x01\x19"):
        return "UFS image"
    return None


def load_sources(rev):
    known = {}
    try:
        text = git("show", f"{rev}:{SOURCES}")
    except subprocess.CalledProcessError:
        return known
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.split("\t")
        if len(cols) < 3:
            sys.exit(f"{SOURCES}:{n}: expected path, sha256, class")
        known[cols[0]] = (cols[1], cols[2])
    return known


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="base", required=True, help="main before the merge")
    ap.add_argument("--to", dest="head", default="HEAD", help="the merge commit")
    ap.add_argument("--libre", action="store_true", help="also remove dropped blobs")
    args = ap.parse_args()

    try:
        changed = git("diff", "--name-only", "--diff-filter=AMR", "-z",
                      args.base, args.head).split("\0")
    except subprocess.CalledProcessError as err:
        print(err.stderr.decode(), file=sys.stderr)
        return 2

    known = load_sources(args.head)
    problems = []
    for path in filter(None, changed):
        data = git("show", f"{args.head}:{path}", binary=True)
        what = kind(data)
        if what is None:
            continue
        digest = hashlib.sha256(data).hexdigest()
        if path not in known:
            problems.append(f"new {what}: {path} ({digest})")
        elif known[path][0] != digest:
            problems.append(f"changed {what}: {path} (was {known[path][0]}, now {digest})")

    if args.libre:
        for path, (_, cls) in sorted(known.items()):
            if cls == "dropped":
                subprocess.run(["git", "rm", "-q", "--ignore-unmatch", "--", path], check=True)

    for p in problems:
        print(p)
    if problems:
        print(f"\n{len(problems)} blob(s) arrived without a recipe or a maker check.")
        print(f"Add each to {SOURCES} only once it is built here or checked against its maker.")
        return 1
    print("every blob in this merge is already accounted for")
    return 0


if __name__ == "__main__":
    sys.exit(main())
