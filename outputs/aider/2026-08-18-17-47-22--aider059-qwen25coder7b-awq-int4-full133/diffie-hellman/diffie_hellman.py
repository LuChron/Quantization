import random

def private_key(p):
    # Generate a random private key a such that 1 < a < p
    return random.randint(2, p - 1)


def public_key(p, g, private):
    # Calculate the public key A = g^a mod p
    return pow(g, private, p)


def secret(p, public, private):
    # Calculate the shared secret s = B^a mod p (for Alice)
    # or s = A^b mod p (for Bob)
    return pow(public, private, p)
