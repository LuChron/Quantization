class Scale:
    SHARP_SCALE = ['A', 'A♯', 'B', 'C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯']
    FLAT_SCALE = ['A', 'B♭', 'B', 'C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭']

    def __init__(self, tonic):
        self.tonic = tonic.upper()
        self.scale_type = self._determine_scale_type()

    def _determine_scale_type(self):
        if self.tonic in ['C', 'A']:
            return 'sharp'
        elif self.tonic in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
            return 'flat'
        else:
            raise ValueError("Invalid tonic")

    def chromatic(self):
        scale = self.SHARP_SCALE if self.scale_type == 'sharp' else self.FLAT_SCALE
        index = scale.index(self.tonic)
        return scale[index:] + scale[:index]

    def interval(self, intervals):
        scale = self.chromatic()
        result = [self.tonic]
        current_index = 0

        for interval in intervals:
            steps = 1 if interval == 'm' else 2
            if interval == 'A':
                steps += 1
            current_index = (current_index + steps) % len(scale)
            result.append(scale[current_index])

        return result
