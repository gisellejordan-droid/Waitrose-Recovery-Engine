def validate_source(source_name):
    print(f"DEBUG: Checking {source_name}")
    return source_name in ["Phone", "Web", "Email"]