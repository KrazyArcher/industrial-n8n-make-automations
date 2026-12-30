# Industrial n8n + Make.com AI Automation Systems

**Enterprise-grade, zero-shortcut B2B automation architectures** engineered for deterministic financial operations, anti-hallucination AI support triage, and Apify-powered revenue & AI-Search (GEO) proposal generation.

Every system in this repository ships as a **dual-platform production package**—NOT a toy 8-node skeleton:
- **35–38 node `n8n_workflow.json`** (`n8n-mcp` validated: `valid: true`, **0 errors, 0 warnings**), complete with organized Creator Hub Sticky Note zones, constant-time HMAC-SHA256 verification, SHA-256 idempotency locking, AI Agent + Structured JSON Output Parser sub-nodes, Slack interactive HITL approval gates (`Wait` webhook resume), 3x exponential retries, per-node HTTP 502 error paths, and a dedicated global `Error Trigger` Dead-Letter Queue.
- **27–28 module `make_blueprint.json`** (structurally verified), with **3 `BasicRouter` gates**, Data Store idempotency locks, and full `onerror` fault handling (`Break`, `Resume`, `Ignore`, + DLQ HTTP alerts).
- **Dark-mode `architecture.svg`** vector architecture diagram + **`mock_payloads/` & `test_payloads.py`** 10-second local dry-run verifier.
- **Zero hardcoded secrets or PII** — 100% clean `{{$env.*}}` placeholders.

---

## Enterprise Systems Matrix

| # | System | Vertical | n8n Nodes (`0` Errors) | Make.com Modules (Routers / `onerror`) | Key Guardrails |
|---|---|---|---:|---:|---|
| **01** | [**Autonomous AI Invoice, PO & Document-to-ERP Ops Engine**](./01_autonomous_invoice_erp_hitl_engine/) | Finance & AP Operations | **35 nodes** (29 exec + 6 zones) | **28 modules** (3 routers · 6 `onerror`) | Constant-time HMAC, PDF/OCR fallback, SHA-256 duplicate lock (`409`), 3-way math/PO reconciliation, Slack CFO HITL (`>= $1,000` or `< 0.90` conf), immutable audit log + DLQ |
| **02** | [**Production AI Support Triage, RAG Knowledge Engine & VIP Escalation**](./02_production_ai_support_rag_escalation/) | SaaS & E-commerce Support | **35 nodes** (29 exec + 6 zones) | **27 modules** (3 routers · 6 `onerror`) | Prompt-injection/spam guard, Redis rate-limit (`429`), Memory + Vector RAG + Order verify, citation allow-list anti-hallucination gate, VIP Slack HITL dossier, CSAT telemetry + DLQ |
| **03** | [**Multi-Agent B2B Account Intelligence & SEO/GEO Proposal Swarm**](./03_multi_agent_b2b_revenue_geo_swarm/) | Digital, RevOps & SEO/GEO Agencies | **38 nodes** (33 exec + 5 zones) | **28 modules** (3 routers · 7 `onerror`) | 7-day SHA-256 account cooldown, 3 live public Apify Store Actors (`reckon-all-in-one-suite`, `reckonseo-auditor`, `reckongeo-generator`), 2-stage LLM "Theory of the Account" + 3 outreach drafts, Slack 1-Click HITL + CRM upsert |

---

## System Architecture Overviews

### 01 · Autonomous AI Invoice, PO & Document-to-ERP Ops Engine
[![System 01 Architecture](./01_autonomous_invoice_erp_hitl_engine/architecture.svg)](./01_autonomous_invoice_erp_hitl_engine/)
- **Explore & Import:** [`01_autonomous_invoice_erp_hitl_engine/`](./01_autonomous_invoice_erp_hitl_engine/) · `python 01_autonomous_invoice_erp_hitl_engine/test_payloads.py`

### 02 · Production AI Support Triage, RAG Knowledge Engine & VIP Escalation
[![System 02 Architecture](./02_production_ai_support_rag_escalation/architecture.svg)](./02_production_ai_support_rag_escalation/)
- **Explore & Import:** [`02_production_ai_support_rag_escalation/`](./02_production_ai_support_rag_escalation/) · `python 02_production_ai_support_rag_escalation/test_payloads.py`

