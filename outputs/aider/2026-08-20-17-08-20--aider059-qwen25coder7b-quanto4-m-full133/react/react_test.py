import unittest
from react import InputCell, ComputeCell

class ReactTest(unittest.TestCase):

    def test_basic_computation(self):
        input = InputCell(1)
        output = ComputeCell([input], lambda inputs: inputs[0] * 2)
        self.assertEqual(output.value, 2)

    def test_input_changes_propagate(self):
        input = InputCell(1)
        output = ComputeCell([input], lambda inputs: inputs[0] * 2)
        input.set_value(2)
        self.assertEqual(output.value, 4)

    def test_callback_cells_only_fire_on_change(self):
        input = InputCell(1)
        output = ComputeCell([input], lambda inputs: 111 if inputs[0] < 3 else 222)
        self.assertEqual(output.value, 111)
        input.set_value(3)
        self.assertEqual(output.value, 222)

    def test_callbacks_can_be_added_and_removed(self):
        input = InputCell(1)
        output = ComputeCell([input], lambda inputs: inputs[0] + 1)
        callback_fired = False
        def callback():
            nonlocal callback_fired
            callback_fired = True
        output.add_callback(callback)
        input.set_value(2)
        self.assertTrue(callback_fired)
        output.remove_callback(callback)
        input.set_value(3)
        self.assertFalse(callback_fired)

    def test_callbacks_can_fire_from_multiple_cells(self):
        input1 = InputCell(1)
        input2 = InputCell(2)
        plus_one = ComputeCell([input1], lambda inputs: inputs[0] + 1)
        sum_of_inputs = ComputeCell([input1, input2], lambda inputs: inputs[0] + inputs[1])
        self.assertEqual(sum_of_inputs.value, 3)
        input1.set_value(3)
        self.assertEqual(sum_of_inputs.value, 5)

if __name__ == '__main__':
    unittest.main()
