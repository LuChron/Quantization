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
        if isinstance(inputs, InputCell):
            inputs = [inputs]
        self.inputs = inputs
        self.compute_function = compute_function
        self.value = self._compute_value()
        self.callbacks = []
        self._register_input_callbacks()

    def _compute_value(self):
        return self.compute_function(*[cell.value for cell in self.inputs])

    def add_callback(self, callback):
        self.callbacks.append(callback)

    def remove_callback(self, callback):
        self.callbacks.remove(callback)

    def _update_value(self):
        new_value = self._compute_value()
        if self.value != new_value:
            self.value = new_value
            self._notify_callbacks()

    def _register_input_callbacks(self):
        for input_cell in self.inputs:
            input_cell.add_callback(self._update_value)

    def _unregister_input_callbacks(self):
        for input_cell in self.inputs:
            input_cell.remove_callback(self._update_value)

    def __del__(self):
        self._unregister_input_callbacks()
