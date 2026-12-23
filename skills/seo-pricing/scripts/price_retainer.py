#!/usr/bin/env python3
"""Work out the cost floor and the price of an SEO retainer. Standard library only.

Usage:
    python scripts/price_retainer.py scope.csv
    python scripts/price_retainer.py scope.csv --tools 120 --margin 50 --customer-value 900
    python scripts/price_retainer.py scope.csv --tools 120 --discount 20

The CSV needs a header row with these columns:
    deliverable, quantity, role, hours_each, hourly_cost

    quantity     how many in a normal month
    hours_each   hours one of them takes
    hourly_cost  what an hour of that role costs you, not what you charge

Options:
    --tools            monthly tool, freelancer and other direct costs for this client (default 0)
    --overhead         percent added on top for calls, messages and project management (default 15)
    --margin           target margin in percent (default 50)
    --customer-value   what one new customer is worth to the client, for the value check
    --discount         a discount in percent the client asked for, to see what it does to your margin

Exit code 0 means the sum was printed, 2 means the input needs fixing.
"""
import argparse
import csv
import sys

NEEDED = ["deliverable", "quantity", "role", "hours_each", "hourly_cost"]


def stop(message):
    print("Cannot work out the price. " + message)
    sys.exit(2)


def money(value):
    return "{:,.2f}".format(value)


def number(text, line, column):
    try:
        value = float(str(text).replace(",", "").strip())
    except ValueError:
        stop("Row %d has %r in %s. Write a plain number." % (line, text, column))
    if value < 0:
        stop("Row %d has a negative number in %s." % (line, column))
    return value


def main():
    parser = argparse.ArgumentParser(description="Cost floor and price for an SEO retainer.")
    parser.add_argument("csv_file")
    parser.add_argument("--tools", type=float, default=0.0)
    parser.add_argument("--overhead", type=float, default=15.0)
    parser.add_argument("--margin", type=float, default=50.0)
    parser.add_argument("--customer-value", type=float)
    parser.add_argument("--discount", type=float)
    args = parser.parse_args()
    if not 0 <= args.margin < 100:
        stop("The margin must be from 0 up to, but not including, 100 percent.")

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

    lines, by_role = [], {}
    for index, row in enumerate(rows, 2):
        quantity = number(row["quantity"], index, "quantity")
        hours = quantity * number(row["hours_each"], index, "hours_each")
        rate = number(row["hourly_cost"], index, "hourly_cost")
        role = row["role"].strip() or "role not stated"
        lines.append((row["deliverable"].strip(), quantity, role, hours, rate, hours * rate))
        by_role[role] = by_role.get(role, 0.0) + hours

    hours_total = sum(line[3] for line in lines)
    labour = sum(line[5] for line in lines)
    overhead = labour * args.overhead / 100.0
    floor = labour + overhead + args.tools
    price = floor / (1 - args.margin / 100.0)

    print("Cost table")
    print("%-28s %5s  %-14s %7s %9s %11s" % ("deliverable", "qty", "role", "hours", "per hour", "cost"))
    for name, quantity, role, hours, rate, cost in lines:
        print("%-28s %5g  %-14s %7.1f %9s %11s" % (name[:28], quantity, role[:14], hours, money(rate), money(cost)))
    print()
    print("Delivery hours             %8.1f" % hours_total)
    for role in sorted(by_role):
        print("  %-24s %8.1f" % (role[:24], by_role[role]))
    print("Delivery cost              %12s" % money(labour))
    print("Calls and management, %g%%  %12s" % (args.overhead, money(overhead)))
    print("Tools and direct costs     %12s" % money(args.tools))
    print("COST FLOOR                 %12s   never sell below this" % money(floor))
    print("PRICE at %g%% margin        %12s   cost floor divided by (1 minus %.2f)" % (args.margin, money(price), args.margin / 100.0))
    print()
    print("What other prices leave you")
    print("%12s %12s %8s" % ("price", "profit", "margin"))
    for percent in (30, 40, 50, 60):
        option = floor / (1 - percent / 100.0)
        print("%12s %12s %7d%%" % (money(option), money(option - floor), percent))

    if args.customer_value:
        print()
        needed = price / args.customer_value
        print("Value check. One new customer is worth %s to the client." % money(args.customer_value))
        print("The fee is paid back by %.1f new customers a month. Ask whether that lift is believable for this site." % needed)

    if args.discount is not None:
        cut = price * (1 - args.discount / 100.0)
        left = (cut - floor) / cut * 100.0 if cut else 0.0
        print()
        print("Discount check. %g%% off the price is %s." % (args.discount, money(cut)))
        if cut < floor:
            print("That is below the cost floor. Do not accept it. Offer a smaller scope.")
        else:
            print("Your margin falls from %g%% to %.0f%%. Profit falls from %s to %s." % (args.margin, left, money(price - floor), money(cut - floor)))
            print("To keep the margin at that price, cut the scope until the cost floor is %s." % money(cut * (1 - args.margin / 100.0)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
