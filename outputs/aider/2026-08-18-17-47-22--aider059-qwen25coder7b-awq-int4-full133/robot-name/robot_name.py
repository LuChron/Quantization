import random
import string

class Robot:
    used_names = set()

    def __init__(self):
        self.name = self.generate_unique_name()

    def generate_unique_name(self):
        while True:
            name = self.create_random_name()
            if name not in Robot.used_names:
                Robot.used_names.add(name)
                return name

    def create_random_name(self):
        letters = ''.join(random.choices(string.ascii_uppercase, k=2))
        digits = ''.join(random.choices(string.digits, k=3))
        return letters + digits

    def reset(self):
        Robot.used_names.discard(self.name)  # Remove the old name from the set
        self.name = self.generate_unique_name()  # Generate a new unique name
