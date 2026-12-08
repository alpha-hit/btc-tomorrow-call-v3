#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (round 3 / FINAL, Dec 9, 2026).

A deterministic, stdlib-only price call for BTC's Dec 9, 2026 daily close,
computed in-session from fresh Dec 8, 2026 market research.

Fresh facts (Dec 8, 2026, ~16:35 UTC, Finnhub/Binance + CoinGecko):
  * BTC now            ~$46,330 (Finnhub 16:35 UTC print $46,326, -2.29% day)
  * Dec 8 so far       open $47,410, high $48,267, low $46,191
  * Dec 7              open $46,428, high $48,767, low $45,868, close $47,428
  * Dec 6 close        $46,429 (high $47,314, low $42,939)
  * Dec 5 flush low    $40,833 (close $43,079) - quantum-scare capitulation
  * The $48,767 high was rejected TWICE: Dec 7, then a lower Dec 8 high
    $48,267 - a lower high, and BTC has now slipped UNDER the 0.236 Fib
    $46,895. The bounce is not just cooling, it is rolling over.
  * Fed decision Dec 9, 14:00 EST (19:00 UTC): 25bp HIKE to 4.00-4.25%
    expected, ~95% priced (CME FedWatch 94.6% 25bp, rest 50bp); the
    risk is hawkish: SEP dots likely shift up for 2027, 67% odds of
    another hike in January, US 10Y back above 5%. Chair Warsh presser
    14:30 EST. Nov CPI lands Dec 10, after the call window.
  * Fear & Greed 7 (extreme fear); ETF inflows returning but not
    enough to hold the highs.

Model: Fibonacci structure of the $40,833 -> $48,767 bounce swing, plus a
scenario-weighted expected value for the Fed-day close. With the 0.236 Fib
already broken, the magnet for tomorrow is the 0.382 Fib $45,736; the
hike itself is priced in, so the day is a drift toward that level, with
the decision at 19:00 UTC able to spike either way into the close.
"""

import os

# --- Fresh market data (Dec 8, 2026, ~16:35 UTC) ---------------------------
NOW = 46_326            # BTC spot, USD (Finnhub 16:35 UTC print)
LOW_DEC5 = 40_833       # Dec 5 flush low (quantum-scare capitulation)
HIGH_DEC7 = 48_767      # Dec 7 high - rejected
HIGH_DEC8 = 48_267      # Dec 8 high - LOWER high, second rejection
LOW_DEC7 = 45_868       # Dec 7 low
LOW_DEC8 = 46_191       # Dec 8 low so far

# --- Fibonacci structure of the $40,833 -> $48,767 bounce swing ------------
SWING = HIGH_DEC7 - LOW_DEC5            # 7,934
FIB_236 = HIGH_DEC7 - 0.236 * SWING     # 46,895 - already broken
FIB_382 = HIGH_DEC7 - 0.382 * SWING     # 45,736 - tomorrow's magnet
FIB_500 = HIGH_DEC7 - 0.500 * SWING     # 44,800 - hawkish-scenario floor
FIB_618 = HIGH_DEC7 - 0.618 * SWING     # 43,864

# --- Scenario-weighted expected value for the Dec 9 close ------------------
# Base (55%): 25bp hike as priced in, hawkish dots cap any relief rally;
#   pre-decision drift grinds down to hold just above the 0.382 Fib.
BASE = 46_400
# Hawkish (25%): 50bp dissent or a hawkish SEP, 0.382 Fib breaks and the
#   close slides toward the 0.5 Fib.
HAWKISH = 44_900
# Dovish (20%): no hike or dovish dots, relief rally back toward $48,200.
DOVISH = 48_200

EV = 0.55 * BASE + 0.25 * HAWKISH + 0.20 * DOVISH   # 46,385

CALL = 46_400          # point call: rounds the scenario EV
RANGE_LOW = 45_700     # just under the 0.382 Fib, above the Dec 7 low
RANGE_HIGH = 48_200    # dovish-scenario top, below the rejected high
WRONG_BELOW = 45_736   # a close under the 0.382 Fib breaks the call

assert HIGH_DEC8 < HIGH_DEC7, "second rejection must be a lower high"
assert NOW < FIB_236, "0.236 Fib already broken at research time"
assert LOW_DEC8 < LOW_DEC7 + 400, "Dec 8 low already probing the Dec 7 low area"
assert abs(EV - 46_385) < 1, "scenario EV must be 46,385"
assert RANGE_LOW < CALL < RANGE_HIGH
assert RANGE_HIGH - RANGE_LOW <= 2_600, "Fed-day range stays tight"

ENTRY = (
    "BTC tomorrow (Dec 9, 2026): $46,400 (range $45,700-$48,200) -- "
    "the $48,767 high was rejected twice (Dec 7, then a lower Dec 8 high "
    "$48,267) and BTC has already slipped under the 0.236 Fib $46,895 to "
    "~$46,330, so Fed-day drift grinds toward the 0.382 Fib $45,736; "
    "scenario-weighted EV $46,385 (55% base $46,400 / 25% hawkish $44,900 / "
    "20% dovish $48,200), wrong below $45,736."
)


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
