#!/usr/bin/env python3
"""What a discount really costs, and what to ask for in return. Standard library only, no network, writes nothing.

usage: price_trade.py --list 2400 --floor 1900 --cost 400 --ask 1700 [--trades trades.csv]

--list    your normal price for this deal (the same period for all four numbers, for example one year)
--floor   the lowest price you would still be glad to sign. Decide it before the call
--cost    what serving this one deal costs you in the same period (tools, hours, fees)
--ask     the price the buyer asked for
--trades  CSV with the columns trade, percent_off, you_get. Percentages add up and come off the list price
          worth_to_you (may be empty): what that trade is worth to you in money. Offers are sorted by what is left for you
          own_price and saved_cost: a smaller package instead of a percentage, its price and the work it saves you.
          One that costs as much as --list or more is never offered. The trades.csv beside this script is a sample
          for a deal of 2,400: put your own numbers in

It does not know what a trade is worth: that number is yours, and an empty one counts as zero and is named.

Exit 0: done. Exit 1: an input is missing or unreadable, nothing was worked out.
"""
import argparse
import csv
import itertools
import math
import pathlib
import re
import sys

SAMPLE, SAMPLE_LIST = pathlib.Path(__file__).resolve().with_name("trades.csv"), 2400
NUMBER = re.compile(r"^\d+(\.\d+)?$|^\d{1,3}(,\d{3})+(\.\d+)?$")


class BadInput(Exception):
    pass


def number(text, what):
    """Read 1200, 1,234.50 or 1200 with a currency sign. A date or 1.234,50 stops the run: a guess would be wrong."""
    clean = re.sub(r"^[^\d\-+.,(]+|\s|%$", "", str(text or "").strip())
    if not NUMBER.match(clean):
        raise BadInput(f"{what}: cannot read {str(text)!r} as a number. Write it like 1200 or 1,234.50.")
    return float(clean.replace(",", ""))


def money(x):
    return f"{x:,.2f}".removesuffix(".00")


