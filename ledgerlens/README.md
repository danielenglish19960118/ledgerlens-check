# LedgerLens — Your Invoice Said $1,050. The Math Said Otherwise. 🧾

**One wrong tax line. One duplicate invoice. That's real money walking out the door.**

LedgerLens is a free, tiny Python tool that checks invoice math before you pay:
subtotal + tax = total? Duplicate invoice number from the same vendor? Missing fields?

```bash
pip install ledgerlens-check
ledgerlens-check --subtotal 1000 --tax-rate 0.05 --total 1050 --invoice-number INV-1 --vendor Acme
# {"ok": true, "expected_tax": "50.00", "expected_total": "1050.00", "difference": "0.00", "verdict": "ready"}
```

```python
from ledgerlens import check_invoice, find_duplicates
check_invoice(1000, 0.05, 1060, "INV-1", "Acme")  # flags +10.00 mismatch
find_duplicates([{"vendor":"Acme","invoice_number":"INV-1"}]*2)  # ['INV-1']
```

## Why people use it
- Accounts payable / bookkeeping sanity check in CI or scripts
- Decimal rounding (no float surprises)
- Zero dependencies, MIT, runs anywhere

Not accounting/tax/legal advice. Built by Chenghan Yang, indie developer in Tainan, Taiwan.
Pro workflows (batch CSV, vendor rules, audit reports) available from the author — see package metadata.
