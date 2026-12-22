# IT Help Desk Ticket Management System

A terminal-based Python project that models the fundamentals of IT support ticket intake and tracking. It demonstrates structured problem reporting, priority classification, object-oriented design and JSON persistence.

## Features

- Create tickets with a title, description, category and priority.
- Assign a numeric ticket ID and timestamp.
- Display all tickets, including status and technician fields.
- Search by title, description or category; delete tickets by ID.
- Retain ticket records in a local JSON file between runs.

A new ticket starts as **Open** and **Unassigned**. The current CLI does not yet support changing the status or assigning technicians.

## Getting started

**Requirements:** Python 3; no third-party packages are required.

```bash
git clone https://github.com/pranavv0014/it-helpdesk-ticket-system.git
cd it-helpdesk-ticket-system
python main.py
```

Choose **Create Ticket** and enter a synthetic issue such as a Wi-Fi connectivity problem. Select a priority, then view or search for the ticket. Records persist in `tickets.json` in the current working directory.

## Project structure

| File | Responsibility |
| --- | --- |
| `main.py` | CLI menu, input validation and priority selection |
| `ticket.py` | Ticket data model and JSON serialization |
| `ticket_manager.py` | Ticket creation, display, search and deletion |
| `storage.py` | JSON persistence and malformed-JSON warning |
| `tickets.json` | Example data / local storage |

## Skills demonstrated

Python, OOP, data validation, JSON, modular program design and basic ticket triage.

## Limitations and next steps

This is a local practice application, not an enterprise help-desk or SIEM. Planned improvements include ticket assignment, status transitions, audit history, automated tests and stronger persistence. Use synthetic data; do not enter customer details, passwords or confidential incident reports.

[More projects and cybersecurity learning](https://github.com/pranavv0014)
