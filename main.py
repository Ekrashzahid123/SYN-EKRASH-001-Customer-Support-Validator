import json
from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI, HTTPException, status
import requests

# Base directory for locating JSON files
BASE_DIR = Path(__file__).resolve().parent

BRIEF_FILE = BASE_DIR / "SYN-EKRASH-001.json"
EXPECTED_RESULT_FILE = BASE_DIR / "expected_result.json"
ACTUAL_RESULT_FILE = BASE_DIR / "actual_result.json"

VALIDATION_API_URL = "https://brief-validator-api.onrender.com/validate"
CASE_ID = "SYN-EKRASH-001"

app = FastAPI(
    title="SYN-EKRASH-001 Customer Support Validator",
    description="Validation service for AI Customer Support Reply Assistant project brief against live Brief-to-Package API.",
    version="1.0.0"
)


def load_json_file(file_path: Path) -> Dict[str, Any]:
    """Helper to read and parse a JSON file."""
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path.name}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json_file(file_path: Path, data: Dict[str, Any]) -> None:
    """Helper to write data to a JSON file."""
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


@app.get("/")
def get_root() -> Dict[str, str]:
    """Return basic project information and case ID."""
    return {
        "project": "AI Customer Support Reply Assistant",
        "case_id": CASE_ID,
        "client": "NovaTech Demo Solutions",
        "description": "Validation service for SYN-EKRASH-001 brief against live Brief-to-Package Validation API",
        "status": "online"
    }


@app.get("/health")
def get_health() -> Dict[str, str]:
    """Return application health status."""
    return {
        "status": "healthy"
    }


@app.get("/validate-case")
def validate_case() -> Dict[str, Any]:
    """
    Validate the project brief against the live validation API:
    1. Load SYN-EKRASH-001.json.
    2. Read expected result from expected_result.json.
    3. Send brief to live validation API (POST).
    4. Receive actual API response.
    5. Save actual result in actual_result.json.
    6. Return validation response and summary.
    """
    # 1. Load the synthetic brief
    try:
        brief_data = load_json_file(BRIEF_FILE)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to load project brief ({BRIEF_FILE.name}): {str(e)}"
        )

    # 2. Read expected result
    try:
        expected_data = load_json_file(EXPECTED_RESULT_FILE)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to load expected results ({EXPECTED_RESULT_FILE.name}): {str(e)}"
        )

    # 3 & 4. Send brief to live validation API via POST
    try:
        response = requests.post(
            VALIDATION_API_URL,
            json=brief_data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="Timeout connecting to live validation API."
        )
    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Failed to connect to live validation API."
        )
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Request to validation API failed: {str(e)}"
        )

    # 5. Receive actual API response
    http_status_code = response.status_code
    try:
        validation_response = response.json()
    except Exception:
        validation_response = {"raw_text": response.text}

    if http_status_code != 200:
        actual_record = {
            "case_id": CASE_ID,
            "actual_result": {
                "http_status_code": http_status_code,
                "validation_status": "ERROR",
                "score": 0,
                "checks_passed": 0,
                "total_checks": 0,
                "errors": [f"HTTP {http_status_code}: {response.text}"],
                "warnings": 0,
                "validation_response": validation_response
            }
        }
        save_json_file(ACTUAL_RESULT_FILE, actual_record)
        raise HTTPException(
            status_code=http_status_code,
            detail=f"Live validation API returned status code {http_status_code}: {response.text}"
        )

    # Parse validation details
    validation_status = validation_response.get("validation_status", "UNKNOWN")
    score = validation_response.get("score", 0)
    validation_report = validation_response.get("validation_report", {})

    checks = validation_report.get("checks", [])
    total_checks = len(checks)
    checks_passed = sum(1 for c in checks if c.get("passed") is True)
    errors = len(validation_report.get("errors", []))
    warnings = len(validation_report.get("warnings", []))

    # 6. Save actual result in actual_result.json
    actual_record = {
      "case_id": CASE_ID,
      "actual_result": {
        "http_status_code": http_status_code,
        "validation_status": validation_status,
        "score": score,
        "checks_passed": checks_passed,
        "total_checks": total_checks,
        "errors": errors,
        "warnings": warnings,
        "validation_response": validation_response
      }
    }
    save_json_file(ACTUAL_RESULT_FILE, actual_record)

    # 7. Return validation response
    return {
        "case_id": CASE_ID,
        "status": validation_status,
        "score": score,
        "checks_passed": checks_passed,
        "total_checks": total_checks,
        "errors": errors,
        "warnings": warnings,
        "expected": expected_data.get("expected_result"),
        "validation_response": validation_response
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
