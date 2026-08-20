import random

def private_key(p):
    # Generate a private key a greater than 1 and less than p
    return random.randint(2, p - 1)


def public_key(p, g, private):
    # Calculate the public key A = g^a mod p
    return pow(g, private, p)


def secret(p, public, private):
    # Calculate the shared secret s = B^a mod p (or A^b mod p)
    return pow(public, private, p)
