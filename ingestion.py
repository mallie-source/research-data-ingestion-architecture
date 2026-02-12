import csv


def load_csv(filepath: str) -> list:
    """
    Ingestion Layer
    ----------------
    Responsible ONLY for reading structured input data.

    No cleaning.
    No validation.
    No transformation.

    Returns a list of raw records.
    """

    try:
        with open(filepath, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            records = list(reader)

        if not records:
            raise ValueError("Input file is empty.")

        return records

    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {filepath}")