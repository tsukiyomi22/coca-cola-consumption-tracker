# Coca Cola Consumption Tracker
[![Python 3.9+](https://img.shields.io/pypi/v/coca-cola-consumption-tracker.svg)](https://pypi.org/project/coca-cola-consumption-tracker/)
[![GitHub License](https://img.shields.io/github/license/coca-cola-consumption-tracker)](https://github.com/yorsh/coca-cola-consumption-tracker)

## Description

A simple command-line application to track your daily Coca Cola consumption.

## Installation Instructions

To install the Coca Cola Consumption Tracker, run the following command:

```bash
pip install coca-cola-consumption-tracker
```

You can also clone this repository and install using pip from local source:

```bash
git clone https://github.com/yorsh/coca-cola-consumption-tracker.git
cd coca-cola-consumption-tracker
python setup.py install
```

## Usage Examples

### Creating a new user account

To create a new user account, run the following command:

```bash
coca_cola_consumption_tracker create_user
```

This will prompt you to enter your username and password.

### Logging consumption

To log a consumption entry, run the following command:

```bash
coca_cola_consumption_tracker log -t Coke -q 1 -d Today
```

Replace `-t`, `-q`, and `-d` with the corresponding values for each entry you want to track.

### Viewing summary statistics

To view daily/weekly/monthly consumption summaries, run the following command:

```bash
coca_cola_consumption_tracker summarize -d today
```

This will display a summary of your current day's consumption. You can also use `-w` and `-m` flags for weekly and monthly summaries respectively.

## Features

*   **User Authentication and Authorization**: Users can create new accounts, log in, and view their own consumption data.
*   **Log Entries with Timestamp, Quantity, and Type**: Users can track their daily Coca Cola consumption by logging entries with timestamp, quantity, and type (e.g., Coke, Diet Coke).
*   **Summary Statistics for Daily/Weekly/Monthly Consumption**: The application provides summary statistics for daily, weekly, and monthly consumption.

## License

This project is licensed under the MIT License. See [LICENSE](https://github.com/yorsh/coca-cola-consumption-tracker/blob/main/LICENSE) for more information.