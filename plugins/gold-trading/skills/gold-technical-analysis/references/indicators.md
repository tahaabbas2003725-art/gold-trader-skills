# Indicators Reference (XAU/USD)

## Contents
1. Trend
2. Momentum
3. Volatility
4. Volume
5. Divergence
6. Settings by style
7. Reading combined indicator states

## 1. Trend
- **SMA** = average of last n closes. **EMA** = weights recent prices: EMA_t = price x k + EMA_(t-1) x (1-k), k = 2/(n+1).
- Standard set: EMA 20, 50, 200. Bullish stack: price > 20 > 50 > 200 with rising slopes. Bearish is inverse.
- **ADX (14)**: below 20 = range, 20-25 = building, above 25 = trend, above 40 = strong (possible exhaustion). +DI/-DI cross gives direction.
- **Parabolic SAR**: dots flip at reversal; good as a trailing stop in trends, noisy in ranges.
- **Supertrend (10,3)**: ATR-based trend line; flip = bias change.

## 2. Momentum
- **RSI (14)**: RS = average gain / average loss; RSI = 100 - 100/(1+RS). Bull regime: stays 40-80; bear regime: stays 20-60. Overbought/oversold alone is not a reversal signal on gold in a strong trend.
- **MACD (12,26,9)**: MACD line = EMA12 - EMA26; signal = EMA9 of MACD; histogram = MACD - signal. Signal-line cross, zero-line cross, and histogram shrinking (momentum fading) are the readings.
- **Stochastic (14,3,3)**: %K position within the 14-bar range; cross in extreme zones (above 80 / below 20) helps in ranges.
- **CCI (20)**, **Williams %R (14)**, **ROC (12)**: variants; use one, not all.

## 3. Volatility
- **ATR (14)**: average true range; true range = max(H-L, |H-prevC|, |L-prevC|). Uses: stop distance (1-1.5 x ATR beyond structure), target sizing, filter dead markets.
- **Bollinger Bands (20, 2)**: middle = SMA20, bands = +/-2 standard deviations. Squeeze (narrow bands) precedes expansion; walking the band = strong trend; close back inside after a band pierce in a range = mean-reversion.
- **Keltner Channel** (EMA20 +/- 2 x ATR): Bollinger inside Keltner = squeeze.
- **Donchian Channel**: N-bar high/low breakout (Turtle style).

## 4. Volume
- Tick volume on spot gold approximates activity; futures (GC) volume is real.
- **OBV**, **Volume MA**, **VWAP** (anchored), **Volume Profile** (see schools.md). Rising price with falling volume = weak move.

## 5. Divergence
- Regular bullish: price lower low, indicator higher low -> possible up-reversal at support.
- Regular bearish: price higher high, indicator lower high -> possible down-reversal at resistance.
- Hidden bullish: price higher low, indicator lower low -> uptrend continuation. Hidden bearish mirrors it.
- Require: a key level, two clear swing points, and a candle trigger. Divergences can persist for many candles; never enter on divergence alone.

## 6. Settings by style
| Style | Timeframes | Core settings |
|---|---|---|
| Scalping | M1-M15 | EMA 9/21, RSI 7-9, ATR 10, VWAP |
| Intraday | M15-H4 | EMA 20/50/200, RSI 14, MACD 12-26-9, ATR 14 |
| Swing | H4-W1 | EMA 50/200, RSI 14, MACD, ADX, Ichimoku |

## 7. Reading combined indicator states
| State | Meaning |
|---|---|
| Price above EMA 200, ADX > 25, RSI 50-70 | Healthy uptrend: buy pullbacks |
| Price below EMA 200, ADX > 25, RSI 30-50 | Healthy downtrend: sell rallies |
| ADX < 20, flat EMAs, Bollinger squeeze | Range/compression: trade edges or wait for breakout |
| Price extended > 2.5 x ATR above EMA 20 | Stretched: do not chase; wait for pullback |
| RSI divergence at a key level + reversal candle | Reversal setup candidate |
| MACD histogram shrinking while price pushes | Momentum fading; tighten stops |
