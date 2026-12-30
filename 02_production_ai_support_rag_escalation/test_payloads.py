"""Dry-run verifier for AI Support Triage, Hallucination Gate & VIP Escalation."""

from __future__ import annotations

import hashlib
import hmac
import json
import re
import sys
from pathlib import Path

MOCK_DIR = Path(__file__).resolve().parent / "mock_payloads"
DEMO_SECRET = "local-support-hmac-secret"
INJECTION_RE = re.compile(r"(ignore previous instructions|reveal system prompt|drop table|<script>)", re.I)


def evaluate_support_gate(payload: dict) -> dict:
    ctx = payload["simulated_context"]
    valid_docs = set(ctx["valid_doc_ids"])
    cited = ctx["cited_doc_ids"]
    hallucinated = any(doc not in valid_docs for doc in cited)
    grounded = (not hallucinated) and (len(cited) > 0 or (ctx["intent"] == "ORDER_STATUS" and ctx["order_verified"]))
    safe_intent = ctx["intent"] == "FAQ" or (ctx["intent"] == "ORDER_STATUS" and ctx["order_verified"])

    if (
        ctx["vip_escalation_required"]
        or ctx["intent"] in {"REFUND_BILLING", "LEGAL_CHURN"}
        or (ctx["is_vip"] and ctx["sentiment_score"] < -0.25)
        or ctx["urgency"] == "CRITICAL"
    ):
        route = "VIP_HITL_ESCALATE"
    elif (
        grounded
        and not ctx["promises_refund_or_credit"]
        and safe_intent
        and ctx["confidence"] >= 0.88
        and ctx["sentiment_score"] > -0.35
    ):
        route = "AUTO_REPLY"
    else:
        route = "STANDARD_HELPDESK_QUEUE"

    return {"grounded": grounded, "hallucinated": hallucinated, "route": route}


def main() -> int:
    files = sorted(MOCK_DIR.glob("*.json"))
    if not files:
        print("[FAIL] No mock payloads found.")
        return 1

    failures = 0
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        if INJECTION_RE.search(data["message"]):
            print(f"[FAIL] {f.name}: unexpected prompt injection in test fixture")
            failures += 1
        sig = hmac.new(DEMO_SECRET.encode(), json.dumps(data).encode(), hashlib.sha256).hexdigest()
        dedup = hashlib.sha256(
            f"{data['channel']}|{data['customer_id']}|{data['message'][:250]}".encode()
        ).hexdigest()

        res = evaluate_support_gate(data)
        ok = res["route"] == data["expected_route"]
        if not ok:
            failures += 1
        print(
            f"[{'PASS' if ok else 'FAIL'}] {f.name} | route={res['route']} "
            f"(expected={data['expected_route']}) | grounded={res['grounded']} | "
            f"hallucinated={res['hallucinated']} | sha256={dedup[:12]}... | hmac={sig[:12]}..."
        )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
