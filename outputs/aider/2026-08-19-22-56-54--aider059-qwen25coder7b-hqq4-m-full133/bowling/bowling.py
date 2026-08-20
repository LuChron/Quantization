class BowlingGame:
    def __init__(self):
        self.rolls = []
        self.current_frame = 0

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")
        if self.current_frame > 9 and len(self.rolls) < 21:
            raise ValueError("Cannot roll after game is over")
        
        self.rolls.append(pins)
        if pins == 10:  # Strike
            self.current_frame += 2  # Count as two rolls in the current frame
        else:
            self.current_frame += 1

    def score(self):
        if self.current_frame < 10:
            raise ValueError("Cannot score before game is over")
        
        score = 0
        roll_index = 0
        
        for _ in range(10):
            if self.rolls[roll_index] == 10:  # Strike
                score += 10 + self.rolls[roll_index + 1] + self.rolls[roll_index + 2]
                roll_index += 2
            elif self.rolls[roll_index] + self.rolls[roll_index + 1] == 10:  # Spare
                score += 10 + self.rolls[roll_index + 2]
                roll_index += 2
            else:  # Open frame
                score += self.rolls[roll_index] + self.rolls[roll_index + 1]
                roll_index += 2
        
        return score
