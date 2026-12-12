from decimal import Decimal


class RailhaulAdapter:
    """Rail carrier: flat handling uplift."""

    def rate_multiplier(self, amount: Decimal) -> Decimal:
        return Decimal("1.04")


ADAPTER = RailhaulAdapter()
