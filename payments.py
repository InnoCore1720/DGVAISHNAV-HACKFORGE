import uuid

def generate_rupay_upi_link(payee_upi, amount):
    txn_id = str(uuid.uuid4())
    upi_link = (
        f"upi://pay?"
        f"pa={payee_upi}&"
        f"pn=SocialTab&"
        f"am={amount}&"
        f"cu=INR&"
        f"tr={txn_id}"
    )
    return upi_link, txn_id
