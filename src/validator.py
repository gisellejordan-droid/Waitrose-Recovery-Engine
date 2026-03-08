def apply_pii_mask(phone, mask_char="*", visible_digits=3): 
    mask_length = len(phone) - visible_digits 
    return (mask_char * mask_length) + phone[-visible_digits:]
