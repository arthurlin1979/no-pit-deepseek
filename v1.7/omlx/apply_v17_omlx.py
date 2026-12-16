#!/usr/bin/env python3
"""Apply v1.7 oMLX settings for DeepSeek 1214 oQ2.5h-ngram (admin PUT).
Usage: OMLX_ADMIN_KEY=<key> python3 apply_v17_omlx.py [--host http://127.0.0.1:8000]
Reads ds1214-oq25h-settings.example.json next to this script. Never hardcode keys.
"""
import json
import os
import sys
import urllib.request

BASE = sys.argv[sys.argv.index("--host") + 1] if "--host" in sys.argv else "http://127.0.0.1:8000"
KEY = os.environ.get("OMLX_ADMIN_KEY", "")
if not KEY:
    print("missing OMLX_ADMIN_KEY env; skip (nothing applied)")
    sys.exit(2)

MODEL = "DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp"
HERE = os.path.dirname(os.path.abspath(__file__))
settings = json.load(open(os.path.join(HERE, "ds1214-oq25h-settings.example.json")))
req = urllib.request.Request(
    BASE + "/admin/api/models/" + MODEL + "/settings",
    data=json.dumps(settings).encode(),
    headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY},
)
out = json.load(urllib.request.urlopen(req, timeout=60))["settings"]
print("applied kv:", out.get("turboquant_kv_bits"), "mtp:", out.get("mtp_enabled"), out.get("mtp_adaptive_max_depth"))
