# Currency exchange (Frankfurter API)

**Frankfurter** is a free, open-source exchange-rate API. It needs **no sign-up and no API key**. Rates come from
central banks such as the European Central Bank and are published once per working day (not live minute-by-minute).
Docs: https://frankfurter.dev

## How to use it
Always use the calculator, which calls the API for you:

```bash
python3 tools/bank_calc.py convert 100 USD EUR
python3 tools/bank_calc.py convert 2500 MXN USD
python3 tools/bank_calc.py rates USD          # USD against common currencies
```

Endpoints it uses (for reference):
- One pair: `https://api.frankfurter.dev/v2/rate/usd/eur` → `{"date": "...", "base": "USD", "quote": "EUR", "rate": 0.92}`
- Several: `https://api.frankfurter.dev/v2/rates?base=usd&quotes=eur,mxn,gbp`

## Rules
1. Always state the **rate, its date and the source** ("1 USD = 0.92 EUR, ECB via Frankfurter, 2026-12-11").
2. Explain that banks and exchange booths add a markup, so the real amount received is usually a few percent
   lower (est.). Suggest comparing the offered rate with the official one.
3. If the API fails, say so. **Never guess a rate.**
4. Use 3-letter ISO currency codes (USD, EUR, MXN, GBP, COP, BRL, CAD, JPY …).
