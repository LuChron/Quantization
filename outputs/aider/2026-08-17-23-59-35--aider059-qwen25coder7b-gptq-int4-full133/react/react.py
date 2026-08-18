class InputCell:
    def __init__(self, initial_value):
        self.value = initial_value
        self.callbacks = []

    def get_value(self):
        return self.value

    def set_value(self, new_value):
        if self.value != new_value:
            self.value = new_value
            self._notify_callbacks()

    def _notify_callbacks(self):
        for callback in self.callbacks:
            callback()


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self.value = self._compute_value()
        self.callbacks = []
        self._register_input_callbacks()

    def get_value(self):
        return self.value

    def add_callback(self, callback):
        self.callbacks.append(callback)

    def remove_callback(self, callback):
        self.callbacks.remove(callback)

    def _compute_value(self):
        return self.compute_function([cell.get_value() for cell in self.inputs])

    def _update_value(self):
        new_value = self._compute_value()
        if self.value != new_value:
            self.value = new_value
            self._notify_callbacks()

    def _register_input_callbacks(self):
        for input_cell in self.inputs:
            input_cell.add_callback(self._update_value)


# Example usage:
if __name__ == "__main__":
    def add(a, b):
        return a + b

    input1 = InputCell(5)
    input2 = InputCell(10)
    compute_cell = ComputeCell([input1, input2], add)

    def callback():
        print(f"ComputeCell value changed to: {compute_cell.get_value()}")

    compute_cell.add_callback(callback)

    input1.set_value(7)
    input2.set_value(15)
