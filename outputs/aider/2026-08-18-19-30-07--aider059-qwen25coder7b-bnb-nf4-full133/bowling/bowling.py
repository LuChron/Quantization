class BowlingGame:
    def __init__(self):
        self.rolls = []
        self.current_frame = 1
        self.strike_count = 0

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")
        
        self.rolls.append(pins)
        
        if self.current_frame == 10:
            if len(self.rolls) == 10:
                self.current_frame += 1
            elif len(self.rolls) == 11 and self.rolls[-2] == 10:
                self.current_frame += 1
            elif len(self.rolls) == 12 and (self.rolls[-2] == 10 or self.rolls[-3] + self.rolls[-2] == 10):
                self.current_frame += 1
        else:
            if sum(self.rolls[-2:]) == 10:
                self.current_frame += 1
            elif len(self.rolls) % 2 == 0:
                self.current_frame += 1

    def score(self):
        if len(self.rolls) != 20 and self.current_frame != 10:
            raise ValueError("All rolls must be made before calculating the score")
        
        score = 0
        i = 0
        
        while i < len(self.rolls):
            if self.rolls[i] == 10:  # Strike
                if i + 2 < len(self.rolls):
                    score += 10 + self.rolls[i+1] + self.rolls[i+2]
                else:
                    score += 10
                i += 1
            elif self.rolls[i] + self.rolls[i+1] == 10:  # Spare
                if i + 2 < len(self.rolls):
                    score += 10 + self.rolls[i+2]
                else:
                    score += 10
                i += 2
            else:  # Open frame
                score += self.rolls[i] + self.rolls[i+1]
                i += 2
        
        return score
