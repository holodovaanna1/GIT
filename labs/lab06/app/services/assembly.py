from app.services.fraud_service import FraudService
from app.domain.risk_rules import LargeAmountRule, HighRiskMerchantRule

def build_service(rules=None):
    return FraudService([LargeAmountRule(), HighRiskMerchantRule()] if rules is None else rules)
