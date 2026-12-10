"""Тесты интерпретатора."""

import unittest

from tests.helpers import run_example


class InterpreterTest(unittest.TestCase):
    """Проверка операций с памятью."""

    def test_copy(self):
        """Массив копируется на новый адрес."""
        memory = run_example("copy.csv")
        self.assertEqual(memory.cells[2000:2005], [10, 20, 30, 40, 50])


if __name__ == "__main__":
    unittest.main()
