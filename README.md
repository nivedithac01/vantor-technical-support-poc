# Vantor Technical Support Operations Monitor

CLI tool for technical and customer support teams handling EMEA customers at Vantor (Maxar).

## Features

- **Case Queue** - EMEA customer case queue with priority and SLA risk visibility
- **SaaS Incidents** - Platform incident tracker for SecureWatch, GBDX, and Maxar ARD
- **Order Status** - Order management and quality control dashboard
- **Escalations** - Escalation workflow tracking with reason and status
- **On-Call** - On-call rotation schedule with region coverage
- **Report** - Daily support summary with action items

## Usage

```bash
python app.py case-queue [--region EMEA|EU|MEA|AF]
python app.py saas-incidents
python app.py order-status
python app.py escalations
python app.py oncall
python app.py report
```

## Tests

```bash
pytest test_app.py -q
```

## Tech Stack

Python 3, argparse, CSV data backend
