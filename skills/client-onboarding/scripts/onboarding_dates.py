#!/usr/bin/env python3
"""Lay out the first 90 days of a new client from the day they sign. Standard library only.

Usage:
    python scripts/onboarding_dates.py 2026-01-12
    python scripts/onboarding_dates.py 2026-01-12 --client "Harbor Physio"

The date is day 0, the day the client signs or the agreed start, as YYYY-MM-DD.
A date that lands on a Saturday or Sunday moves to the Monday after.
Exit code 0 means the dates were printed, 2 means the input needs fixing.
"""
import argparse
import sys
from datetime import date, timedelta

def forward(day):
    """A weekend date moves to the Monday after."""
    return day + timedelta(days=7 - day.weekday()) if day.weekday() >= 5 else day


def back(day):
    """A weekend date moves to the Friday before."""
    return day - timedelta(days=day.weekday() - 4) if day.weekday() >= 5 else day


def main():
    parser = argparse.ArgumentParser(description="Onboarding dates for a new client.")
    parser.add_argument("start", help="day 0, YYYY-MM-DD")
    parser.add_argument("--client", default="")
    args = parser.parse_args()
    try:
        start = date.fromisoformat(args.start)
    except ValueError:
        print("Cannot work out the dates. Write the date as YYYY-MM-DD.")
        return 2

    def day(number):
        return start + timedelta(days=number)

    kickoff = forward(day(5))
    recap = forward(kickoff + timedelta(days=1))
    rows = [
        (forward(day(0)), "agency", "Send the welcome message and the access list"),
        (forward(day(3)), "agency", "First chase for any access still missing"),
        (back(day(5)), "client, then agency", "Access granted and tested, shared folder and channel open"),
        (kickoff, "both", "Kickoff call, 45 minutes, agenda sent two days ahead"),
        (recap, "agency", "Recap with decisions, owners and dates, within 24 hours of the call"),
        (forward(day(7)), "agency", "Second chase for any access still missing"),
        (forward(day(10)), "agency", "Access still missing? Tell the client which deliverable moves and by how many days"),
        (forward(day(14)), "agency, then both", "Baseline snapshot saved, first quick win delivered, short check in"),
        (forward(day(30)), "agency", "First report sent and the 30 60 90 day plan confirmed"),
        (forward(day(60)), "agency", "End of the first full cycle of scoped work"),
        (forward(day(90)), "both", "Early results against the baseline and the first review of the plan"),
    ]
    name = (" for " + args.client) if args.client else ""
    print("Onboarding dates%s, day 0 is %s, %s" % (name, start.isoformat(), start.strftime("%A")))
    print("%-5s %-11s %-10s %-20s %s" % ("day", "date", "weekday", "who", "what happens"))
    for when, who, what in sorted(rows, key=lambda row: row[0]):
        print("%-5d %-11s %-10s %-20s %s" % ((when - start).days, when.isoformat(), when.strftime("%A"), who, what))
    print("No change goes live on the site before the baseline is saved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
