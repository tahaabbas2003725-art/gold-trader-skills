#!/usr/bin/env python3
"""Technical snapshot for gold (XAU/USD) from an OHLC CSV.

Usage: python analyze.py data.csv [--timeframe H1] [--lookback 5]
CSV columns (case-insensitive): time, open, high, low, close [, volume]. Oldest first.
Pure Python, no third-party packages.
"""
import argparse
import csv
import json
import sys


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [h.strip().lower() for h in reader.fieldnames]
        for r in reader:
            try:
                rows.append({
                    "time": r.get("time") or r.get("date") or r.get("datetime") or "",
                    "o": float(r["open"]), "h": float(r["high"]),
                    "l": float(r["low"]), "c": float(r["close"]),
                })
            except (KeyError, ValueError, TypeError):
                continue
    return rows


# ---------- indicators ----------
def ema(vals, n):
    if len(vals) < n:
        return [None] * len(vals)
    k = 2 / (n + 1)
    out = [None] * (n - 1)
    cur = sum(vals[:n]) / n
    out.append(cur)
    for v in vals[n:]:
        cur = v * k + cur * (1 - k)
        out.append(cur)
    return out


def sma(vals, n):
    return [None if i + 1 < n else sum(vals[i + 1 - n:i + 1]) / n for i in range(len(vals))]


def rsi(closes, n=14):
    if len(closes) <= n:
        return [None] * len(closes)
    gains, losses = [], []
    for i in range(1, len(closes)):
        d = closes[i] - closes[i - 1]
        gains.append(max(d, 0))
        losses.append(max(-d, 0))
    ag, al = sum(gains[:n]) / n, sum(losses[:n]) / n
    out = [None] * n
    out.append(100 - 100 / (1 + (ag / al if al else float("inf"))))
    for i in range(n, len(gains)):
        ag = (ag * (n - 1) + gains[i]) / n
        al = (al * (n - 1) + losses[i]) / n
        out.append(100 - 100 / (1 + (ag / al if al else float("inf"))))
    return out


def atr(rows, n=14):
    trs = []
    for i, r in enumerate(rows):
        if i == 0:
            trs.append(r["h"] - r["l"])
        else:
            pc = rows[i - 1]["c"]
            trs.append(max(r["h"] - r["l"], abs(r["h"] - pc), abs(r["l"] - pc)))
    if len(trs) < n:
        return [None] * len(trs)
    out = [None] * (n - 1)
    cur = sum(trs[:n]) / n
    out.append(cur)
    for t in trs[n:]:
        cur = (cur * (n - 1) + t) / n
        out.append(cur)
    return out


def macd(closes, fast=12, slow=26, sig=9):
    ef, es = ema(closes, fast), ema(closes, slow)
    line = [a - b if a is not None and b is not None else None for a, b in zip(ef, es)]
    valid = [x for x in line if x is not None]
    sig_valid = ema(valid, sig)
    signal = [None] * (len(line) - len(valid)) + sig_valid
    hist = [a - b if a is not None and b is not None else None for a, b in zip(line, signal)]
    return line, signal, hist


def bollinger(closes, n=20, k=2):
    mid = sma(closes, n)
    up, lo = [], []
    for i, m in enumerate(mid):
        if m is None:
            up.append(None)
            lo.append(None)
            continue
        window = closes[i + 1 - n:i + 1]
        sd = (sum((x - m) ** 2 for x in window) / n) ** 0.5
        up.append(m + k * sd)
        lo.append(m - k * sd)
    return up, mid, lo


# ---------- structure ----------
def swings(rows, w=2):
    highs, lows = [], []
    for i in range(w, len(rows) - w):
        if all(rows[i]["h"] > rows[j]["h"] for j in range(i - w, i + w + 1) if j != i):
            highs.append((i, rows[i]["h"], rows[i]["time"]))
        if all(rows[i]["l"] < rows[j]["l"] for j in range(i - w, i + w + 1) if j != i):
            lows.append((i, rows[i]["l"], rows[i]["time"]))
    return highs, lows


def classify_trend(highs, lows, close, e50, e200):
    label = "range"
    if len(highs) >= 2 and len(lows) >= 2:
        hh, hl = highs[-1][1] > highs[-2][1], lows[-1][1] > lows[-2][1]
        lh, ll = highs[-1][1] < highs[-2][1], lows[-1][1] < lows[-2][1]
        if hh and hl:
            label = "uptrend (HH+HL)"
        elif lh and ll:
            label = "downtrend (LH+LL)"
    bias = None
    if e50 is not None and e200 is not None:
        bias = "bullish" if close > e50 > e200 else "bearish" if close < e50 < e200 else "mixed"
    return label, bias


# ---------- candlesticks ----------
def parts(c):
    body = abs(c["c"] - c["o"])
    rng = max(c["h"] - c["l"], 1e-9)
    up = c["h"] - max(c["o"], c["c"])
    lo = min(c["o"], c["c"]) - c["l"]
    return body, rng, up, lo


