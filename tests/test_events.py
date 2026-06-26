from app.rules_engine import rule_matches


class DummyRule:
    def __init__(self, field, operator, value):
        self.field = field
        self.operator = operator
        self.value = value


def test_greater_than_rule_matches():
    rule = DummyRule("amount", "greater_than", "1000")
    payload = {"amount": 1500}
    assert rule_matches(rule, payload) is True


def test_equals_rule_matches():
    rule = DummyRule("status", "equals", "paid")
    payload = {"status": "paid"}
    assert rule_matches(rule, payload) is True


def test_rule_does_not_match():
    rule = DummyRule("amount", "greater_than", "1000")
    payload = {"amount": 500}
    assert rule_matches(rule, payload) is False
