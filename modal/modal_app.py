"""LedgerLens on Modal — free invoice math / tax / duplicate checker.

Author: Chenghan Yang, Tainan, Taiwan. MIT. AI-assisted, disclosed.
Deploy:  modal deploy modal_app.py
Endpoints (URLs printed by deploy, format https://<workspace>--ledgerlens-<fn>.modal.run):
  POST /  (check)   {"subtotal":1000,"tax_rate":0.05,"total":1050,
                     "invoice_number":"INV-1","vendor":"Acme",
                     "invoices":[{"vendor":"Acme","invoice_number":"INV-1"}, ...]}
  GET  /  (health)  {"ok": true, "service": "ledgerlens", "version": "1.0.0"}
No GPU, CPU only, scales to zero. No secrets required.
"""
import modal

from core import check_invoice, find_duplicates

app = modal.App("ledgerlens")
image = modal.Image.debian_slim(python_version="3.12").uv_pip_install(
    "fastapi[standard]"
).add_local_python_source("core")


@app.function(image=image)
@modal.fastapi_endpoint(method="POST", docs=True)
def check(item: dict) -> dict:
    result = check_invoice(
        item.get("subtotal", 0),
        item.get("tax_rate", 0),
        item.get("total", 0),
        item.get("invoice_number", ""),
        item.get("vendor", ""),
    )
    invoices = item.get("invoices") or []
    if invoices:
        result["duplicate_invoice_numbers"] = find_duplicates(invoices)
    return result


@app.function(image=image)
@modal.fastapi_endpoint(method="GET")
def health() -> dict:
    return {"ok": True, "service": "ledgerlens", "version": "1.0.0",
            "author": "Chenghan Yang"}


@app.local_entrypoint()
def main():
    print(check.local({"subtotal": 1000, "tax_rate": 0.05, "total": 1050,
                       "invoice_number": "INV-1", "vendor": "Acme"}))
