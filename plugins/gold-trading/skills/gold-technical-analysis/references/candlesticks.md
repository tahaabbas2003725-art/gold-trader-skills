# Japanese Candlesticks Reference (for XAU/USD)

## Contents
1. Anatomy and how to read a candle
2. Validity rules for gold
3. Single-candle shapes
4. Two-candle patterns
5. Three-candle patterns
6. Multi-candle and continuation patterns
7. Quick decision table

---

## 1. Anatomy
- **Body** = |close - open|. Colour/direction: bullish (close > open), bearish (close < open).
- **Upper wick (shadow)** = high - max(open, close). **Lower wick** = min(open, close) - low.
- **Range** = high - low.
- Body size says who controlled the period; wicks say who was rejected.
  - Long lower wick = buyers rejected lower prices. Long upper wick = sellers rejected higher prices.
  - Small body + long wicks = indecision / absorption. Big body + tiny wicks = conviction.
- Rough size classes (relative to the last 14 candles' average range, ATR): long body > 0.7 x ATR, small body < 0.25 x ATR, doji body < 10% of range.

## 2. Validity rules for gold
1. **Location first.** A pattern at a support/resistance zone, order block, Fibonacci level, round number ($X00/$X50) or EMA 50/200 matters. In the middle of nowhere it is noise.
2. **Prior trend.** Reversal patterns need a trend to reverse (at least 3-5 candles in one direction). Continuation patterns need the trend to continue.
3. **Timeframe weight.** H1 and above are reliable; M5 and below produce many false signals, especially around news and the rollover spread.
4. **Confirmation.** Best practice: wait for the next candle to close beyond the pattern's high (bullish) or low (bearish). Aggressive traders enter on the pattern close with a stop beyond its extreme.
5. **Volume/volatility.** Higher tick volume or a range above ATR on the signal candle adds weight. A pattern with a tiny range gives a tiny edge.
6. **Stop loss** goes beyond the pattern's extreme (plus a buffer of about 0.3 x ATR for stop hunts).
7. **Gaps** on gold appear mostly at the weekly open; intraday "gap" patterns (kicker, abandoned baby, tasuki gap) should be read with price levels/body overlap rather than exact gaps. Counting them requires clear non-overlap of the real bodies or wicks.
8. **Reliability** below is general experience, not a statistical guarantee. Never trade a pattern alone.

---

## 3. Single-candle shapes

| Shape | Description | Meaning |
|---|---|---|
| Bullish Marubozu | Long bullish body, no/tiny wicks | Strong buying control; continuation up, or breakout candle |
| Bearish Marubozu | Long bearish body, no/tiny wicks | Strong selling control |
| Opening Marubozu | No wick on the open side only | Control from the open; bullish if no lower wick, bearish if no upper wick |
| Closing Marubozu | No wick on the close side only | Close at the extreme; strength into the close |
| Long bullish / long bearish candle | Large body, small wicks | Momentum candle; watch for exhaustion when it extends far from EMA 20 |
| Short (small) candle | Small body and range | Low volatility, pause |
| Spinning Top | Small body, wicks both sides about equal | Indecision; weak signal alone, stronger after a long run |
| High Wave | Spinning top with very long wicks | High volatility and strong indecision; often near turning points |
| Standard Doji | Open ~ close, wicks both sides | Balance; signal depends on location and the candle after |
| Long-Legged Doji | Doji with very long wicks | Big fight, no winner; reversal warning at extremes |
| Dragonfly Doji | Open ~ close ~ high, long lower wick | Bullish rejection at support |
| Gravestone Doji | Open ~ close ~ low, long upper wick | Bearish rejection at resistance |
| Four-Price Doji | Open = high = low = close | Almost no trading; data issue or illiquid moment, ignore |
| Hammer | Small body at top, lower wick >= 2x body, almost no upper wick, after a downtrend | Bullish reversal at support |
| Hanging Man | Same shape as hammer, after an uptrend | Bearish warning; needs bearish confirmation |
| Inverted Hammer | Small body at bottom, upper wick >= 2x body, after a downtrend | Possible bullish reversal; needs confirmation |
| Shooting Star | Same shape as inverted hammer, after an uptrend | Bearish reversal at resistance |
| Pin Bar | Wick at least 2/3 of the range, small body, pointing at a level | Price Action rejection signal (hammer/shooting star family) |
| Belt Hold (bullish/bearish) | Opens at the low (high) and closes near the high (low), long body | Reversal signal at the end of a trend |
| Long upper/lower shadow candle | One dominant wick | Rejection of that side |
| Paper umbrella family | Umbrella = hammer or hanging man (by trend) | See above |

## 4. Two-candle patterns

| Pattern | Structure | Meaning |
|---|---|---|
| Bullish Engulfing | Small bearish candle, then bullish body that fully covers the previous body | Strong bullish reversal after a decline, at support |
| Bearish Engulfing | Small bullish candle, then bearish body that fully covers it | Strong bearish reversal after a rally, at resistance |
| Piercing Line | Long bearish candle, then bullish candle opening below the low/close and closing above the midpoint of the first body | Bullish reversal (moderate) |
| Dark Cloud Cover | Long bullish candle, then bearish candle opening above and closing below the midpoint of the first body | Bearish reversal (moderate) |
| Bullish Harami | Long bearish candle, then small bullish body inside the first body | Selling slows; weak alone, needs confirmation |
| Bearish Harami | Long bullish candle, then small bearish body inside the first body | Buying slows |
| Harami Cross | Harami where the second candle is a doji | Stronger than a plain harami |
| Tweezer Bottom | Two candles with nearly equal lows, first bearish second bullish, after a decline | Bullish: the level held twice |
| Tweezer Top | Two candles with nearly equal highs, first bullish second bearish, after a rally | Bearish: the level capped twice |
| Bullish Kicker | Bearish candle, then bullish candle opening at/above the previous open (gap-like) | Very strong bullish reversal after a sudden shift |
| Bearish Kicker | Bullish candle, then bearish candle opening at/below the previous open | Very strong bearish reversal |
| Inside Bar | Second candle's high/low inside the first candle's range | Compression; trade the breakout of the mother bar |
| Outside Bar | Second candle's range engulfs the first candle's whole range | Expansion; direction by the close |
| On-Neck Line | Long bearish, then small bullish closing at the previous low | Bearish continuation (weak bounce) |
| In-Neck Line | Same, closing slightly into the previous body | Bearish continuation |
| Thrusting Line | Same, closing below the midpoint of the previous body | Bearish continuation, weaker than piercing |
| Bullish Counterattack | Bearish long candle, then bullish long candle closing at the previous close | Reversal hint, needs confirmation |
| Bearish Counterattack | Mirror of the above | Same |
| Matching Low | Two bearish candles with equal closes | Support forming; bullish hint |
| Matching High | Two bullish candles with equal closes | Resistance forming; bearish hint |
| Separating Lines | Opposite-colour candles with the same open, second in trend direction | Trend continuation |
| Meeting Lines | Same close, opposite colours | Possible reversal, weak |
| Homing Pigeon | Two bearish candles, second body inside the first | Bullish, selling weakens |
| Two Crows | Long bullish, gap-up bearish candle, then bearish candle closing into the first body | Bearish reversal |
| Upside Gap Two Crows | Bullish, then two small bearish candles gapping above, second engulfs the first | Bearish reversal (rare) |

## 5. Three-candle patterns

| Pattern | Structure | Meaning |
|---|---|---|
| Morning Star | Long bearish, small-bodied candle (star), then long bullish closing above the midpoint of the first | Bullish reversal at support (high reliability) |
| Evening Star | Long bullish, small star, then long bearish closing below the midpoint of the first | Bearish reversal at resistance (high reliability) |
| Morning Doji Star | Morning star where the middle candle is a doji | Stronger bullish version |
| Evening Doji Star | Evening star with a doji middle | Stronger bearish version |
| Abandoned Baby (bull/bear) | Star/doji separated from both neighbours by gaps (wicks do not overlap) | Rare and very strong reversal |
| Three White Soldiers | Three long bullish candles, each opening inside the previous body and closing higher | Strong bullish reversal or continuation; beware of exhaustion if very extended |
| Three Black Crows | Three long bearish candles closing lower each time | Strong bearish reversal/continuation |
| Three Inside Up | Bullish harami followed by a close above the first candle's open | Bullish reversal (confirmed harami) |
| Three Inside Down | Bearish harami followed by a close below the first candle's open | Bearish reversal |
| Three Outside Up | Bullish engulfing followed by a higher close | Bullish reversal, confirmed engulfing |
| Three Outside Down | Bearish engulfing followed by a lower close | Bearish reversal, confirmed |
| Tri-Star | Three consecutive dojis, the middle one gapping | Rare exhaustion reversal |
| Bullish / Bearish Three Line Strike | Three same-direction candles, then one large opposite candle engulfing all three | Debated: often a trap that continues the trend; confirm with the next candle |
| Three Stars in the South | Three bearish candles with shrinking bodies and ranges | Selling exhaustion (rare) |
| Deliberation (Stalled) | Two long bullish candles, then a small third candle | Rally stalling; bearish warning |
| Advance Block | Three bullish candles with shrinking bodies and growing upper wicks | Buying losing steam |
| Identical Three Crows | Three bearish candles each opening at the prior close | Strong bearish continuation |
| Unique Three River Bottom | Long bearish, bearish hammer with a lower low, small bullish below the hammer's close | Bullish reversal (rare) |
| Stick Sandwich | Bearish, bullish, bearish with equal closes of the two bearish candles | Support; bullish hint |
| Upside / Downside Tasuki Gap | Gap in trend direction, a counter-candle that fails to close the gap | Trend continuation |
| Side-by-Side White Lines | Gap up followed by two similar bullish candles | Bullish continuation |
| Tower Top / Tower Bottom | Long candle, small candles, long opposite candle | Reversal after consolidation |

## 6. Multi-candle patterns (four or more)

| Pattern | Structure | Meaning |
|---|---|---|
| Rising Three Methods | Long bullish, 3 small bearish candles contained in its range, then bullish breakout | Bullish continuation |
| Falling Three Methods | Long bearish, 3 small bullish candles within its range, then bearish breakdown | Bearish continuation |
| Mat Hold | Like rising three methods with a gap on the second candle; pullback holds above the midpoint | Strong bullish continuation |
| Ladder Bottom | Three bearish candles with lower closes, a bearish candle with a long upper wick, then a gap-up bullish | Bullish reversal |
| Concealing Baby Swallow | Four bearish candles, the last engulfing the previous | Rare bullish reversal |
| Bullish / Bearish Breakaway | Five-candle gap sequence ending with a candle that fills the gap | Reversal |
| Converging / compression sequences | Series of smaller candles (inside bars) | Energy build-up before a breakout |

## 7. Quick decision table

| What you see at a key level | Reading | Action idea |
|---|---|---|
| Hammer / bullish engulfing / morning star at support after a decline | Buyers defend the level | Look for a buy above the pattern high; stop below the pattern low |
| Shooting star / bearish engulfing / evening star at resistance after a rally | Sellers defend the level | Look for a sell below the pattern low; stop above the pattern high |
| Doji or spinning top mid-range | Indecision | Wait |
| Three white soldiers / three black crows far from EMA 20 | Strong but extended | Prefer pullback entries, not chasing |
| Inside bar below resistance in an uptrend | Compression | Buy the break of the mother bar high, or skip if the break fails |
| Pattern against the higher-timeframe trend | Lower probability | Smaller size or skip |

Reliability tiers (general experience, no guarantee):
- High: engulfing at a key level, morning/evening star, abandoned baby, kicker, pin bar at a swept level.
- Medium: piercing line, dark cloud cover, three white soldiers/black crows, tweezers, three inside/outside.
- Low alone: harami, doji, spinning top, inverted hammer, hanging man (need confirmation).
