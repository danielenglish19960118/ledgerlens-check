import argparse, json
from .core import check_invoice
def main():
    p=argparse.ArgumentParser(prog="ledgerlens", description="Catch invoice math errors before you pay")
    p.add_argument("--subtotal", required=True); p.add_argument("--tax-rate", required=True)
    p.add_argument("--total", required=True); p.add_argument("--invoice-number", default=""); p.add_argument("--vendor", default="")
    a=p.parse_args(); print(json.dumps(check_invoice(a.subtotal,a.tax_rate,a.total,a.invoice_number,a.vendor), indent=2))
if __name__=="__main__": main()
