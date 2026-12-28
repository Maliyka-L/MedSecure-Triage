import csv
import os
import re
from datetime import datetime, timezone

LOG_FIELDS = [
    "timestamp",
    "event",
    "case_id",
    "prediction",
    "confidence",
    "risk_category",
    "model_hash",
    "analyst_id",
]

CASE_ID_PATTERN = re.compile(r"^CASE-\d{4}$")


def log_prediction(log_path, case_id, prediction, confidence, risk_category, model_hash, analyst_id="analyst-01"):
    if not CASE_ID_PATTERN.match(case_id):
        raise ValueError("Case ID must look like CASE-0001. Patient names or details must never be logged.")

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "event": "prediction",
        "case_id": case_id,
        "prediction": prediction,
        "confidence": f"{confidence:.1f}",
        "risk_category": risk_category,
        "model_hash": model_hash[:12],
        "analyst_id": analyst_id,
    }

    os.makedirs(os.path.dirname(os.path.abspath(log_path)), exist_ok=True)
    is_new_file = not os.path.isfile(log_path)

    with open(log_path, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=LOG_FIELDS)
        if is_new_file:
            writer.writeheader()
        writer.writerow(entry)

    return entry
