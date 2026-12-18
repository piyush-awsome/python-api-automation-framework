# Python API Automation Framework

A learning/portfolio framework using Python, Requests, Pytest, YAML configuration, reusable HTTP methods, logging, HTML reports, GitHub and Jenkins.

## Requirements
- Python 3.10+
- Git
- Jenkins (for CI execution)

## Setup (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run tests
```powershell
python -m pytest -v
```

## Generate an HTML report
```powershell
python -m pytest -v --html=reports/api-test-report.html --self-contained-html
```

## Framework layout
- `config/`: environment configuration and settings loader
- `test_data/`: JSON test data
- `utils/`: reusable API client, authentication helper and logger
- `tests/`: Pytest fixtures and API test cases
- `reports/`: generated logs and reports
- `Jenkinsfile`: Windows-agent Jenkins pipeline example

## API under test
The practice suite targets the public Restful Booker demo API: https://restful-booker.herokuapp.com. It is an external demo service, so availability and data persistence are not guaranteed. Tests create their own booking records for update/delete scenarios.

## Notes
- Never commit real passwords, API keys, tokens or other secrets.
- The Jenkinsfile assumes a Windows Jenkins agent with Python 3.10 available as `py -3.10`, and the Jenkins HTML Publisher plugin installed.
- For a Linux Jenkins agent, replace the `bat` commands with equivalent `sh` commands.
