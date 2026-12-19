# InvoiceGuard AI — Verification Log

## Testing Environment

- Frontend: React + Vite
- Backend: Django REST Framework
- Database: SQLite
- AI extraction: Google Gemini
- PDF extraction: PyMuPDF
- Image OCR: Tesseract OCR
- Operating system: Windows

## Test Cases

| Test ID | Scenario | Expected Result | Actual Result |
|---|---|---|---|
| TC-01 | Upload a valid PDF invoice | Invoice uploaded successfully | Passed |
| TC-02 | Extract invoice fields using Gemini | Structured invoice data returned | Passed |
| TC-03 | Validate invoice totals | Correct subtotal, tax, and total accepted | Passed |
| TC-04 | Upload the same invoice again | Duplicate invoice detected | Passed |
| TC-05 | Approve a valid invoice | Invoice status changes to approved | Passed |
| TC-06 | Attempt to approve an invoice with validation issues | Approval rejected | Passed |
| TC-07 | Reject an invoice requiring review | Invoice status changes to rejected | To be tested |
| TC-08 | Upload an unsupported file | Upload rejected | To be tested |
| TC-09 | Upload an unreadable document | Extraction error returned | To be tested |

## Verified Test Evidence

### TC-01 — PDF Upload
- Uploaded a sample invoice PDF.
- Invoice record was created.
- Result: Passed.

### TC-02 — AI Extraction
- Extracted vendor name: ABC Technologies.
- Invoice number: INV-2026-001.
- Invoice date: 15 December 2026.
- Subtotal: ₹10,000.
- Tax: ₹1,800.
- Total: ₹11,800.
- Result: Passed.

### TC-03 — Invoice Validation
- Checked subtotal plus tax against total.
- ₹10,000 + ₹1,800 = ₹11,800.
- No arithmetic validation issue was reported.
- Result: Passed.

### TC-04 — Duplicate Detection
- Uploaded the same invoice again.
- System identified the existing invoice as ID #3.
- New invoice was marked as needing review.
- Result: Passed.

### TC-05 — Approval Workflow
- Approved a valid invoice.
- Status changed to approved.
- Review timestamp was recorded.
- Result: Passed.

### TC-06 — Approval Restriction
- Attempted to approve an invoice containing validation issues.
- System prevented approval.
- Result: Passed.

## Known Issues and Limitations

- AI services may temporarily return availability errors.
- OCR accuracy depends on document quality.
- Duplicate detection currently uses vendor name and invoice number.
- Additional edge-case testing is still required.

## Verification Summary

The core invoice upload, AI extraction, validation, duplicate detection, and approval workflow have been verified using sample invoices. Additional negative and edge-case testing remains necessary before production use.