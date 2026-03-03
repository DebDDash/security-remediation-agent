import json

def parse_sast_report(report_path: str) -> list:
    try:
        with open(report_path, "r") as f:
            report = json.load(f)
    except FileNotFoundError:
        print(f"No SAST report found at {report_path}")
        return []

    vulnerabilities = []
    results = report.get("results", [])
    for issue in results:
        vuln = {
            "severity": issue.get("issue_severity", "UNKNOWN"),
            "confidence": issue.get("issue_confidence", "UNKNOWN"),
            "description": issue.get("issue_text", ""),
            "file": issue.get("filename", ""),
            "line": issue.get("line_number", 0),
            "code": issue.get("code", ""),
            "test_id": issue.get("test_id", ""),
            "test_name": issue.get("test_name", ""),
        }
        vulnerabilities.append(vuln)

    print(f"Found {len(vulnerabilities)} vulnerabilities")
    return vulnerabilities


def prioritize_vulnerabilities(vulnerabilities: list) -> list:
    severity_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2, "UNKNOWN": 3}
    return sorted(
        vulnerabilities,
        key=lambda x: severity_order.get(x["severity"], 3)
    )