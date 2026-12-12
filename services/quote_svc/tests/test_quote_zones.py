from quote_svc.zones import resolve_zone


def test_sub_zone_rolls_up_through_transshipment_hub():
    assert resolve_zone("INNSA") == "Z4"


def test_unknown_port_is_remote():
    assert resolve_zone("XXXXX") == "Z9"
