class Scale:
    SHARP_SCALE = ['a', 'a#', 'b', 'c', 'c#', 'd', 'd#', 'e', 'f', 'f#', 'g', 'g#']
    FLAT_SCALE = ['a', 'bb', 'b', 'c', 'db', 'd', 'eb', 'e', 'f', 'gb', 'g', 'ab']

    def __init__(self, tonic):
        self.tonic = tonic.lower()
        self.scale = self.SHARP_SCALE if self.tonic in self.SHARP_SCALE else self.FLAT_SCALE

    def chromatic(self):
        start_index = self.scale.index(self.tonic)
        return self.scale[start_index:] + self.scale[:start_index]

    def interval(self, intervals):
        scale = self.chromatic()
        result = [self.tonic]
        current_index = 0

        for interval in intervals:
            if interval == 'm':
                steps = 1
            elif interval == 'M':
                steps = 2
            elif interval == 'A':
                steps = 3
            else:
                raise ValueError(f"Invalid interval: {interval}")

            current_index += steps
            result.append(scale[current_index % len(scale)])

        return result
