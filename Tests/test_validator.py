def test_phone_masking():
    from src.validator import apply_pii_mask 
    assert apply_pii_mask("07123456789") == "********789"
