import random
import string

class Robot:
    used_names = set()

    def __init__(self):
        self.name = self.generate_unique_name()

    @classmethod
    def generate_unique_name(cls):
        while True:
            name = cls.create_random_name()
            if name not in cls.used_names:
                cls.used_names.add(name)
                return name

    @staticmethod
    def create_random_name():
        letters = ''.join(random.choices(string.ascii_uppercase, k=2))
        digits = ''.join(random.choices(string.digits, k=3))
        return f"{letters}{digits}"

    def reset(self):
        self.name = self.generate_unique_name()
