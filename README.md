# Industrial n8n + Make.com Automation Blueprints

Production-grade, idempotent B2B agency & SaaS automation blueprints engineered for zero-duplicate execution, sub-60s lead response, failed-payment recovery, and automated SEO/AI-Search (GEO) client audits.

Every blueprint in this repository includes:
- **Import-ready `n8n_workflow.json`** (validated with `n8n-mcp` — 0 errors, 0 warnings)
- **Import-ready `make_blueprint.json`** (Make.com scenario blueprint with routers & `onerror` dead-letter handlers)
- **Architecture README** (Mermaid diagrams, ROI benchmarks, and environment variable tables)

---

## Included Blueprints

| # | Blueprint | Target Vertical | Core Architecture |
|---|---|---|---|
| **01** | [`01_ai_speed_to_lead_qualifier`](./01_ai_speed_to_lead_qualifier/) | Home-Service & B2B Agencies | Signed webhook guard -> SHA-256 daily dedup -> LLM JSON intent scoring -> Idempotent CRM upsert + Slack alert + DLQ |
| **02** | [`02_idempotent_commerce_order_recovery`](./02_idempotent_commerce_order_recovery/) | E-commerce / Shopify / Stripe Ops | Signed commerce webhook -> Event-ID idempotency key -> Paid fulfillment sync OR 3-step smart dunning + DLQ |
| **03** | [`03_apify_b2b_seo_geo_audit_factory`](./03_apify_b2b_seo_geo_audit_factory/) | Digital & SEO/GEO Agencies | Domain batch trigger -> Live Apify SEO & GEO Actors -> LLM Executive ROI Brief -> Slack Deal Card + DLQ |

---

## Quick Import Guides

### n8n (Self-Hosted or Cloud)
1. Open your n8n workspace and click **Workflows -> Add Workflow**.
2. Click the top-right **...** menu -> **Import from File** and select any `n8n_workflow.json`.
3. Configure the required environment variables listed in that blueprint's `README.md`.
4. Activate the workflow and send a test `POST` payload.

### Make.com
1. Create a new Scenario in Make.com.
2. Click **More (...)** on the bottom toolbar -> **Import Blueprint** and select any `make_blueprint.json`.
3. Bind your Custom Webhook and replace the `{{$env.*}}` placeholders with your scenario variables or connections.

---

## Live Ecosystem & Proof

- **Agency Portfolio & Architecture Proof:** [https://krazyarcher-portfolio.pages.dev/](https://krazyarcher-portfolio.pages.dev/)
- **Apify Store Actor Suite (SEO + GEO + Lead Ops):** [https://apify.com/krazyarcher](https://apify.com/krazyarcher)
- **Live n8n Creator Hub Workflow (`#24744`):** [https://n8n.io/workflows/24744](https://n8n.io/workflows/24744)
- **Free AEO/GEO ROI Hub:** [https://reckon-landing-page.krazyarcher.workers.dev](https://reckon-landing-page.krazyarcher.workers.dev)
- **Dev.to Technical Guide (Automated `llms.txt` & `LocalBusiness` JSON-LD):** [Read on Dev.to](https://dev.to/krazyarcher/generate-llmstxt-and-localbusiness-json-ld-for-client-sites-automatically-geo-aeo-2eo)

---

*Need a custom idempotent n8n/Make.com pipeline, webhook recovery audit, or Apify data-ops engine deployed for your agency? Visit [krazyarcher-portfolio.pages.dev](https://krazyarcher-portfolio.pages.dev/).*
