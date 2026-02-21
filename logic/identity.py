import random
import string

def generate_cid():
    # Génère un code type CID-237-A1B2
    suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"CID-237-{suffix}"