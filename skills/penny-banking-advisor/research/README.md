# Personal Banking — Research Notes

Background facts Penny uses. _Research date: December 2026._ Interest rates, fees and bank offers change often:
always check current numbers (see `skills/cited-research.md`).

## Key facts

| Fact | Value | Certainty | Source |
|------|-------|-----------|--------|
| FDIC deposit insurance (banks) | $250,000 per depositor, per insured bank, per ownership category | Confirmed | FDIC |
| NCUA share insurance (credit unions) | $250,000, same structure as FDIC | Confirmed | NCUA |
| FICO score range (base scores) | 300–850 | Confirmed | myFICO |
| 50/30/20 budget | 50% needs, 30% wants, 20% savings/debt, of after-tax income | Confirmed (popularized by Warren & Tyagi, *All Your Worth*, 2005) | Book |
| Emergency fund | 3–6 months of essential expenses | Reported (common guidance, not a law) | CFPB and personal-finance press |
| Rule of 72 | Years to double ≈ 72 ÷ rate % | Confirmed (approximation) | Standard finance math |
| Exchange rates | Daily reference rates from central banks, free via Frankfurter API | Confirmed | frankfurter.dev |

## APR vs. APY
- **APR** (Annual Percentage Rate) is used for **borrowing**: the yearly cost of a loan or credit card.
- **APY** (Annual Percentage Yield) is used for **saving**: what you earn in a year, including compounding.
  The same nominal rate gives a slightly higher APY when interest compounds more often.

## Checking vs. savings vs. CD
- Checking: everyday spending, debit card, bill pay; little or no interest.
- Savings: money you keep; earns interest; high-yield savings accounts (often online banks) usually pay more than
  big branch banks (Reported — check current APYs).
- CD: fixed rate for a fixed term; penalty for early withdrawal.

## Fees to watch
Monthly maintenance, overdraft and non-sufficient funds (NSF), out-of-network ATM, wire transfer and foreign
transaction fees. Many banks waive monthly fees for students or with direct deposit or a minimum balance
(Reported — check each bank).

## Open questions (look up when needed)
- Current average savings APY and credit card APR (FRED / Federal Reserve, FDIC national rates).
- Specific bank or credit-union offers the user is comparing.

## Sources
- FDIC, Deposit Insurance: https://www.fdic.gov/resources/deposit-insurance
- NCUA, Share Insurance: https://ncua.gov/consumers/share-insurance-coverage
- Consumer Financial Protection Bureau: https://www.consumerfinance.gov
- myFICO, credit score basics: https://www.myfico.com
- Frankfurter exchange-rate API: https://frankfurter.dev
- Elizabeth Warren & Amelia Warren Tyagi, *All Your Worth* (2005)
