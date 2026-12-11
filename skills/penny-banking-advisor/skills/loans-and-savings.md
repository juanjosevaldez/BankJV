# Loans and savings math

Always run the calculator and show inputs and results.

## Loan payment (amortized loan: car, student, personal)
`python3 tools/bank_calc.py loan <amount> <apr%> <months>`

Formula: payment = P × r / (1 − (1 + r)^−n), where P = amount, r = APR / 12, n = months.
Report: monthly payment, total paid, **total interest**. Compare at least two options (shorter vs. longer term)
so the user sees that longer terms mean smaller payments but more interest.

## Savings growth (compound interest)
`python3 tools/bank_calc.py savings <start> <monthly deposit> <apy%> <years>`

Report: final balance, total deposited, interest earned.

## Rule of 72
Years to double money ≈ 72 ÷ interest rate (%). At 4%, about 18 years. Good for quick explanations.

## Credit cards
Credit cards often charge much higher APRs than other loans. Paying only the minimum makes debt last years.
Look up current average credit card APRs with `skills/cited-research.md` before quoting a number.
