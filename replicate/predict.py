from cog import BasePredictor, Input
from core import check_invoice

class Predictor(BasePredictor):
    def predict(
        self,
        subtotal: float = Input(description="Invoice subtotal before tax", default=1000.0),
        tax_rate: float = Input(description="Tax rate as a fraction, e.g. 0.05 for 5%", default=0.05),
        total: float = Input(description="Invoice total as printed", default=1050.0),
        invoice_number: str = Input(description="Invoice number", default="INV-1"),
        vendor: str = Input(description="Vendor name", default="Acme"),
    ) -> dict:
        return check_invoice(subtotal, tax_rate, total, invoice_number, vendor)
