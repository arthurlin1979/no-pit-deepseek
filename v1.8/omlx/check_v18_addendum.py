#!/usr/bin/env python3
"""Check the v1.8 addendum markers in oMLX deepseek_v41 encoding.py."""
import argparse
import sys

ap = argparse.ArgumentParser()
ap.add_argument("--app", default="/Applications/oMLX.app")
a = ap.parse_args()
p = a.app + "/Contents/Resources/omlx/patches/deepseek_v41/encoding.py"
s = open(p, encoding="utf-8").read()
need = ["State-tracking rule:", "Placeholder-schema rule:", "Nothing-else output rule:",
        "Source-shorthand rule:", "Constraint-check rule:", "Code-imports rule:",
        "Read-before-mutate rule:"]
ok = True
for n in need:
    if n in s: print("OK  ", n)
    else: print("MISS", n); ok = False
sys.exit(0 if ok else 1)