def bull(c):
    return c["c"] > c["o"]


def bear(c):
    return c["c"] < c["o"]


def mid_body(c):
    return (c["o"] + c["c"]) / 2


def prior_trend(rows, i, n=5):
    if i < n:
        return "none"
    seg = rows[i - n:i]
    ch = seg[-1]["c"] - seg[0]["o"]
    avg_rng = sum(x["h"] - x["l"] for x in seg) / n
    if ch > avg_rng * 0.8:
        return "up"
    if ch < -avg_rng * 0.8:
        return "down"
    return "none"


def detect_at(rows, i, atr_val):
    """Return list of (name, bias) patterns that END at candle i."""
    found = []
    c = rows[i]
    body, rng, up, lo = parts(c)
    trend = prior_trend(rows, i)
    long_body = atr_val is not None and body > 0.7 * atr_val

    # single candle
    if body <= 0.1 * rng:
        if lo >= 0.6 * rng and up <= 0.1 * rng:
            found.append(("Dragonfly Doji", "bullish"))
        elif up >= 0.6 * rng and lo <= 0.1 * rng:
            found.append(("Gravestone Doji", "bearish"))
        elif up >= 0.3 * rng and lo >= 0.3 * rng:
            found.append(("Long-Legged Doji", "neutral"))
        else:
            found.append(("Doji", "neutral"))
    elif body <= 0.3 * rng and up >= 0.25 * rng and lo >= 0.25 * rng:
        found.append(("Spinning Top", "neutral"))
    if body >= 0.9 * rng:
        found.append(("Bullish Marubozu" if bull(c) else "Bearish Marubozu",
                      "bullish" if bull(c) else "bearish"))
    if body > 0 and body > 0.05 * rng:
        if lo >= 2 * body and up <= 0.15 * rng:
            if trend == "down":
                found.append(("Hammer", "bullish"))
            elif trend == "up":
                found.append(("Hanging Man", "bearish"))
        if up >= 2 * body and lo <= 0.15 * rng:
            if trend == "up":
                found.append(("Shooting Star", "bearish"))
            elif trend == "down":
                found.append(("Inverted Hammer", "bullish"))

    # two candle
    if i >= 1:
        p = rows[i - 1]
        pb, prng, _, _ = parts(p)
        if bear(p) and bull(c) and c["c"] >= p["o"] and c["o"] <= p["c"] and body > pb:
            found.append(("Bullish Engulfing", "bullish"))
        if bull(p) and bear(c) and c["c"] <= p["o"] and c["o"] >= p["c"] and body > pb:
            found.append(("Bearish Engulfing", "bearish"))
        if bear(p) and bull(c) and pb > 0.5 * prng and c["o"] < p["c"] and mid_body(p) < c["c"] < p["o"]:
            found.append(("Piercing Line", "bullish"))
        if bull(p) and bear(c) and pb > 0.5 * prng and c["o"] > p["c"] and p["o"] < c["c"] < mid_body(p):
            found.append(("Dark Cloud Cover", "bearish"))
        inside = max(c["o"], c["c"]) < max(p["o"], p["c"]) and min(c["o"], c["c"]) > min(p["o"], p["c"])
        if inside and pb > 0.5 * prng and body < 0.5 * pb:
            if bear(p) and trend != "up":
                found.append(("Bullish Harami", "bullish"))
            elif bull(p) and trend != "down":
                found.append(("Bearish Harami", "bearish"))
        tol = 0.05 * max(prng, rng)
        if abs(c["l"] - p["l"]) <= tol and bear(p) and bull(c) and trend == "down":
            found.append(("Tweezer Bottom", "bullish"))
        if abs(c["h"] - p["h"]) <= tol and bull(p) and bear(c) and trend == "up":
            found.append(("Tweezer Top", "bearish"))
        if c["h"] < p["h"] and c["l"] > p["l"]:
            found.append(("Inside Bar", "neutral"))
        if c["h"] > p["h"] and c["l"] < p["l"]:
            found.append(("Outside Bar", "neutral"))
        if bear(p) and bull(c) and c["o"] >= p["o"] and pb > 0.5 * prng and body > 0.5 * rng:
            found.append(("Bullish Kicker", "bullish"))
        if bull(p) and bear(c) and c["o"] <= p["o"] and pb > 0.5 * prng and body > 0.5 * rng:
            found.append(("Bearish Kicker", "bearish"))

    # three candle
    if i >= 2:
        a, b = rows[i - 2], rows[i - 1]
        ab, arng, _, _ = parts(a)
        bb, brng, _, _ = parts(b)
        small_star = bb < 0.3 * ab if ab else False
        if bear(a) and ab > 0.5 * arng and small_star and bull(c) and c["c"] > mid_body(a):
            found.append(("Morning Star", "bullish"))
        if bull(a) and ab > 0.5 * arng and small_star and bear(c) and c["c"] < mid_body(a):
            found.append(("Evening Star", "bearish"))
        if all(bull(x) for x in (a, b, c)) and a["c"] < b["c"] < c["c"] \
                and a["o"] < b["o"] < a["c"] and b["o"] < c["o"] < b["c"] \
                and all(parts(x)[0] > 0.5 * parts(x)[1] for x in (a, b, c)):
            found.append(("Three White Soldiers", "bullish"))
        if all(bear(x) for x in (a, b, c)) and a["c"] > b["c"] > c["c"] \
                and a["c"] < a["o"] and a["c"] < b["o"] < a["o"] and b["c"] < c["o"] < b["o"] \
                and all(parts(x)[0] > 0.5 * parts(x)[1] for x in (a, b, c)):
            found.append(("Three Black Crows", "bearish"))
        # three inside up/down: harami then close beyond the first candle's open
        a_inside = max(b["o"], b["c"]) < max(a["o"], a["c"]) and min(b["o"], b["c"]) > min(a["o"], a["c"])
        if bear(a) and bull(b) and a_inside and bull(c) and c["c"] > a["o"]:
            found.append(("Three Inside Up", "bullish"))
        if bull(a) and bear(b) and a_inside and bear(c) and c["c"] < a["o"]:
            found.append(("Three Inside Down", "bearish"))
        # three outside up/down: engulfing then continuation close
        if bear(a) and bull(b) and b["c"] >= a["o"] and b["o"] <= a["c"] and bb > ab \
                and bull(c) and c["c"] > b["c"]:
            found.append(("Three Outside Up", "bullish"))
        if bull(a) and bear(b) and b["c"] <= a["o"] and b["o"] >= a["c"] and bb > ab \
                and bear(c) and c["c"] < b["c"]:
            found.append(("Three Outside Down", "bearish"))
    return found, trend, long_body


