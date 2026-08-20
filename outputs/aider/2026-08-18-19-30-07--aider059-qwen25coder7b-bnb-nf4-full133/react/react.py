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
        self._add_dependency_callbacks()

    def _compute_value(self):
        return self.compute_function([cell.value for cell in self.inputs])

    def _add_dependency_callbacks(self):
        for input_cell in self.inputs:
            input_cell.callbacks.append(self._update_value)

    def _update_value(self):
        new_value = self._compute_value()
        if self.value != new_value:
            self.value = new_value
            self._notify_callbacks()

    def add_callback(self, callback):
        self.callbacks.append(callback)
        if len(self.callbacks) == 1:
            self._add_dependency_callbacks()

    def remove_callback(self, callback):
        self.callbacks.remove(callback)
        if not self.callbacks:
            self._remove_dependency_callbacks()

    def _remove_dependency_callbacks(self):
        for input_cell in self.inputs:
            input_cell.callbacks.remove(self._update_value)


# Example usage
if __name__ == "__main__":
    import unittest

    class ReactTest(unittest.TestCase):
        def test_compute_cells_fire_callbacks(self):
            def compute_sum(values):
                return sum(values)

            a = InputCell(1)
            b = InputCell(2)
            c = ComputeCell([a, b], compute_sum)

            cb1_observer = []
            cb1 = lambda: cb1_observer.append(c.value)
            c.add_callback(cb1)

            a.set_value(3)
            self.assertEqual(len(cb1_observer), 1)
            self.assertEqual(cb1_observer[-1], 5)

            b.set_value(4)
            self.assertEqual(len(cb1_observer), 2)
            self.assertEqual(cb1_observer[-1], 7)

        # Add other test cases similarly

    unittest.main()
