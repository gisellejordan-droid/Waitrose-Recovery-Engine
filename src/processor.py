from src.constants import APPROVED_SOURCES, REQUIRED_TYPE

def validate_case(source_name, case_type):
    is_source_valid = source_name in APPROVED_SOURCES
    is_type_valid = case_type == REQUIRED_TYPE
    return is_source_valid and is_type_valid