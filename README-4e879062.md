# X2 Finance Studio | Customer statement automation

A portfolio case study by Alexander Zulfiqar, Sydney, Australia.

I built a tool with ChatGPT to automate repetitive steps in monthly customer statement preparation. I translated supplier payment terms and exceptions into rules and compared the generated statements with my manual work. Preparation time fell from 10–15 minutes to 2 minutes or less per statement across 90–100 monthly statements.

## Run the fictional demonstration

Run `python demo.py` from this directory with Python 3. No packages are required. Compare the console output with `expected-statement.txt`.

The example models a 30-day default, a 60-day supplier rule, and a store-specific override. It checks that signed invoice and credit amounts reconcile to the original export, flags unknown suppliers, and stops on duplicate transaction references. The input, rules, and statement are fictional illustrations. The demonstration is a standalone recreation for this portfolio.
