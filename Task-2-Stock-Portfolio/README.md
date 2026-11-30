# Stock Portfolio Performance Tracker

A Python-based investment portfolio tracking utility developed as part of the Datheon Python Programming Internship.

## Features

- Accepts multiple stock ticker symbols.
- Records purchase prices and share quantities.
- Fetches the latest available stock prices using Yahoo Finance.
- Calculates total invested capital.
- Calculates current portfolio market value.
- Computes individual stock profit/loss and percentage returns.
- Calculates overall portfolio performance.
- Automatically saves performance records to a CSV file.
- Includes input validation and error handling.

## Project Structure

Task-2-Stock-Portfolio/
├── portfolio.py
├── portfolio_summary.csv
└── README.md

## Requirements

- Python 3.x
- yfinance

## Installation

Install the required dependency:

pip install yfinance

## How to Run

Execute the following command:

python3 portfolio.py

Enter stock ticker symbols, purchase prices, and share quantities when prompted.

Enter DONE to generate the portfolio performance report.

## Output

The program generates:

portfolio_summary.csv

The CSV contains:
- Timestamp
- Stock ticker
- Purchase price
- Current price
- Quantity
- Invested amount
- Current market value
- Profit/Loss
- Percentage return

## Technologies Used

- Python
- CSV module
- yfinance
- pathlib
- datetime