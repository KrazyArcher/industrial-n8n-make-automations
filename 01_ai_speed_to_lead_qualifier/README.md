# 01 — Industrial AI Speed-to-Lead & Multi-Channel Qualification Engine

**Target Verticals:** Home-Service Businesses, B2B Agencies, High-Ticket Consultancies  
**Platforms Included:** `n8n_workflow.json` (n8n v1+) & `make_blueprint.json` (Make.com)

## Architecture

```mermaid
flowchart LR
    A[Signed Webhook Intake] --> B[HMAC/Secret Guard + SHA-256 Dedup]
    B -->|Invalid| C[HTTP 401 Reject]
    B -->|Valid| D[LLM Intent & Urgency Scorer]
    D --> E[JSON Normalizer]
    E --> F[Idempotent CRM Upsert]
    E --> G[Sub-60s Slack/SMS Alert]
    F --> H[HTTP 200 Accepted]
    ERR[Dead-Letter Error Trigger] --> DLQ[Structured Ops Alert]
```

## ROI & Performance Benchmarks
- **Response Time:** Sub-60 second qualification and rep routing (vs. 42-hour industry average).
- **Zero Duplicate CRM Records:** Deterministic daily SHA-256 `dedup_hash` (`email|phone|date`) passed via `X-Idempotency-Key`.
- **Resilience:** Built-in retry-on-fail for LLM & CRM endpoints + dedicated Dead-Letter Error Trigger.

## Required Environment Variables
| Variable | Purpose | Example Placeholder |
|---|---|---|
| `WEBHOOK_SECRET` | Shared secret for `x-webhook-secret` header | `replace-with-webhook-secret` |
| `OPENAI_API_KEY` | LLM JSON intent scoring (`gpt-4o-mini`) | `sk-...` |
| `CRM_UPSERT_WEBHOOK_URL` | HubSpot / Pipedrive / GoHighLevel endpoint | `https://crm.yourdomain.com/upsert` |
| `CRM_API_KEY` | Bearer token for CRM API | `crm-token` |
| `SLACK_ALERT_WEBHOOK_URL` | Slack Incoming Webhook for sales alerts | `https://hooks.slack.com/services/...` |
| `DLQ_OPS_WEBHOOK_URL` | Dead-Letter Queue / Ops alerting endpoint | `https://ops.yourdomain.com/dlq` |

## Setup Steps
1. **n8n:** Import `n8n_workflow.json` via *Workflows -> Import from File*, configure the environment variables above, and activate.
2. **Make.com:** Create a new scenario -> *More (...) -> Import Blueprint* -> select `make_blueprint.json`, bind your Custom Webhook, and map environment variables.
