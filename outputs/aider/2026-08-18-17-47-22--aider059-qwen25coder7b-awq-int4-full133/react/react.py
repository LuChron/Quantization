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
        self.value = self._compute_value()
        self.callbacks = []
        self._add_input_dependencies()

    def _compute_value(self):
        return self.compute_function(*[cell.value for cell in self.inputs])

    def _add_input_dependencies(self):
        for input_cell in self.inputs:
            input_cell.callbacks.append(self._recompute)

    def _recompute(self):
        new_value = self._compute_value()
        if self.value != new_value:
            self.value = new_value
            self._notify_callbacks()

    def add_callback(self, callback):
        self.callbacks.append(callback)
        if len(self.callbacks) == 1:
            self._add_input_dependencies()

    def remove_callback(self, callback):
        self.callbacks.remove(callback)
        if not self.callbacks:
            self._remove_input_dependencies()

    def _remove_input_dependencies(self):
        for input_cell in self.inputs:
            input_cell.callbacks.remove(self._recompute)
