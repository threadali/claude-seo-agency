#!/usr/bin/env python3
"""Work out the follow up dates after a proposal is sent. Standard library only.

Usage:
    python scripts/followup_dates.py 2026-01-13
    python scripts/followup_dates.py 2026-01-13 --days 2,5,10,17

The date is the day the proposal goes out, as YYYY-MM-DD.
A follow up that lands on a Saturday or Sunday moves to the Monday after.
Exit code 0 means the dates were printed, 2 means the input needs fixing.
"""
import argparse
import sys
from datetime import date, timedelta

PLAN = {
    2: ("Confirm it arrived", "Send one line and one question that is easy to answer"),
    5: ("Something useful", "Share one new finding from their own data, with no pressure"),
    10: ("A smaller step", "Offer a 15 minute walk through or a reduced scope"),
    17: ("Close the loop", "Say you assume the timing is wrong, leave the door open and set a date to check back"),
}


def main():
    parser = argparse.ArgumentParser(description="Follow up dates after a proposal.")
    parser.add_argument("sent", help="the day the proposal is sent, YYYY-MM-DD")
    parser.add_argument("--days", default="2,5,10,17")
    args = parser.parse_args()
    try:
        sent = date.fromisoformat(args.sent)
        days = [int(part) for part in args.days.split(",") if part.strip()]
    except ValueError:
        print("Cannot work out the dates. Write the date as YYYY-MM-DD and the days as numbers with commas.")
        return 2
    print("Proposal sent on %s, %s" % (sent.isoformat(), sent.strftime("%A")))
    for day in days:
        when = sent + timedelta(days=day)
        moved = ""
        if when.weekday() >= 5:
            when += timedelta(days=7 - when.weekday())
            moved = " Moved off the weekend."
        title, action = PLAN.get(day, ("Follow up", "Add something new, never only a check in"))
        print("Day %-3d %s %-9s %s. %s.%s" % (day, when.isoformat(), when.strftime("%A"), title, action, moved))
    print("Stop at once on a clear no and note the reason.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
