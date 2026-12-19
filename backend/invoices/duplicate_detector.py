
from .models import Invoice


def normalize_value(value):
    """Normalize text for reliable comparison."""
    return " ".join(str(value or "").casefold().split())


def find_duplicate_invoice(vendor_name, invoice_number, current_invoice_id):
    """
    Find an existing invoice with the same vendor
    and invoice number.
    """

    normalized_vendor = normalize_value(vendor_name)
    normalized_number = normalize_value(invoice_number)

    # Cannot reliably identify duplicates without both fields.
    if not normalized_vendor or not normalized_number:
        return None

    candidates = (
        Invoice.objects
        .exclude(pk=current_invoice_id)
        .exclude(vendor_name="")
        .filter(invoice_number__iexact=invoice_number.strip())
        .order_by("uploaded_at")
    )

    for candidate in candidates:
        if normalize_value(candidate.vendor_name) == normalized_vendor:
            return candidate

    return None
