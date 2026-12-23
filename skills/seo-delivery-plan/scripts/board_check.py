#!/usr/bin/env python3
"""Check a task board for overload, late work and client approvals that need a chase. Standard library only.

Usage:
    python scripts/board_check.py tasks.csv --today 2026-01-20 --limit "Sara=30,Omar=45"
    python scripts/board_check.py tasks.csv --default-limit 40

The CSV needs a header row with these columns:
    task, client, owner, hours, due, status, sent_to_client

    hours            hours the task still needs this month
    due              YYYY-MM-DD
    status           to do, doing, internal check, with client, done or blocked
    sent_to_client   YYYY-MM-DD, filled only when the status is with client

Rules it applies:
    Hours for each person are added up and set against their limit for the month.
    A person with more than three tasks in doing is flagged.
    A task with client is chased 2 and 5 working days after it was sent.
    On working day 7 you tell the client which delivery date moves.
    A task past its due date that is not done is listed as late.
Exit code 0 means the check was printed, 2 means the input needs fixing.
"""
import argparse
import csv
import sys
from datetime import date, timedelta

NEEDED = ["task", "client", "owner", "hours", "due", "status", "sent_to_client"]
STATUSES = {"to do", "doing", "internal check", "with client", "done", "blocked"}


def stop(message):
    print("Cannot check the board. " + message)
    sys.exit(2)


def parse_date(text, line, column):
    text = (text or "").strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        stop("Row %d has %r in %s. Write dates as YYYY-MM-DD." % (line, text, column))


def add_working_days(start, count):
    day = start
    while count > 0:
        day += timedelta(days=1)
        if day.weekday() < 5:
            count -= 1
    return day


def working_days_between(start, end):
    day, count = start, 0
    while day < end:
        day += timedelta(days=1)
        if day.weekday() < 5:
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description="Check an agency task board.")
    parser.add_argument("csv_file")
    parser.add_argument("--today", help="YYYY-MM-DD, defaults to the date on this computer")
    parser.add_argument("--limit", default="", help='hours each person has this month, such as "Sara=30,Omar=45"')
    parser.add_argument("--default-limit", type=float, help="hours for anyone not named in --limit")
    args = parser.parse_args()
    try:
        today = date.fromisoformat(args.today) if args.today else date.today()
    except ValueError:
        stop("Write --today as YYYY-MM-DD.")
    limits = {}
    for part in [p for p in args.limit.split(",") if p.strip()]:
        if "=" not in part:
            stop('Write --limit as "Name=hours,Name=hours".')
        name, hours = part.split("=", 1)
        try:
            limits[name.strip().lower()] = float(hours)
        except ValueError:
            stop("The limit for %s is not a number." % name.strip())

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

    people, late, waiting, no_owner, blocked = {}, [], [], [], []
    for index, row in enumerate(rows, 2):
        status = (row["status"] or "").strip().lower()
        if status not in STATUSES:
            stop("Row %d has %r in status. Use %s." % (index, row["status"], ", ".join(sorted(STATUSES))))
        owner = (row["owner"] or "").strip()
        try:
            hours = float((row["hours"] or "0").strip() or 0)
        except ValueError:
            stop("Row %d has %r in hours. Write a plain number." % (index, row["hours"]))
        due = parse_date(row["due"], index, "due")
        sent = parse_date(row["sent_to_client"], index, "sent_to_client")
        label = "%s (%s)" % (row["task"].strip(), row["client"].strip())
        if not owner:
            no_owner.append(label)
        if status != "done":
            person = people.setdefault(owner or "no owner", {"hours": 0.0, "doing": 0, "open": 0})
            person["hours"] += hours
            person["open"] += 1
            if status == "doing":
                person["doing"] += 1
            if due and due < today:
                late.append((due, label, owner or "no owner", status))
        if status == "blocked":
            blocked.append(label)
        if status == "with client":
            if not sent:
                stop("Row %d is with client and has no sent_to_client date." % index)
            waiting.append((sent, label, owner or "no owner", working_days_between(sent, today)))

    print("Board check on %s" % today.isoformat())
    print()
    print("Hours by person")
    print("%-14s %7s %7s %6s %5s  %s" % ("person", "hours", "limit", "tasks", "doing", "note"))
    for name in sorted(people):
        person = people[name]
        limit = limits.get(name.lower(), args.default_limit)
        notes = []
        if limit is not None and person["hours"] > limit:
            notes.append("over by %.1f hours, move work or dates" % (person["hours"] - limit))
        if person["doing"] > 3:
            notes.append("%d tasks in doing, finish before starting more" % person["doing"])
        shown = "%.1f" % limit if limit is not None else "not set"
        print("%-14s %7.1f %7s %6d %5d  %s" % (name[:14], person["hours"], shown, person["open"], person["doing"], ". ".join(notes)))
    print()
    print("Waiting on the client")
    if not waiting:
        print("Nothing is with a client.")
    for sent, label, owner, days in sorted(waiting):
        first, second, move = add_working_days(sent, 2), add_working_days(sent, 5), add_working_days(sent, 7)
        if days >= 7:
            action = "tell the client today which delivery date moves"
        elif days >= 5:
            action = "second chase is due"
        elif days >= 2:
            action = "first chase is due"
        else:
            action = "no chase yet"
        print("%s, sent %s, %d working days ago, owner %s. Now %s." % (label, sent.isoformat(), days, owner, action))
        print("   chase 1 on %s, chase 2 on %s, date moves on %s" % (first.isoformat(), second.isoformat(), move.isoformat()))
    print()
    print("Late and not done")
    if not late:
        print("Nothing is late.")
    for due, label, owner, status in sorted(late):
        days = (today - due).days
        print("%s, due %s, %d day%s late, owner %s, status %s" % (label, due.isoformat(), days, "" if days == 1 else "s", owner, status))
    if blocked:
        print()
        print("Blocked. " + ". ".join(blocked) + ".")
    if no_owner:
        print()
        print("No owner. " + ". ".join(no_owner) + ". Every task needs one name.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
