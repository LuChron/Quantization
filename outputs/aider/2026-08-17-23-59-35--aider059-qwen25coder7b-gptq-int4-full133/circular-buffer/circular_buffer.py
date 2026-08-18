class BufferFullException(BufferError):
    """Exception raised when CircularBuffer is full.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


class BufferEmptyException(BufferError):
    """Exception raised when CircularBuffer is empty.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


class CircularBuffer:
    def __init__(self, capacity):
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.head = -1
        self.tail = -1
        self.size = 0

    def read(self):
        if self.is_empty():
            raise BufferEmptyException("Circular buffer is empty")
        value = self.buffer[self.head]
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return value

    def write(self, data):
        if self.is_full():
            raise BufferFullException("Circular buffer is full")
        if self.is_empty():
            self.head = 0
        self.tail = (self.tail + 1) % self.capacity
        self.buffer[self.tail] = data
        self.size += 1

    def overwrite(self, data):
        if self.is_full():
            self.head = (self.head + 1) % self.capacity
        else:
            self.size += 1
        self.tail = (self.tail + 1) % self.capacity
        self.buffer[self.tail] = data

    def clear(self):
        self.buffer = [None] * self.capacity
        self.head = -1
        self.tail = -1
        self.size = 0

    def is_full(self):
        return self.size == self.capacity

    def is_empty(self):
        return self.size == 0
