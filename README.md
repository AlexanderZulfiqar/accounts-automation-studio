# Accounts Automation Studio
### ▶ [Run the live demo](https://muse.ai/s/x2-finance-studio-live-demo-uxj78gx09gxextxk/oadfV9qzueCiU78-qnJ3efwFEGA63LThZhHCaWUWqsQ)
*One click in your browser — nothing to install. Press Run and watch the customer statement build, checks and all.*

A portfolio case study by Alexander Zulfiqar, Sydney, Australia.

I built a set of tools with ChatGPT that automate the repetitive month-end accounts work in an X2-based finance operation: statements, supplier rebates and credit control. The design principle throughout: the system prepares and checks, a person reviews and sends — nothing posts or emails automatically.

## The three workflows

**Statements** — Customer statements generated from an X2 export using a saved supplier rule book (payment terms and exceptions per supplier), with anything unusual held for review before it goes out. Supplier statements are matched against X2 purchases to build the remittance advice.

**Rebates** — Monthly and quarterly supplier rebate calculations, checked against each supplier's terms, each producing a credit ready to upload to X2.

**Credit control** — The aged trial balance turned into a worklist: balances, overdue amounts, credit limits, risk ratings and follow-ups, so chasing is systematic instead of ad hoc.

## The result

Customer statement preparation fell from 10–15 minutes to 2 minutes or less per statement, across 90–100 monthly statements.

## Run the fictional demonstration

Run `python demo.py` from this directory with Python 3. No packages are required. Compare the console output with `expected-statement.txt`.

The example models a 30-day default, a 60-day supplier rule, and a store-specific override. It checks that signed invoice and credit amounts reconcile to the original export, flags unknown suppliers, and stops on duplicate transaction references. The input, rules, and statement are fictional illustrations. The demonstration is a standalone recreation for this portfolio.
