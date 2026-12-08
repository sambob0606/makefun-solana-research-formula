#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula (1-600 chars) to /output/entry.txt:
an ordered daily loop for automating Solana market research and alerting.
Stdlib only.
"""

import os

FORMULA = (
    "DAILY SOL RESEARCH FORMULA - 06:00 UTC cron (GitHub Actions). "
    "1) PULL: CoinGecko SOL price + 24h vol; Helius RPC on-chain "
    "(new mints, DEX vol via Birdeye, whale moves >$500k via Solscan); "
    "LunarCrush sentiment; DefiLlama TVL. "
    "2) SCORE: flag if |24h change| > 8% vs 7d mean, vol > 2x 30d avg, "
    "or new-token mints > 150/day. "
    "3) BRIEF: GPT-4o-mini writes a 5-line brief of top 3 signals. "
    "4) ALERT: Telegram bot, only on flags; 6h cooldown per signal hash; "
    "dedupe by hash; quiet days run, alerts only on flags. "
    "5) SAFE: retry 3x, 30s backoff, cache last-good data, "
    "cap cost $2/day, page on missing feed."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)
    print(f"[{len(FORMULA)} chars -> {out_path}]")


if __name__ == "__main__":
    main()
