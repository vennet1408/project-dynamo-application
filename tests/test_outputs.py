import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground-truth values for the shipped /app/access.log:
#   6 request lines; IPs {192.168.0.1, 192.168.0.2, 10.0.0.5};
#   /index.html x3, /about.html x2, /api/login x1  ->  top = /index.html
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load():
    assert REPORT.exists(), "no /app/report.json found"
    assert REPORT.stat().st_size > 0, "report.json is empty"
    return json.loads(REPORT.read_text())


def test_report_is_json_object():
    """The report is valid JSON and a top-level object."""
    assert isinstance(_load(), dict), "report.json must be a JSON object"


def test_total_requests():
    """total_requests matches the number of request lines."""
    assert _load().get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """unique_ips matches the number of distinct client IPs."""
    assert _load().get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path():
    """top_path is the most-requested path."""
    assert _load().get("top_path") == EXPECTED_TOP_PATH
