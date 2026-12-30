"""Dry-run verifier for B2B Account Intelligence & Apify SEO/GEO Proposal Swarm."""

from __future__ import annotations

import hashlib
import hmac
import json
import re
import sys
from pathlib import Path

MOCK_DIR = Path(__file__).resolve().parent / "mock_payloads"
DEMO_SECRET = "local-revops-hmac-secret"
DOMAIN_RE = re.compile(r"^[a-z0-9.-]+\.[a-z]{2,}$")


def normalize_domain(raw: str) -> str:
    clean = re.sub(r"^https?://", "", raw.strip().lower())
    clean = re.sub(r"^www\.", "", clean)
    return clean.split("/")[0].split("?")[0]


def score_swarm(payload: dict) -> dict:
    sw = payload["simulated_swarm"]
    leak_usd = round(((100 - sw["seo_score"]) * 45) + ((100 - sw["geo_score"]) * 55) + (sw["critical_issues"] * 250))
    if (not sw["has_placeholder"]) and sw["confidence"] >= 0.85 and leak_usd >= 2500:
        route = "VIP_HITL_SLACK"
    else:
        route = "NURTURE_CRM_ONLY"
    return {"leak_usd": leak_usd, "route": route}


def main() -> int:
    files = sorted(MOCK_DIR.glob("*.json"))
    if not files:
        print("[FAIL] No mock payloads found.")
        return 1

    failures = 0
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        domain = normalize_domain(data["domain"])
        if not DOMAIN_RE.match(domain):
            print(f"[FAIL] {f.name}: invalid normalized domain '{domain}'")
            failures += 1
        sig = hmac.new(DEMO_SECRET.encode(), json.dumps(data).encode(), hashlib.sha256).hexdigest()
        dedup = hashlib.sha256(f"{domain}|2026-W53".encode()).hexdigest()

        res = score_swarm(data)
        ok = res["route"] == data["expected_route"]
        if not ok:
            failures += 1
        print(
            f"[{'PASS' if ok else 'FAIL'}] {f.name} | domain={domain} | "
            f"leak_usd=${res['leak_usd']}/mo | route={res['route']} "
            f"(expected={data['expected_route']}) | sha256={dedup[:12]}... | hmac={sig[:12]}..."
        )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
