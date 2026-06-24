import json
from pathlib import Path


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    p = Path("/app/report.json")
    assert p.exists(), "/app/report.json not found"
    data = json.loads(p.read_text())
    assert isinstance(data, dict), "report.json is not a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-blank lines in the log."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6, f"expected 6, got {data['total_requests']}"


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct source IPs."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3, f"expected 3, got {data['unique_ips']}"


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data['top_path']}"
