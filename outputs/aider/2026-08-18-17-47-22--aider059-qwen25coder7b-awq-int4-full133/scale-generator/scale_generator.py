class Scale:
    SHARP_SCALE = ['A', 'A♯', 'B', 'C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯']
    FLAT_SCALE = ['A', 'B♭', 'B', 'C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭']

    def __init__(self, tonic):
        self.tonic = tonic.upper()
        self.scale_type = self._determine_scale_type()

    def _determine_scale_type(self):
        if self.tonic in self.SHARP_SCALE:
            return 'sharp'
        elif self.tonic in self.FLAT_SCALE:
            return 'flat'
        else:
            raise ValueError("Invalid tonic")

    def chromatic(self):
        if self.scale_type == 'sharp':
            index = self.SHARP_SCALE.index(self.tonic)
            return self.SHARP_SCALE[index:] + self.SHARP_SCALE[:index]
        else:
            index = self.FLAT_SCALE.index(self.tonic)
            return self.FLAT_SCALE[index:] + self.FLAT_SCALE[:index]

    def interval(self, intervals):
        scale = [self.tonic]
        current_index = self.SHARP_SCALE.index(self.tonic) if self.scale_type == 'sharp' else self.FLAT_SCALE.index(self.tonic)

        for interval in intervals:
            if interval == 'm':
                steps = 1
            elif interval == 'M':
                steps = 2
            elif interval == 'A':
                steps = 3
            else:
                raise ValueError("Invalid interval")

            if self.scale_type == 'sharp':
                current_index = (current_index + steps) % len(self.SHARP_SCALE)
            else:
                current_index = (current_index + steps) % len(self.FLAT_SCALE)

            scale.append(self.SHARP_SCALE[current_index] if self.scale_type == 'sharp' else self.FLAT_SCALE[current_index])

        return scale
