#!/usr/bin/env python3
"""Show what each client account earns once the hours spent on it are counted. Standard library only.

Usage:
    python scripts/account_profit.py accounts.csv time.csv
    python scripts/account_profit.py accounts.csv time.csv --target-margin 50 --capacity "Sara=140,Omar=120"

accounts.csv needs a header row with these columns:
    client, fee, hours_sold, direct_costs

    fee           what the client paid for the period
    hours_sold    the hours the price was built on
    direct_costs  tools, freelancers and anything else bought for this client

time.csv needs a header row with these columns:
    client, person, hours, hourly_cost

    One row for each person and client, or one row for each time entry. Both work.
    hourly_cost is what an hour of that person costs you, not what you charge.
    Time logged to a name that is not in accounts.csv is counted as internal time.

Options:
    --target-margin   the margin you want on every account, in percent (default 50)
    --capacity        hours each person had in the period, such as "Sara=140,Omar=120"
    --concentration   flag a client whose fee is above this share of all fees, in percent (default 25)

Exit code 0 means the report was printed, 2 means the input needs fixing.
"""
import argparse
import csv
import re
import sys


def stop(message):
    print("Cannot build the report. " + message)
    sys.exit(2)


def money(value):
    return "{:,.0f}".format(value)


def number(text, line, column, name):
    digits = re.sub(r"[^0-9.\-]", "", str(text or ""))
    try:
        return float(digits) if digits else 0.0
    except ValueError:
        stop("Row %d of %s has %r in %s. Write a plain number." % (line, name, text, column))


def load(path, needed):
    try:
        with open(path, newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            missing = [c for c in needed if c not in (reader.fieldnames or [])]
            if missing:
                stop("%s has no column named %s." % (path, ", ".join(missing)))
            rows = list(reader)
    except OSError as error:
        stop("%s could not be opened (%s)." % (path, error))
    if not rows:
        stop("%s has a header and no rows." % path)
    return rows


def main():
    parser = argparse.ArgumentParser(description="Profit and hours by client account.")
    parser.add_argument("accounts_csv")
    parser.add_argument("time_csv")
    parser.add_argument("--target-margin", type=float, default=50.0)
    parser.add_argument("--capacity", default="")
    parser.add_argument("--concentration", type=float, default=25.0)
    args = parser.parse_args()

    capacity = {}
    for part in [p for p in args.capacity.split(",") if p.strip()]:
        if "=" not in part:
            stop('Write --capacity as "Name=hours,Name=hours".')
        name, hours = part.split("=", 1)
        capacity[name.strip().lower()] = number(hours, 0, "capacity", "the command")

    accounts, order = {}, []
    for index, row in enumerate(load(args.accounts_csv, ["client", "fee", "hours_sold", "direct_costs"]), 2):
        name = row["client"].strip()
        accounts[name.lower()] = {
            "client": name,
            "fee": number(row["fee"], index, "fee", args.accounts_csv),
            "sold": number(row["hours_sold"], index, "hours_sold", args.accounts_csv),
            "direct": number(row["direct_costs"], index, "direct_costs", args.accounts_csv),
            "spent": 0.0, "labour": 0.0,
        }
        order.append(name.lower())

    people, internal = {}, 0.0
    for index, row in enumerate(load(args.time_csv, ["client", "person", "hours", "hourly_cost"]), 2):
        hours = number(row["hours"], index, "hours", args.time_csv)
        cost = hours * number(row["hourly_cost"], index, "hourly_cost", args.time_csv)
        person = people.setdefault(row["person"].strip() or "not named", {"client": 0.0, "internal": 0.0})
        account = accounts.get(row["client"].strip().lower())
        if account:
            account["spent"] += hours
            account["labour"] += cost
            person["client"] += hours
        else:
            internal += hours
            person["internal"] += hours

    rows = []
    for key in order:
        a = accounts[key]
        a["profit"] = a["fee"] - a["labour"] - a["direct"]
        a["margin"] = a["profit"] / a["fee"] * 100.0 if a["fee"] else 0.0
        a["rate"] = a["fee"] / a["spent"] if a["spent"] else 0.0
        a["over"] = (a["spent"] - a["sold"]) / a["sold"] * 100.0 if a["sold"] else 0.0
        rows.append(a)
    rows.sort(key=lambda a: a["margin"])
    total_fee = sum(a["fee"] for a in rows)
    total_profit = sum(a["profit"] for a in rows)

    print("Profit by account, lowest margin first")
    print("%-22s %8s %6s %6s %6s %8s %8s %7s %8s" % ("client", "fee", "sold", "spent", "over", "cost", "profit", "margin", "per hour"))
    for a in rows:
        print("%-22s %8s %6.1f %6.1f %5.0f%% %8s %8s %6.0f%% %8s" % (
            a["client"][:22], money(a["fee"]), a["sold"], a["spent"], a["over"],
            money(a["labour"] + a["direct"]), money(a["profit"]), a["margin"], money(a["rate"])))
    print("sold and spent are hours. over is hours spent above hours sold. per hour is the fee divided by hours spent.")
    print()
    margin = total_profit / total_fee * 100.0 if total_fee else 0.0
    print("All accounts. Fees %s, profit %s, margin %.0f%%, target %g%%." % (money(total_fee), money(total_profit), margin, args.target_margin))
    print()
    print("What needs a decision")
    flagged = False
    for a in rows:
        notes = []
        if a["profit"] < 0:
            notes.append("Loses %s in this period" % money(-a["profit"]))
        elif a["margin"] < args.target_margin:
            gap = a["labour"] + a["direct"]
            notes.append("Margin %.0f%% is below the %g%% target. The fee for this workload would be %s" % (a["margin"], args.target_margin, money(gap / (1 - args.target_margin / 100.0))))
        if a["sold"] and a["over"] > 10:
            notes.append("Over serviced by %.0f%%, which is %.1f hours given away" % (a["over"], a["spent"] - a["sold"]))
        if a["sold"] and a["over"] < -25:
            notes.append("Only %.0f%% of the sold hours were used. Check that the client got what they paid for" % (100 + a["over"]))
        if total_fee and a["fee"] / total_fee * 100.0 > args.concentration:
            notes.append("It is %.0f%% of all fees, above the %g%% line for one client" % (a["fee"] / total_fee * 100.0, args.concentration))
        if not a["spent"]:
            notes.append("No time is logged, so its numbers are not checked")
        if notes:
            flagged = True
            print("%s. %s." % (a["client"], ". ".join(notes)))
    if not flagged:
        print("Nothing is below target, over serviced or too large a share of fees.")
    print()
    print("Hours by person")
    print("%-14s %8s %9s %9s %12s" % ("person", "client", "internal", "capacity", "billable"))
    for name in sorted(people):
        p = people[name]
        cap = capacity.get(name.lower())
        if cap:
            print("%-14s %8.1f %9.1f %9.1f %11.0f%%" % (name[:14], p["client"], p["internal"], cap, p["client"] / cap * 100.0))
        else:
            print("%-14s %8.1f %9.1f %9s %12s" % (name[:14], p["client"], p["internal"], "not set", "not known"))
    if internal:
        print("Internal time in the file %.1f hours." % internal)
    return 0


if __name__ == "__main__":
    sys.exit(main())
