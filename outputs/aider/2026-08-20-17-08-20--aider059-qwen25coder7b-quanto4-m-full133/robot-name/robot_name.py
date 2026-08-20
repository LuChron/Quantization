import random
import string

class Robot:
    used_names = set()

    @staticmethod
    def generate_unique_name():
        while True:
            name = Robot.generate_name()
            if name not in Robot.used_names:
                Robot.used_names.add(name)
                return name

    @staticmethod
    def generate_name():
        letters = ''.join(random.choices(string.ascii_uppercase, k=2))
        digits = ''.join(random.choices(string.digits, k=3))
        return f"{letters}{digits}"

    def __init__(self):
        self.name = Robot.generate_unique_name()

    def reset(self):
        Robot.used_names.remove(self.name)
        self.name = Robot.generate_unique_name()
