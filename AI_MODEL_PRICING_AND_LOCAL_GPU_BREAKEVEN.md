# Live AI Model Pricing, Context-Window & Capability-Matched Local GPU TCO Index

> Generated `2026-12-30T23:02:31.027970Z` from `https://openrouter.ai/api/v1/models` (`491` production models across `67` providers).
> **Methodology & Honesty Disclosure:** Local RTX 5070 (12 GB VRAM) total operating cost (TCO) is compared **ONLY against comparable <=14B open-weight models** that fit in 12 GB VRAM—never against 70B+ or frontier proprietary cloud models. TCO (`~$0.2246 USD / 1M` blended 3:1 tokens) accounts for separate input prefill (~1,800 tok/s) vs output decode (~96 tok/s, concurrency=1), 36-month hardware depreciation (`$999` GPU+host allocation at 15% duty cycle), and marginal Hydro-Quebec electricity (`$0.0090 / 1M`). **All comparisons are theoretical planning estimates—NOT realized operational savings (`realized_operational_savings_usd = $0.00`).**

## Key Cross-Market Indicators
- **Total Models Normalized:** `491` (`200` open-weight, `18` free-tier)
- **Comparable 12 GB VRAM Open-Weight Paid Models:** `32` (median cloud blended 3:1 price: `$0.11 / 1M`)
- **Estimated Local RTX 5070 Full TCO (15% duty, single-stream):** `$0.2246 / 1M` (`$0.009` electricity + `$0.2156` hardware amortization)
- **Theoretical TCO Verdict on Comparable <=14B Tier:** Local TCO beats `7` cloud endpoints; cloud APIs remain cheaper at 15% duty cycle on `25` endpoints (and offer elastic batch concurrency).

## Lowest-Cost >=1M Context Window Models (Blended 3:1 USD / 1M Tokens)
| Model | Provider | Tier | Context | Input $/1M | Output $/1M | Blended $/1M |
|---|---|---|---:|---:|---:|---:|
| `scaledown/extract` | scaledown | PROPRIETARY_CLOUD_ONLY | 1,000,000 | 0.0400 | 0.0000 | 0.0300 |
| `scaledown/summarize` | scaledown | PROPRIETARY_CLOUD_ONLY | 1,000,000 | 0.0400 | 0.0000 | 0.0300 |
| `z-ai/glm-5.3-flash:batch` | z-ai | LARGE_OPEN_WEIGHT_EXCEEDS_12GB_VRAM | 1,048,576 | 0.0230 | 0.0680 | 0.0343 |
| `thinkingmachines/inkling-2-mini` | thinkingmachines | LOCAL_12GB_COMPARABLE_OPEN_WEIGHT | 1,048,576 | 0.0248 | 0.0990 | 0.0433 |
| `qwen/qwen3.7-flash` | qwen | PROPRIETARY_CLOUD_ONLY | 1,000,000 | 0.0300 | 0.1300 | 0.0550 |
| `tencent/hy4.1-flash` | tencent | LARGE_OPEN_WEIGHT_EXCEEDS_12GB_VRAM | 1,048,576 | 0.0350 | 0.1405 | 0.0614 |
| `mistralai/mistral-5-nano` | mistralai | LOCAL_12GB_COMPARABLE_OPEN_WEIGHT | 1,048,576 | 0.0420 | 0.1200 | 0.0615 |
| `deepseek/deepseek-v4.1-flash-1017:batch` | deepseek | LARGE_OPEN_WEIGHT_EXCEEDS_12GB_VRAM | 1,048,576 | 0.0350 | 0.1490 | 0.0635 |

## Capability-Matched <=14B Open-Weight Cloud API vs. Local RTX 5070 Full TCO (Theoretical Only)
| Comparable <=14B Model | Cloud Blended $/1M | Est. Local TCO $/1M | Theoretical Spread $/1M | Cheaper at 15% Duty |
|---|---:|---:|---:|---|
| `aion-labs/aion-rp-llama-3.1-8b` | 1.0000 | 0.2246 | +0.7754 | Local RTX 5070 (theoretical) |
| `thinkingmachines/inkling-2-small` | 0.5175 | 0.2246 | +0.2929 | Local RTX 5070 (theoretical) |
| `thinkingmachines/inkling-small:batch` | 0.5100 | 0.2246 | +0.2854 | Local RTX 5070 (theoretical) |
| `thinkingmachines/inkling-2-small:tee` | 0.4750 | 0.2246 | +0.2504 | Local RTX 5070 (theoretical) |
| `thedrummer/unslopnemo-12b` | 0.4000 | 0.2246 | +0.1754 | Local RTX 5070 (theoretical) |
| `qwen/qwen3-vl-8b-instruct` | 0.3750 | 0.2246 | +0.1504 | Local RTX 5070 (theoretical) |
| `mistralai/mistral-small-2603` | 0.2625 | 0.2246 | +0.0379 | Local RTX 5070 (theoretical) |
| `mistralai/ministral-14b-2512` | 0.2000 | 0.2246 | -0.0246 | Cloud API |
| `meta-llama/llama-guard-4-12b` | 0.1800 | 0.2246 | -0.0446 | Cloud API |
| `mistralai/ministral-8b-2512` | 0.1500 | 0.2246 | -0.0746 | Cloud API |
