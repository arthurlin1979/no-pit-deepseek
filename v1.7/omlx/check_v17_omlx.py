#!/usr/bin/env python3
"""Check v1.7 oMLX registration for DeepSeek 1214 oQ2.5h-ngram (read-only).
Usage: OMLX_ADMIN_KEY=<key> python3 check_v17_omlx.py [--host http://127.0.0.1:8000]
"""
import json
import os
import sys
import urllib.request

BASE = sys.argv[sys.argv.index("--host") + 1] if "--host" in sys.argv else "http://127.0.0.1:8000"
KEY = os.environ.get("OMLX_ADMIN_KEY", "")
if not KEY:
    print("missing OMLX_ADMIN_KEY env; skip")
    sys.exit(2)

MODEL = "DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp"
req = urllib.request.Request(
    BASE + "/admin/api/models",
    headers={"Authorization": "Bearer " + KEY},
)
models = json.load(urllib.request.urlopen(req, timeout=60)).get("models", [])
hit = [m for m in models if m.get("id") == MODEL]
if not hit:
    print("NOT REGISTERED:", MODEL)
    sys.exit(1)
m = hit[0]
print("registered:", m.get("id"), "| loaded:", m.get("loaded"), "| actual:", m.get("actual_size_formatted"))
