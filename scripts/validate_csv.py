import csv
import re
import sys
from pathlib import Path

EXPECTED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

ALLOWED_STAGES = {
    "processing", "shipped", "complete", "received"
}

ALLOWED_STATUSES = {
    "pending", "open", "closed"
}

ALLOWED_VERSIONS = {
    "Version 1", "Version 2", "Version 3",
    "Version 4", "Version 5"
}


def validate_csv(file_path):
    path = Path(file_path)

    if not path.exists():
        print(f"FAIL: File not found: {path}")
        return False

    errors = []

    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != EXPECTED_COLUMNS:
            print("FAIL: CSV headers do not match expected columns.")
            return False

        seen_ids = set()
        row_count = 0

        for row_number, row in enumerate(reader, start=2):
            row_count += 1

            if None in row or any(
                value is None or not value.strip()
                for value in row.values()
            ):
                errors.append(f"Row {row_number}: Missing or empty value.")
                continue

            run_id = row["run_id"].strip()
            stage = row["stage"].strip()
            status = row["status"].strip()
            duration = row["duration_seconds"].strip()
            version = row["version"].strip()

            if not re.fullmatch(r"RUN-\d{4}", run_id):
                errors.append(f"Row {row_number}: Invalid run_id.")

            if run_id in seen_ids:
                errors.append(f"Row {row_number}: Duplicate run_id.")

            seen_ids.add(run_id)

            if stage not in ALLOWED_STAGES:
                errors.append(f"Row {row_number}: Invalid stage.")

            if status not in ALLOWED_STATUSES:
                errors.append(f"Row {row_number}: Invalid status.")

            if not duration.isdigit() or int(duration) <= 0:
                errors.append(f"Row {row_number}: Invalid duration.")

            if version not in ALLOWED_VERSIONS:
                errors.append(f"Row {row_number}: Invalid version.")

        if row_count == 0:
            errors.append("CSV contains no data rows.")

    if errors:
        print("FAIL: CSV validation failed.")

        for error in errors:
            print(f"- {error}")

        return False

    print(f"PASS: CSV validation successful ({row_count} data rows).")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_csv.py <csv-file>")
        sys.exit(2)

    success = validate_csv(sys.argv[1])
    sys.exit(0 if success else 1)
