#!/usr/bin/env python3
"""Penny's banking calculator.

Examples:
  python3 bank_calc.py convert 100 USD EUR       # live rate from the Frankfurter API (no key)
  python3 bank_calc.py rates USD                 # USD against common currencies
  python3 bank_calc.py loan 15000 6.5 60         # amount, APR %, months
  python3 bank_calc.py savings 500 100 4 5       # start, monthly deposit, APY %, years
  python3 bank_calc.py goal 3000 12 4            # target, months, APY %
  python3 bank_calc.py budget 2400               # monthly take-home pay (50/30/20)
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

API = "https://api.frankfurter.dev/v2"
COMMON = ["USD", "EUR", "MXN", "GBP", "CAD", "JPY", "COP", "BRL"]


def money(x):
    return f"{x:,.2f}"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "penny-banking-advisor"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.load(r)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        sys.exit(f"Could not reach the exchange-rate API ({e}). No rate was made up.")


def convert(args):
    src, dst = args.src.upper(), args.dst.upper()
    if src == dst:
        print(f"{money(args.amount)} {src} = {money(args.amount)} {dst}")
        return
    data = fetch(f"{API}/rate/{src.lower()}/{dst.lower()}")
    rate = data["rate"]
    print(f"{money(args.amount)} {src} = {money(args.amount * rate)} {dst}")
    print(f"Rate: 1 {src} = {rate} {dst}  (date {data['date']}, source: Frankfurter / central banks)")


def rates(args):
    base = args.base.upper()
    quotes = ",".join(c.lower() for c in COMMON if c != base)
    data = fetch(f"{API}/rates?base={base.lower()}&quotes={quotes}")
    print(f"1 {base} =")
    for row in data:
        print(f"  {row['rate']:>12} {row['quote']}   ({row['date']})")


def loan_payment(amount, apr, months):
    r = apr / 100 / 12
    if r == 0:
        return amount / months
    return amount * r / (1 - (1 + r) ** -months)


def loan(args):
    pay = loan_payment(args.amount, args.apr, args.months)
    total = pay * args.months
    print(f"Loan: {money(args.amount)} at {args.apr}% APR for {args.months} months")
    print(f"  Monthly payment: {money(pay)}")
    print(f"  Total paid:      {money(total)}")
    print(f"  Total interest:  {money(total - args.amount)}")


def grow(start, monthly, apy, months):
    r = (1 + apy / 100) ** (1 / 12) - 1  # monthly rate equivalent to the APY
    bal = start
    for _ in range(months):
        bal = bal * (1 + r) + monthly
    return bal


def savings(args):
    months = round(args.years * 12)
    bal = grow(args.start, args.monthly, args.apy, months)
    deposited = args.start + args.monthly * months
    print(f"Savings: start {money(args.start)}, +{money(args.monthly)}/month, {args.apy}% APY, {args.years} years")
    print(f"  Final balance:   {money(bal)}")
    print(f"  Total deposited: {money(deposited)}")
    print(f"  Interest earned: {money(bal - deposited)}")
    if args.apy > 0:
        print(f"  Rule of 72: money doubles in about {72 / args.apy:.1f} years at this rate")


def goal(args):
    # monthly deposit needed so grow(0, d, apy, months) == target (linear in d)
    per_dollar = grow(0, 1, args.apy, args.months)
    need = args.target / per_dollar
    print(f"Goal: {money(args.target)} in {args.months} months at {args.apy}% APY")
    print(f"  Save per month:  {money(need)}")
    print(f"  Interest helps:  {money(args.target - need * args.months)}")


def budget(args):
    pay = args.income
    print(f"50/30/20 budget for {money(pay)} take-home pay per month")
    print(f"  Needs   (50%): {money(pay * 0.50)}")
    print(f"  Wants   (30%): {money(pay * 0.30)}")
    print(f"  Savings (20%): {money(pay * 0.20)}")


def main():
    p = argparse.ArgumentParser(description="Penny's banking calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("convert", help="convert money with a live exchange rate")
    s.add_argument("amount", type=float); s.add_argument("src"); s.add_argument("dst")
    s.set_defaults(func=convert)

    s = sub.add_parser("rates", help="show rates for common currencies")
    s.add_argument("base", nargs="?", default="USD")
    s.set_defaults(func=rates)

    s = sub.add_parser("loan", help="monthly payment and total interest")
    s.add_argument("amount", type=float); s.add_argument("apr", type=float); s.add_argument("months", type=int)
    s.set_defaults(func=loan)

    s = sub.add_parser("savings", help="compound savings growth")
    s.add_argument("start", type=float); s.add_argument("monthly", type=float)
    s.add_argument("apy", type=float); s.add_argument("years", type=float)
    s.set_defaults(func=savings)

    s = sub.add_parser("goal", help="monthly saving needed to reach a goal")
    s.add_argument("target", type=float); s.add_argument("months", type=int); s.add_argument("apy", type=float)
    s.set_defaults(func=goal)

    s = sub.add_parser("budget", help="50/30/20 budget")
    s.add_argument("income", type=float)
    s.set_defaults(func=budget)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
