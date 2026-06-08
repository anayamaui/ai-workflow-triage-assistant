"""
AI Workflow Triage Assistant - triage logic

This file contains the simple rule-based logic that reads a request message
and assigns:
- category
- urgency
- suggested owner
- next step
- draft response

The point of this project is not to be a perfect AI system.
The point is to show how a repetitive workflow can be turned into a simple automation.
"""

from datetime import datetime, timedelta


def classify_category(message: str) -> str:
    """Return a category based on keywords in the request message."""
    text = message.lower()

    if any(word in text for word in ["login", "log in", "access", "portal", "link", "broken", "course materials"]):
        return "Technical Support"

    if any(word in text for word in ["employer", "partner", "company", "contact"]):
        return "Partner / Employer Update"

    if any(word in text for word in ["duplicate", "submitted twice", "remove"]):
        return "Duplicate Submission"

    if any(word in text for word in ["financial aid", "deadline", "documents"]):
        return "Deadline / Documents"

    if any(word in text for word in ["report", "status update", "weekly"]):
        return "Reporting Request"

    if any(word in text for word in ["record", "wrong email", "name is spelled", "correct"]):
        return "Record Correction"

    if any(word in text for word in ["billing", "charged", "payment"]):
        return "Billing"

    if any(word in text for word in ["onboarding", "checklist", "new hire"]):
        return "Onboarding"

    if any(word in text for word in ["form", "enrollment"]):
        return "Enrollment Support"

    return "General Request"


def classify_urgency(message: str) -> str:
    """Return urgency based on keywords in the request message."""
    text = message.lower()

    high_keywords = ["urgent", "today", "deadline", "cannot access", "can't access", "class starts"]
    medium_keywords = ["wrong", "duplicate", "charged", "broken", "update", "status update"]

    if any(word in text for word in high_keywords):
        return "High"

    if any(word in text for word in medium_keywords):
        return "Medium"

    return "Low"


def suggest_owner(category: str) -> str:
    """Return the suggested team or person based on category."""
    owner_map = {
        "Technical Support": "Support Team",
        "Partner / Employer Update": "Operations Team",
        "Duplicate Submission": "Records Team",
        "Deadline / Documents": "Student Services",
        "Reporting Request": "Operations / Reporting",
        "Record Correction": "Records Team",
        "Billing": "Billing Team",
        "Onboarding": "People / Training",
        "Enrollment Support": "Enrollment Team",
        "General Request": "General Support"
    }

    return owner_map.get(category, "General Support")


def suggest_next_step(category: str) -> str:
    """Return a practical next step based on category."""
    step_map = {
        "Technical Support": "Confirm the access issue, check account status, and escalate if needed.",
        "Partner / Employer Update": "Verify the updated partner information and update the tracker.",
        "Duplicate Submission": "Review the submissions and remove or mark the duplicate record.",
        "Deadline / Documents": "Confirm the correct deadline or document requirement and reply to requester.",
        "Reporting Request": "Pull the current open-request list and prepare a summary report.",
        "Record Correction": "Verify the correct information and update the student record.",
        "Billing": "Review billing history and send to Billing Team for resolution.",
        "Onboarding": "Resend the onboarding resource and confirm receipt.",
        "Enrollment Support": "Review enrollment requirements and direct requester to the correct form.",
        "General Request": "Review request details and route to the correct team."
    }

    return step_map.get(category, "Review request details and route to the correct team.")


def calculate_due_date(date_received: str, urgency: str) -> str:
    """
    Calculate a suggested due date.
    High = 1 business-ish day
    Medium = 2 days
    Low = 5 days

    This keeps the project simple and easy to understand.
    """
    received = datetime.strptime(date_received, "%Y-%m-%d").date()

    if urgency == "High":
        due = received + timedelta(days=1)
    elif urgency == "Medium":
        due = received + timedelta(days=2)
    else:
        due = received + timedelta(days=5)

    return due.isoformat()


def draft_response(category: str, urgency: str) -> str:
    """Return a simple draft response for the requester."""
    if category == "Technical Support":
        return "Thanks for reaching out. I’m sorry you’re having trouble accessing the system. We’ll review the issue and follow up with next steps."

    if category == "Partner / Employer Update":
        return "Thanks for the update. We’ll review the partner information and update the tracker as needed."

    if category == "Duplicate Submission":
        return "Thanks for letting us know. We’ll review the duplicate submission and update the record if appropriate."

    if category == "Deadline / Documents":
        return "Thanks for your message. We’ll confirm the correct deadline or document requirement and follow up with you."

    if category == "Reporting Request":
        return "Thanks for the request. We’ll prepare the requested status update and share the summary when complete."

    if category == "Record Correction":
        return "Thanks for flagging this. We’ll verify the correct information and update the record if needed."

    if category == "Billing":
        return "Thanks for your message. We’ll review the billing concern and route it to the appropriate team."

    if category == "Onboarding":
        return "Thanks for reaching out. We’ll resend the onboarding checklist and confirm that you received it."

    if category == "Enrollment Support":
        return "Thanks for your message. We’ll review your enrollment question and point you to the correct form or next step."

    return "Thanks for reaching out. We’ll review your request and follow up with the appropriate next step."


def triage_request(row: dict) -> dict:
    """
    Take one row from the CSV and return a new row with triage columns added.
    """
    message = row["message"]
    category = classify_category(message)
    urgency = classify_urgency(message)
    owner = suggest_owner(category)
    next_step = suggest_next_step(category)
    due_date = calculate_due_date(row["date_received"], urgency)
    response = draft_response(category, urgency)

    return {
        "request_id": row["request_id"],
        "date_received": row["date_received"],
        "requester_type": row["requester_type"],
        "message": row["message"],
        "category": category,
        "urgency": urgency,
        "suggested_owner": owner,
        "suggested_due_date": due_date,
        "next_step": next_step,
        "draft_response": response,
        "status": "Needs Review"
    }
