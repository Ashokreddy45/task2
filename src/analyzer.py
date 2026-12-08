import csv
from pathlib import Path

def load_students(csv_path: str | Path) -> list[dict]:
    students = []
    with open(csv_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append({
                "name": row["name"].strip(),
                "marks": float(row["marks"]),
            })
    return students

def analyze_performance(students: list[dict], pass_mark: float = 50.0) -> dict:
    if not students:
        return {
            "total_students": 0,
            "average": 0.0,
            "highest": None,
            "passed": [],
            "failed": [],
        }

    total_marks = sum(s["marks"] for s in students)
    average = total_marks / len(students)
    highest = max(students, key=lambda s: s["marks"])
    passed = [s for s in students if s["marks"] >= pass_mark]
    failed = [s for s in students if s["marks"] < pass_mark]

    return {
        "total_students": len(students),
        "average": average,
        "highest": highest,
        "passed": passed,
        "failed": failed,
    }

def format_report(results: dict, pass_mark: float = 50.0) -> str:
    lines = [
        "=" * 45,
        "       STUDENT PERFORMANCE REPORT",
        "=" * 45,
        f"Total Students : {results['total_students']}",
        f"Average Marks  : {results['average']:.2f}",
    ]

    if results["highest"]:
        top = results["highest"]
        lines.append(f"Highest Scorer : {top['name']} ({top['marks']:.0f})")

    lines.append("-" * 45)
    lines.append(f"Passed Students: {len(results['passed'])} (Marks >= {pass_mark:.0f})")
    if results["passed"]:
        for s in results["passed"]:
            lines.append(f"  - {s['name']}: {s['marks']:.0f}")
    else:
        lines.append("  None")

    lines.append("-" * 45)
    lines.append(f"Failed Students: {len(results['failed'])} (Marks < {pass_mark:.0f})")
    if results["failed"]:
        for s in results["failed"]:
            lines.append(f"  - {s['name']}: {s['marks']:.0f}")
    else:
        lines.append("  None")

    lines.append("=" * 45)
    return "\n".join(lines)
