# InvoiceGuard AI — AI Usage Disclosure

## AI Tools Used

Google Gemini was integrated into the application to extract structured information from invoice text.

ChatGPT was used as a development assistant during implementation.

## How AI Is Used in the Application

1. Invoice text is extracted using PDF processing or OCR.
2. The extracted text is sent to Google Gemini.
3. Gemini identifies invoice fields and returns structured data.
4. The backend validates the returned information.
5. Potential duplicate invoices are flagged.
6. A human reviewer makes the final approval or rejection decision.

## Development Assistance

ChatGPT assisted with:
- Understanding the project requirements.
- Designing the Django REST API.
- Troubleshooting implementation errors.
- Developing validation and duplicate detection logic.
- Frontend integration guidance.
- Preparing project documentation and testing scenarios.

## Human Oversight

AI-generated information is not treated as automatically correct. Validation checks and human review are important parts of the workflow.

The system does not automatically approve invoices based solely on AI extraction.