# Multi-Threaded Network Port Scanner

A fast, lightweight, multi-threaded network port scanner written in Python. This tool scans a target host across a specified range of ports using concurrent execution to speed up port status discovery and outputs structured scan results.

## Features
- **Multi-Threading:** Uses `concurrent.futures.ThreadPoolExecutor` for fast parallel scanning.
- **Socket Programming:** Directly tests TCP socket connections to detect open ports.
- **JSON Output:** Exports scan results cleanly to JSON format for easy inspection or logging.
- **Customizable:** Easily configure target IP/hostname, port ranges, and thread counts.

## Requirements
- Python 3.x

## How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/kakaralaprashanth07/multi-threaded-port-scanner.git](https://github.com/kakaralaprashanth07/multi-threaded-port-scanner.git)
   cd multi-threaded-port-scanner
   ```

2. Run the port scanner:
   ```bash
   python3 port_scanner.py
   ```

## Disclaimer
This tool is intended for educational and authorization-approved network testing purposes only.
