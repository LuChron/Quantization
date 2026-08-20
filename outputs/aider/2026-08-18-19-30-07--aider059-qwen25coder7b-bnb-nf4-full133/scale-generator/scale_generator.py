class Scale:
    SHARP_SCALE = ['A', 'A♯', 'B', 'C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯']
    FLAT_SCALE = ['A', 'B♭', 'B', 'C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭']

    def __init__(self, tonic):
        self.tonic = tonic.upper()
        self.scale_type = self._determine_scale_type(tonic)

    def _determine_scale_type(self, tonic):
        if tonic in ['A', 'A♯', 'B', 'C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯']:
            return 'SHARP'
        elif tonic in ['A♭', 'B♭', 'C', 'C♯', 'D', 'D♯', 'E♭', 'E', 'F', 'G♭', 'G', 'A']:
            return 'FLAT'
        else:
            raise ValueError("Invalid tonic")

    def chromatic(self):
        index = self.SHARP_SCALE.index(self.tonic)
        return self.SHARP_SCALE[index:] + self.SHARP_SCALE[:index]

    def interval(self, intervals):
        scale = self.chromatic() if self.scale_type == 'SHARP' else self.FLAT_SCALE
        result = [self.tonic]
        current_index = self.SHARP_SCALE.index(self.tonic) if self.scale_type == 'SHARP' else self.FLAT_SCALE.index(self.tonic)

        for interval in intervals:
            if interval == 'm':
                steps = 1
            elif interval == 'M':
                steps = 2
            elif interval == 'A':
                steps = 3
            else:
                raise ValueError("Invalid interval")

            current_index += steps
            if current_index >= len(scale):
                current_index -= len(scale)

            result.append(scale[current_index])

        return result
