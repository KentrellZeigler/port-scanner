# Port Scanner

A Python-based network security tool that scans a target host for open ports, identifies running services, and generates a timestamped report.

## What it does
- Accepts a target IP address as user input
- Scans ports 1–8084 for open connections
- Identifies the service name running on each open port
- Flags unexpected or unknown services
- Saves a timestamped report to a text file

## Why I built it
Port scanning is one of the first steps in any network security assessment. This tool replicates that workflow — mapping open ports and identifying what services are exposed on a host, which is critical for spotting misconfigured or unnecessary services that could be exploited.

## Tech stack
- Python 3
- Built-in libraries only: `socket`, `datetime`

## How to run it

1. Clone this repository

git clone https://github.com/KentrellZeigler/port-scanner.git
cd port-scanner

2. Run the scanner

python3 port_scanner.py

3. Enter a target IP address when prompted

Enter target IP address to scan: 127.0.0.1

4. View the output
   - Open ports and service names print to the terminal in real time
   - A full report is saved to `scan_report.txt`

## Sample output

--- Port Scan Report ---
Generated: 2026-05-01 04:11:30
Host scanned: 127.0.0.1
Ports scanned: 1-8084
[OPEN] Port 5000 (commplex-main)
[OPEN] Port 7000 (afs3-fileserver)
[OPEN] Port 8080 (http-alt)
Total open ports: 3
--- Scan Complete ---

## Author
Kentrell Zeigler  
[LinkedIn](https://www.linkedin.com/in/kentrell.zeigler) | [Portfolio](https://www.youtube.com/playlist?list=PLSJ9pQBYMJnCjqzSaE6GTfqEodK2FAhbi)