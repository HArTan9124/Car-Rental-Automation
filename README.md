# Car Rental Automation

This project is a Python-based automation script for booking a car from a car rental website. It uses Selenium to automate the browser interaction and `pytest` for testing the booking flow.

## Features

- Automates the entire car booking process, from selecting a car to confirming the booking.
- Navigates to the car catalog and selects a car.
- Fills in the booking form with specified pickup and return dates.
- Confirms the booking and downloads the receipt.
- The test is designed to be resilient, with features like safe-clicking and robust date setting.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd Car-Rental-Automation
    ```

2.  **Create a virtual environment:**
    ```bash
    python3 -m venv forPython
    source forPython/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

The script uses a `.env` file for configuration. Create a `.env` file in the root of the project and add the following variables:

```
BASE_URL=http://localhost:3000
```

Replace `http://localhost:3000` with the URL of the car rental website you want to automate.

## Usage

To run the booking automation script, you can run the `pytest` command, which will execute the test case in `tests/test_booking_flow.py`.

## Running Tests

To run the tests, execute the following command in the root of the project:

```bash
pytest -s tests/test_booking_flow.py -v   
```

This will launch a browser and run through the entire booking flow, from selecting a car to downloading the receipt. The test results will be displayed in the terminal.
