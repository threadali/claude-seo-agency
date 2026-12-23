---
name: invoice-chase
description: Chase a late client invoice without hurting the relationship, with a dated reminder sequence from a friendly nudge to a pause notice, the wording for each step, every overdue invoice listed by age and the point where the agency owner picks up the phone. Use when asked for a payment reminder email, an overdue invoice email, how to chase a late payment, what to do when a client has not paid, an unpaid invoice, a late payment policy for an agency, whether to pause work for non payment, or which invoices are overdue.
metadata:
  version: 1.0.0
---

# Invoice chase

A late payment is a cash problem and a warning sign at once. A calm sequence with dates gets most invoices paid without a fight and shows early which accounts are heading for trouble.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The invoice list with client, invoice number, amount, due date and paid date.
- The payment terms in the contract. Days to pay, any late fee and whether work may pause.
- Who receives invoices on the client side and who approves payment.
- Anything open on the account, such as a complaint or a deliverable you owe.

## The method
1. **Restate the case in five lines.** Who owes what, since when, the contract terms, what has been sent so far and how the account stands.
2. **Check your own side first.** Did the invoice go to the right person? Does their accounts team need a purchase order number? Is a deliverable late or disputed? Fix or acknowledge that before any reminder.
3. **Find the step** from the number of days late. The script below lists it for every invoice.
4. **Draft the message for that step.** One ask in each message, which is a payment date.
5. **Log every reminder** with the date, who sent it and what came back.
6. **Pass the signal on.** One late payment makes money amber in `account-health-check`. Two make it red.
7. **After it is paid,** say thank you and fix the cause, such as the billing date, the contact or a missing purchase order, so it does not repeat.

## The sequence
Days are counted from the due date.

| Day | Step | Who | What it carries |
|---|---|---|---|
| 3 days before | Heads up, for large invoices only | Account manager | The invoice again, the due date and how to pay |
| 1 | Friendly nudge | Account manager | Assume it was missed. Attach the invoice and ask for the payment date |
| 7 | Second reminder | Account manager | Ask what is in the way and whether someone else should get the invoice |
| 14 | Firm reminder and a call | Agency owner | Amount, days late and a request for a date in writing |
| 21 | Pause notice | Agency owner | Only if the contract allows it. Work pauses on a named date unless paid, and what restarts when it is |
| 30 | Final notice | Agency owner | A last date, an offer of a payment plan, and the next step your contract and local law allow |

The days are starting values. Use your own, and never a step your contract does not support.

## The messages
Drafts to adapt and send yourself.

```
Day 1
Subject. Invoice [number], due [date]

Hi [name], a quick note that invoice [number] for [amount] was due on [date] and has not reached us yet.
It is attached again. Could you tell me the date it will be paid?
If it has already gone, thank you and please ignore this.
```

```
Day 7
Subject. Invoice [number], now 7 days past due

Hi [name], invoice [number] for [amount] is 7 days past its due date of [date].
Is anything in the way on your side, such as a purchase order number or a different contact for accounts?
Tell me what you need and I will send it today. Could you confirm a payment date by [date]?
```

```
Day 14, sent after the call
Subject. Invoice [number], 14 days past due

Hi [name], thank you for the call today. As agreed, invoice [number] for [amount], due on [date], will be paid by [date they gave].
For clarity, our agreement sets payment at [terms]. I will check in on [date].
```

```
Day 21, only if the contract allows a pause
Subject. Invoice [number], work pauses on [date]

Hi [name], invoice [number] for [amount] is now 21 days past due. Under [clause] of our agreement, work on your account pauses on [date] unless it is paid by then.
Your accounts, files and data stay fully in your hands throughout. Work restarts the day payment arrives.
If a payment plan would help, tell me and I will set one up today.
```

## List what is overdue with the script
Save the invoices as a CSV with the columns `client`, `invoice`, `amount`, `due_date` and `paid_date`. Leave `paid_date` empty while an invoice is unpaid. Run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/overdue_invoices.py assets/sample-invoices.csv --today 2026-01-20
```

The output for the sample list, as printed.

```
Unpaid invoices on 2026-01-20, latest first
client                 invoice         amount due          late  reminder due now
Kestrel Roofing        INV-1043      2,400.00 2025-12-15    36d  final notice, then decide the next step with your contract in hand
Pine and Oak Furniture INV-1056      1,500.00 2026-01-12     8d  second reminder, ask what is in the way
Northgate Dental       INV-1053      1,900.00 2026-01-15     5d  friendly nudge, attach the invoice again
Kestrel Roofing        INV-1054      2,400.00 2026-01-15     5d  friendly nudge, attach the invoice again

Overdue in total 8,200.00. Not yet due 3,500.00.
  1 to 7 days            4,300.00
  8 to 14 days           1,500.00
  15 to 30 days              0.00
  31 days and more       2,400.00

Payment record by client
Harbor Physio. 2 invoices, 0 late, pays 2 days early on average.
Kestrel Roofing. 3 invoices, 3 late, pays 24 days late on average. Two or more late payments. That is a red money signal for the account.
Lumen Law. 1 invoice, 0 late, no paid invoice in the file.
Northgate Dental. 2 invoices, 2 late, pays 7 days late on average. Two or more late payments. That is a red money signal for the account.
Pine and Oak Furniture. 1 invoice, 1 late, no paid invoice in the file. One late payment. That is an amber money signal.
```

What to do with it. Kestrel Roofing is past the final step with a second invoice already late, so the agency owner calls today and no new work is planned until there is a date. Pine and Oak Furniture gets the day 7 message. Northgate Dental gets the day 1 nudge, and because it also paid late last month, its billing date or contact is worth a question.

## Rules that matter
- Every message names the invoice number, the amount, the due date and the days late. Vague reminders get vague answers.
- Keep money apart from the work. A reminder never rides in the same message as a report or good news.
- Never pause work unless the contract says you may, and never without a notice that names the date.
- The client's accounts, content and data are theirs. They are never held back to force a payment.
- A disputed invoice stops the sequence. Settle the dispute first, in a call.
- A late fee or interest is charged only if the contract has it and your country's law allows it.
- No threats and no public naming. Before any legal or collection step, get advice.
- Messages are drafts. A person sends them, and the agency owner decides on a pause.

## Output format
1. The five line restatement.
2. The overdue list, latest first, with days late and the step due now.
3. The draft message for each invoice at its step, with the brackets filled.
4. For day 14 and later, a short call plan for the agency owner with the opening line and the one ask.
5. The payment record by client and what it means for account health.
6. What is not known, such as contract terms you have not shown.

## Limits
Rules on late payment, interest and pausing a service differ by country and by contract, so this is not legal advice. The script reads dates and amounts as given and cannot see a payment that has not been entered.
