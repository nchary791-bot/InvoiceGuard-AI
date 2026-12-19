# InvoiceGuard AI — Intelligent Invoice Processing & Verification

An AI-powered invoice processing prototype that extracts invoice information, validates financial data, detects duplicate invoices, and supports human approval workflows.

## Project Overview

InvoiceGuard AI is designed to simplify invoice processing for organizations such as city councils.

Instead of manually reviewing every invoice from the beginning, users can upload PDF or image invoices and let the system extract important information using AI.

The application then checks the extracted data, identifies potential duplicates, and highlights invoices that require manual attention.

## Key Features

- **Invoice Upload:** Upload PDF, JPG, JPEG, and PNG invoices.
- **Text Extraction:** Extract text from PDFs using PyMuPDF.
- **OCR Support:** Read text from image-based invoices using Tesseract OCR.
- **AI-Powered Extraction:** Use Google Gemini to identify invoice information.
- **Data Validation:** Check required fields, monetary values, and total calculations.
- **Duplicate Detection:** Identify invoices with matching vendor names and invoice numbers.
- **Review Workflow:** Approve or reject invoices through the application.
- **Dashboard:** View invoice records and their processing statuses.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Backend | Python, Django |
| API | Django REST Framework |
| Database | SQLite |
| AI | Google Gemini |
| PDF Processing | PyMuPDF |
| OCR | Tesseract OCR |
| HTTP Client | Axios |

## Application Workflow

1. User uploads an invoice.
2. Backend extracts text from the document.
3. Extracted text is sent to Google Gemini.
4. Gemini returns structured invoice information.
5. Backend validates the extracted information.
6. Duplicate detection checks the vendor and invoice number.
7. Invoice is marked as ready for review or needing review.
8. Human reviewer approves or rejects the invoice.

## Extracted Invoice Fields

- Vendor name
- Vendor tax ID
- Invoice number
- Invoice date
- Due date
- Subtotal
- Tax amount
- Total amount
- Currency
- Line items
- Confidence scores

## Validation Rules

The backend checks:

- Required invoice fields.
- Non-negative monetary values.
- Whether subtotal plus tax matches the total.
- Whether confidence scores are within the accepted range.
- Whether the invoice appears to be a duplicate.

Invoices with validation issues are sent for manual review.

## Project Structure

```text
InvoiceGuard/
│
├── backend/
│   ├── config/
│   ├── invoices/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── invoice_reader.py
│   │   ├── ai_extractor.py
│   │   ├── invoice_validator.py
│   │   ├── duplicate_detector.py
│   │   └── urls.py
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── App.css
│   └── package.json
│
├── documentation/
│   ├── questions_and_assumptions.md
│   ├── verification_log.md
│   └── ai_usage.md
│
└── README.md
```

## Local Setup

### Prerequisites

- Python
- Node.js and npm
- Tesseract OCR
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/nchary791-bot/InvoiceGuard-AI.git
cd InvoiceGuard
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file inside the backend folder:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your actual API key to GitHub.

### 4. Run database migrations

```bash
python manage.py migrate
```

### 5. Start the Django server

```bash
python manage.py runserver
```

Backend API:

`http://127.0.0.1:8000/api/invoices/`

### 6. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the frontend at:

`http://localhost:5173/`

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/invoices/` | List invoices |
| POST | `/api/invoices/` | Upload invoice |
| GET | `/api/invoices/{id}/` | Retrieve invoice |
| POST | `/api/invoices/{id}/extract/` | Extract invoice information |
| POST | `/api/invoices/{id}/review/` | Approve or reject invoice |

For the review endpoint, send an action of `approve` or `reject`.

## Current Limitations

- AI extraction may produce incorrect or incomplete values.
- OCR quality depends on the uploaded document.
- Duplicate detection currently relies on vendor name and invoice number.
- Gemini API availability and usage limits can affect extraction.
- The prototype requires additional security, authentication, and production deployment work.

## Future Improvements

- User authentication and role-based access.
- Advanced duplicate detection.
- Audit logs and reviewer history.
- Improved support for different invoice layouts.
- Cloud database and secure document storage.
- Accounting system integration.
- More extensive automated testing.

## Documentation

Additional project documents are available in the `documentation/` folder:

- Questions and Assumptions
- Verification Log
- AI Usage Disclosure

## Project Status

Core functionality implemented and tested locally. Additional edge-case testing and deployment preparation are ongoing.

## Author

Ch. Narendra chary