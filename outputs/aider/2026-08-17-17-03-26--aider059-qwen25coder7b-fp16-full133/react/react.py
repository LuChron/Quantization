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

    def add_callback(self, callback):
        if callback not in self.callbacks:
            self.callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self.value = self._compute_value()
        self.callbacks = []
        self._register_input_callbacks()

    def _compute_value(self):
        return self.compute_function([cell.value for cell in self.inputs])

    def _register_input_callbacks(self):
        for input_cell in self.inputs:
            input_cell.add_callback(self._update_value)

    def _update_value(self):
        new_value = self._compute_value()
        if self.value != new_value:
            self.value = new_value
            self._notify_callbacks()

    def add_callback(self, callback):
        if callback not in self.callbacks:
            self.callbacks.append(callback)
            # Register the callback with all input cells
            for input_cell in self.inputs:
                input_cell.add_callback(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)
            # Unregister the callback from all input cells
            for input_cell in self.inputs:
                input_cell.remove_callback(callback)
