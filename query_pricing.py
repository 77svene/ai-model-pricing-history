#!/usr/bin/env python3
"""Zero-dependency CLI to query AI model pricing, filter by context/open-weight, and compute local GPU break-even."""

from __future__ import annotations
import argparse, json
from pathlib import Path

DEFAULT_JSON = Path(__file__).parent / "data" / "models_pricing_latest.json"

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Query normalized LLM API pricing & local GPU break-even dataset.")
    p.add_argument("--data", type=Path, default=DEFAULT_JSON)
    p.add_argument("--min-context", type=int, default=0, help="Minimum context window tokens (e.g. 128000 or 1000000).")
    p.add_argument("--open-weight-only", action="store_true", help="Filter to open-weight models only.")
    p.add_argument("--max-blended-usd", type=float, default=None, help="Maximum blended 3:1 USD per 1M tokens.")
    p.add_argument("--gpu-capex-usd", type=float, default=549.0, help="Local GPU purchase price USD for break-even math.")
    p.add_argument("--electricity-usd-per-1m", type=float, default=0.0255, help="Local electricity cost USD per 1M tokens.")
    p.add_argument("--top", type=int, default=15)
    args = p.parse_args(argv)

    rows = json.loads(args.data.read_text(encoding="utf-8"))
    filtered = []
    for r in rows:
        price = r.get("blended_3to1_usd_per_1m")
        if price is None:
            continue
        if int(r.get("context_length") or 0) < args.min_context:
            continue
        if args.open_weight_only and not r.get("is_open_weight"):
            continue
        if args.max_blended_usd is not None and price > args.max_blended_usd:
            continue
        net = price - args.electricity_usd_per_1m
        be = round(args.gpu_capex_usd / net, 2) if net > 0.05 else None
        filtered.append({**r, "custom_breakeven_m_tokens": be})
    filtered.sort(key=lambda x: (x["blended_3to1_usd_per_1m"], -int(x.get("context_length") or 0)))
    print(json.dumps({"matched": len(filtered), "results": filtered[: args.top]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
