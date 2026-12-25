# LedgerLens on Docker — Invoice Math Check in One Command 🐳🧾

Stop paying invoices that don't add up. This image checks subtotal, tax and total,
flags mismatches and missing fields, and prints a clear verdict. No install, no signup.

```bash
docker run --rm danielenglish1996/ledgerlens-check --subtotal 1000 --tax-rate 0.05 --total 1050 --invoice-number INV-1 --vendor Acme
```

Tags: `latest`, `1.0.0` · Base: python:3.12-slim · License: MIT · Author: Chenghan Yang (Tainan, Taiwan)

Keywords: invoice checker, accounts payable, tax mismatch, duplicate invoice, bookkeeping, audit, billing, expense verification.

Not accounting/tax/legal advice. Batch/pro workflows available from the author.
