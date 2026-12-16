#!/usr/bin/env python3
"""Verify the v1.7 contract injection in oMLX's deepseek_v41 encoder files.
Read-only; exit 0 = all green, 1 = something missing."""
import argparse
import sys

CHECKS_ENC = [
    ("NPDS_CONTRACT =", "base contract constant"),
    ("NPDS_TOOL_CONTRACT =", "tool contract constant"),
    ("if index == 0 and NPDS_CONTRACT:", "index-0 system gets base contract"),
    ('(NPDS_TOOL_CONTRACT + "\\n\\n" if NPDS_TOOL_CONTRACT else "")', "tools join carries conditional tool contract"),
]
CHECKS_PROC = [
    ("no-pit-deepseek v1.7: always lead with a system message", "leading system message enforced"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default="/Applications/oMLX.app")
    a = ap.parse_args()
    base = a.app + "/Contents/Resources/omlx/patches/deepseek_v41/"
    enc = open(base + "encoding.py", encoding="utf-8").read()
    proc = open(base + "processing.py", encoding="utf-8").read()
    ok = True
    for needle, label in CHECKS_ENC:
        if needle in enc:
            print("OK  ", label)
        else:
            print("MISS", label)
            ok = False
    for needle, label in CHECKS_PROC:
        if needle in proc:
            print("OK  ", label)
        else:
            print("MISS", label)
            ok = False
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
