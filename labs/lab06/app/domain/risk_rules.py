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
        if type(minimum_count) is not int or minimum_count < 1:
            raise DomainError("INVALID_CONFIG")

        if type(points) is not int or not 0 <= points <= 100:
            raise DomainError("INVALID_CONFIG")

        self.minimum_count = minimum_count
        self.points = points

    def evaluate(self, context):
        return self.points if context.recent_count >= self.minimum_count else 0

class CategoryRiskRule(FraudRule):
    code = "CATEGORY_RISK"

    def __init__(self, categories, points):
        if type(points) is not int or not 0 <= points <= 100:
            raise DomainError("INVALID_CONFIG")

        self.categories = tuple(categories)
        self.points = points

    def evaluate(self, context):
        return (
            self.points
            if context.merchant_category in self.categories
            else 0
        )