### 03 · Multi-Agent B2B Account Intelligence & SEO/GEO Proposal Swarm (Apify-Powered)
[![System 03 Architecture](./03_multi_agent_b2b_revenue_geo_swarm/architecture.svg)](./03_multi_agent_b2b_revenue_geo_swarm/)
- **Explore & Import:** [`03_multi_agent_b2b_revenue_geo_swarm/`](./03_multi_agent_b2b_revenue_geo_swarm/) · `python 03_multi_agent_b2b_revenue_geo_swarm/test_payloads.py`

---

## 10-Second Local Dry-Run Verification

Every blueprint ships with realistic JSON fixtures (`happy path`, `HITL / VIP escalation`, and `edge-case discrepancy / hallucination block`) so any CTO or ops engineer can verify schema contracts, HMAC signatures, SHA-256 idempotency keys, and routing rules locally with zero external credentials:

```bash
python 01_autonomous_invoice_erp_hitl_engine/test_payloads.py
python 02_production_ai_support_rag_escalation/test_payloads.py
python 03_multi_agent_b2b_revenue_geo_swarm/test_payloads.py
```

---

## Quick Deployment Guides

### Import into n8n (Cloud or Self-Hosted)
1. Open your n8n workspace -> **Workflows -> Add Workflow -> ... -> Import from File**.
2. Upload any `n8n_workflow.json` from folders `01_*`, `02_*`, or `03_*`.
3. Attach your **OpenAI API** credential to the `OpenAi*Model` sub-node.
4. Set the required `{{$env.*}}` environment variables documented in each system's `README.md`.
5. Activate and test against the signed webhook endpoint.

### Import into Make.com
1. Create a new Scenario in Make.com -> bottom toolbar **More (...)** -> **Import Blueprint**.
2. Select any `make_blueprint.json`.
3. Bind your Custom Webhook (`Module 1`), attach the required Data Store(s), and populate scenario variables for `{{$env.*}}`.

---

## Live Ecosystem & Verified Production Proofs

- **Live B2B Automation Portfolio & Scope Audits:** [https://krazyarcher-portfolio.pages.dev/](https://krazyarcher-portfolio.pages.dev/)
- **Public Apify Store Actor Suite (SEO + GEO + Lead Ops):** [https://apify.com/krazyarcher](https://apify.com/krazyarcher)
  - [`krazyarcher/reckon-all-in-one-suite`](https://apify.com/krazyarcher/reckon-all-in-one-suite)
  - [`krazyarcher/reckonseo-auditor`](https://apify.com/krazyarcher/reckonseo-auditor)
  - [`krazyarcher/reckongeo-generator`](https://apify.com/krazyarcher/reckongeo-generator)
- **Official Approved n8n Creator Hub Workflow (`#24744`):** [https://n8n.io/workflows/24744](https://n8n.io/workflows/24744)
- **Free AEO/GEO ROI Hub:** [https://reckon-landing-page.krazyarcher.workers.dev](https://reckon-landing-page.krazyarcher.workers.dev)
- **Dev.to Architecture Deep-Dive (Why 90% of AI Automations Fail + These 3 Blueprints):** [Read on Dev.to](https://dev.to/krazyarcher/why-90-of-ai-automations-fail-in-production-and-3-open-source-n8n-makecom-blueprints-that-ngp)
- **Dev.to Technical Guide (Automated `llms.txt` & JSON-LD):** [Read on Dev.to](https://dev.to/krazyarcher/generate-llmstxt-and-localbusiness-json-ld-for-client-sites-automatically-geo-aeo-2eo)

---

*Need a fault-tolerant, idempotent n8n or Make.com finance, support RAG, or Apify RevOps pipeline deployed for your agency or operations team? Book a 15-minute scope audit at [krazyarcher-portfolio.pages.dev](https://krazyarcher-portfolio.pages.dev/).*
