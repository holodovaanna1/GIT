from app.services.fraud_service import FraudService
from app.domain.risk_rules import (
    LargeAmountRule,
    HighRiskMerchantRule,
    VelocityRule
)

def build_service(rules=None):
    if rules is None:
        rules = [
            LargeAmountRule(),
            HighRiskMerchantRule(),
            VelocityRule()
        ]

    return FraudService(rules)
