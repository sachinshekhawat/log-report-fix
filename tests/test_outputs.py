import json
from pathlib import Path

def load_report():
    assert Path("/app/report.json").exists(), "report.json not found"
    with open("/app/report.json") as f:
        return json.load(f)

def test_report_exists_and_valid():
    """1. The output file must be located exactly at /app/report.json."""
    load_report()

def test_total_requests():
    """2. The JSON must contain a total_requests key with the integer value of the total number of log requests."""
    data = load_report()
    assert data.get("total_requests") == 6, "Expected exactly 6 total requests"

def test_unique_ips():
    """3. The JSON must contain a unique_ips key with the integer count of unique client IP addresses."""
    data = load_report()
    assert data.get("unique_ips") == 3, "Expected exactly 3 unique IPs"

def test_top_path():
    """4. The JSON must contain a top_path key with the string value of the most frequently requested path."""
    data = load_report()
    assert data.get("top_path") == "/index.html", "Expected top path to be /index.html"