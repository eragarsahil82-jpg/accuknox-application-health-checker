# Application Health Checker

A Python-based tool to monitor web application availability and response time.

## Features
- Accepts an application URL as user input.
- Sends HTTP GET requests to check availability.
- Identifies healthy applications using HTTP 2xx status codes.
- Reports non-2xx responses as unhealthy.
- Measures response time in milliseconds.
- Handles request timeouts and connection failures.
- Logs results with timestamps.

## Technology Stack
- Python 3
- Requests library
- Logging module
- Time module

## Project Structure
```text
application-health-checker/
├── health_checker.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python health_checker.py
```
Enter the application URL when prompted.

## Configuration
- TIMEOUT: Maximum request wait time in seconds.
- LOG_FILE: File used to store health check results.

## Logging
Results are stored in health_check.log with timestamps.
INFO records successful checks; ERROR records failures.

## Testing
1. https://www.google.com — healthy response.
2. http://localhost:9999 — connection failure.
3. https://httpbin.org/delay/10 — timeout handling.

All three scenarios were tested.

## Author
DevOps Practical Assessment – Application Health Checker
