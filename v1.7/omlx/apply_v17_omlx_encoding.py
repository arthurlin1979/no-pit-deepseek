#!/usr/bin/env python3
"""no-pit-deepseek v1.7 (oMLX): inject the v1.6 output/tool contract into oMLX's
DeepSeek V4.1 Python encoder.

For model_type deepseek_v41 oMLX ignores Jinja chat templates:
Processor.apply_chat_template replaces the tokenizer's method and renders via
patches/deepseek_v41/encoding.py. The template therefore lives there.

Edits under <app>/Contents/Resources/omlx/patches/deepseek_v41/:
  1. encoding.py: NPDS_CONTRACT + NPDS_TOOL_CONTRACT constants; base contract
     before the first system message; tool contract only when tools present.
  2. processing.py: Processor.apply_chat_template always leads with a system
     message so the contract renders even when the caller sends none.

Contract text = old/v1.6/contract_v16.txt + tool_v16.txt (same text Maya ran).
Backups: <target>.pre-v17.bak beside the original files.
Re-run after every oMLX app update; refuses to double-patch.
Usage: python3 apply_v17_omlx_encoding.py [--app /Applications/oMLX.app] [--dry-run]
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_V16 = os.path.normpath(os.path.join(HERE, "..", "..", "old", "v1.6"))
CONTRACT_FILE = os.path.join(REPO_V16, "contract_v16.txt")
TOOL_FILE = os.path.join(REPO_V16, "tool_v16.txt")

ANCHOR_ENC = '''        prompt += system_msg_template.format(content=content or "")
        if tools:
            prompt += "\\n\\n" + render_tools(tools)
'''
REPL_ENC = '''        # no-pit-deepseek v1.7 contract (added; engine otherwise unchanged)
        if index == 0 and NPDS_CONTRACT:
            prompt += NPDS_CONTRACT + "\\n\\n"
        prompt += system_msg_template.format(content=content or "")
        if tools:
            prompt += "\\n\\n" + (NPDS_TOOL_CONTRACT + "\\n\\n" if NPDS_TOOL_CONTRACT else "") + render_tools(tools)
'''
ANCHOR_PROC = '''        messages = deepcopy(messages)
        if tools:
            if not messages or messages[0]["role"] != "system":
                messages.insert(0, {"role": "system", "content": ""})
            messages[0]["tools"] = tools
'''
REPL_PROC = '''        messages = deepcopy(messages)
        # no-pit-deepseek v1.7: always lead with a system message so the
        # injected contract block renders even when the caller sends none.
        if not messages or not isinstance(messages[0], dict) or messages[0].get("role") != "system":
            messages.insert(0, {"role": "system", "content": ""})
        if tools:
            messages[0]["tools"] = tools
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default="/Applications/oMLX.app")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    base = os.path.join(a.app, "Contents/Resources/omlx/patches/deepseek_v41")
    enc_path = os.path.join(base, "encoding.py")
    proc_path = os.path.join(base, "processing.py")
    if not os.path.exists(enc_path) or not os.path.exists(proc_path):
        sys.exit("target files not found under " + base)
    contract = open(CONTRACT_FILE, encoding="utf-8").read().strip()
    tool = open(TOOL_FILE, encoding="utf-8").read().strip()
    for name, txt in (("contract", contract), ("tool", tool)):
        if '"""' in txt:
            sys.exit(f"{name} text contains triple quotes; refuse")
    header = 'NPDS_CONTRACT = """\n' + contract + '\n"""\n\nNPDS_TOOL_CONTRACT = """\n' + tool + '\n"""\n\n\n'
    enc = open(enc_path, encoding="utf-8").read()
    if "NPDS_CONTRACT" in enc:
        print("already patched:", enc_path)
        return
    if enc.count(ANCHOR_ENC) != 1:
        sys.exit("encoding anchor count != 1: %d" % enc.count(ANCHOR_ENC))
    if "def render_tools(" not in enc:
        sys.exit("render_tools marker missing")
    new_enc = enc.replace("def render_tools(", header + "def render_tools(", 1)
    new_enc = new_enc.replace(ANCHOR_ENC, REPL_ENC, 1)
    proc = open(proc_path, encoding="utf-8").read()
    new_proc = None
    if "no-pit-deepseek v1.7: always lead with a system message" in proc:
        print("processing already patched")
    else:
        if proc.count(ANCHOR_PROC) != 1:
            sys.exit("processing anchor count != 1: %d" % proc.count(ANCHOR_PROC))
        new_proc = proc.replace(ANCHOR_PROC, REPL_PROC, 1)
    if a.dry_run:
        print("dry-run OK: encoding +%d bytes, processing +%d bytes" % (len(new_enc) - len(enc), 0 if new_proc is None else len(new_proc) - len(proc)))
        return
    for src in (enc_path, proc_path):
        if not os.path.exists(src + ".pre-v17.bak"):
            open(src + ".pre-v17.bak", "wb").write(open(src, "rb").read())
    open(enc_path, "w", encoding="utf-8").write(new_enc)
    if new_proc is not None:
        open(proc_path, "w", encoding="utf-8").write(new_proc)
    print("patched:", enc_path, "+ processing.py")


if __name__ == "__main__":
    main()
