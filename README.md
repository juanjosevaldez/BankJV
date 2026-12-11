# BankJV — Penny, Personal Banking Advisor 🏦

A Claude **agent (skill)** that works as a friendly personal banking advisor for students and young adults.
It follows the same pattern as the Miami coffee shop advisor (Victor): a persona, a set of skill files,
a research library, a knowledge folder and a fixed answer format.

**Penny can:**
- 💱 **Convert currencies with live exchange rates** from the free [Frankfurter API](https://frankfurter.dev)
  (no sign-up, no API key — found on the [Vibe Coding API Directory](https://mcp-api.netlify.app/))
- 📊 **Build a 50/30/20 budget** from your monthly pay
- 🚗 **Calculate loans:** monthly payment, total paid, total interest
- 💰 **Grow savings:** compound interest, Rule of 72, how much to save each month for a goal
- 📚 **Explain banking basics:** checking vs. savings, APR vs. APY, fees, FDIC insurance, credit scores

## How it works

```
Question ──► Penny (SKILL.md)
               ├─ reads knowledge/   (your own budget, goals, offers)
               ├─ reads research/    (banking facts with sources)
               ├─ loads skills/*.md  (method for each topic)
               ├─ runs tools/bank_calc.py ──► Frankfurter API (live rates)
               └─ answers as an advisory memo, signed "— Penny"
```

## Project structure

```
.claude-plugin/plugin.json                 Plugin manifest
skills/penny-banking-advisor/
├── SKILL.md                               Penny's persona, rules and workflow
├── skills/
│   ├── currency-exchange.md               Live conversion with the Frankfurter API
│   ├── budgeting.md                       50/30/20, emergency fund, goals
│   ├── loans-and-savings.md               Loan and compound-interest math
│   ├── banking-basics.md                  Accounts, APR/APY, fees, FDIC, credit scores
│   ├── cited-research.md                  How to research and cite facts
│   └── advisory-memo.md                   Answer format
├── tools/bank_calc.py                     Calculator (Python, no extra libraries)
├── research/README.md                     Banking facts with sources
└── knowledge/README.md                    Put your own budget / goals here
```

## Try the calculator yourself

Needs only Python 3 and internet (for `convert` and `rates`).

```bash
cd skills/penny-banking-advisor/tools
```

```bash
python3 bank_calc.py convert 100 USD EUR      # live exchange rate
```

```bash
python3 bank_calc.py rates USD                # USD vs. common currencies
```

```bash
python3 bank_calc.py loan 15000 6.5 60        # $15,000 car loan, 6.5% APR, 60 months
```

```bash
python3 bank_calc.py savings 500 100 4 5      # $500 start, +$100/month, 4% APY, 5 years
```

```bash
python3 bank_calc.py goal 3000 12 4           # save $3,000 in 12 months at 4% APY
```

```bash
python3 bank_calc.py budget 2400              # 50/30/20 split of $2,400 take-home pay
```

## Install Penny in Claude

- **Claude Code:** copy the `skills/penny-banking-advisor` folder into `~/.claude/skills/`
  (or add this repo as a plugin). Then ask a banking question and Claude loads Penny.
- **Claude app:** zip the `skills/penny-banking-advisor` folder and upload it as a skill in Claude's settings.
  Live rates need Claude's code execution to be allowed to reach `api.frankfurter.dev`.

## Demo questions for class

1. "I'm traveling to Spain with $800. How many euros will I get?"
2. "I make $2,400 a month after taxes. Make me a budget."
3. "Should I take a $15,000 car loan for 48 or 72 months at 6.5%?"
4. "I want $3,000 for a trip in 12 months. How much should I save each month?"
5. "What's the difference between APR and APY?"

> Penny gives educational information, not professional financial advice.
> Never put account numbers, card numbers, PINs or passwords in the `knowledge/` folder.
