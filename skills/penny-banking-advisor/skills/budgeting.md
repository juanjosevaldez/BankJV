# Budgeting

## 50/30/20 method
Split **take-home pay** (after taxes):
| Bucket | Share | Examples |
|--------|-------|----------|
| Needs | 50% | Rent, utilities, groceries, transportation, insurance, minimum loan payments |
| Wants | 30% | Eating out, streaming, shopping, travel, hobbies |
| Savings & debt payoff | 20% | Emergency fund, savings goals, extra debt payments |

Run: `python3 tools/bank_calc.py budget 2400` (monthly take-home pay).
To check a real budget, compare the user's spending in each bucket with the targets and point out the biggest gap.

## Emergency fund
Common guidance: build up **3–6 months of essential expenses** in a savings account. Start with a small first goal
(for example $500–$1,000) so it feels possible.

## Savings goals
For "how much per month to reach $X by date Y", use `python3 tools/bank_calc.py goal <target> <months> <apy%>`.

## Tips to suggest
- Pay yourself first: automatic transfer to savings on payday.
- Track spending for one month before cutting anything.
- Cancel unused subscriptions; compare prices on the biggest monthly bills first.
