from src.validator import apply_pii_mask
from src.processor import filter_merchandise_claims

def run_recovery_engine():
    print("Waitrose MCClaim Engine: START")
    raw_data = [{"id": "001", "type": "Merchandise_Complaint", "phone": "07123456789", "amount": 150.00}]
    claims = filter_merchandise_claims(raw_data)
    for claim in claims:
        claim['phone'] = apply_pii_mask(claim['phone'])
        print(f"ID: {claim['id']} | Amount: £{claim['amount']} | Phone: {claim['phone']}")
        print("Engine Run Complete")

if  __name__ == "__main__":
    run_recovery_engine()