import random

def private_key(p):
    """Generate a private key a such that 1 < a < p."""
    return random.randint(2, p - 1)


def public_key(p, g, private):
    """Calculate the public key A = g^a mod p."""
    return pow(g, private, p)


def secret(p, public, private):
    """Calculate the shared secret s = public^private mod p."""
    return pow(public, private, p)
