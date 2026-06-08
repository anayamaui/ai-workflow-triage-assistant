# AI Workflow Triage Assistant

## Overview

This project demonstrates how AI-assisted development can be used to automate a repetitive administrative workflow.

## Portfolio Summary

This project shows how I use AI-assisted development to solve practical workflow problems. Instead of building a random coding exercise, I focused on a realistic business process: reviewing incoming requests, identifying urgency, routing work to the right team, and creating a cleaner tracker for follow-up.

The goal of this project is to demonstrate workflow thinking, process improvement, documentation, and the ability to use AI tools to build useful automations.


The tool takes a CSV file of incoming requests and organizes each request by:

- Category
- Urgency
- Suggested owner/team
- Suggested due date
- Next step
- Draft response
- Status

This project is designed for a job-search portfolio. It shows workflow analysis, practical automation, documentation, and quality review.

## Why I Built This

Many teams receive repetitive requests through email, forms, spreadsheets, or support queues. Manually reviewing each request can take time and lead to inconsistent routing.

I built this project to show how a simple automation can help turn messy incoming requests into a cleaner tracker that is easier to review and act on.
## Demo Screenshots


### Before: Incoming Requests

The project starts with a simple CSV of fictional incoming requests.

![Before: Incoming Requests](screenshots/before-sample-requests.png)

### After: Automated Triage Output

The automation adds category, urgency, suggested owner, due date, next step, draft response, and review status.

![After: Automated Triage Output](screenshots/after-triaged-output.png)

### Summary Chart

The project also creates a quick category summary that could support reporting or team review.

![Category Summary Chart](screenshots/category-summary-chart.png)
## Example Use Case

A team receives messages like:

> "I cannot log into the portal and I have an assignment deadline today."

The tool turns that into a structured tracker row:

- Category: Technical Support
- Urgency: High
- Suggested Owner: Support Team
- Next Step: Confirm access issue and escalate if needed
- Draft Response: A ready-to-review message for the requester

## Tools Used

- Python
- Streamlit
- Pandas
- CSV files
- GitHub
- ChatGPT for planning, troubleshooting, and documentation support

## Project Files

```text
ai-workflow-triage-assistant/
├── app.py
├── triage_logic.py
├── generate_output.py
├── requirements.txt
├── README.md
├── prompt_log.md
├── process_map.md
├── data/
│   └── sample_requests.csv
├── output/
│   └── triaged_requests_output.csv
└── screenshots/
    └── add_screenshots_here.txt
```

## How to Run the Project

### Option 1: Run the Streamlit app

Install the project requirements:

```bash
pip install -r requirements.txt
```

Start the app:

```bash
streamlit run app.py
```

Then upload:

```text
data/sample_requests.csv
```

### Option 2: Generate the output CSV without the app

```bash
python generate_output.py
```

The output will appear here:

```text
output/triaged_requests_output.csv
```

## Sample Input

```csv
request_id,date_received,message,requester_type
REQ-001,2026-01-05,"I cannot log into the portal and I have an assignment deadline today.",Student
```

## Sample Output

```csv
request_id,category,urgency,suggested_owner,next_step
REQ-001,Technical Support,High,Support Team,"Confirm the access issue, check account status, and escalate if needed."
```

## What This Project Demonstrates

- Identifying a repetitive workflow
- Breaking the workflow into smaller decision rules
- Creating a simple automation
- Reviewing outputs for accuracy
- Documenting the process clearly
- Using AI-assisted development in a practical way

## Privacy Note

All data in this project is fictional and created for portfolio purposes. No real student, customer, employer, or company records are included.

## Future Improvements

Possible next versions:

- Add more categories
- Add a manual review screen
- Add an Excel export option
- Add charts for weekly reporting
- Connect to a form submission workflow
- Add AI-generated responses using an API
