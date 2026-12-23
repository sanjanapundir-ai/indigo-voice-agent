"""Checks the Mesa mock API against the seed records before testing by voice.

Run:  MESA_KEY=your_key python3 tests/api_check.py
The key is read from the environment and never saved or printed.
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request

BASE = os.environ.get("MESA_BASE", "https://api-production-ace1b4c4.up.railway.app/v1") + "/airline/"
KEY = os.environ.get("MESA_KEY") or sys.exit("Set MESA_KEY first.")


def call(method, path, data, key=KEY):
    url, body = BASE + path, None
    headers = {"Authorization": f"Bearer {key}"}
    if method == "GET":
        url += "?" + urllib.parse.urlencode(data)
    else:
        body, headers["Content-Type"] = json.dumps(data).encode(), "application/json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, body, headers, method=method), timeout=15) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, {}


CASES = [
    ("verify Sharma", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Sharma"}, 200, {"status": "cancelled"}),
    ("wrong last name", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Kumar"}, 404, {"error": "BOOKING_NOT_FOUND"}),
    ("missing last name", "GET", "bookings", {"pnr": "SB7K2P"}, 422, {"field": "last_name"}),
    ("alternatives", "GET", "alternatives", {"pnr": "SB7K2P"}, 200, {}),
    ("rebook option 1", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-1"}, 200, {"seat": "14C"}),
    ("full option", "POST", "rebook", {"pnr": "SB8M4Q", "option_id": "OPT-1"}, 409, {"available": ["OPT-2"]}),
    ("unknown option", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-9"}, 404, {"error": "OPTION_NOT_FOUND"}),
    ("refund Das", "POST", "refund", {"pnr": "SB3D6W"}, 200, {"refund_id": "RF-9698", "amount_inr": 8120}),
]

failed = 0
for name, method, path, data, status, want in CASES + [("wrong key", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Sharma"}, 401, {})]:
    got, body = call(method, path, data, "wrong" if name == "wrong key" else KEY)
    ok = got == status and all(body.get(k) == v for k, v in want.items())
    failed += not ok
    print("PASS" if ok else "FAIL", name, got, "" if ok else body)
sys.exit(bool(failed))
