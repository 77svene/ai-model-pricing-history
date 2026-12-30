# AI Model Pricing, Context-Window & Capability-Matched Local GPU TCO Dataset

Normalized **Parquet** + **JSON** temporal dataset tracking **491 live production AI models across 67 providers** (sourced from OpenRouter's public `/api/v1/models` catalog), with strict **capability-matched local GPU Total Operating Cost (TCO)** comparisons.

## What Changed in `v1.1.0` (Methodology Correction)
- **Apples-to-Apples Capability Matching:** Local 12 GB VRAM hardware (e.g., RTX 5070) is compared **only against `<=14B` open-weight models** that fit in 12 GB VRAM—never against 70B+ or frontier proprietary models.
- **Full Total Operating Cost (TCO), Not Electricity Alone:** Accounts for separate input prefill (~1,800 tok/s) vs output decode (~96 tok/s, concurrency=1), 36-month amortized GPU+host depreciation (`$999` over 36 mo at 15% duty cycle = `$0.2156/1M`), and marginal electricity (`$0.0090/1M`) -> **`$0.2246 USD / 1M` blended 3:1 tokens**.
- **Honest Disclosure:** On comparable `<=14B` paid endpoints (`32` models, median cloud price `$0.11/1M`), cloud APIs are cheaper at 15% duty cycle on `25` endpoints while local TCO beats `7` endpoints. All figures are **theoretical planning estimates, not realized operational savings**.

## Quickstart
```bash
python3 query_pricing.py --comparable-12gb-only --top 10
python3 query_pricing.py --min-context 1000000 --open-weight-only --top 10
```

See [AI_MODEL_PRICING_AND_LOCAL_GPU_BREAKEVEN.md](AI_MODEL_PRICING_AND_LOCAL_GPU_BREAKEVEN.md) for the full snapshot tables.
