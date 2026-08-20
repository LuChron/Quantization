import io
import socket

class MeteredFile(io.BufferedRandom):
    """Implement using a subclassing model."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.read_bytes = 0
        self.write_bytes = 0
        self.read_ops = 0
        self.write_ops = 0

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            # Handle exception if one was raised
            return False  # Propagate the exception
        return True  # No exception, do not propagate

    def __iter__(self):
        return self

    def __next__(self):
        return next(super())

    def read(self, size=-1):
        data = super().read(size)
        self.read_bytes += len(data)
        self.read_ops += 1
        return data

    @property
    def read_bytes(self):
        return self._read_bytes

    @read_bytes.setter
    def read_bytes(self, value):
        self._read_bytes = value

    @property
    def read_ops(self):
        return self._read_ops

    @read_ops.setter
    def read_ops(self, value):
        self._read_ops = value

    def write(self, b):
        bytes_written = super().write(b)
        self.write_bytes += bytes_written
        self.write_ops += 1
        return bytes_written

    @property
    def write_bytes(self):
        return self._write_bytes

    @write_bytes.setter
    def write_bytes(self, value):
        self._write_bytes = value

    @property
    def write_ops(self):
        return self._write_ops

    @write_ops.setter
    def write_ops(self, value):
        self._write_ops = value


class MeteredSocket:
    """Implement using a delegation model."""

    def __init__(self, socket):
        self.socket = socket
        self.recv_bytes = 0
        self.send_bytes = 0
        self.recv_ops = 0
        self.send_ops = 0

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            # Handle exception if one was raised
            return False  # Propagate the exception
        return True  # No exception, do not propagate

    def recv(self, bufsize, flags=0):
        data = self.socket.recv(bufsize, flags)
        self.recv_bytes += len(data)
        self.recv_ops += 1
        return data

    @property
    def recv_bytes(self):
        return self._recv_bytes

    @recv_bytes.setter
    def recv_bytes(self, value):
        self._recv_bytes = value

    @property
    def recv_ops(self):
        return self._recv_ops

    @recv_ops.setter
    def recv_ops(self, value):
        self._recv_ops = value

    def send(self, data, flags=0):
        bytes_sent = self.socket.send(data, flags)
        self.send_bytes += bytes_sent
        self.send_ops += 1
        return bytes_sent

    @property
    def send_bytes(self):
        return self._send_bytes

    @send_bytes.setter
    def send_bytes(self, value):
        self._send_bytes = value

    @property
    def send_ops(self):
        return self._send_ops

    @send_ops.setter
    def send_ops(self, value):
        self._send_ops = value
