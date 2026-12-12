from reporting.catalog import all_reports


def test_every_report_renders_usd():
    rows = [{"lane_id": "CNSHA-NLRTM", "amount_minor": 250000, "status": "ISSUED"}]
    rendered = {name: render(rows) for name, render in all_reports().items()}
    assert len(rendered) == 56
    assert rendered["weekly_revenue_cnsha_nlrtm"].endswith("2,500.00 USD")
