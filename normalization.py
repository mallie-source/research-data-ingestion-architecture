from datetime import datetime


def normalize_text(value: str) -> str:
    return value.strip().title()


def normalize_count(value: str) -> int:
    # By this stage we assume validation passed
    return int(value)


def normalize_date(value: str) -> str:
    formats = ["%Y/%m/%d", "%d-%m-%Y", "%Y-%m-%d"]

    for fmt in formats:
        try:
            parsed = datetime.strptime(value, fmt)
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            continue

    raise ValueError(f"Unrecognized date format: {value}")


def normalize_record(record: dict) -> dict:
    """
    Returns a cleaned and normalized version of a validated record.
    """

    return {
        "researcher_name": normalize_text(record["researcher_name"]),
        "location": normalize_text(record["location"]),
        "species": normalize_text(record["species"]),
        "count": normalize_count(record["count"]),
        "date_observed": normalize_date(record["date_observed"])
    }