def read_trades(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
            head = rows[0].keys() if rows else []
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        raise BadInput(f"cannot read {path}: {e.__class__.__name__}")
    if not rows:
        raise BadInput(f"{path} has no trades. Add one row per thing you would accept in return for a lower price.")
    missing = [c for c in ("trade", "percent_off", "you_get") if c not in head]
    if missing:
        raise BadInput(f"{path} has no column {missing[0]!r}. It needs trade, percent_off and you_get.")
    out, packs = [], []
    for i, r in enumerate(rows, 2):
        name, get = (r["trade"] or "").strip(), (r["you_get"] or "").strip()
        if not name or not get:
            raise BadInput(f"{path} line {i}: a trade needs a name and what you get. A cut with nothing back is not a trade.")
        opt = lambda c: number(r[c], f"{path} line {i}, {c}") if (r.get(c) or "").strip() else None
        worth, own, saved = opt("worth_to_you"), opt("own_price"), opt("saved_cost")
        if own is not None:
            if (r["percent_off"] or "").strip():
                raise BadInput(f"{path} line {i}: a smaller package has its own_price, so leave percent_off empty.")
            packs.append((name, own, get, worth, saved or 0))
            continue
        pct = number(r["percent_off"], f"{path} line {i}, percent_off")
        if not 0 < pct < 100:
            raise BadInput(f"{path} line {i}: percent_off must be above 0 and below 100.")
        out.append((name, pct, get, worth))
    if len(out) > 8:
        raise BadInput(f"{path} has {len(out)} trades. Keep the 8 you would really accept.")
    return out, packs


def deals_needed(list_price, price, cost, base=10):
    """How many deals at `price` earn what `base` deals earn at the list price. None when each one loses money."""
    if price <= cost:
        return None
    return math.ceil(round(base * (list_price - cost) / (price - cost), 9))


def combos(list_price, floor, trades):
    """Every set of trades with its price, split into (at or above the floor, below it)."""
    ok, below = [], []
    for n in range(1, len(trades) + 1):
        for group in itertools.combinations(trades, n):
            price = round(list_price * (1 - sum(t[1] for t in group) / 100), 2)
            (ok if price >= floor else below).append((price, group))
    return sorted(ok, key=lambda x: (-x[0], len(x[1]))), sorted(below, key=lambda x: (len(x[1]), -x[0]))


def report(list_price, floor, cost, ask, trades, packs=()):
    out = []
    if floor > list_price:
        raise BadInput("the floor is above the list price. One of the two is wrong.")
    if cost >= list_price:
        raise BadInput("serving this deal costs as much as the list price or more. Fix the price before you talk discounts.")
    if ask >= list_price:
        out.append(f"They asked for {money(ask)}, which is not below your list price of {money(list_price)}. No trade is needed.")
        return out
    off = 100 * (list_price - ask) / list_price
    out.append(f"THE ASK   {money(ask)} against a list price of {money(list_price)}: {off:.1f}% off.")
    need = deals_needed(list_price, ask, cost)
    if need is None:
        out.append(f"THE COST  Serving the deal costs {money(cost)}. At this price you lose money on every one.")
    else:
        out.append(f"THE COST  Profit falls from {money(list_price - cost)} to {money(ask - cost)} a deal. You need {need} deals at this price to earn what 10 earn at list.")
    if floor <= cost:
        out.append("WARNING   Your floor does not cover what the deal costs you.")
    out.append("ANSWER    " + ("Below your floor. Do not agree to it." if ask < floor else "Above your floor. Still ask for something back.") + " The floor stays between you and this screen.")
    if not trades and not packs:
        out.append("TRADES    none given. Add --trades to see what you can offer in return.")
        return out
    ok, below = combos(list_price, floor, trades)
    out.append("")
    offers = [(price - cost + sum(t[3] or 0 for t in group), price, " + ".join(t[0] for t in group), "; ".join(t[2] for t in group)) for price, group in ok]
    thin, dear = [], []
    for name, price, get, worth, saved in packs:
        if saved > cost:
            raise BadInput(f"{name}: it saves {money(saved)}, more than the {money(cost)} the whole deal costs you. One of the two is wrong.")
        left = price - (cost - saved) + (worth or 0)
        if price >= list_price:
            dear.append((price, name))
            continue
        (offers if left >= floor - cost and left > 0 else thin).append((left, price, name, get))
    out.append("YOU CAN OFFER (what is left for you decides the order: price, less your cost, plus what the trade is worth)")
    out.append(f"  {'price':>10}  {'left for you':>12}")
    for left, price, name, get in sorted(offers, key=lambda o: (-o[0], -o[1])):
        out.append(f"  {money(price):>10}  {money(left):>12}  {name}")
        out.append(f"  {'':>10}  {'':>12}  you get: {get}")
    if not offers:
        out.append("  nothing: every trade goes below your floor. Offer a smaller package with its own price.")
    out.append(f"  To compare: list price {money(list_price - cost)}, your floor {money(floor - cost)}, their ask {money(ask - cost)}")
    for left, price, name, _ in thin:
        out.append(f"  NOT THIS  {name} at {money(price)} leaves {money(left)}, less than a full deal at your floor. Raise its price or take more out")
    for price, name in dear:
        out.append(f"  NOT THIS  {name} at {money(price)} is not below the {money(list_price)} of the full deal. Give it a price for this deal")
    zero = [t[0] for t in trades if t[3] is None]
    if zero:
        out.append("  Counted as worth nothing, because worth_to_you is empty: " + "; ".join(zero))
    singles_ok = {g[0] for p, g in ok if len(g) == 1}
    trap = [(p, g) for p, g in below if len(g) > 1 and all(t in singles_ok for t in g)]
    if trap:
        out.append("")
        out.append("SMALL YESES THAT ADD UP TO A NO (each one is fine alone, together they break the floor)")
        for price, group in trap:
            out.append(f"  {money(price):>12}  " + " + ".join(t[0] for t in group))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for flag in ("--list", "--floor", "--cost", "--ask"):
        ap.add_argument(flag, required=True)
    ap.add_argument("--trades")
    a = ap.parse_args(argv)
    try:
        values = [number(getattr(a, k), "--" + k) for k in ("list", "floor", "cost", "ask")]
        print("\n".join(report(*values, *(read_trades(a.trades) if a.trades else ([], [])))))
        if a.trades and pathlib.Path(a.trades).resolve() == SAMPLE and values[0] != SAMPLE_LIST:
            print(f"\nSAMPLE NUMBERS  worth_to_you, own_price and saved_cost in trades.csv were set for a deal of {money(SAMPLE_LIST)}. Unless you put your own in, the order above does not fit yours")
    except BadInput as e:
        print(f"price_trade: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
