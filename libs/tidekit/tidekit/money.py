"""Money helpers. Amounts travel between services as integer minor units."""

from decimal import ROUND_HALF_EVEN, Decimal

CURRENCY_EXPONENTS = {"USD": 2, "EUR": 2, "GBP": 2, "INR": 2, "JPY": 0}


def round_half_even(amount: Decimal) -> Decimal:
    """Round a major-unit amount to cents using banker's rounding."""
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


def to_minor_units(amount: Decimal, currency: str) -> int:
    """Convert a major-unit amount to integer minor units for the given currency."""
    exponent = CURRENCY_EXPONENTS[currency]
    scaled = amount * (Decimal(10) ** exponent)
    return int(scaled.to_integral_value(rounding=ROUND_HALF_EVEN))


def format_minor(amount_minor: int, currency: str) -> str:
    """Render minor units for humans, e.g. 123456 USD -> '1,234.56 USD'."""
    exponent = CURRENCY_EXPONENTS[currency]
    major = Decimal(amount_minor) / (Decimal(10) ** exponent)
    return f"{major:,.{exponent}f} {currency}"
