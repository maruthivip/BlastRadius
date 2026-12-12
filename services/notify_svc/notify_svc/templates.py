from tidekit.money import format_minor


def render_invoice_email(payload: dict) -> str:
    amount = format_minor(int(payload["amount_minor"]), payload["currency"])
    return f"Your invoice {payload['invoice_id']} for {amount} is ready."
