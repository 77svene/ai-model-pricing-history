# AI Model Pricing, Context-Window & Local GPU Break-Even Temporal Dataset

Normalized **Parquet** + **JSON** temporal dataset tracking **491 live production AI models across 67 providers** (sourced from OpenRouter's public unauthenticated `/api/v1/models` catalog), paired with reproducible **cloud API vs. local GPU break-even calculations** and historical price/context change deltas.

## Snapshot Highlights (`v1.0.0`)
- **Models Normalized:** `491` (`200` open-weight, `18` free-tier, `464` paid with numeric pricing, up to `4,194,304` context tokens)
- **Open-Weight vs. Proprietary Spread:** Median blended 3:1 (75% input / 25% output) price is **`$0.3425 / 1M tokens`** for open-weight models vs. **`$2.2500 / 1M tokens`** for proprietary models (**6.57× spread**)
- **Local GPU Electricity Reference:** `434` paid cloud models exceed an example RTX 5070 local electricity baseline (`~$0.0255 USD / 1M tokens` at `96 tok/s`, `$0.067 CAD/kWh`)
- **Full Summary Table:** See [AI_MODEL_PRICING_AND_LOCAL_GPU_BREAKEVEN.md](AI_MODEL_PRICING_AND_LOCAL_GPU_BREAKEVEN.md)

## Included Files
- `data/models_pricing_latest.parquet` — Normalized catalog of all 491 models (`prompt_usd_per_1m`, `completion_usd_per_1m`, `cache_read_usd_per_1m`, `blended_3to1_usd_per_1m`, `context_length`, `is_open_weight`, `modality`)
- `data/models_price_deltas.parquet` — Append-only temporal log of price changes, context expansions, new listings, and delistings
- `data/cloud_vs_local_breakeven.parquet` — Ranked cloud-vs-local GPU capex break-even table
- `data/dataset_manifest.json` — SHA-256 provenance, source URL, licenses, and quality metrics
- `query_pricing.py` — Zero-dependency Python CLI for filtering models and computing custom GPU capex/electricity break-even volumes

## Quickstart

### Zero-dependency Python CLI
```bash
python3 query_pricing.py --min-context 1000000 --open-weight-only --top 10
python3 query_pricing.py --gpu-capex-usd 549 --electricity-usd-per-1m 0.0255 --top 10
```

### Query directly with DuckDB
```sql
SELECT model_id, context_length, blended_3to1_usd_per_1m, local_rtx5070_breakeven_million_tokens
FROM 'data/models_pricing_latest.parquet'
WHERE context_length >= 1000000 AND blended_3to1_usd_per_1m > 0
ORDER BY blended_3to1_usd_per_1m ASC
LIMIT 10;
```

## License & Attribution
Code & derived schema: MIT License. Underlying catalog metadata retrieved from public OpenRouter `/api/v1/models` endpoint.
