"""Usage: MAILGATE_API_KEY=rev_live_... python check.py example.com
Without MAILGATE_API_KEY it uses the free demo endpoint (3 checks/IP/UTC day)."""
import json, os, sys, urllib.request, urllib.error

BASE = "https://rev-engine-c001.escalatorbrief.workers.dev"
domain = sys.argv[1] if len(sys.argv) > 1 else "example.com"
key = os.environ.get("MAILGATE_API_KEY")
headers = {"Content-Type": "application/json", "User-Agent": "mailgate-preflight-examples/1.0"}
if key:
    headers["Authorization"] = "Bearer " + key
req = urllib.request.Request(BASE + ("/api/deliver" if key else "/api/demo"),
                             data=json.dumps({"domain": domain}).encode(), headers=headers, method="POST")
try:
    with urllib.request.urlopen(req, timeout=15) as r:
        print(r.status, r.read().decode())
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode())
