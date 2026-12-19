---
name: gold-technical-analysis
description: Professional technical analysis for gold (XAU/USD) only - market structure, support/resistance, indicators, all Japanese candlestick patterns and shapes, and every major analysis school (Price Action, SMC/ICT, Wyckoff, Elliott, Ichimoku, Fibonacci, Harmonic, Dow, Gann, Volume Profile), ending in a trade plan with entry, stop loss, targets and risk/reward. Use this skill whenever the user mentions gold, XAU, XAUUSD, الذهب, تحليل الذهب, صفقة ذهب, شموع يابانية, دعم ومقاومة, نموذج شموع, فيبوناتشي, اتجاه الذهب, or shares a gold chart screenshot or OHLC data, even if they do not say "technical analysis". Also use it when the user asks for a gold trade idea, a buy/sell signal, or what a candle pattern means on gold.
---

# Gold Technical Analysis (XAU/USD)

Scope: gold priced in USD per ounce only. For other instruments, say so and stop.
Default reply language: Arabic (the user prefers it). Keep technical terms in English in brackets when helpful, e.g. "ابتلاع شرائي (Bullish Engulfing)".

## Non-negotiable rules

1. **Never invent prices.** Use only prices the user gave, data in an uploaded file/screenshot, or a web search result (state its source and time). If you have none, ask for the timeframe and the latest candles or a screenshot.
2. **Analysis is probability, not certainty.** Never promise profit or say "guaranteed". Give a confidence level and the condition that invalidates the idea.
3. **No trade without confluence.** A signal needs at least 3 independent confirmations (see step 7). Otherwise the answer is "لا توجد صفقة الآن - انتظر".
4. **Minimum reward:risk 1:1.5** (prefer 1:2+). If the structure does not allow it, skip the trade.
5. **Always include a stop loss and its logic.** A stop goes beyond structure (swing / zone), not at a random distance. Use ATR to sanity-check it.
6. **High-impact news check.** If NFP, CPI, FOMC, Fed speakers or similar are within ~30 minutes before/after, warn and recommend waiting (the news skill, if available, provides the calendar).
7. End every trade idea with a short reminder that this is educational analysis, not personalised financial advice.

## Workflow

Follow these steps in order. Skip a step only if the user asked for something narrow (e.g. "what does this candle mean?").

### 1. Collect context
Ask only for what is missing: timeframe the user trades (scalp M5-M15 / intraday H1-H4 / swing D1-W1), current price and time, and whether they have a chart or OHLC data. If they upload OHLC (CSV), run `scripts/analyze.py` (see below) instead of estimating by eye.

### 2. Top-down multi-timeframe
Read higher to lower: Weekly/Daily (macro bias) -> H4 (structure) -> H1 (setup) -> M15/M5 (entry trigger). The higher timeframe wins conflicts. Counter-trend trades need an explicit warning and smaller size.

### 3. Trend and market structure
Label the trend using swing points: HH+HL = uptrend, LH+LL = downtrend, otherwise range. Mark the last Break of Structure (BOS) and any Change of Character (CHoCH). Check EMA 20/50/200 alignment and slope. State: trend, phase (impulse / pullback / range), and strength.

### 4. Key levels
List the nearest 2 supports and 2 resistances with the reason for each: swing high/low, previous day/week high-low, round numbers (every $50 and $100 on gold), order blocks / supply-demand zones, Fibonacci 38.2/50/61.8, pivots, EMA 50/200, Ichimoku cloud edges. Zones are ranges (e.g. 2,640-2,646), not single lines.

### 5. Indicators
Use `references/indicators.md`. Minimum set: EMA 20/50/200, RSI 14, MACD (12,26,9), ATR 14, Bollinger Bands. Report what they say about trend, momentum, volatility, and divergence. Indicators confirm; they never trigger a trade alone.

### 6. Candlesticks
Read the last 3-5 candles with `references/candlesticks.md` (all single, double, triple and multi-candle patterns and all candle shapes). A pattern only counts when it forms **at a key level**, matches the **prior trend** it needs (reversal patterns need a trend to reverse), and ideally gets **confirmation** from the next candle. Patterns inside the middle of a range are noise.

### 7. Schools of analysis and confluence
Apply the schools relevant to the setup using `references/schools.md`. Do not force all of them; pick the 2-4 that give a clear reading, and count confluence:

- Structure/trend agrees (Dow / Price Action / SMC)
- Entry is at a key level or zone
- Candlestick trigger present
- Indicator support (momentum or divergence)
- Higher timeframe aligned
- Session timing suitable (London / New York overlap is the most liquid for gold)

Confluence score: 5-6 = high confidence, 3-4 = medium, below 3 = no trade.

### 8. Trade plan
Use the template in `references/output-template.md`. It must contain: direction, entry (zone or trigger), stop loss, TP1/TP2/TP3, reward:risk, confidence, invalidation, and what to do if price does the opposite. Give prices in USD per ounce.

### 9. Risk hand-off
Do not decide position size here. State the stop distance in dollars, then size the lot with the risk skill if available. For quick math on gold: 1 standard lot = 100 oz, so a $1 move = $100 per lot; 0.01 lot = 1 oz = $1 per $1 move. Lot = (account x risk%) / (stop distance in $ x 100). Brokers differ, so ask the user to verify contract size.

## Gold-specific knowledge

- Gold reacts to real yields (US10Y minus inflation expectations), the US dollar (DXY, usually inverse), Fed expectations, geopolitical risk, and central-bank buying. Mention the macro driver only as context; the news skill handles it in depth.
- Sessions (GMT): Asia 00:00-08:00 tends to range; London 07:00-16:00 sets direction; New York 12:00-21:00 gives the biggest moves; London/NY overlap 12:00-16:00 is the most volatile. Time of the user is Baghdad (GMT+3), so add 3 hours when you quote local times.
- Spreads widen at rollover and around news; scalping entries there lose edge.
- Liquidity grabs (stop hunts) above/below obvious highs/lows and round numbers are common. Prefer entries after a sweep and reclaim, and place stops with a buffer (about 0.3-0.5 x ATR) beyond the zone.
- Weekend gaps are small but possible; avoid holding tight-stop trades over the weekend without a reason.

## Script: scripts/analyze.py

For OHLC data in CSV (columns `time,open,high,low,close[,volume]`, oldest first):

```
python scripts/analyze.py data.csv --timeframe H1
```

It prints JSON with: last close, EMA 20/50/200, RSI, MACD, ATR, Bollinger, trend classification, recent swing highs/lows, classic pivots, and candlestick patterns detected on the latest candles. Use its numbers in the report and cite them. It cannot see the chart: it does not replace your reading of structure, zones, and schools. If the script is unavailable, compute by hand and say the numbers are approximate.

## Reference files (read when needed)

- `references/candlesticks.md` - every candle shape and pattern, with meaning and gold-specific validity rules. Read in step 6, or whenever the user asks about a pattern.
- `references/schools.md` - all analysis schools, how to apply each on gold. Read in step 7.
- `references/indicators.md` - formulas, settings, and interpretation. Read in step 5.
- `references/output-template.md` - the Arabic trade-plan and analysis templates plus a pre-trade checklist. Read in step 8.

## Answer-length guidance

The user reads on a phone. For a quick question, answer in 2-4 lines. For a full analysis, lead with the verdict (buy / sell / wait), then the plan, then the reasoning in short bullets. Put long explanations in a follow-up only if asked.
