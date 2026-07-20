def validate_required_fields(data, fields):
    for field in fields:
        if field not in data:
            return False, f"{field} is required"
    return True, ""
