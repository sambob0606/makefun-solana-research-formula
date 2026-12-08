# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sambob0606/makefun-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sambob0606/makefun-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research
and alerting, entered in make.fun's
[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
bounty ($2.00 total prize).

## The entry

`main.py` (Python 3.13, stdlib only) writes a single formula text
(597 characters, inside the 1–600 gate) to `/output/entry.txt`:

> DAILY SOL RESEARCH FORMULA - 06:00 UTC cron (GitHub Actions). 1) PULL:
> CoinGecko SOL price + 24h vol; Helius RPC on-chain (new mints, DEX vol via
> Birdeye, whale moves >$500k via Solscan); LunarCrush sentiment; DefiLlama
> TVL. 2) SCORE: flag if |24h change| > 8% vs 7d mean, vol > 2x 30d avg, or
> new-token mints > 150/day. 3) BRIEF: GPT-4o-mini writes a 5-line brief of
> top 3 signals. 4) ALERT: Telegram bot, only on flags; 6h cooldown per
> signal hash; dedupe by hash; quiet days run, alerts only on flags.
> 5) SAFE: retry 3x, 30s backoff, cache last-good data, cap cost $2/day,
> page on missing feed.

The formula covers all five judge criteria: ordered steps, named sources /
models / tools, the daily loop in order, alert design with thresholds,
routing and dedup, and real-world failure handling (retries, cost cap,
missing-feed paging).

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_PATH)
```
