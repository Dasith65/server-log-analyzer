# Server Log Analyzer

A Python command-line tool that analyzes server log files, finds error and warning lines, counts them, and saves a summary report with a timestamp.

## Features

- Checks whether the log file exists before reading it
- Finds and prints every line containing error or warning (case-insensitive)
- Counts the total number of errors and warnings
- Appends the result to report.txt with the date and time, so past runs are kept as a history
- Handles file reading errors with try/except instead of crashing

## Usage

```bash
python3 log_analyzer.py <logfile>
