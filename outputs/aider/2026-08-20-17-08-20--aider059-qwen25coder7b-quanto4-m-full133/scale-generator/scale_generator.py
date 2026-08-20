class Scale:
    SHARP_SCALE = ['A', 'A♯', 'B', 'C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯']
    FLAT_SCALE = ['A', 'B♭', 'B', 'C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭']

    def __init__(self, tonic):
        self.tonic = tonic.upper()
        if self.tonic in self.SHARP_SCALE:
            self.scale = self.SHARP_SCALE
        elif self.tonic in self.FLAT_SCALE:
            self.scale = self.FLAT_SCALE
        else:
            raise ValueError(f"Tonic '{tonic}' is not a valid note.")

    def chromatic(self):
        index = self.scale.index(self.tonic)
        return self.scale[index:] + self.scale[:index]

    def interval(self, intervals):
        result = [self.tonic]
        current_index = self.scale.index(self.tonic)

        for interval in intervals:
            steps = 0
            if interval == 'm':
                steps = 1
            elif interval == 'M':
                steps = 2
            elif interval == 'A':
                steps = 3

            current_index = (current_index + steps) % len(self.scale)
            result.append(self.scale[current_index])

        return result
