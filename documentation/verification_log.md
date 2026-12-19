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

| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-01 | Upload a valid PDF invoice | Invoice uploaded successfully | Invoice record created | PASS |
| TC-02 | Extract invoice fields using Gemini | Structured invoice data returned | Invoice fields extracted successfully | PASS |
| TC-03 | Validate invoice totals | Correct subtotal, tax, and total accepted | ₹10,000 + ₹1,800 = ₹11,800 | PASS |
| TC-04 | Upload the same invoice again | Duplicate invoice detected | Existing invoice ID #3 identified | PASS |
| TC-05 | Approve a valid invoice | Invoice status changes to approved | Status changed to approved | PASS |
| TC-06 | Attempt to approve an invoice with validation issues | Approval rejected | Approval restriction verified | PASS |
| TC-07 | Reject an invoice requiring review | Invoice status changes to rejected | Duplicate invoice successfully rejected | PASS |
| TC-08 | Upload an unsupported file | Upload rejected | unsupported.txt rejected with an error message | PASS |
| TC-09 | Upload an unreadable document | Extraction error returned | Not yet tested | NOT TESTED |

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
- Verified that an invoice containing validation issues cannot be approved.
- Result: Passed.

### TC-07 — Rejection Workflow
- Selected the duplicate invoice requiring review.
- Clicked Reject Invoice and confirmed the action.
- System successfully rejected the invoice.
- Result: Passed.

### TC-08 — Unsupported File Format
- Created a file named unsupported.txt.
- Attempted to upload it through the frontend.
- Application rejected the file and displayed an unsupported file type error.
- Result: Passed.

### TC-09 — Unreadable Document
- Not yet tested.
- Result: Not tested.

## Known Issues and Limitations

- AI services may temporarily return availability errors.
- OCR accuracy depends on document quality.
- Duplicate detection currently uses vendor name and invoice number.
- Additional edge-case testing is still required.
- Gemini confidence scores are estimates and are not calibrated probabilities.

## Verification Summary

The core invoice upload, AI extraction, validation, duplicate detection, approval, and rejection workflows have been verified using sample invoices.

Unsupported file format validation has also been tested successfully.

Unreadable document handling and additional edge cases remain