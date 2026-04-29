# IT Incident Auto-Triage & Tracker

## Project Overview
This project is a Python-based command-line application that automates IT incident triaging and tracking.

It reads incident data from a JSON file, classifies each incident based on type and severity using regex logic, creates mock tickets across ServiceNow, Jira, and Azure Boards, and generates a final HTML report.

---

## Objective
To simulate how real IT operations teams:
- Analyze incidents
- Classify them 
- Create tickets in multiple platforms
- Track and report them efficiently

---

## Technologies Used
- Python 3
- JSON
- Regex
- OOP (Classes & Inheritance)
- File Handling
- Decorators (Logging & Retry)
- Functional Programming (map, filter, reduce)

---

## Project Structure

incident_tracker/
│
├── main.py
├── config.py
│
├── models/
│   ├── incident.py
│   └── report.py
│
├── services/
│   ├── servicenow.py
│   ├── jira.py
│   └── azure_boards.py
│
├── utils/
│   ├── classifier.py
│   ├── decorators.py
│   └── helpers.py
│
├── data/
│   └── incidents.json
│
├── output/
│   └── report.html
│
└── README.md

---

## How It Works

1. Reads incident data from `incidents.json`
2. Classifies incident type:
   - Network
   - Application
   - Security
3. Detects severity:
   - Critical
   - High
   - Medium
   - Low
4. Creates mock tickets:
   - ServiceNow
   - Jira
   - Azure Boards
5. Stores ticket IDs
6. Generates HTML report

---

## How to Run

Open terminal in project folder and run:

python main.py

---

## Output

After execution:

- Console shows mock API payloads
- HTML report generated at:

output/report.html

Open this file in browser to view the report.