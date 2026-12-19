# InvoiceGuard AI — Questions & Assumptions

## 1. Problem Understanding

InvoiceGuard AI is a prototype designed to help a city council process supplier invoices more efficiently.

The system extracts invoice information from uploaded PDF and image files, uses AI to identify important fields, validates extracted values, detects potential duplicate invoices, and supports human review before approval.

## 2. Key Questions Considered

1. What invoice formats should the system accept?
2. Which invoice fields are essential for verification?
3. How should the system handle unreadable or incomplete invoices?
4. How can incorrect AI extraction be identified?
5. How should duplicate invoices be detected?
6. Should invoices be automatically approved?
7. How should extraction errors and validation issues be communicated?

## 3. Assumptions

- The prototype accepts PDF, JPG, JPEG, and PNG invoice files.
- Maximum upload size is 10 MB.
- Invoice amounts are stored using decimal values to avoid ordinary floating-point arithmetic issues.
- INR is the default currency.
- Vendor name, invoice number, invoice date, subtotal, tax amount, and total amount are treated as important validation fields.
- Gemini AI is used to extract structured information from invoice text.
- PDF text extraction and Tesseract OCR are used to read invoice content.
- An invoice with missing or inconsistent information requires manual review.
- Duplicate detection compares normalized vendor names and invoice numbers.
- A potential duplicate must not be automatically approved.
- Human review is required before an invoice can be approved.
- AI confidence scores are treated as estimates and are not independently calibrated probabilities.

## 4. Design Decisions

- Django REST Framework provides the backend API.
- React with Vite provides the user interface.
- SQLite is used for local prototype data storage.
- PyMuPDF extracts text from PDFs.
- Tesseract OCR handles image-based invoice text extraction.
- Google Gemini generates structured invoice data.
- Validation rules check required fields, monetary values, and arithmetic consistency.
- Duplicate detection flags invoices with matching vendor names and invoice numbers.
- The approval workflow separates AI extraction from human decision-making.

## 5. Limitations

- AI extraction may produce incorrect or incomplete values.
- OCR accuracy depends on image quality and document readability.
- Duplicate detection currently relies on vendor name and invoice number.
- Different invoice formats may require additional extraction rules.
- The prototype does not provide complete accounting-system integration.
- Production deployment requires secure database configuration, authentication, file storage, and monitoring.

## 6. Future Improvements

- Add authentication and role-based permissions.
- Support additional invoice formats and currencies.
- Improve duplicate detection using fuzzy matching.
- Add audit logs for approval and rejection actions.
- Introduce configurable validation rules.
- Integrate with accounting and procurement systems.
- Add secure cloud file storage and production database support.