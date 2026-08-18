class Scale:
    SHARP_SCALE = ['A', 'A♯', 'B', 'C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯']
    FLAT_SCALE = ['A', 'B♭', 'B', 'C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭']

    def __init__(self, tonic):
        self.tonic = tonic.upper()
        self.scale_type = self._determine_scale_type(tonic)

    def _determine_scale_type(self, tonic):
        if tonic in ['C', 'A']:
            return 'sharp'
        elif tonic in ['F', 'B♭', 'E♭', 'A♭', 'D♭', 'G♭']:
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
        scale = self.chromatic() if self.scale_type == 'sharp' else self.FLAT_SCALE
        result = [self.tonic]
        current_index = scale.index(self.tonic)

        for interval in intervals:
            steps = 1 if interval == 'm' else 2
            if interval == 'A':
                steps += 1
            current_index = (current_index + steps) % len(scale)
            result.append(scale[current_index])

        return result
