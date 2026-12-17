# API Quality Engineering & Test Automation – Booking Management System

## Project Overview

This project demonstrates manual API testing and Python-based test automation using the publicly available Restful-Booker practice API.

The project focuses on validating booking-related API operations, authentication, response codes, request and response data, and error handling.

**Note:** Restful-Booker is an existing practice API. This project tests the API; it is not an application developed from scratch.

## Application Under Test

- API: https://restful-booker.herokuapp.com/
- API Documentation: https://restful-booker.herokuapp.com/apidoc/index.html

## Tools & Technologies

- Postman – Manual API testing and assertions
- Python 3.11 – API test automation
- Pytest – Test execution and reporting
- Requests – HTTP requests
- Excel – Test case documentation and traceability
- Git and GitHub – Version control and project hosting

## Testing Coverage

A total of 20 manual test cases were documented across the following areas:

- Booking creation
- Booking retrieval
- Booking updates (PUT and PATCH)
- Booking deletion
- Authentication and authorization
- Input validation and unexpected API behaviour

Six selected scenarios were automated using Python and Pytest.

## Automated Test Scenarios

| Test Scenario | HTTP Method |
|---|---|
| Create booking | POST |
| Retrieve booking | GET |
| Full booking update | PUT |
| Partial booking update | PATCH |
| Delete booking | DELETE |
| Update without authentication | PUT |

## Automation Execution Results

Latest recorded execution:

| Metric | Result |
|---|---:|
| Total tests | 6 |
| Passed | 6 |
| Failed | 0 |
| Execution time | 14.393 seconds |

Detailed reports are available in `test-results/`.

## Project Structure

```text
Booking_API_Quality_Engineering/
│
├── test-plan/
│
├── test-cases/
│   └── Booking_API_Test_Case_Register.xlsx
│
├── postman/
│   └── Booking_API_Quality_Engineering.postman_collection.json
│
├── automation/
│   ├── test_booking_api.py
│   └── requirements.txt
│
├── bug-reports/
│
├── test-results/
│   ├── pytest-results.xml
│   └── Execution_Summary.md
│
└── README.md
```

## Defect Reporting

Potential defects and unexpected API behaviour were documented separately.

- BUG-001: HTTP 500 responses for invalid booking creation requests.
- Other unexpected responses were recorded for investigation where the documented expected behaviour had not been confirmed.

## How to Run the Automation Tests

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Booking_API_Quality_Engineering
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r automation/requirements.txt
```

### 5. Execute tests

```bash
python -m pytest automation/test_booking_api.py -v -s
```

### 6. Generate an XML report

```bash
python -m pytest automation/test_booking_api.py -v --junitxml=test-results/pytest-results.xml
```

## Learning Outcomes

- Understanding REST API testing principles.
- Creating and executing positive and negative API test cases.
- Validating HTTP status codes and JSON response data.
- Working with authentication tokens.
- Performing full and partial API updates.
- Writing automated API tests using Python, Requests and Pytest.
- Generating test execution reports and maintaining traceability.

## Project Status

Manual API testing and initial Python automation completed. Further improvements may include additional automated negative scenarios and continuous integration using GitHub Actions.