import random
import string

class Cipher:
    def __init__(self, key=None):
        self.key = self._generate_random_key() if key is None else self._validate_key(key)

    def _generate_random_key(self):
        return ''.join(random.choices(string.ascii_lowercase, k=100))

    def _validate_key(self, key):
        if not key.islower():
            raise ValueError("Key must contain only lowercase letters")
        return key

    def _shift_char(self, char, shift):
        if 'a' <= char <= 'z':
            return chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        return char

    def encode(self, text):
        key_iter = iter(self.key)
        encoded_text = []
        for char in text:
            shift = ord(next(key_iter)) - ord('a')
            encoded_text.append(self._shift_char(char, shift))
        return ''.join(encoded_text)

    def decode(self, text):
        key_iter = iter(self.key)
        decoded_text = []
        for char in text:
            shift = ord(next(key_iter)) - ord('a')
            decoded_text.append(self._shift_char(char, -shift))
        return ''.join(decoded_text)
