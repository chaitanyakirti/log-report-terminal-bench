import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    assert REPORT_PATH.exists(), "Expected /app/report.json to be created"

    try:
        with REPORT_PATH.open(encoding="utf-8") as report_file:
            report = json.load(report_file)
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc

    assert isinstance(report, dict), "The report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}, (
        "The report must contain exactly total_requests, unique_ips, and top_path"
    )

    return report


def test_total_requests():
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    report = load_report()
    assert report["top_path"] == "/index.html"
