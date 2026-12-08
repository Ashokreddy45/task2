from pathlib import Path
from analyzer import analyze_performance, format_report, load_students


def main():
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "students.csv"
    students = load_students(csv_path)
    results = analyze_performance(students)
    report = format_report(results)
    print(report)


if __name__ == "__main__":
    main()
