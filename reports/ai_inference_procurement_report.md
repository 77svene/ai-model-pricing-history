# AI Inference Procurement & Hardware-vs-Cloud Cost Report

- **Generated (UTC):** `2027-01-02T02:24:32.948004Z`
- **Source:** `https://openrouter.ai/api/v1/models` (fingerprint `217097366b892eaf52368522`, snapshot `2027-01-02T02:02:41.097772Z`)
- **Live Host Hardware Telemetry:** NVIDIA RTX 5070 12 GB (`8.13 W` observed; Hydro-Québec Rate D `$0.10342` CAD/kWh)

## Verified Market & TCO Benchmarks
- Models tracked: **490** across **67** providers (`201` open-weight, `18` free-tier)
- Comparable 12 GB VRAM open-weight models analyzed: **32**
- Median comparable 12 GB cloud blended price: **$0.12 USD / 1M tokens** (vs proprietary median **$2.4 USD / 1M**)
- Local RTX 5070 theoretical full TCO (15% duty): **$0.2246 USD / 1M** (marginal electricity **$0.009 USD / 1M**)
- Comparable 12 GB models cheaper locally (theoretical full TCO): **7** vs cheaper via cloud API: **24**
- Price delta events recorded across history: **1**

> **Uncertainty Notice:** Local TCO figures are modeled engineering estimates, **not** realized operational savings (`realized_operational_savings_usd = 0.0`).
