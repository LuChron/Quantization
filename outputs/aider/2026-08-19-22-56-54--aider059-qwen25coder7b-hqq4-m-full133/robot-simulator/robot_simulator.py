# Globals for the directions
EAST = 'E'
NORTH = 'N'
WEST = 'W'
SOUTH = 'S'

DIRECTIONS = [NORTH, EAST, SOUTH, WEST]

class Robot:
    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.direction_index = DIRECTIONS.index(direction)
        self.x_pos = x_pos
        self.y_pos = y_pos

    def turn_right(self):
        self.direction_index = (self.direction_index + 1) % len(DIRECTIONS)

    def turn_left(self):
        self.direction_index = (self.direction_index - 1) % len(DIRECTIONS)

    def advance(self):
        direction = DIRECTIONS[self.direction_index]
        if direction == NORTH:
            self.y_pos += 1
        elif direction == EAST:
            self.x_pos += 1
        elif direction == SOUTH:
            self.y_pos -= 1
        elif direction == WEST:
            self.x_pos -= 1

    def simulate(self, instructions):
        for instruction in instructions:
            if instruction == 'R':
                self.turn_right()
            elif instruction == 'L':
                self.turn_left()
            elif instruction == 'A':
                self.advance()

    @property
    def coordinates(self):
        return (self.x_pos, self.y_pos)
