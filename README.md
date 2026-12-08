# SYN-EKRASH-001: AI Customer Support Reply Assistant Validator

A lightweight, clean FastAPI project designed to validate a synthetic project brief for an **AI Customer Support Reply Assistant** against the live **Brief-to-Package Validation API**.

## 1. Project Information

- **Case ID:** `SYN-EKRASH-001`
- **Client:** NovaTech Demo Solutions
- **Project:** AI Customer Support Reply Assistant
- **Live Validation API:** `https://brief-validator-api.onrender.com/validate`

## 2. Technology Stack

- **Python 3.11+**
- **FastAPI** – Modern, high-performance web framework for building APIs
- **Uvicorn** – Lightning-fast ASGI server
- **Requests** – HTTP library for communicating with the live validation API
- **JSON** – Pure JSON serialization without external databases or LLM dependencies

## 3. Project Structure

```text
SYN-EKRASH-001-Customer-Support-Validator/
│
├── main.py                # FastAPI application & validation endpoints
├── SYN-EKRASH-001.json     # Synthetic project brief
├── expected_result.json   # Expected validation target metrics (PASS 100)
├── actual_result.json     # Real results populated from the live validation API
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## 4. Synthetic Brief Details (`SYN-EKRASH-001.json`)

The synthetic brief represents an AI Customer Support Reply Assistant for **NovaTech Demo Solutions**:
- **Description:** An advanced AI-powered assistant designed to assist customer support teams by generating clear, empathetic, and professional responses to inbound customer inquiries across multiple channels.
- **Objectives (6):**
  1. Generate helpful customer support replies.
  2. Maintain a professional communication tone.
  3. Reduce manual response time.
  4. Support common customer inquiries.
  5. Improve first-contact resolution rates.
  6. Provide support agents with context-aware response suggestions.
- **Requirements (6):**
  1. Accept customer questions.
  2. Generate relevant responses.
  3. Use simple and understandable language.
  4. Allow human review before sending replies.
  5. Classify inquiries by sentiment and category.
  6. Support template-based canned responses with dynamic personalization.
- **Constraints (4):**
  1. Synthetic demonstration data only.
  2. No automatic replies to real customers.
  3. Protect customer information.
  4. Ensure sub-3-second latency for response generation.
- **Deliverables (5):**
  1. Basic customer support assistant.
  2. Reply generation functionality.
  3. Simple demonstration interface.
  4. REST API documentation and testing collection.
  5. End-user agent review dashboard.
- **Timeline:** 6 weeks
- **Budget:** $8,500

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Returns project metadata, case ID, and service status |
| `GET` | `/health` | Application health check endpoint |
| `GET` | `/validate-case` | Loads brief, validates against live API, records actual results, and returns output |

### Endpoint Operations for `/validate-case`:
1. Reads `SYN-EKRASH-001.json`.
2. Reads the baseline expectations from `expected_result.json`.
3. Dispatches an HTTP `POST` request with JSON payload to `https://brief-validator-api.onrender.com/validate`.
4. Parses the live response and evaluates checks passed, score, errors, and warnings.
5. Updates `actual_result.json` with the real API results and status code.
6. Returns the full validation output.

## 6. Installation & Execution

### Prerequisites
- Python 3.11 or newer

### Setup
```bash
# Clone the repository
git clone https://github.com/Ekrashzahid123/SYN-EKRASH-001-Customer-Support-Validator.git
cd SYN-EKRASH-001-Customer-Support-Validator

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
# Start the FastAPI server using Uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
Or directly execute:
```bash
python main.py
```

Access interactive API docs at: `http://localhost:8000/docs`

### Executing Validation
You can trigger the validation via browser or curl:
```bash
curl http://localhost:8000/validate-case
```

## 7. Validation Results Comparison

| Field | Expected Result | Actual Live Result | Status |
|---|---:|---:|:---:|
| **Validation Status** | `PASS` | `PASS` | MATCH |
| **Score** | `100` | `100` | MATCH |
| **Checks Passed** | `8` | `8` | MATCH |
| **Total Checks** | `8` | `8` | MATCH |
| **Errors** | `0` | `0` | MATCH |
| **Warnings** | `0` | `0` | MATCH |

### Individual Checks Evaluated:
1. `required_fields_presence` – Passed (All required brief and package fields are present and non-empty).
2. `objectives_not_empty` – Passed (Brief has 6 objective(s); package has 6).
3. `requirements_not_empty` – Passed (Brief has 6 requirement(s); package has 6).
4. `deliverables_not_empty` – Passed (Brief has 5 deliverable(s); package has 5).
5. `requirements_coverage` – Passed (All original requirements are retained in the generated package).
6. `deliverables_coverage` – Passed (All original deliverables are retained in the generated package).
7. `project_details_consistency` – Passed (Project title, timeline, and budget match between brief and package).
8. `no_information_loss` – Passed (All objectives and constraints are completely preserved without loss).

### Generator Knowledge-Base Note
Consistent with the Brief-to-Package Validation API (`generated_package.assumptions` recorded in `actual_result.json`), every generated package includes three baseline execution `assumptions`:
- `"Client will provide timely access to necessary knowledge base source files and systems."`
- `"Project delivery is bound strictly to the defined timeline and specified constraints."`
- `"Scope additions outside listed deliverables require formal review and approval."`

This knowledge-base source-access note is added as a standard baseline assumption across all generated packages and remains consistent with the 8-point validation checks without affecting scoring (`PASS`, score `100`).
