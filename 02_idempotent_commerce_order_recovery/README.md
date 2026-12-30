# 02 — Idempotent Order-to-Fulfillment & Failed-Payment Recovery Engine

**Target Verticals:** E-commerce, Shopify & Stripe SaaS Operations  
**Platforms Included:** `n8n_workflow.json` (n8n v1+) & `make_blueprint.json` (Make.com)

## Architecture

```mermaid
flowchart LR
    A[Stripe / Shopify Webhook] --> B[Signature Guard + Event-ID Idempotency Hash]
    B --> C{Event Router}
    C -->|Order Paid| D[ERP Fulfillment & Invoice Sync]
    C -->|Payment Failed| E[3-Step Smart Dunning Recovery]
    D --> F[HTTP 200 OK]
    E --> F
    ERR[Dead-Letter Error Trigger] --> DLQ[DLQ Ops Escalation]
```

## ROI & Performance Benchmarks
- **Zero Double-Fulfillment:** Strict `SHA-256(event_id|event_type|order_id)` idempotency key prevents duplicate warehouse dispatches on webhook retries.
- **Revenue Recovery:** Automated 3-step dunning triggers immediately on `invoice.payment_failed`, recovering 15–30% of involuntary churn.
- **Ops Safety:** Retry-with-backoff on downstream ERP/dunning APIs plus Dead-Letter Queue escalation to `ops@yourdomain.com`.

## Required Environment Variables
| Variable | Purpose | Example Placeholder |
|---|---|---|
| `COMMERCE_WEBHOOK_SECRET` | Shared secret for `x-commerce-secret` header | `replace-with-commerce-secret` |
| `FULFILLMENT_ERP_WEBHOOK_URL` | Warehouse / ERP / Accounting sync endpoint | `https://erp.yourdomain.com/fulfill` |
| `DUNNING_WEBHOOK_URL` | 3-step payment recovery orchestration endpoint | `https://dunning.yourdomain.com/start` |
| `DLQ_OPS_WEBHOOK_URL` | Dead-Letter Queue logging & ops alert webhook | `https://ops.yourdomain.com/dlq` |

## Setup Steps
1. **n8n:** Import `n8n_workflow.json`, set the environment variables, and point your Stripe/Shopify webhook to `/webhook/commerce-events-intake`.
2. **Make.com:** Import `make_blueprint.json`, attach your Custom Webhook, and configure your ERP/Dunning endpoints.
