class InputCell:
    def __init__(self, initial_value):
        self.value = initial_value
        self.callbacks = []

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
        self.value = None
        self.callbacks = []
        self._update_value()
        for input_cell in inputs:
            input_cell.add_callback(self._update_value)

    def add_callback(self, callback):
        self.callbacks.append(callback)

    def remove_callback(self, callback):
        self.callbacks.remove(callback)

    def _update_value(self):
        new_value = self.compute_function(*[cell.value for cell in self.inputs])
        if self.value != new_value:
            self.value = new_value
            self._notify_callbacks()
