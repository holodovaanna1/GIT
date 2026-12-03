from abc import ABC, abstractmethod
from app.support.types import money, decimal_value
from app.support.errors import DomainError


class FraudRule(ABC):
    code = ""

    @abstractmethod
    def evaluate(self, context):
        raise NotImplementedError


class LargeAmountRule(FraudRule):
    code = "LARGE_AMOUNT"

    def evaluate(self, context):
        return 40 if context.amount.amount > 1000 else 0


class HighRiskMerchantRule(FraudRule):
    code = "HIGH_RISK_MERCHANT"

    def evaluate(self, context):
        return 40 if context.merchant_category == "GAMBLING" else 0


class VelocityRule(FraudRule):
    code = "VELOCITY"

    def __init__(self, minimum_count=3, points=30):
        raise NotImplementedError("ЛР6: реализуйте VelocityRule.__init__ по TASK.md")

    def evaluate(self, context):
        raise NotImplementedError("ЛР6: реализуйте VelocityRule.evaluate по TASK.md")


class CategoryRiskRule(FraudRule):
    code = "CATEGORY_RISK"

    def __init__(self, categories, points):
        raise NotImplementedError("ЛР6: реализуйте CategoryRiskRule.__init__ по TASK.md")

    def evaluate(self, context):
        raise NotImplementedError("ЛР6: реализуйте CategoryRiskRule.evaluate по TASK.md")
