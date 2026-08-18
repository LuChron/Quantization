import random
import string

class Robot:
    used_names = set()

    def __init__(self):
        self.reset()

    def generate_unique_name(self):
        while True:
            name = self.create_random_name()
            if name not in Robot.used_names:
                Robot.used_names.add(name)
                return name

    @staticmethod
    def create_random_name():
        letters = ''.join(random.choices(string.ascii_uppercase, k=2))
        digits = ''.join(random.choices(string.digits, k=3))
        return f"{letters}{digits}"

    def reset(self):
        Robot.used_names.discard(self.name)  # Remove the old name if it exists
        self.name = self.generate_unique_name()
