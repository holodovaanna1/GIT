import pytest
from datetime import date, datetime, timezone
from decimal import Decimal
from app import api
from app.support.errors import DomainError


def code(expected, operation):
    with pytest.raises(DomainError) as caught:
        operation()
    assert caught.value.code == expected

from app.domain.fraud import FraudCheckContext
from app.support.types import money

def test_progression_risk_does_not_accumulate():
    service = api.create()
    safe = FraudCheckContext(money("10"), "RESTAURANT", 0)
    risky = FraudCheckContext(money("1001"), "GAMBLING", 0)
    first = service.check(safe)
    denial = service.check(risky)
    third = service.check(safe)
    assert first.score == third.score == 0
    assert first.decision == third.decision == "ALLOW"
    assert denial.score == 80 and denial.decision == "DECLINE"
    assert first.triggered_rules == third.triggered_rules == ()

from app.domain.risk_rules import FraudRule
from app.services.fraud_service import FraudService

def test_progression_dependency_error_then_success_does_not_accumulate():
    calls = []
    class Once(FraudRule):
        code = "CONTROL"
        def evaluate(self, context):
            calls.append(context)
            if len(calls) == 1: raise DomainError("TEMPORARY")
            return 11
    rules = [Once()]
    service = FraudService(rules)
    rules.clear()
    context = FraudCheckContext(money("1"), "RESTAURANT", 0)
    code("TEMPORARY", lambda: service.check(context))
    assert len(calls) == 1
    result = service.check(context)
    assert result.score == 11 and result.triggered_rules == ("CONTROL",) and len(calls) == 2

from app.domain.risk_rules import VelocityRule, HighRiskMerchantRule
from app.services.fraud_service import FraudService

@pytest.mark.parametrize("threshold,points", [(0,30), (True,30), (2,-1), (2,101), (2,True)])
def test_progression_velocity_configuration_is_validated(threshold, points):
    code("INVALID_CONFIG", lambda: VelocityRule(threshold, points))

def test_progression_velocity_combines_with_existing_risk():
    rule = VelocityRule(2, 20)
    assert rule.evaluate(FraudCheckContext(money("1"), "RESTAURANT", 1)) == 0
    assert rule.evaluate(FraudCheckContext(money("1"), "RESTAURANT", 2)) == 20
    result = FraudService([HighRiskMerchantRule(), rule]).check(FraudCheckContext(money("1"), "GAMBLING", 2))
    assert result.score == 60 and result.decision == "DECLINE"
    assert VelocityRule(2, 0).evaluate(FraudCheckContext(money("1"), "RESTAURANT", 2)) == 0
    assert VelocityRule().evaluate(FraudCheckContext(money("1"), "RESTAURANT", 2)) == 0

from app.domain.risk_rules import CategoryRiskRule
from app.domain.fraud import FraudCheckContext
from app.support.types import money

def test_progression_extra_lab06():
    rule = CategoryRiskRule(["GAMBLING"], 25)
    assert rule.evaluate(FraudCheckContext(money("10"), "GAMBLING", 0)) == 25
    assert rule.evaluate(FraudCheckContext(money("10"), "GROCERY", 0)) == 0
    code("INVALID_CONFIG", lambda: CategoryRiskRule(["GAMBLING"], True))
