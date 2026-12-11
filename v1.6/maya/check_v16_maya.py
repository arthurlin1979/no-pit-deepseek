"""no-pit-deepseek v1.6 (maya): verify the contract injection.

Checks a (patched or live) ds41_encoding.py for:
  1. NPDS_CONTRACT / NPDS_TOOL_CONTRACT constants present.
  2. effort anchor carries the base contract.
  3. tools join carries the conditional tool contract.
Exit 0 = injected; exit 1 = missing (with what is missing).

Usage:
  python3 check_v1_maya.py --src serve/ds41_encoding.py
"""
import argparse
import sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    a = ap.parse_args()
    with open(a.src, encoding='utf-8') as f:
        src = f.read()
    checks = [
        ('NPDS_CONTRACT =', 'base contract constant'),
        ('NPDS_TOOL_CONTRACT =', 'tool contract constant'),
        ('prompt += "\\n\\n" + NPDS_CONTRACT', 'effort anchor carries contract'),
        ('(NPDS_TOOL_CONTRACT + "\\n\\n" if tools else "")', 'tools join carries conditional tool contract'),
    ]
    ok = True
    for needle, label in checks:
        if needle in src:
            print('OK  ', label)
        else:
            print('MISS', label)
            ok = False
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
