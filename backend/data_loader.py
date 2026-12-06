from pathlib import Path

# Find the LawGPT project folder automatically
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = PROJECT_ROOT / "dataset" / "sample_cases.txt"


def load_cases(file_path=DATASET_PATH):
    """Load case records from a text file."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    content = file_path.read_text(encoding="utf-8")

    cases = []

    # Each case is separated by a line containing ---
    records = content.split("\n---\n")

    for record in records:
        record = record.strip()

        if not record:
            continue

        case = {}

        for line in record.splitlines():
            if ":" not in line:
                continue

            key, value = line.split(":", 1)

            case[key.strip().lower()] = value.strip()

        if "case_id" in case and "judgment" in case:
            cases.append(case)

    return cases


if __name__ == "__main__":
    cases = load_cases()

    print("LawGPT Dataset Loader")
    print("-" * 30)
    print(f"Dataset loaded successfully!")
    print(f"Total cases: {len(cases)}")

    for case in cases:
        print(f"\n{case['case_id']}: {case['title']}")
        print(f"Year: {case.get('year', 'Unknown')}")
        print(f"Act: {case.get('act', 'Not provided')}")