def pivots(prev):
    h, l, c = prev["h"], prev["l"], prev["c"]
    p = (h + l + c) / 3
    return {"P": p, "R1": 2 * p - l, "S1": 2 * p - h,
            "R2": p + (h - l), "S2": p - (h - l),
            "R3": h + 2 * (p - l), "S3": l - 2 * (h - p)}


def r(x, d=2):
    return None if x is None else round(x, d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--timeframe", default="unknown")
    ap.add_argument("--lookback", type=int, default=5, help="candles to scan for patterns")
    args = ap.parse_args()

    rows = load(args.csv)
    if len(rows) < 30:
        sys.exit("Need at least 30 candles (200+ recommended for EMA 200).")
    closes = [x["c"] for x in rows]
    e20, e50, e200 = ema(closes, 20), ema(closes, 50), ema(closes, 200)
    rs = rsi(closes)
    at = atr(rows)
    ml, ms, mh = macd(closes)
    bu, bm, bl = bollinger(closes)
    highs, lows = swings(rows)
    trend, bias = classify_trend(highs, lows, closes[-1], e50[-1], e200[-1])

    patterns = []
    for i in range(max(2, len(rows) - args.lookback), len(rows)):
        res, trend_before, long_body = detect_at(rows, i, at[i])
        for name, direction in res:
            patterns.append({"candle_time": rows[i]["time"], "pattern": name,
                             "bias": direction, "prior_trend": trend_before})

    width = (bu[-1] - bl[-1]) if bu[-1] is not None else None
    out = {
        "timeframe": args.timeframe,
        "candles": len(rows),
        "last_time": rows[-1]["time"],
        "last_close": r(closes[-1]),
        "ema": {"20": r(e20[-1]), "50": r(e50[-1]), "200": r(e200[-1])},
        "rsi14": r(rs[-1], 1),
        "macd": {"line": r(ml[-1], 3), "signal": r(ms[-1], 3), "hist": r(mh[-1], 3)},
        "atr14": r(at[-1]),
        "bollinger": {"upper": r(bu[-1]), "mid": r(bm[-1]), "lower": r(bl[-1]),
                      "width": r(width)},
        "distance_from_ema20_in_atr": r((closes[-1] - e20[-1]) / at[-1], 2)
        if e20[-1] is not None and at[-1] else None,
        "trend_structure": trend,
        "ema_bias": bias,
        "recent_swing_highs": [{"time": t, "price": r(p)} for _, p, t in highs[-3:]],
        "recent_swing_lows": [{"time": t, "price": r(p)} for _, p, t in lows[-3:]],
        "classic_pivots_from_previous_candle": {k: r(v) for k, v in pivots(rows[-2]).items()},
        "suggested_stop_distance_usd": {
            "1.0x_ATR": r(at[-1]), "1.5x_ATR": r(at[-1] * 1.5) if at[-1] else None},
        "candlestick_patterns_recent": patterns,
        "note": "Numbers only. Judge structure, zones, and confluence before any trade idea.",
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
