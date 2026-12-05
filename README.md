# cybersecurity--portfolio
My cybersecurity learning and projects
# Python Security Log Analyzer

## Overview
The **Python Security Log Analyzer** is a beginner-friendly cybersecurity project built using Python. It analyzes sample authentication logs, identifies failed and successful login attempts, counts failed attempts by IP address, and flags IP addresses with repeated failed login attempts.

The project demonstrates basic security log analysis and helps beginners understand how suspicious login activity can be identified.

## Features
- Reads authentication logs from a text file.
- Counts failed login attempts.
- Counts successful login attempts.
- Groups failed login attempts by IP address.
- Flags IP addresses with three or more failed attempts.
- Generates a CSV report containing the analysis results.

## Technologies Used
- Python
- CSV module
- Collections module
- Git and GitHub

## Project Structure

```text
security-log-analyzer/
│
├── analyzer.py
├── sample.log
└── report.csv
```

## Requirements
- Python 3.x
- Windows, Linux, or macOS

No external Python libraries are required.

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Ganesh-abc/cybersecurity--portfolio.git
```

### 2. Open the project folder

```bash
cd cybersecurity--portfolio/security-log-analyzer
```

### 3. Run the Python script

On Windows:

```powershell
py analyzer.py
```

On Linux or macOS:

```bash
python3 analyzer.py
```

## Sample Output

```text
===== SECURITY LOG REPORT =====

Failed logins: 4
Successful logins: 2

Failed login attempts by IP:
192.168.1.10 : 3
WARNING: Repeated failed login attempts!
192.168.1.40 : 1

CSV report generated: report.csv
```

## Learning Outcomes
Through this project, I practiced:

- Python file handling.
- Reading and processing log data.
- Using dictionaries to count events.
- Identifying potentially suspicious login patterns.
- Exporting results to CSV.
- Using Git and GitHub for version control.

## Limitations
This is a basic educational project that analyzes sample authentication logs. It is not a production intrusion detection system and does not independently confirm malicious activity.

## Future Improvements
- Add support for different log formats.
- Include timestamps in the analysis.
- Generate more detailed security reports.
- Add visual charts for login activity.
- Detect unusual login patterns.

## Author
**Ganesh**

GitHub: https://github.com/Ganesh-abc