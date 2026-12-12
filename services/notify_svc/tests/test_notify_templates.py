from notify_svc.templates import render_invoice_email


def test_invoice_email_formats_amount():
    body = render_invoice_email({"invoice_id": "inv_1", "amount_minor": 123456, "currency": "USD"})
    assert "1,234.56 USD" in body
