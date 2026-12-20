# VirusTotal Hash Checker

A Python CLI tool that hashes a local file with SHA-256 and queries the VirusTotal API v3 for detection stats without uploading the file itself.

## Features
- Computes the SHA-256 hash locally in binary mode (`rb`)
- Loads the API key from the `VT_API_KEY` environment variable (no hardcoded secrets)
- Sends authentication via the `x-apikey` HTTP header
- Handles missing files (`FileNotFoundError`) and unknown hashes (`404`) cleanly
- Prints concise malicious vs. undetected engine counts

## Setup
1. Install `requests`:
```bash
py -m pip install requests
```
2. Set your free VirusTotal API key in PowerShell:
```bash
$env:VT_API_KEY = "YOUR_API_KEY"
``` 
## Usage
```bash 
py vt_scanner.py
```
## Example Output
Malicious: 0 | Undetected: 61
