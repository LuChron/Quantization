class BowlingGame:
    def __init__(self):
        self.frames = []
        self.current_frame = []

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")
        
        self.current_frame.append(pins)
        
        if len(self.current_frame) == 2:
            self.frames.append(self.current_frame)
            self.current_frame = []
        
        if len(self.frames) == 10:
            if len(self.current_frame) == 1:
                raise ValueError("Invalid number of pins in the last frame")
            self.frames.append(self.current_frame)

    def score(self):
        total_score = 0
        frame_index = 0
        
        while frame_index < 10:
            if self.is_strike(frame_index):
                total_score += 10 + self.strike_bonus(frame_index)
                frame_index += 1
            elif self.is_spare(frame_index):
                total_score += 10 + self.spare_bonus(frame_index)
                frame_index += 2
            else:
                total_score += sum(self.frames[frame_index])
                frame_index += 1
        
        return total_score

    def is_strike(self, index):
        return self.frames[index][0] == 10

    def is_spare(self, index):
        return sum(self.frames[index]) == 10

    def strike_bonus(self, index):
        if index + 1 >= len(self.frames):
            return 0
        if len(self.frames[index + 1]) == 1:
            return self.frames[index + 1][0]
        return sum(self.frames[index + 1])

    def spare_bonus(self, index):
        if index + 1 >= len(self.frames):
            return 0
        return self.frames[index + 1][0]
