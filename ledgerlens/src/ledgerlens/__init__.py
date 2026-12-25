"""LedgerLens — catch invoice math errors before you pay."""
from .core import check_invoice, find_duplicates
__all__=["check_invoice","find_duplicates"]
__version__="1.0.0"
