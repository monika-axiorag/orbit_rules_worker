def get_nested_value(payload: dict, field: str):
    keys = field.split(".")
    value = payload

    for key in keys:
        if not isinstance(value, dict):
            return None
        value = value.get(key)

    return value


def rule_matches(rule, payload: dict) -> bool:
    actual_value = get_nested_value(payload, rule.field)
    expected_value = rule.value

    if rule.operator == "equals":
        return str(actual_value) == expected_value

    if rule.operator == "not_equals":
        return str(actual_value) != expected_value

    if rule.operator == "contains":
        return expected_value in str(actual_value)

    if rule.operator == "greater_than":
        return float(actual_value) > float(expected_value)

    if rule.operator == "less_than":
        return float(actual_value) < float(expected_value)

    return False