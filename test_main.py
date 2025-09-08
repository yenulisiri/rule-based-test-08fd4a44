import unittest
from unittest.mock import patch, MagicMock
from calculator import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(10, 4)
        self.assertEqual(result, 6)
        self.assertEqual(self.calculator.getResult(), 6)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(7, 8)
        self.assertEqual(result, 56)
        self.assertEqual(self.calculator.getResult(), 56)

    def test_divide_functionality(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_decimal_number_operations(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_large_number_calculations(self):
        result = self.calculator.add(999999, 1)
        self.assertEqual(result, 1000000)
        self.assertEqual(self.calculator.getResult(), 1000000)

    def test_clear_function(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_sequential_operations(self):
        self.calculator.add(5, 3)
        self.calculator.subtract(self.calculator.getResult(), 2)
        self.assertEqual(self.calculator.getResult(), 6)

    def test_negative_number_handling(self):
        result = self.calculator.add(-5, 3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_addition_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('builtins.print')
    def test_subtraction_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 - 4.0 = 6.0")

    @patch('builtins.input', side_effect=['3', '7', '8', '6'])
    @patch('builtins.print')
    def test_multiplication_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("7.0 * 8.0 = 56.0")

    @patch('builtins.input', side_effect=['4', '15', '3', '6'])
    @patch('builtins.print')
    def test_division_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("15.0 / 3.0 = 5.0")

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_division_by_zero_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared!")
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['invalid', '6'])
    @patch('builtins.print')
    def test_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid choice! Please enter 1-6.")

    @patch('builtins.input', side_effect=['1', 'a', '5', '3', '6'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Please enter a valid number!")
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('builtins.print')
    def test_keyboard_interrupt(self, mock_print, mock_input):
        with self.assertRaises(StopIteration):
          self.ui.start()
        mock_print.assert_any_call("Goodbye!")

if __name__ == '__main__':
    unittest.main()