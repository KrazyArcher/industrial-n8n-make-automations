# 03 — Automated B2B Lead Audit, SEO & AI-Search (GEO) Proposal Factory

**Target Verticals:** Digital Marketing Agencies, SEO/AEO/GEO Consultancies, B2B Outbound Teams  
**Platforms Included:** `n8n_workflow.json` (n8n v1+) & `make_blueprint.json` (Make.com)

## Architecture

```mermaid
flowchart LR
    A[Domain Batch Webhook] --> B[Apify SEO Auditor Actor]
    B --> C[Apify GEO Generator Actor]
    C --> D[LLM Executive ROI Audit Brief]
    D --> E[Slack Deal Card Alert]
    E --> F[HTTP 200 Audit Brief Response]
    ERR[Dead-Letter Error Trigger] --> DLQ[Ops DLQ Alert]
```

## Powered by Live Apify Store Actors
- **SEO Auditor:** [`krazyarcher/reckonseo-auditor`](https://apify.com/krazyarcher)
- **GEO / `llms.txt` + JSON-LD Generator:** [`krazyarcher/reckongeo-generator`](https://apify.com/krazyarcher)
- **Full Apify Suite:** [`https://apify.com/krazyarcher`](https://apify.com/krazyarcher)

## ROI & Performance Benchmarks
- **Proposal Speed:** Turns any prospect domain into an executive technical SEO + AI-Search (GEO) gap report in under 60 seconds.
- **Higher Close Rates:** Surfaces missing `llms.txt`, broken `LocalBusiness` JSON-LD, and crawlability gaps directly inside a Slack deal card.

## Required Environment Variables
| Variable | Purpose | Example Placeholder |
|---|---|---|
| `APIFY_TOKEN` | Apify API token for running public Store Actors | `replace-with-apify-token` |
| `OPENAI_API_KEY` | LLM executive ROI summary generator | `sk-...` |
| `SLACK_DEAL_CARD_WEBHOOK_URL` | Slack channel webhook for sales deal cards | `https://hooks.slack.com/services/...` |
| `DLQ_OPS_WEBHOOK_URL` | Dead-Letter Queue ops alerting endpoint | `https://ops.yourdomain.com/dlq` |

## Setup Steps
1. **n8n:** Import `n8n_workflow.json`, add `APIFY_TOKEN` and `OPENAI_API_KEY` to your n8n environment, and trigger via `POST /webhook/seo-geo-audit-factory` with `{"domain": "https://client-site.com"}`.
2. **Make.com:** Import `make_blueprint.json`, bind your Custom Webhook, and set your Apify & OpenAI tokens.
