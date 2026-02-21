import hashlib

def create_hash(data_string):
    # Crée l'empreinte numérique inviolable
    return hashlib.sha256(data_string.encode()).hexdigest()