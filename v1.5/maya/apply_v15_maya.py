"""no-pit-deepseek v1.5 (maya): inject the output/tool contract into Maya's
DeepSeek encoder (serve/ds41_encoding.py), following the no-pit-qwen4
v1/v1.1/v1.2 encoder-patch pattern (NOT the v1.3 Strata Jinja pattern:
Maya renders with ds41_encoding.py; its chat_template.jinja is a legacy
export, see the header comment in the tokenizer copy).

Injection (mirrors Qwen v1.3 layout):
  prompt = SYSTEM_SP_TOKEN + reasoning_effort_prompt
         + NPDS_CONTRACT
         [+ NPDS_TOOL_CONTRACT when tools present]
         + render_tools(tools) ...

Anchor: the line
    prompt += "\\n\\n" + render_tools(tools)
in the index-0 user/system branch, and
    prompt += reasoning_effort_prompt
for the base contract. This script edits a COPY (or --in-place).

Usage:
  python3 apply_v1_maya.py --src serve/ds41_encoding.py --out /tmp/ds41_patched.py
  python3 apply_v1_maya.py --src serve/ds41_encoding.py --in-place   # careful: live engine file
  (contract text from contract_v15.txt and tool_v15.txt next to this script)
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)


def load(name):
    with open(os.path.join(BASE, name), encoding='utf-8') as f:
        return f.read().strip()


ANCHOR_TOOLS = 'prompt += "\\n\\n" + render_tools(tools)'
ANCHOR_EFFORT = 'prompt += reasoning_effort_prompt'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--out', default=None)
    ap.add_argument('--in-place', action='store_true')
    a = ap.parse_args()
    with open(a.src, encoding='utf-8') as f:
        src = f.read()
    if ANCHOR_TOOLS not in src:
        sys.exit('anchor not found: render_tools join line (wrong engine version?)')
    if ANCHOR_EFFORT not in src:
        sys.exit('anchor not found: reasoning_effort join line')
    patched = src.replace(
        ANCHOR_EFFORT,
        ANCHOR_EFFORT + '\n    prompt += "\\n\\n" + NPDS_CONTRACT',
    )
    patched = patched.replace(
        ANCHOR_TOOLS,
        'prompt += "\\n\\n" + (NPDS_TOOL_CONTRACT + "\\n\\n" if tools else "") + render_tools(tools)',
    )
    header = (
        'NPDS_CONTRACT = """\n' + load('contract_v15.txt') + '\n"""\n'
        'NPDS_TOOL_CONTRACT = """\n' + load('tool_v15.txt') + '\n"""\n'
    )
    # insert constants after the TOOLS_TEMPLATE block (before render_tools def)
    marker = 'def render_tools('
    patched = patched.replace(marker, header + '\n' + marker, 1)
    dst = a.src if a.in_place else a.out
    if not dst:
        sys.exit('give --out or --in-place')
    with open(dst, 'w', encoding='utf-8') as f:
        f.write(patched)
    print('wrote', dst)


if __name__ == '__main__':
    main()
