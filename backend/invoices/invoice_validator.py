
from decimal import Decimal, InvalidOperation


def validate_invoice_data(data):
    issues = []

    required_fields = [
        "vendor_name",
        "invoice_number",
        "invoice_date",
        "subtotal",
        "tax_amount",
        "total_amount",
    ]

    for field in required_fields:
        if data.get(field) is None or data.get(field) == "":
            issues.append(f"Missing required field: {field}")

    monetary_fields = ["subtotal", "tax_amount", "total_amount"]

    amounts = {}

    for field in monetary_fields:
        value = data.get(field)

        if value is None:
            continue

        try:
            amount = Decimal(str(value))

            if not amount.is_finite() or amount < 0:
                raise InvalidOperation

            amounts[field] = amount

        except (InvalidOperation, ValueError, TypeError):
            issues.append(f"Invalid monetary value: {field}")

    if all(field in amounts for field in monetary_fields):
        calculated_total = amounts["subtotal"] + amounts["tax_amount"]

        if abs(calculated_total - amounts["total_amount"]) > Decimal("0.01"):
            issues.append(
                "Total mismatch: subtotal plus tax does not equal total amount."
            )

    confidence_scores = data.get("confidence_scores") or {}

    for field, score in confidence_scores.items():
        try:
            score = float(score)

            if not 0 <= score <= 1:
                issues.append(f"Invalid confidence score: {field}")
            elif score < 0.75:
                issues.append(f"Low confidence for field: {field}")

        except (ValueError, TypeError):
            issues.append(f"Invalid confidence score: {field}")

    return issues
