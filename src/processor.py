APPROVED_SOURCES = ["Phone", "Web", "Email"]

def validate_source(source_name):
    return source_name in APPROVED_SOURCES