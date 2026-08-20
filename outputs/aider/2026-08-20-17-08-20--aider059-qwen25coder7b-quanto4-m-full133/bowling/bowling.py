class BowlingGame:
    def __init__(self):
        self.rolls = []
        self.current_frame = 1
        self.frame_index = 0

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins rolled")
        
        self.rolls.append(pins)
        
        if self.current_frame == 10:
            if len(self.rolls) == 21:
                if self.is_strike(18) or self.is_spare(17):
                    if len(self.rolls) == 21:
                        raise ValueError("Too many rolls for 10th frame")
                    elif len(self.rolls) == 22:
                        if self.rolls[20] + self.rolls[21] > 10:
                            raise ValueError("Invalid fill ball")
                    else:
                        raise ValueError("Invalid number of rolls for 10th frame")
                elif len(self.rolls) != 20:
                    raise ValueError("Invalid number of rolls for 10th frame")
            elif len(self.rolls) == 20:
                if self.is_strike(18) or self.is_spare(17):
                    raise ValueError("Invalid fill ball")
        else:
            if self.current_frame == 9 and (self.is_strike(16) or self.is_spare(15)):
                if len(self.rolls) != 20:
                    raise ValueError("Invalid number of rolls for 9th frame")
            elif self.current_frame == 9 and len(self.rolls) != 19:
                raise ValueError("Invalid number of rolls for 9th frame")
            
            if self.current_frame == 8 and (self.is_strike(14) or self.is_spare(13)):
                if len(self.rolls) != 19:
                    raise ValueError("Invalid number of rolls for 8th frame")
            elif self.current_frame == 8 and len(self.rolls) != 18:
                raise ValueError("Invalid number of rolls for 8th frame")
            
            if self.current_frame == 7 and (self.is_strike(12) or self.is_spare(11)):
                if len(self.rolls) != 18:
                    raise ValueError("Invalid number of rolls for 7th frame")
            elif self.current_frame == 7 and len(self.rolls) != 17:
                raise ValueError("Invalid number of rolls for 7th frame")
            
            if self.current_frame == 6 and (self.is_strike(10) or self.is_spare(9)):
                if len(self.rolls) != 17:
                    raise ValueError("Invalid number of rolls for 6th frame")
            elif self.current_frame == 6 and len(self.rolls) != 16:
                raise ValueError("Invalid number of rolls for 6th frame")
            
            if self.current_frame == 5 and (self.is_strike(8) or self.is_spare(7)):
                if len(self.rolls) != 16:
                    raise ValueError("Invalid number of rolls for 5th frame")
            elif self.current_frame == 5 and len(self.rolls) != 15:
                raise ValueError("Invalid number of rolls for 5th frame")
            
            if self.current_frame == 4 and (self.is_strike(6) or self.is_spare(5)):
                if len(self.rolls) != 15:
                    raise ValueError("Invalid number of rolls for 4th frame")
            elif self.current_frame == 4 and len(self.rolls) != 14:
                raise ValueError("Invalid number of rolls for 4th frame")
            
            if self.current_frame == 3 and (self.is_strike(4) or self.is_spare(3)):
                if len(self.rolls) != 14:
                    raise ValueError("Invalid number of rolls for 3rd frame")
            elif self.current_frame == 3 and len(self.rolls) != 13:
                raise ValueError("Invalid number of rolls for 3rd frame")
            
            if self.current_frame == 2 and (self.is_strike(2) or self.is_spare(1)):
                if len(self.rolls) != 13:
                    raise ValueError("Invalid number of rolls for 2nd frame")
            elif self.current_frame == 2 and len(self.rolls) != 12:
                raise ValueError("Invalid number of rolls for 2nd frame")
            
            if self.current_frame == 1 and (self.is_strike(0) or self.is_spare(0)):
                if len(self.rolls) != 12:
                    raise ValueError("Invalid number of rolls for 1st frame")
            elif self.current_frame == 1 and len(self.rolls) != 11:
                raise ValueError("Invalid number of rolls for 1st frame")

        if self.is_strike(self.frame_index - 1):
            self.rolls[self.frame_index - 2] += pins
        elif self.is_spare(self.frame_index - 1):
            self.rolls[self.frame_index - 2] += pins
        
        self.frame_index += 1
        
        if pins == 10:
            self.current_frame += 1

    def score(self):
        if len(self.rolls) != 21:
            raise ValueError("Not enough rolls for a complete game")
        
        score = 0
        frame_index = 0
        
        for _ in range(10):
            if self.is_strike(frame_index):
                score += 10 + self.rolls[frame_index + 1] + self.rolls[frame_index + 2]
                frame_index += 1
            elif self.is_spare(frame_index):
                score += 10 + self.rolls[frame_index + 2]
                frame_index += 2
            else:
                score += self.rolls[frame_index] + self.rolls[frame_index + 1]
                frame_index += 2
        
        return score

    def is_strike(self, index):
        return self.rolls[index] == 10

    def is_spare(self, index):
        return self.rolls[index] + self.rolls[index + 1] == 10
