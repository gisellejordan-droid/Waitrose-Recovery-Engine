from src.processor import validate_source

def test_case_sources():
    assert validate_source("Phone") is True
    assert validate_source("Twitter") is False

