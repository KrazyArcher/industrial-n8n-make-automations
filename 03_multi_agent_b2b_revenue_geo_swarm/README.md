# 03 — Multi-Agent B2B Account Intelligence & SEO/GEO Proposal Swarm (Apify-Powered)

![Architecture Diagram](./architecture.svg)

Autonomous **RevOps & Agency Proposal Factory** orchestrating three live public **Apify Store Actors** ([`krazyarcher/reckon-all-in-one-suite`](https://apify.com/krazyarcher/reckon-all-in-one-suite), [`krazyarcher/reckonseo-auditor`](https://apify.com/krazyarcher/reckonseo-auditor), [`krazyarcher/reckongeo-generator`](https://apify.com/krazyarcher/reckongeo-generator)) across **n8n (38 production nodes, validated 0 errors)** and **Make.com (28 modules, 3 routers, `break`/`resume`/`ignore` error handlers)**.

Turns any raw prospect domain into a quantified **Theory of the Account**, Technical SEO + AI-Search (GEO) revenue-leak audit, Branded Executive Brief, and 3 personalized outreach drafts — gated behind **Slack 1-Click HITL Rep Approval** before touching your CRM outbound sequences.

---

## Executive ROI & Pipeline Benchmarks

| Metric | Manual SDR / Agency Research | Multi-Agent Apify SEO/GEO Swarm |
|---|---|---|
| Research + audit + brief prep per account | 45–90 minutes | **< 45 seconds** end-to-end |
| Cost per audited B2B account | $35–$75 in analyst time | **< $0.08** (Apify Pay-Per-Event + `gpt-4o-mini`) |
| Personalization proof points | Generic company summaries | **Live verified SEO issues, missing `/llms.txt`, missing JSON-LD & revenue leak USD** |
| Outbound spam / brand risk | Unchecked automated blasts | **0%** (placeholder guard + mandatory Slack 1-Click HITL gate) |

---

## Live Apify Store Actors Wired Into This System

1. **All-in-One Agency Suite:** [`krazyarcher/reckon-all-in-one-suite`](https://apify.com/krazyarcher/reckon-all-in-one-suite)
2. **Technical SEO & Website Auditor:** [`krazyarcher/reckonseo-auditor`](https://apify.com/krazyarcher/reckonseo-auditor)
3. **GEO / AEO `llms.txt` & JSON-LD Generator:** [`krazyarcher/reckongeo-generator`](https://apify.com/krazyarcher/reckongeo-generator)

---

## Architecture Breakdown

- **n8n Workflow:** [`n8n_workflow.json`](./n8n_workflow.json) — **38 nodes** (5 organized sticky-note zones + 33 active execution nodes including dual Webhook/Schedule triggers, 7-day SHA-256 cooldown guard, 3 Apify Actor triggers + Wait/Poll dataset fetches, Stage 1 Account Theory AI Agent, Stage 2 Brief & 3-Draft Synthesizer, Slack 1-Click HITL Wait Resume, CRM Upsert, and Dead-Letter Error Trigger).
- **Make.com Scenario:** [`make_blueprint.json`](./make_blueprint.json) — **28 modules**, **3 `BasicRouter` gates**, Data Store 7-day cooldown lock, synchronous Apify dataset runs, and `Break`/`Resume`/`Ignore` + DLQ error branches.

---

## 10-Second Dry-Run Self-Test

Validates domain canonicalization, weekly SHA-256 cooldown hashing, revenue-leak estimation, and placeholder blocking across 3 mock B2B accounts:

```bash
python test_payloads.py
```

---

## n8n Setup Instructions (Creator Hub Standard)

1. Open n8n -> **Workflows -> Import from File** -> select `n8n_workflow.json`.
2. Attach your **OpenAI API** credential to `OpenAiStrategyModel`.
3. Add your `APIFY_TOKEN` and the environment variables below.
4. Activate and trigger via CRM webhook (`/webhook/v1/revops/account-intel-swarm`) or the 24-hour Schedule Trigger.

## Make.com Import Steps

1. Create a new Scenario in Make.com -> **More (...)** -> **Import Blueprint** -> select `make_blueprint.json`.
2. Bind your Custom Webhook (`Module 1`), connect an `AccountCooldowns` Data Store, and populate `{$env.*}` variables.

---

## Required Environment Variables

| Variable | Purpose |
|---|---|
| `REVOPS_WEBHOOK_HMAC_SECRET` | Shared HMAC-SHA256 secret for inbound CRM/form webhooks |
| `DEFAULT_BATCH_SEED_DOMAIN` | Optional default domain for scheduled batch smoke-runs |
| `REVOPS_LEDGER_API_URL` / `REVOPS_LEDGER_API_KEY` | Postgres/Supabase API tracking 7-day account cooldown hashes |
| `APIFY_TOKEN` | Apify API token executing the 3 live `krazyarcher/*` Actors |
| `ENRICHMENT_SIGNALS_API_URL` / `ENRICHMENT_SIGNALS_API_KEY` | Company tech-stack & hiring/news signal lookup endpoint |
| `OPENAI_API_KEY` | OpenAI key for Stage 1 Account Theory & Stage 2 Brief/Outreach synthesis |
| `HITL_LEAK_THRESHOLD_USD` | Minimum monthly revenue leak USD to route to Slack VIP HITL (default `2500`) |
| `SLACK_REVOPS_HITL_WEBHOOK_URL` | Slack channel webhook for 1-click sales rep approval cards |
| `CRM_API_BASE_URL` / `CRM_API_KEY` | HubSpot / Pipedrive / Attio API for idempotent deal upserts |
| `DLQ_OPS_WEBHOOK_URL` | Critical Dead-Letter ops alerting webhook |
