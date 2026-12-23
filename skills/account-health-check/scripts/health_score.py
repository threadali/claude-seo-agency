#!/usr/bin/env python3
"""Turn five signal scores per client into an overall health and a risk ordered list. Standard library only.

Usage:
    python scripts/health_score.py accounts.csv --today 2026-01-20

The CSV needs a header row with these columns:
    client, fee, renewal_date, results, relationship, engagement, money, scope

    fee            the monthly fee as a number, currency signs and commas are ignored
    renewal_date   YYYY-MM-DD, or empty when there is none
    the five signal columns each hold green, amber, red or unknown

An optional said_leaving column holds yes when the client has said they are thinking of leaving.

The rule it applies:
    red     any red in money, two or more reds, or said_leaving is yes
    amber   two or more ambers, or one red outside money
    green   no red and at most one amber
A renewal inside 90 days moves the account up the list. Unknown never counts as green.
Exit code 0 means the list was printed, 2 means the input needs fixing.
"""
import argparse
import csv
import re
import sys
from datetime import date, timedelta

SIGNALS = ["results", "relationship", "engagement", "money", "scope"]
NEEDED = ["client", "fee", "renewal_date"] + SIGNALS
ALLOWED = {"green", "amber", "red", "unknown"}


def stop(message):
    print("Cannot score the accounts. " + message)
    sys.exit(2)


def money(value):
    return "{:,.0f}".format(value)


def overall(scores, leaving):
    reds = [s for s in SIGNALS if scores[s] == "red"]
    ambers = [s for s in SIGNALS if scores[s] == "amber"]
    if leaving or "money" in reds or len(reds) >= 2:
        return "red"
    if reds or len(ambers) >= 2:
        return "amber"
    return "green"


def main():
    parser = argparse.ArgumentParser(description="Score client account health.")
    parser.add_argument("csv_file")
    parser.add_argument("--today", help="YYYY-MM-DD, defaults to the date on this computer")
    args = parser.parse_args()
    try:
        today = date.fromisoformat(args.today) if args.today else date.today()
    except ValueError:
        stop("Write --today as YYYY-MM-DD.")

    try:
        with open(args.csv_file, newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            missing = [c for c in NEEDED if c not in (reader.fieldnames or [])]
            if missing:
                stop("The file has no column named " + ", ".join(missing) + ".")
            rows = list(reader)
    except OSError as error:
        stop("The file could not be opened (%s)." % error)
    if not rows:
        stop("The file has a header and no rows.")

    accounts = []
    for index, row in enumerate(rows, 2):
        scores = {}
        for signal in SIGNALS:
            value = (row[signal] or "").strip().lower() or "unknown"
            if value not in ALLOWED:
                stop("Row %d has %r in %s. Use green, amber, red or unknown." % (index, row[signal], signal))
            scores[signal] = value
        digits = re.sub(r"[^0-9.]", "", row["fee"] or "")
        fee = float(digits) if digits else 0.0
        days = None
        if (row["renewal_date"] or "").strip():
            try:
                days = (date.fromisoformat(row["renewal_date"].strip()) - today).days
            except ValueError:
                stop("Row %d has %r in renewal_date. Write dates as YYYY-MM-DD." % (index, row["renewal_date"]))
        leaving = (row.get("said_leaving") or "").strip().lower() in ("yes", "y", "true", "1")
        health = overall(scores, leaving)
        soon = days is not None and 0 <= days <= 90
        attention = {"green": 0, "amber": 1, "red": 2}[health] + (1 if soon else 0)
        unknown = [s for s in SIGNALS if scores[s] == "unknown"]
        accounts.append({"client": row["client"].strip(), "fee": fee, "days": days, "scores": scores,
                         "health": health, "attention": attention, "soon": soon, "unknown": unknown,
                         "leaving": leaving})

    accounts.sort(key=lambda a: (-a["attention"], -a["fee"], a["client"]))
    mark = {"green": "G", "amber": "A", "red": "R", "unknown": "?"}
    print("Account health on %s, ordered by risk then fee" % today.isoformat())
    print("%-22s %8s %8s  %-5s  %-6s %s" % ("client", "fee", "renewal", "RREMS", "health", "notes"))
    for a in accounts:
        letters = "".join(mark[a["scores"][s]] for s in SIGNALS)
        renewal = "none" if a["days"] is None else ("%dd" % a["days"])
        notes = []
        if a["leaving"]:
            notes.append("said they may leave")
        if a["soon"]:
            notes.append("renewal inside 90 days")
        if a["days"] is not None and a["days"] < 0:
            notes.append("renewal date has passed")
        if a["unknown"]:
            notes.append("not known " + ", ".join(a["unknown"]))
        print("%-22s %8s %8s  %-5s  %-6s %s" % (a["client"][:22], money(a["fee"]), renewal, letters, a["health"], ". ".join(notes)))
    print("RREMS is results, relationship, engagement, money, scope. G green, A amber, R red, ? not known.")
    print()
    total = sum(a["fee"] for a in accounts)
    red = sum(a["fee"] for a in accounts if a["health"] == "red")
    amber = sum(a["fee"] for a in accounts if a["health"] == "amber")
    counts = {h: sum(1 for a in accounts if a["health"] == h) for h in ("red", "amber", "green")}
    print("Accounts %d. Red %d, amber %d, green %d." % (len(accounts), counts["red"], counts["amber"], counts["green"]))
    share = (red + amber) / total * 100.0 if total else 0.0
    print("Monthly fee at risk %s of %s (%.0f%%). Red %s, amber %s." % (money(red + amber), money(total), share, money(red), money(amber)))
    weak = [a["client"] for a in accounts if a["health"] == "green" and len(a["unknown"]) >= 2]
    if weak:
        print("Green on thin data, check these before trusting the score. " + ", ".join(weak) + ".")
    need_plan = [a["client"] for a in accounts if a["health"] != "green"]
    if need_plan:
        print("Write a save plan for " + ", ".join(need_plan) + ".")
    print("Next check for red accounts %s. Next check for all accounts %s." % ((today + timedelta(days=7)).isoformat(), (today + timedelta(days=30)).isoformat()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
