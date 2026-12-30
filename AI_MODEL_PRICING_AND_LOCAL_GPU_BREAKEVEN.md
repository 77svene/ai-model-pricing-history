# Live AI Model Pricing, Context-Window & Local RTX 5070 Break-Even Index

> Generated `2026-12-30T16:16:38.855762Z` from `https://openrouter.ai/api/v1/models` (public unauthenticated catalog, `491` production models across `67` providers) combined with measured HP OMEN RTX 5070 local inference (`96 tok/s`, Hydro-Québec `~\$0.0255 USD` electricity per 1M tokens, `\$549 USD` GPU capex reference).

## Key Cross-Market Indicators
- **Total Models Normalized:** `491` (`200` open-weight, `18` free-tier)
- **Median Blended Price (3:1 Input:Output, USD / 1M tokens):** Open-weight `\$0.3425` vs Proprietary `\$2.25`
- **Models Where Local RTX 5070 Electricity Beats Cloud API:** `434`

## Lowest-Cost >=1M Context Window Models (Blended 3:1 USD / 1M Tokens)
| Model | Provider | Open Weight | Context | Input $/1M | Output $/1M | Blended $/1M |
|---|---|---:|---:|---:|---:|---:|
| `scaledown/extract` | scaledown | False | 1,000,000 | 0.0400 | 0.0000 | 0.0300 |
| `scaledown/summarize` | scaledown | False | 1,000,000 | 0.0400 | 0.0000 | 0.0300 |
| `z-ai/glm-5.3-flash:batch` | z-ai | True | 1,048,576 | 0.0230 | 0.0680 | 0.0343 |
| `thinkingmachines/inkling-2-mini` | thinkingmachines | True | 1,048,576 | 0.0248 | 0.0990 | 0.0433 |
| `qwen/qwen3.7-flash` | qwen | False | 1,000,000 | 0.0300 | 0.1300 | 0.0550 |
| `tencent/hy4.1-flash` | tencent | True | 1,048,576 | 0.0350 | 0.1405 | 0.0614 |
| `mistralai/mistral-5-nano` | mistralai | True | 1,048,576 | 0.0420 | 0.1200 | 0.0615 |
| `deepseek/deepseek-v4.1-flash-1017:batch` | deepseek | True | 1,048,576 | 0.0350 | 0.1490 | 0.0635 |

## Fastest Local RTX 5070 Capex Break-Even vs Cloud API (Highest-Cost Cloud Models)
| Model | Blended $/1M | Break-Even Volume (M Tokens) |
|---|---:|---:|
| `openai/gpt-6.2-cyber` | 80.0000 | 6.9M |
| `openai/gpt-5.4-pro` | 67.5000 | 8.1M |
| `openai/gpt-5.5-pro` | 67.5000 | 8.1M |
| `openai/gpt-5.2-pro` | 57.7500 | 9.5M |
| `openai/gpt-5.4-pro:batch` | 33.7500 | 16.3M |
| `openai/gpt-5.5-pro:batch` | 33.7500 | 16.3M |
| `anthropic/claude-opus-4.1` | 30.0000 | 18.3M |
| `openai/gpt-5.2-pro:batch` | 28.8750 | 19.0M |
