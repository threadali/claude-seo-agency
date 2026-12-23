#!/usr/bin/env python3
"""List unpaid invoices by how late they are and say which reminder each one is due. Standard library only.

Usage:
    python scripts/overdue_invoices.py invoices.csv --today 2026-01-20

The CSV needs a header row with these columns:
    client, invoice, amount, due_date, paid_date

    amount      a number, currency signs and commas are ignored
    due_date    YYYY-MM-DD
    paid_date   YYYY-MM-DD, empty while the invoice is unpaid

The reminder steps it applies, counted in days after the due date:
    1    friendly nudge with the invoice attached again
    7    second reminder that asks what is in the way
    14   firm reminder, and the account owner calls
    21   notice that work pauses, only if your contract allows a pause
    30   final notice, then the next step your contract and local law allow
Exit code 0 means the list was printed, 2 means the input needs fixing.
"""
import argparse
import csv
import re
import sys
from datetime import date

NEEDED = ["client", "invoice", "amount", "due_date", "paid_date"]
STEPS = [
    (30, "final notice, then decide the next step with your contract in hand"),
    (21, "pause notice, only if the contract allows a pause"),
    (14, "firm reminder and a call from the account owner"),
    (7, "second reminder, ask what is in the way"),
    (1, "friendly nudge, attach the invoice again"),
]
BUCKETS = [(1, 7), (8, 14), (15, 30), (31, 100000)]


def stop(message):
    print("Cannot list the invoices. " + message)
    sys.exit(2)


def money(value):
    return "{:,.2f}".format(value)


def parse_date(text, line, column):
    text = (text or "").strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        stop("Row %d has %r in %s. Write dates as YYYY-MM-DD." % (line, text, column))


def main():
    parser = argparse.ArgumentParser(description="Overdue invoices and the reminder each is due.")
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

    overdue, not_due, history = [], 0.0, {}
    for index, row in enumerate(rows, 2):
        digits = re.sub(r"[^0-9.]", "", row["amount"] or "")
        if not digits:
            stop("Row %d has no amount." % index)
        amount = float(digits)
        due = parse_date(row["due_date"], index, "due_date")
        paid = parse_date(row["paid_date"], index, "paid_date")
        if not due:
            stop("Row %d has no due_date." % index)
        client = row["client"].strip()
        record = history.setdefault(client, {"late": 0, "count": 0, "days": []})
        record["count"] += 1
        if paid:
            record["days"].append((paid - due).days)
            if paid > due:
                record["late"] += 1
            continue
        days = (today - due).days
        if days <= 0:
            not_due += amount
            continue
        record["late"] += 1
        step = next(text for limit, text in STEPS if days >= limit)
        overdue.append((days, client, row["invoice"].strip(), amount, due, step))

    print("Unpaid invoices on %s, latest first" % today.isoformat())
    if not overdue:
        print("Nothing is overdue.")
    else:
        print("%-22s %-10s %11s %-11s %5s  %s" % ("client", "invoice", "amount", "due", "late", "reminder due now"))
        for days, client, invoice, amount, due, step in sorted(overdue, reverse=True):
            print("%-22s %-10s %11s %-11s %4dd  %s" % (client[:22], invoice[:10], money(amount), due.isoformat(), days, step))
    print()
    total = sum(item[3] for item in overdue)
    print("Overdue in total %s. Not yet due %s." % (money(total), money(not_due)))
    for low, high in BUCKETS:
        amount = sum(item[3] for item in overdue if low <= item[0] <= high)
        label = "%d days and more" % low if high > 1000 else "%d to %d days" % (low, high)
        print("  %-18s %12s" % (label, money(amount)))
    print()
    print("Payment record by client")
    for client in sorted(history):
        record = history[client]
        if not record["days"]:
            paid_text = "no paid invoice in the file"
        else:
            average = sum(record["days"]) / len(record["days"])
            if average > 0.5:
                paid_text = "pays %.0f days late on average" % average
            elif average < -0.5:
                paid_text = "pays %.0f days early on average" % -average
            else:
                paid_text = "pays on the due date on average"
        flag = ""
        if record["late"] >= 2:
            flag = " Two or more late payments. That is a red money signal for the account."
        elif record["late"] == 1:
            flag = " One late payment. That is an amber money signal."
        count = "1 invoice" if record["count"] == 1 else "%d invoices" % record["count"]
        print("%s. %s, %d late, %s.%s" % (client, count, record["late"], paid_text, flag))
    return 0


if __name__ == "__main__":
    sys.exit(main())
