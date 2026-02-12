import csv
from ingestion import load_csv
from validation import validate_record
from normalization import normalize_record


INPUT_FILE = "data/raw_observations.csv"
OUTPUT_FILE = "output/cleaned_observations.csv"


def process_pipeline():
    print("Starting ingestion...")
    raw_records = load_csv(INPUT_FILE)

    validated_records = []
    rejected_records = []

    print("Validating records...")

    for record in raw_records:
        result = validate_record(record)

        if result["valid"]:
            validated_records.append(result["record"])
        else:
            rejected_records.append(result)

    print(f"Valid records: {len(validated_records)}")
    print(f"Rejected records: {len(rejected_records)}")

    print("Normalizing valid records...")

    normalized_records = [
        normalize_record(record)
        for record in validated_records
    ]

    if normalized_records:
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=normalized_records[0].keys())
            writer.writeheader()
            writer.writerows(normalized_records)

        print("Structured output written to output/cleaned_observations.csv")

    if rejected_records:
        with open("output/rejected_records.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=rejected_records[0]["record"].keys()
            )
            writer.writeheader()
            writer.writerows([r["record"] for r in rejected_records])

        print("Rejected records written to output/rejected_records.csv")


if __name__ == "__main__":
    process_pipeline()