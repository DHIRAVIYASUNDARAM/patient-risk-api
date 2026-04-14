def to_vector(patient: dict) -> list:
    """
    Converts a patient dictionary to a numeric vector list.
    Extracts: age, bp, chol (in that order).
    """
    return [
        float(patient["age"]),
        float(patient["bp"]),
        float(patient["chol"])
    ]
