#!/usr/bin/env python3
"""Append the v1.8 rule addendum to the oMLX deepseek_v41 contract constants.
Idempotent: checks for the State-tracking marker. Backs up before edit."""
import argparse
import re
import shutil
import sys

import os
HERE = os.path.dirname(os.path.abspath(__file__))
MARK = "State-tracking rule:"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default="/Applications/oMLX.app")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    p = a.app + "/Contents/Resources/omlx/patches/deepseek_v41/encoding.py"
    enc = open(p, encoding="utf-8").read()
    if MARK in enc:
        print("already has v1.8 addendum")
        return
    base_add = open(HERE + "/contract_v18_addendum.txt", encoding="utf-8").read().strip()
    tool_add = open(HERE + "/tool_v18_addendum.txt", encoding="utf-8").read().strip()
    new = re.sub(
        r'(NPDS_CONTRACT = """\n)(.*?)(\n""")',
        lambda m: m.group(1) + m.group(2).rstrip() + "\n\n" + base_add + m.group(3),
        enc, count=1, flags=re.S)
    if new == enc:
        sys.exit("NPDS_CONTRACT block not found")
    new2 = re.sub(
        r'(NPDS_TOOL_CONTRACT = """\n)(.*?)(\n""")',
        lambda m: m.group(1) + m.group(2).rstrip() + "\n\n" + tool_add + m.group(3),
        new, count=1, flags=re.S)
    if new2 == new:
        sys.exit("NPDS_TOOL_CONTRACT block not found")
    if a.dry_run:
        print("dry-run OK: encoding +%d bytes" % (len(new2) - len(enc)))
        return
    shutil.copy(p, p + ".pre-v18.bak")
    open(p, "w", encoding="utf-8").write(new2)
    print("v1.8 addendum appended:", p)


if __name__ == "__main__":
    main()
