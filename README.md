# Datheon Python Programming Internship

**Python Programming Internship – Project Submissions**

This repository contains my projects completed as part of the Datheon Python Programming Internship.

## Task 1: Hangman Word Guessing Game

### Description
An interactive, console-based Hangman game developed using Python. The player guesses a randomly selected English word one letter at a time with a maximum of six incorrect attempts.

### Features
- Random English word selection.
- Six incorrect attempts.
- ASCII Hangman drawing.
- Tracks previously guessed letters.
- Prevents duplicate guesses.
- Validates user input.
- Victory and defeat messages.

### Files
- `hangman.py` – Main Python program.
- `words.txt` – English word dataset.

### How to Run
```bash
python hangman.py
```

## Task 2: Stock Portfolio Performance Tracker

### Description
A Python-based investment portfolio tracking utility that allows users to enter stock ticker symbols, purchase prices, and share quantities. It calculates investment value, current market value, and individual and overall profit or loss.

### Features
- Accepts multiple stock ticker symbols.
- Stores stock positions using Python dictionaries.
- Retrieves the latest available daily closing prices using Yahoo Finance through yfinance.
- Calculates total invested capital.
- Calculates current portfolio value.
- Calculates individual stock profit/loss and percentage.
- Calculates overall portfolio performance.
- Handles invalid numerical inputs.
- Exports portfolio results to a CSV file.

### Files
- `portfolio.py` – Main portfolio tracking program.
- `portfolio_summary.csv` – Generated portfolio report.

### Installation
Install the required package:
```bash
python -m pip install yfinance
```

### How to Run
```bash
python portfolio.py
```

Enter the stock ticker, purchase price, and number of shares when prompted.

The program generates `portfolio_summary.csv` automatically.

## Technologies Used
- Python 3
- Random module
- Dictionary data structures
- yfinance
- CSV module
- File handling

## Internship
**Organization:** Datheon  
**Program:** Python Programming Internship

