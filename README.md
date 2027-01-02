# AI Model Pricing, Context-Window & Capability-Matched Local GPU TCO Dataset

Normalized **Parquet** + **JSON** temporal dataset tracking **490+ live production AI models across 67 providers** (sourced from OpenRouter's public `/api/v1/models` catalog), with strict **capability-matched local GPU Total Operating Cost (TCO)** comparisons and a portable SHA-256 verified manifest (`data/dataset_manifest.json`).

## Methodology & Honesty Disclosures
- **Apples-to-Apples Capability Matching:** Local 12 GB VRAM hardware (e.g., RTX 5070) is compared **only against `<=14B` open-weight models** that fit in 12 GB VRAM—never against 70B+ or frontier proprietary models.
- **Full Total Operating Cost (TCO), Not Electricity Alone:** Accounts for separate input prefill (~1,800 tok/s) vs output decode (~96 tok/s, concurrency=1), 36-month amortized GPU+host depreciation (`$999` over 36 mo at 15% duty cycle = `$0.2156/1M`), and marginal electricity (`$0.0090/1M`) → **`$0.2246 USD / 1M` blended 3:1 tokens**.
- **Theoretical Estimates Only:** On comparable `<=14B` paid endpoints, cloud APIs remain cheaper at 15% duty cycle on most endpoints while offering elastic batch concurrency. All comparisons are **theoretical planning estimates, not realized operational savings**.

## Zero-Install Quickstart (DuckDB SQL over Raw Parquet)
```sql
SELECT model_id, provider, context_length, blended_3to1_usd_per_1m
FROM 'https://raw.githubusercontent.com/77svene/ai-model-pricing-history/main/data/models_pricing_latest.parquet'
WHERE context_length >= 1000000 AND blended_3to1_usd_per_1m > 0
ORDER BY blended_3to1_usd_per_1m ASC
LIMIT 10;
```

## Zero-Dependency Python CLI
```bash
python3 query_pricing.py --comparable-12gb-only --top 10
python3 query_pricing.py --min-context 1000000 --open-weight-only --top 10
```

## Portable Manifest & Integrity Verification (`portable-v2`)
Every automated update writes relative-path SHA-256 hashes and exact byte sizes to [`data/dataset_manifest.json`](data/dataset_manifest.json):
```bash
python3 -c "import hashlib,json,pathlib; m=json.load(open('data/dataset_manifest.json')); print({k: hashlib.sha256(pathlib.Path(v['path']).read_bytes()).hexdigest()==v['sha256'] for k,v in m['artifacts'].items()})"
```

## Contents & Licenses
- `data/models_pricing_latest.parquet` / `data/models_pricing_latest.json` — Latest normalized pricing & capability snapshot (`CC-BY-4.0`)
- `data/models_price_deltas.parquet` — Historical price & context-window delta events (`CC-BY-4.0`)
- `data/cloud_vs_local_breakeven.parquet` — Comparable `<=14B` open-weight cloud vs local RTX 5070 TCO table (`CC-BY-4.0`)
- [`AI_MODEL_PRICING_AND_LOCAL_GPU_BREAKEVEN.md`](AI_MODEL_PRICING_AND_LOCAL_GPU_BREAKEVEN.md) — Human-readable snapshot summary
- `query_pricing.py` — Zero-dependency Python CLI (`MIT`, see [`LICENSE`](LICENSE))

## Companion Open-Source Tool
- [llms-txt-geo-studio-action](https://github.com/77svene/llms-txt-geo-studio-action) — Zero-dependency GitHub Action & CLI for generating `llms.txt` / `llms-full.txt` and validating `llms.txt` + RFC 9116 `security.txt` with SARIF 2.1.0 CI output.

## MCP Server & Programmatic x402 API Access

Query live normalized pricing (`490+` models) and local RTX 5070 break-even TCO directly from AI agents, Claude Desktop, or Cursor via the official MCP server:

- **MCP Server Repository:** https://github.com/77svene/sentinel-mcp-server (`server.json`, `smithery.yaml`, `glama.json` included)
- **Measured Latency:** `4.34 ms` per normalized snapshot response.
- **Payment Protocol:** Standard x402 v2 USDC micropayments with strict client-side spending caps and authenticated order recovery.
