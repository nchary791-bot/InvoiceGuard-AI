
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from django.utils import timezone
from datetime import date
from decimal import Decimal

from .models import Invoice
from .serializers import InvoiceSerializer
from .invoice_reader import extract_invoice_text
from .ai_extractor import extract_invoice_fields
from .invoice_validator import validate_invoice_data
from .duplicate_detector import find_duplicate_invoice


class InvoiceListCreateView(generics.ListCreateAPIView):
    queryset = Invoice.objects.all().order_by('-uploaded_at')
    serializer_class = InvoiceSerializer
    parser_classes = [MultiPartParser, FormParser]


class InvoiceDetailView(generics.RetrieveAPIView):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer


class InvoiceExtractView(APIView):

    def post(self, request, pk):

        # Step 1: Find invoice
        try:
            invoice = Invoice.objects.get(pk=pk)
        except Invoice.DoesNotExist:
            return Response(
                {"error": "Invoice not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        if not invoice.file:
            return Response(
                {"error": "No invoice file found."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Step 2: Extract PDF/image text
        try:
            result = extract_invoice_text(invoice.file.path)

            if not result["text"].strip():
                return Response(
                    {"error": "No readable invoice text found."},
                    status=status.HTTP_422_UNPROCESSABLE_ENTITY
                )

        except (RuntimeError, ValueError) as exc:
            return Response(
                {"error": str(exc)},
                status=status.HTTP_422_UNPROCESSABLE_ENTITY
            )

        # Step 3: Extract structured data using Gemini
        try:
            data = extract_invoice_fields(result["text"])

        except Exception as exc:
            return Response(
                {"error": f"AI extraction failed: {str(exc)}"},
                status=status.HTTP_502_BAD_GATEWAY
            )

        # Step 4: Validate extracted data
        issues = validate_invoice_data(data)

        # Step 4.1: Check for duplicate invoices
        duplicate = find_duplicate_invoice(
            vendor_name=data.get("vendor_name"),
            invoice_number=data.get("invoice_number"),
            current_invoice_id=invoice.id
        )

        if duplicate:
            issues.append(
                f"Duplicate invoice detected. Matches invoice ID #{duplicate.id}."
            )

        # Step 5: Save extracted fields
        try:
            invoice.vendor_name = data.get("vendor_name") or ""
            invoice.vendor_tax_id = data.get("vendor_tax_id") or ""
            invoice.invoice_number = data.get("invoice_number") or ""

            invoice.invoice_date = (
                date.fromisoformat(data["invoice_date"])
                if data.get("invoice_date") else None
            )

            invoice.due_date = (
                date.fromisoformat(data["due_date"])
                if data.get("due_date") else None
            )

            invoice.subtotal = (
                Decimal(str(data["subtotal"]))
                if data.get("subtotal") is not None else None
            )

            invoice.tax_amount = (
                Decimal(str(data["tax_amount"]))
                if data.get("tax_amount") is not None else None
            )

            invoice.total_amount = (
                Decimal(str(data["total_amount"]))
                if data.get("total_amount") is not None else None
            )

            invoice.currency = data.get("currency") or "INR"
            invoice.line_items = data.get("line_items") or []
            invoice.confidence_scores = (
                data.get("confidence_scores") or {}
            )
            invoice.ai_extraction_data = data
            invoice.validation_issues = issues
            invoice.extracted_text = result["text"]
            invoice.is_duplicate = duplicate is not None
            invoice.duplicate_of = duplicate
            invoice.extraction_method = result["method"]

            invoice.status = (
                "needs_review" if issues else "ready_for_review"
            )

            invoice.save()

        except (ValueError, TypeError, ArithmeticError) as exc:
            return Response(
                {
                    "error": (
                        "Could not save extracted invoice data: "
                        f"{str(exc)}"
                    )
                },
                status=status.HTTP_422_UNPROCESSABLE_ENTITY
            )

        # Step 6: Return AI extraction result
        return Response(
            {
                "message": "AI invoice extraction completed successfully.",
                "invoice_id": invoice.id,
                "extraction_method": result["method"],
                "pages_processed": result["pages"],
                "invoice_data": data,
                "validation_issues": issues,
                "is_duplicate": invoice.is_duplicate,
                "duplicate_of": invoice.duplicate_of_id,
                "status": invoice.status,
            },
            status=status.HTTP_200_OK
        )


class InvoiceReviewView(APIView):

    def post(self, request, pk):
        try:
            invoice = Invoice.objects.get(pk=pk)
        except Invoice.DoesNotExist:
            return Response(
                {"error": "Invoice not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        action = request.data.get("action")

        if action == "approve":

            if invoice.status != "ready_for_review":
                return Response(
                    {"error": "Only invoices ready for review can be approved."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if invoice.validation_issues:
                return Response(
                    {"error": "Cannot approve an invoice with validation issues."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            invoice.status = "approved"

        elif action == "reject":

            if invoice.status not in ["ready_for_review", "needs_review"]:
                return Response(
                    {"error": "This invoice cannot be rejected in its current status."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            invoice.status = "rejected"

        else:
            return Response(
                {"error": "Invalid action. Use approve or reject."},
                status=status.HTTP_400_BAD_REQUEST
            )

        invoice.reviewed_at = timezone.now()
        invoice.save()

        return Response({
            "message": f"Invoice {action}d successfully.",
            "invoice_id": invoice.id,
            "status": invoice.status,
            "reviewed_at": invoice.reviewed_at
        })
