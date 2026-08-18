import random
import string

class Cipher:
    def __init__(self, key=None):
        if key is None:
            self.key = ''.join(random.choices(string.ascii_lowercase, k=100))
        else:
            self.key = key.lower()

    def encode(self, text):
        encoded_text = []
        key_length = len(self.key)
        for i, char in enumerate(text):
            if char.isalpha():
                shift = ord(self.key[i % key_length]) - ord('a')
                if char.islower():
                    encoded_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
                else:
                    encoded_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                encoded_text.append(encoded_char)
            else:
                encoded_text.append(char)
        return ''.join(encoded_text)

    def decode(self, text):
        decoded_text = []
        key_length = len(self.key)
        for i, char in enumerate(text):
            if char.isalpha():
                shift = ord(self.key[i % key_length]) - ord('a')
                if char.islower():
                    decoded_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
                else:
                    decoded_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
                decoded_text.append(decoded_char)
            else:
                decoded_text.append(char)
        return ''.join(decoded_text)
