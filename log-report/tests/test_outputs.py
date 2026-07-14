import json
from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_is_valid_json():
    """The report file contains valid JSON."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json root must be an object"


def test_total_requests():
    """total_requests equals the number of log lines (6)."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"expected 6, got {data.get('total_requests')}"


def test_unique_ips():
    """unique_ips equals the number of distinct client IPs (3)."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"expected 3, got {data.get('unique_ips')}"


def test_top_path():
    """top_path is the most frequently requested path (/index.html)."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"expected /index.html, got {data.get('top_path')}"
