#!/usr/bin/env python3
"""Zero-dependency CLI to query AI model pricing and compute capability-matched local GPU full TCO."""

from __future__ import annotations
import argparse, json
from pathlib import Path

DEFAULT_JSON = Path(__file__).parent / "data" / "models_pricing_latest.json"

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Query normalized LLM API pricing & capability-matched local GPU TCO.")
    p.add_argument("--data", type=Path, default=DEFAULT_JSON)
    p.add_argument("--min-context", type=int, default=0)
    p.add_argument("--open-weight-only", action="store_true")
    p.add_argument("--comparable-12gb-only", action="store_true", help="Only include <=14B open-weight models runnable on 12 GB VRAM.")
    p.add_argument("--local-tco-usd-per-1m", type=float, default=0.2246, help="Full local TCO USD/1M (electricity + hardware amortization).")
    p.add_argument("--top", type=int, default=15)
    args = p.parse_args(argv)

    rows = json.loads(args.data.read_text(encoding="utf-8"))
    filtered = []
    for r in rows:
        price = r.get("blended_3to1_usd_per_1m")
        if price is None or int(r.get("context_length") or 0) < args.min_context:
            continue
        if args.open_weight_only and not r.get("is_open_weight"):
            continue
        if args.comparable_12gb_only and not r.get("rtx5070_12gb_vram_comparable"):
            continue
        spread = round(price - args.local_tco_usd_per_1m, 6) if r.get("rtx5070_12gb_vram_comparable") else None
        filtered.append({**r, "custom_theoretical_tco_spread_usd_per_1m": spread})
    filtered.sort(key=lambda x: (x["blended_3to1_usd_per_1m"], -int(x.get("context_length") or 0)))
    print(json.dumps({"matched": len(filtered), "theoretical_estimate_not_realized_savings": True, "results": filtered[: args.top]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
