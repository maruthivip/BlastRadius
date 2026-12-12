from decimal import Decimal


class SeawayAdapter:
    """Ocean carrier: small discount on large consignments."""

    def rate_multiplier(self, amount: Decimal) -> Decimal:
        return Decimal("0.97") if amount > Decimal("5000") else Decimal("1.00")


ADAPTER = SeawayAdapter()
