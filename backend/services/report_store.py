
import json
import uuid
from pathlib import Path

REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


def save_report(data: dict) -> str:
    report_id = str(uuid.uuid4())

    data["report_id"] = report_id

    path = REPORTS_DIR / f"{report_id}.json"

    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    return report_id


def get_report(report_id: str):
    path = REPORTS_DIR / f"{report_id}.json"

    if not path.exists():
        return None

    return json.loads(path.read_text(encoding="utf-8"))


def get_all_reports():
    reports = []

    for path in REPORTS_DIR.glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))

        reports.append({
            "report_id": data["report_id"],
            "topic": data["topic"],
            "research_rounds": data["research_rounds"]
        })

    return sorted(
        reports,
        key=lambda item: item["report_id"],
        reverse=True
    )
