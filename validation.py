from datetime import datetime


def is_valid_count(value: str) -> bool:
    try:
        int(value)
        return True
    except ValueError:
        return False


def is_valid_date(value: str) -> bool:
    date_formats = ["%Y/%m/%d", "%d-%m-%Y", "%Y-%m-%d"]

    for fmt in date_formats:
        try:
            datetime.strptime(value, fmt)
            return True
        except ValueError:
            continue

    return False


def validate_record(record: dict) -> dict:
    """
    Returns validation results for a single record.
    Does NOT modify data.
    """

    errors = []

    if not record.get("researcher_name"):
        errors.append("Missing researcher_name")

    if not record.get("location"):
        errors.append("Missing location")

    if not is_valid_count(record.get("count", "")):
        errors.append("Invalid count")

    if not is_valid_date(record.get("date_observed", "")):
        errors.append("Invalid date format")

    return {
        "record": record,
        "valid": len(errors) == 0,
        "errors": errors
    }