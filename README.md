# Student Performance Analyzer

## Description
A Python command-line application that reads student records from a CSV file, calculates class statistics, identifies top performers and pass/fail status (passing threshold: 50 marks), and generates a formatted performance report.

## Features
- CSV student record parsing using Python's `csv` module
- Average marks calculation
- Top-scoring student identification
- Pass/fail classification (`pass_mark = 50`)
- Cleanly formatted terminal report output

## Project Structure
- `src/main.py` — Application entry point
- `src/analyzer.py` — Core student performance analysis logic
- `data/students.csv` — Sample student marks dataset
- `requirements.txt` — Dependency manifest (uses Python standard library only)

## Installation & Virtual Environment Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/Ashokreddy45/task2.git
   cd task2
   ```
2. Create and activate the virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: This project uses only Python standard-library modules (`csv` and `pathlib`), so `requirements.txt` requires no external packages.)*

## How to Run
```bash
python src/main.py
```
