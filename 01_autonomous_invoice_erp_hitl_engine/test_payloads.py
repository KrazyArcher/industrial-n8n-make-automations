"""Dry-run schema, HMAC, SHA-256 idempotency, and math reconciliation verifier."""

from __future__ import annotations

import hashlib
import hmac
import json
import sys
from pathlib import Path

MOCK_DIR = Path(__file__).resolve().parent / "mock_payloads"
DEMO_SECRET = "local-dry-run-hmac-secret"


def reconcile(payload: dict) -> dict:
    ext = payload["simulated_extraction"]
    computed_sub = round(sum(i["quantity"] * i["unit_price"] for i in ext["line_items"]), 2)
    computed_total = round(computed_sub + ext["tax"], 2)
    math_valid = abs(computed_sub - ext["subtotal"]) <= 0.02 and abs(computed_total - ext["total"]) <= 0.02
    po_auth = float(ext["po_authorized_total"])
    po_matched = po_auth > 0 and (abs(ext["total"] - po_auth) / po_auth) <= 0.01
    if not math_valid or not po_matched:
        route = "DISCREPANCY"
    elif ext["confidence"] >= 0.90 and ext["total"] < 1000.0:
        route = "AUTO_STAGE"
    else:
        route = "HITL_APPROVAL"
    return {"math_valid": math_valid, "po_matched": po_matched, "route": route}


def main() -> int:
    files = sorted(MOCK_DIR.glob("*.json"))
    if not files:
        print("[FAIL] No mock payloads found.")
        return 1

    seen_hashes: set[str] = set()
    failures = 0
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        for req in ("correlation_id", "source_channel", "vendor_name", "po_number"):
            if not data.get(req):
                print(f"[FAIL] {f.name}: missing required field '{req}'")
                failures += 1
        sig = hmac.new(DEMO_SECRET.encode(), json.dumps(data).encode(), hashlib.sha256).hexdigest()
        seed = f"{data['vendor_name'].lower()}|{data['po_number'].upper()}|{data['raw_text'][:600]}"
        idem = hashlib.sha256(seed.encode()).hexdigest()
        assert idem not in seen_hashes, f"Unexpected duplicate hash in {f.name}"
        seen_hashes.add(idem)

        res = reconcile(data)
        ok = res["route"] == data["expected_route"]
        status = "PASS" if ok else "FAIL"
        if not ok:
            failures += 1
        print(
            f"[{status}] {f.name} | route={res['route']} (expected={data['expected_route']}) | "
            f"math_valid={res['math_valid']} | po_matched={res['po_matched']} | "
            f"sha256={idem[:12]}... | hmac={sig[:12]}..."
        )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
