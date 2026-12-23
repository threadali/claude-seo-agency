# One month of agency numbers, from the sample files

A made up agency with two people, Sara and Omar, and a handful of clients. Each block below is what one of the scripts prints for the sample CSV that ships with its skill. Nothing has been edited. Run the same commands from each skill's folder to get the same output.

The clients are invented. Any likeness to a real business is a coincidence.

## Which accounts make money

From the `account-profitability` skill.

```
python scripts/account_profit.py assets/sample-accounts.csv assets/sample-time.csv --capacity "Sara=140,Omar=130"
```

```
Profit by account, lowest margin first
client                      fee   sold  spent   over     cost   profit  margin per hour
Kestrel Roofing           2,400   30.0   55.0    83%    1,960      440     18%       44
Northgate Dental          1,900   24.0   23.0    -4%      830    1,070     56%       83
Harbor Physio             2,800   34.0   35.0     3%    1,190    1,610     57%       80
Lumen Law                 3,500   36.0   34.0    -6%    1,210    2,290     65%      103
Pine and Oak Furniture    1,500   20.0   13.0   -35%      445    1,055     70%      115
sold and spent are hours. over is hours spent above hours sold. per hour is the fee divided by hours spent.

All accounts. Fees 12,100, profit 6,465, margin 53%, target 50%.

What needs a decision
Kestrel Roofing. Margin 18% is below the 50% target. The fee for this workload would be 3,920. Over serviced by 83%, which is 25.0 hours given away.
Lumen Law. It is 29% of all fees, above the 25% line for one client.
Pine and Oak Furniture. Only 65% of the sold hours were used. Check that the client got what they paid for.

Hours by person
person           client  internal  capacity     billable
Omar               87.0      18.0     130.0          67%
Sara               73.0      22.0     140.0          52%
Internal time in the file 40.0 hours.
```

## Which invoices are late

From the `invoice-chase` skill.

```
python scripts/overdue_invoices.py assets/sample-invoices.csv --today 2026-01-20
```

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

## Which accounts are at risk

From the `account-health-check` skill.

```
python scripts/health_score.py assets/sample-accounts.csv --today 2026-01-20
```

```
Account health on 2026-01-20, ordered by risk then fee
client                      fee  renewal  RREMS  health notes
Kestrel Roofing           2,400     161d  GARRA  red    
Northgate Dental          1,900      54d  AGAGG  amber  renewal inside 90 days
Lumen Law                 3,500      39d  GGGGA  green  renewal inside 90 days
Harbor Physio             2,800     253d  GGGGG  green  
Brightside Dental         2,200     314d  G??GG  green  not known relationship, engagement
Pine and Oak Furniture    1,500     none  A??GG  green  not known relationship, engagement
RREMS is results, relationship, engagement, money, scope. G green, A amber, R red, ? not known.

Accounts 6. Red 1, amber 1, green 4.
Monthly fee at risk 4,300 of 14,300 (30%). Red 2,400, amber 1,900.
Green on thin data, check these before trusting the score. Brightside Dental, Pine and Oak Furniture.
Write a save plan for Kestrel Roofing, Northgate Dental.
Next check for red accounts 2026-01-27. Next check for all accounts 2026-02-19.
```

## What is late on the board

From the `seo-delivery-plan` skill.

```
python scripts/board_check.py assets/sample-tasks.csv --today 2026-01-20 --limit "Sara=30,Omar=30"
```

```
Board check on 2026-01-20

Hours by person
person           hours   limit  tasks doing  note
Omar              32.0    30.0      5     4  over by 2.0 hours, move work or dates. 4 tasks in doing, finish before starting more
Sara              30.0    30.0      8     3  
no owner           2.0 not set      1     0  

Waiting on the client
Brief approval article 1 (Harbor Physio), sent 2026-01-09, 7 working days ago, owner Sara. Now tell the client today which delivery date moves.
   chase 1 on 2026-01-13, chase 2 on 2026-01-16, date moves on 2026-01-20
Opening hours fix on two profiles (Harbor Physio), sent 2026-01-15, 3 working days ago, owner Sara. Now first chase is due.
   chase 1 on 2026-01-19, chase 2 on 2026-01-22, date moves on 2026-01-26

Late and not done
Brief approval article 1 (Harbor Physio), due 2026-01-13, 7 days late, owner Sara, status with client
Draft article 2 (Harbor Physio), due 2026-01-16, 4 days late, owner Omar, status doing
Title tags for 14 service pages (Harbor Physio), due 2026-01-19, 1 day late, owner Sara, status doing

Blocked. Speed fix handover to developer (Lumen Law).

No owner. Speed fix handover to developer (Lumen Law). Every task needs one name.
```

## What a retainer should cost

From the `seo-pricing` skill.

```
python scripts/price_retainer.py assets/sample-scope.csv --tools 120 --customer-value 900 --discount 20
```

```
Cost table
deliverable                    qty  role             hours  per hour        cost
Article                          4  writer            20.0     25.00      500.00
Technical fix batch              1  seo lead           6.0     40.00      240.00
Monthly report                   1  seo lead           3.0     40.00      120.00
Client call and prep             1  seo lead           3.0     40.00      120.00

Delivery hours                 32.0
  seo lead                     12.0
  writer                       20.0
Delivery cost                    980.00
Calls and management, 15%        147.00
Tools and direct costs           120.00
COST FLOOR                     1,247.00   never sell below this
PRICE at 50% margin            2,494.00   cost floor divided by (1 minus 0.50)

What other prices leave you
       price       profit   margin
    1,781.43       534.43      30%
    2,078.33       831.33      40%
    2,494.00     1,247.00      50%
    3,117.50     1,870.50      60%

Value check. One new customer is worth 900.00 to the client.
The fee is paid back by 2.8 new customers a month. Ask whether that lift is believable for this site.

Discount check. 20% off the price is 1,995.20.
Your margin falls from 50% to 38%. Profit falls from 1,247.00 to 748.20.
To keep the margin at that price, cut the scope until the cost floor is 997.60.
```

## Reading the lists together

One client shows up in three of them. Kestrel Roofing earns an 18 percent margin, has an invoice 36 days late and scores red on engagement and money. No single list would make the case for a call from the agency owner this week. Together they do, and the `weekly-account-review` skill puts all of it on one page.
