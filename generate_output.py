"""
This optional script creates the example output CSV without opening the Streamlit app.

Run:
python generate_output.py
"""

import csv
from pathlib import Path

from triage_logic import triage_request


input_path = Path("data/sample_requests.csv")
output_path = Path("output/triaged_requests_output.csv")

output_path.parent.mkdir(exist_ok=True)

with input_path.open("r", newline="", encoding="utf-8") as input_file:
    reader = csv.DictReader(input_file)
    triaged_rows = [triage_request(row) for row in reader]

fieldnames = [
    "request_id",
    "date_received",
    "requester_type",
    "message",
    "category",
    "urgency",
    "suggested_owner",
    "suggested_due_date",
    "next_step",
    "draft_response",
    "status"
]

with output_path.open("w", newline="", encoding="utf-8") as output_file:
    writer = csv.DictWriter(output_file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(triaged_rows)

print(f"Created {output_path}")
